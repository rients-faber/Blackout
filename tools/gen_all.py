#!/usr/bin/env python3
"""Blackout: put the chapters together (run by build.sh).

Every chapter is a module tools/gen_chN.py (N = 0..6) with:
  DEFINES  '#define name fN / vN / number' lines (its own ranges, RANGES)
  WORDS    {group: "word word ..."}: new groups in its range, or more
           synonyms for a group that exists (tools/words.py looks words up)
  ITEMS    [(number, "inventory name", "look-word", "text of LOOK / the
           inventory screen")]
  DEATHS   [(number, "death_name", "message")]
  STOPS    [(room, "AGI statements: what was won between the stop before
           and the arrival in this room, and score = N;")]: every room of
           the chapter once, in the order of the game (tour and warp)
  DONE     AGI statements: what was won between the last stop and the end
           of the chapter, and score = <the running total> (pasted before
           the next chapter's first stop)
  GLOBAL   (optional) replies that work in every room (logic 90)
  logics() -> {room number: logic text}

This tool writes scripts/<room>.agilogic, scripts/defines.agilogic (from
scripts/defines.base), logics 77 (tour/warp), 89 (items), 90 (global
replies), 94 (deaths), src/words.txt (from src/words.base.txt) and
src/object.json, and checks: flag/var ranges, double words, every word of
every said(), the points (BUDGET, 255 in all).
"""
import importlib
import json
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
sys.path[:0] = [TOOLS, os.path.join(ROOT, "art")] + [os.path.join(ROOT, "art", d)
                                                    for d in ("deel1", "deel2", "deel3")]
import genlib                                   # noqa: E402
from genlib import pr, wrap                     # noqa: E402

BUDGET = {0: 30, 1: 35, 2: 45, 3: 30, 4: 35, 5: 35, 6: 45}      # = 255
ROOMS = {0: range(1, 7), 1: range(7, 14), 2: range(14, 22), 3: range(22, 28),
         4: range(28, 34), 5: range(34, 40), 6: range(40, 50)}
RANGES = {   # ch: (flags, vars, items, word groups, death types)
    0: (range(113, 130), range(120, 130), range(1, 10), range(660, 700), range(2, 10)),
    1: (range(130, 150), range(130, 140), range(10, 16), range(700, 740), range(10, 20)),
    2: (range(150, 170), range(140, 150), range(16, 22), range(740, 780), range(20, 30)),
    3: (range(170, 185), range(150, 160), range(22, 27), range(780, 820), range(30, 40)),
    4: (range(185, 200), range(160, 170), range(27, 32), range(820, 860), range(40, 50)),
    5: (range(200, 220), range(170, 180), range(32, 37), range(860, 900), range(50, 60)),
    6: (range(220, 240), range(180, 190), range(37, 42), range(900, 940), range(60, 70)),
}


def fail(msg):
    print("gen_all ERROR: " + msg)
    sys.exit(1)


def load():
    mods = {}
    for ch in range(7):
        if os.path.exists(os.path.join(TOOLS, f"gen_ch{ch}.py")):
            mods[ch] = importlib.import_module(f"gen_ch{ch}")
    return mods


# ---------------------------------------------------------------- defines
def defines(mods):
    s = open(os.path.join(ROOT, "scripts", "defines.base")).read()
    seen = {}
    for ch, m in mods.items():
        fl, va, _, _, de = RANGES[ch]
        s += f"\n// --- chapter {ch} (tools/gen_ch{ch}.py) ---\n" + m.DEFINES.strip() + "\n"
        for name, kind, num in re.findall(r"#define\s+(\w+)\s+([fv]?)(\d+)\b", m.DEFINES):
            num = int(num)
            ok = {"f": fl, "v": va, "": range(0, 256)}[kind]
            if kind and num not in ok:
                fail(f"chapter {ch}: {name} = {kind}{num} is outside its range "
                     f"{kind}{ok.start}..{kind}{ok.stop - 1}")
            if kind and (kind, num) in seen:
                fail(f"chapter {ch}: {kind}{num} used twice ({name}, {seen[(kind, num)]})")
            seen[(kind, num)] = name
        for num, name, _ in m.DEATHS:
            if num not in de:
                fail(f"chapter {ch}: death {name} = {num} outside {de.start}..{de.stop - 1}")
            s += f"#define {name} {num}\n"
    open(os.path.join(ROOT, "scripts", "defines.agilogic"), "w").write(s)


# ------------------------------------------------------------------ words
def words(mods):
    groups, where = {}, {}
    for line in open(os.path.join(ROOT, "src", "words.base.txt")):
        if not line.strip():
            continue
        g, ws = line.split(":", 1)
        groups[int(g)] = ws.split()
        for w in ws.split():
            where[w] = int(g)
    for ch, m in mods.items():
        for g, ws in m.WORDS.items():
            if g not in groups and g not in RANGES[ch][3]:
                fail(f"chapter {ch}: new word group {g} outside its range")
            for w in ws.split():
                if not re.fullmatch(r"[a-z][a-z0-9'_.-]*", w):
                    fail(f"chapter {ch}: word '{w}' must be lower case and start with a letter")
                if w in where and where[w] != g:
                    # the first chapter that defines a word keeps it: said("w")
                    # then means that group everywhere
                    print(f"gen_all note: chapter {ch}: '{w}' (group {g}) stays in "
                          f"group {where[w]}")
                    continue
                if w not in where:
                    groups.setdefault(g, []).append(w)
                    where[w] = g
    with open(os.path.join(ROOT, "src", "words.txt"), "w") as f:
        f.write("\n".join(f"{g}: {' '.join(groups[g])}" for g in sorted(groups)))
    return where


def check_said(where):
    bad = set()
    for name in sorted(os.listdir(os.path.join(ROOT, "scripts"))):
        if not name.endswith(".agilogic") or name in ("defines.agilogic", "99.agilogic"):
            continue
        text = open(os.path.join(ROOT, "scripts", name)).read()
        for args in re.findall(r"said\(([^)]*)\)", text):
            for w in re.findall(r'"([^"]*)"', args):
                if w in ("anyword", "rol"):
                    continue
                if w not in where:
                    bad.add(f"{name}: said() word '{w}' is not in the dictionary")
                elif where[w] == 0:
                    bad.add(f"{name}: said() word '{w}' is a group-0 word (ignored by the "
                            f"parser): leave it out")
    if bad:
        fail("\n  " + "\n  ".join(sorted(bad)))


# ------------------------------------------------------------------ items
def items(mods):
    objs = {}
    s = """// GENERATED by tools/gen_all.py: logic 89, descriptions of the inventory
// items (set inv_item first). Edit ITEMS in tools/gen_chN.py.

#include "defines.agilogic"

"""
    glob = ""
    for ch, m in mods.items():
        for num, name, word, text in m.ITEMS:
            if num not in RANGES[ch][2]:
                fail(f"chapter {ch}: item {num} ({name}) outside its range")
            objs[num] = name
            s += f"if (inv_item == {num}) {{\n" + pr(text, "  ") + "}\n\n"
            forms = [f'said("look", {", ".join(chr(34) + w + chr(34) for w in alt.split())})'
                     for alt in word.split("|")]
            forms += [f.replace('"look"', '"read"') for f in forms[:1]]
            glob += (f'  if (has("{name}") &&\n      (' + " ||\n       ".join(forms)
                     + f")) {{\n    inv_item = {num};\n    call(89);\n  }}\n")
    s += "return();\n"
    open(os.path.join(ROOT, "scripts", "89.agilogic"), "w").write(s)
    lst = [{"name": objs.get(i, "?"), "startingRoomNumber": 0}
           for i in range(max(objs, default=0) + 1)]
    json.dump({"maxAnimatedObjects": 16, "objects": lst},
              open(os.path.join(ROOT, "src", "object.json"), "w"), indent=2)
    return glob


# ----------------------------------------------------------------- deaths
def deaths(mods):
    base = open(os.path.join(ROOT, "scripts", "94.base")).read()
    s = ""
    for ch, m in mods.items():
        for num, name, text in m.DEATHS:
            s += (f"  if (death_type == {name}) {{\n    print.at({wrap(text)},\n"
                  f"             3, 12, 27);\n  }}\n\n")
    open(os.path.join(ROOT, "scripts", "94.agilogic"), "w").write(
        base.replace("// DEATHS\n", s))


# ------------------------------------------------------------ tour / warp
def tour(mods):
    stops = [(1, "")]
    done = ""
    for ch, m in mods.items():
        rooms = [r for r, _ in m.STOPS]
        want = [r for r in ROOMS[ch] if r != 1]
        if sorted(rooms) != sorted(want):
            fail(f"chapter {ch}: STOPS must hold each of its rooms once: {want}, got {rooms}")
        first = [(m.STOPS[0][0], done + "\n" + m.STOPS[0][1])]
        stops += first + list(m.STOPS[1:])
        done = getattr(m, "DONE", "")
    s = """// GENERATED by tools/gen_all.py: logic 77, the tour (CTRL-P) and the scene
// skip (ALT-N or "warp"): on to the next field with the items, flags and
// score of that point. Edit STOPS in tools/gen_chN.py. CTRL-P sets tour_on:
// hazards leave a reviewer alone.

#include "defines.agilogic"

stop.sound();
accept.input();
player.control();
status.line.on();
reset(disable_game_functions);
set(menu_enabled);
clear.lines(20, 24, 0);
reset(follow_off);
if (controller(key_tour)) {
  set(tour_on);
}
temp2 = 0;
"""
    for i, (r, _) in enumerate(stops):
        s += f"if (room_no == {r}) {{\n  temp2 = {i};\n}}\n"
    s += f"temp2++;\nif (temp2 > {len(stops) - 1}) {{\n  temp2 = 1;\n}}\n"
    for i, (r, code) in enumerate(stops):
        if code.strip():
            body = "\n".join("  " + l.strip() for l in code.strip().split("\n"))
            s += f"if (temp2 > {i - 1}) {{\n{body}\n}}\n"
    for i, (r, _) in enumerate(stops):
        if i:
            s += f"if (temp2 == {i}) {{\n  new.room({r});\n}}\n"
    s += "return();\n"
    open(os.path.join(ROOT, "scripts", "77.agilogic"), "w").write(s)


# ----------------------------------------------------------- global replies
def globals_(mods, item_looks):
    base = open(os.path.join(ROOT, "scripts", "90.base")).read()
    g = item_looks
    for ch, m in mods.items():
        g += getattr(m, "GLOBAL", "")
    open(os.path.join(ROOT, "scripts", "90.agilogic"), "w").write(
        base.replace("// GLOBAL\n", g))


def main():
    mods = load()
    for ch, m in mods.items():
        for n, text in m.logics().items():
            if n not in ROOMS[ch]:
                fail(f"chapter {ch} writes logic {n}, not one of its rooms")
            open(os.path.join(ROOT, "scripts", f"{n}.agilogic"), "w").write(text)
    defines(mods)
    where = words(mods)
    item_looks = items(mods)
    deaths(mods)
    tour(mods)
    globals_(mods, item_looks)
    check_said(where)
    total = 0
    for ch in mods:
        got = sum(n for (c, _), n in genlib.POINTS.items() if c == ch)
        total += got
        mark = "" if got == BUDGET[ch] else f"   <-- must be {BUDGET[ch]}"
        print(f"chapter {ch}: {got} points{mark}")
    print(f"total: {total} of 255")


if __name__ == "__main__":
    main()
