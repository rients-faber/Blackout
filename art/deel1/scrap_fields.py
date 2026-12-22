"""PICs 33-47: the fields of the scrap planet (part 3), after the author's
map (see CLAUDE.md). All neighbouring fields connect over open sand; where
there is no neighbour, heaps of junk close the edge off (and logic 81 says
so). The plates, nose cones and other loose things are objects (logic 80
and the rooms) and lie on the clear spots listed in SPOTS.

33 r2c0  34 r2c1  35 r2c2 (hot sand on the right)
36 r3c0  (32 is the hangar, r3c1)
37 r4c0 (hot sand on the left)  38 r4c1  39 r4c2  40 r4c3
41 r5c2 (the broken droid)
42 r1c0 (the road; a guard tower on the left)  43 r1c1  44 r1c2
   (the fence along the back of row 1, the factory behind it)
45 r0c0 the guard post  46 r0c1 the factory entrance  47 r0c2 the yard
"""

import math
import random

from agi import *
from scrap import *
from city import text

# exits per field: n, s, w, e (True = a neighbour)
EXITS = {
    33: "nse", 34: "nswe", 35: "nw", 36: "nse", 37: "ne", 38: "nwe", 39: "wes",
    40: "w", 41: "n", 42: "se", 43: "swe", 44: "sw",
}

# clear spots (x, baseline) where logic puts plates, noses and things
SPOTS = {
    33: [(60, 130), (96, 150), (100, 108)],
    34: [(30, 140), (110, 124)],
    35: [(40, 128), (60, 156), (90, 140)],
    36: [(40, 150), (100, 120)],
    37: [(90, 150), (52, 132)],
    38: [(30, 130), (110, 152)],
    39: [(64, 148), (118, 122)],
    40: [(40, 126), (90, 140)],
    41: [(74, 134), (44, 144), (78, 144)],
}

HOT = {35: (116, 159), 37: (0, 36)}


KEEP_CLEAR = []        # points along this field's tracks and doors


def clear_of_spots(n, x, base, w):
    for sx, sy in SPOTS.get(n, []):
        if abs(sx + 10 - x) < w // 2 + 18 and abs(sy - base) < 16:
            return False
    for tx, ty in KEEP_CLEAR:
        if abs(tx - x) < w // 2 + 8 and base - 24 < ty < base + 8:
            return False
    return True


def walls(p, n, exits, seed):
    """Heaps of junk closing off the edges without a neighbour."""
    rnd = random.Random(seed)
    if "w" not in exits and n not in (42, 37):
        for base in (104, 128, 152, 167):
            junk_heap(p, 6, base, 22, 22, seed + base)
    if "e" not in exits and n != 35:
        for base in (104, 128, 152, 167):
            junk_heap(p, 154, base, 22, 22, seed + base + 1)
    if "n" not in exits and n not in (42, 43, 44):
        for cx in range(10, 160, 26):
            junk_heap(p, cx + rnd.randint(-3, 3), 92, 30, 16, seed + cx)
    if "s" not in exits:
        # junk in the foreground, priority 15 so Stanley walks behind it
        for cx in range(8, 160, 24):
            before = p.vis.a.copy()
            junk_heap(p, cx + rnd.randint(-3, 3), 172, 28, 14, seed + cx + 7,
                      solid_heap=False)
            p.pri.a[p.vis.a != before] = 15
        p.pri.hline(0, 159, 160, 0)


EXIT_PTS = {"n": (80, 86), "s": (78, 172), "w": (-6, 132), "e": (166, 128)}


def crawler_tracks(p, n, exits, seed):
    """Tracks of the crawler that works the fields, from every way out to
    the middle of the field (the author: paths, like the ones people wear,
    made here by something on caterpillar tracks)."""
    rnd = random.Random(seed)
    mid = (rnd.randint(64, 96), rnd.randint(120, 138))
    for e in exits:
        if n in (42, 43, 44) and e == "n":
            continue
        ex, ey = EXIT_PTS[e]
        bend = ((ex + mid[0]) // 2 + rnd.randint(-14, 14), (ey + mid[1]) // 2 + rnd.randint(-6, 6))
        KEEP_CLEAR.extend(tracks(p, [(ex, ey), bend, mid], seed + ord(e)))


def back_row(p, n, seed):
    """Tall heaps along the back of the field, overlapping the sky."""
    rnd = random.Random(seed)
    x = rnd.randint(-10, 10)
    while x < 170:
        w = rnd.randint(30, 50)
        blocked = any(abs(tx - x) < w // 2 + 8 and ty < 106 for tx, ty in KEEP_CLEAR)
        if not (n in HOT and HOT[n][0] - 10 <= x <= HOT[n][1] + 10) and not blocked:
            junk_heap(p, x, rnd.randint(94, 100), w, rnd.randint(14, 30), seed + x)
        x += w - rnd.randint(4, 14) + rnd.randint(10, 30)


def heaps(p, n, seed, count):
    rnd = random.Random(seed)
    placed = 0
    tries = 0
    while placed < count and tries < 200:
        tries += 1
        w = rnd.randint(30, 56)
        cx = rnd.randint(30, 130)
        base = rnd.randint(108, 160)
        if n in HOT and HOT[n][0] - 14 <= cx <= HOT[n][1] + 14:
            continue
        if not clear_of_spots(n, cx, base, w):
            continue
        junk_heap(p, cx, base, w, rnd.randint(18, 36), seed + tries)
        placed += 1


def hangar_bldg(p, x0, x1, base, door=None):
    """The abandoned hangar seen from outside: corrugated grey metal with a
    rounded roof, rust streaks, a dark door."""
    v, pr = p.vis, p.pri
    before = v.a.copy()
    top = base - 34
    cx, rx = (x0 + x1) // 2, (x1 - x0) // 2
    v.ellipse(cx, top + 6, rx, 10, LGREY)
    v.rect(x0, top + 6, x1, base, LGREY)
    for x in range(x0 + 2, x1, 3):
        v.vline(x, top + 2, base, DGREY)
    for x in range(x0 + 5, x1, 11):
        v.vline(x, top + 10, top + 20, BROWN)
    v.frame(x0, top + 6, x1, base, BLACK)
    for x in range(x0, x1 + 1):
        d = abs(x - cx) / max(1, rx)
        y = round(top + 6 - 10 * max(0.0, 1 - d * d) ** 0.5)
        v.px(x, y, BLACK)
    if door:
        dx0, dx1 = door
        v.rect(dx0, base - 18, dx1, base, BLACK)
        v.rect(dx0 + 1, base - 17, dx1 - 1, base, DGREY)
        v.hline(dx0, dx1, base - 19, YELLOW)
    text_y = top + 12
    p.pri.a[v.a != before] = band(base)
    pr.hline(x0, x1, base, 0)


def factory(p, horizon=HORIZON, entrance=False, seed=4600):
    """The droid factory behind the fence: a long grey building with saw
    tooth roofs, chimneys and warning stripes."""
    v = p.vis
    rnd = random.Random(seed)
    base = horizon + 6
    v.rect(0, base - 30, 159, base, DGREY)
    for x in range(0, 160, 20):
        v.poly([(x, base - 30), (x + 14, base - 42), (x + 14, base - 30)], LGREY)
        v.line(x, base - 30, x + 14, base - 42, BLACK)
        v.vline(x + 14, base - 42, base - 30, BLACK)
    for x in (12, 64, 130):
        v.rect(x, base - 56, x + 5, base - 30, LGREY)
        v.frame(x, base - 56, x + 5, base - 30, BLACK)
        v.hline(x, x + 5, base - 50, LRED)
        for k in range(3):
            v.ellipse(x + 3 + k * 2, base - 60 - k * 4, 3 - k // 2, 2, DGREY)
    for x in range(4, 156, 9):
        v.rect(x, base - 24, x + 4, base - 20, BLACK)
        if rnd.random() < 0.4:
            v.rect(x + 1, base - 23, x + 3, base - 21, YELLOW)
    for x in range(0, 160, 4):
        v.px(x, base - 4, YELLOW)
        v.px(x + 1, base - 4, YELLOW)
    v.hline(0, 159, base - 30, BLACK)
    v.hline(0, 159, base, BLACK)


def road(p, y0, y1):
    """The grey service road along the fence."""
    v, pr = p.vis, p.pri
    v.rect(0, y0, 159, y1, DGREY)
    v.hline(0, 159, y0, BLACK)
    v.hline(0, 159, y1, BLACK)
    for x in range(0, 160, 12):
        v.hline(x, x + 5, (y0 + y1) // 2, YELLOW)
    rnd = random.Random(y0)
    for _ in range(20):
        v.px(rnd.randint(0, 159), rnd.randint(y0 + 1, y1 - 1), LGREY)


def help_me(v, x, y):
    """HELP ME, scratched into the sand by a claw."""
    letters = {"H": ["#.#", "#.#", "###", "#.#", "#.#"], "E": ["###", "#..", "##.", "#..", "###"],
               "L": ["#..", "#..", "#..", "#..", "###"], "P": ["###", "#.#", "###", "#..", "#.."],
               "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#"], " ": ["..", "..", "..", "..", ".."]}
    cx = x
    for ch in "HELP ME":
        g = letters[ch]
        for j, row in enumerate(g):
            for i, c in enumerate(row):
                if c == "#":
                    v.rect(cx + 2 * i, y + j, cx + 2 * i + 1, y + j, BROWN)
        cx += 2 * len(g[0]) + 2


HOLES = {43: (50, 102), 44: (90, 140), 46: (50, 102), 47: (90, 140)}


DOORS = {38: [(80, 100), (80, 112)]}


def field(n, seed, hole=None):
    p = Picture()
    KEEP_CLEAR.clear()
    KEEP_CLEAR.extend(DOORS.get(n, []))
    exits = EXITS.get(n, "")
    suns = ((118, 20, 9), (34, 32, 5)) if n % 2 else ((40, 18, 9), (128, 34, 5))
    desert_sky(p.vis, suns=suns)
    far_scrap(p, seed)
    if n in (42, 43, 44):
        factory(p, seed=seed + 1)
    sand(p, seed + 2)
    if n in HOT:
        hot_sand(p, *HOT[n], seed + 3)
    if n not in (42, 43, 44):
        crawler_tracks(p, n, exits, seed + 9)
        back_row(p, n, seed + 8)
    if n == 34:
        pass
    if n == 36:
        hangar_bldg(p, 120, 159, 136)
    if n == 38:
        hangar_bldg(p, 40, 120, 98, door=(70, 90))
    if n in (42, 43, 44):
        road(p, 104, 116)
        fence(p, 100, hole=hole, weak=None if hole else HOLES.get(n))
    walls(p, n, exits, seed + 4)
    heaps(p, n, seed + 5, 2 if n in (42, 43, 44) else 3)
    if n == 42:
        guard_tower(p, 16, 150)
    if n == 41:
        help_me(p.vis, 40, 140)
    frame(p.vis, seed + 6)
    if n in (42, 43, 44):
        fence_barrier(p, 100, hole=hole)
    return p


def behind_fence(n, seed, hole=None):
    """Row 0: the factory grounds, seen from just inside the fence (which
    runs along the bottom of the screen)."""
    p = Picture()
    desert_sky(p.vis, suns=((140, 16, 8), (60, 26, 5)), horizon=70)
    far_scrap(p, seed, horizon=70)
    v, pr = p.vis, p.pri
    v.rect(0, 71, 159, 167, LGREY)
    for y in range(71, 168, 8):
        v.hline(0, 159, y, DGREY)
    for y in range(71, 168):
        pr.hline(0, 159, y, band(y))
    if n == 46:
        # the factory front with the goods lift
        v.rect(10, 20, 150, 104, DGREY)
        v.frame(10, 20, 150, 104, BLACK)
        for x in range(10, 150, 20):
            v.poly([(x, 20), (x + 14, 8), (x + 14, 20)], LGREY)
            v.line(x, 20, x + 14, 8, BLACK)
        v.rect(52, 50, 108, 104, BLACK)
        v.rect(55, 54, 79, 104, LGREY)
        v.rect(81, 54, 105, 104, LGREY)
        v.vline(80, 54, 104, BLACK)
        for y in range(56, 104, 6):
            v.hline(56, 78, y, DGREY)
            v.hline(82, 104, y, DGREY)
        v.rect(30, 30, 130, 44, BLACK)
        v.frame(30, 30, 130, 44, YELLOW)
        text(v, 50, 32, "AUTOMATED DROID", YELLOW)
        text(v, 37, 38, "MANUFACTURING FACILITY", YELLOW)
        for x in range(10, 151, 4):
            v.px(x, 104, YELLOW)
            v.px(x + 1, 104, YELLOW)
        for y in range(20, 105):
            pr.hline(10, 150, y, 4)
        pr.hline(0, 159, 106, 0)
        pr.hline(56, 104, 106, band(106))
    elif n == 47:
        v.rect(0, 30, 159, 84, DGREY)
        for x in range(0, 160, 20):
            v.poly([(x, 30), (x + 14, 18), (x + 14, 30)], LGREY)
            v.line(x, 30, x + 14, 18, BLACK)
        v.frame(0, 30, 159, 84, BLACK)
        # crates and a dark gap between two containers (where someone hides)
        for x0, x1, top, c in ((10, 50, 88, BROWN), (64, 100, 92, BLUE), (110, 150, 86, LRED)):
            v.rect(x0, top, x1, 116, c)
            v.frame(x0, top, x1, 116, BLACK)
            for x in range(x0 + 3, x1, 4):
                v.vline(x, top + 2, 114, BLACK)
        v.rect(51, 90, 63, 116, BLACK)
        for y in range(84, 117):
            pr.hline(10, 150, y, band(116))
        pr.hline(0, 159, 117, 0)
    else:
        # the guard post: two towers and a gate
        guard_tower(p, 30, 140, facing=1)
        guard_tower(p, 130, 140, facing=-1)
        v.rect(0, 60, 159, 84, DGREY)
        v.frame(0, 60, 159, 84, BLACK)
        pr.hline(0, 159, 100, 0)
    fence(p, 166, hole=hole, weak=None if hole else HOLES.get(n), front=True)
    frame(v, seed + 1)
    fence_barrier(p, 166, hole=hole, front=True)
    return p


def build(out_dir, preview_dir=None):
    for n in range(33, 45):
        p = field(n, n * 101)
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    for n in (45, 46, 47):
        p = behind_fence(n, n * 101)
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    # the same with a hole cut in the fence (pic n + 100)
    for n in (43, 44):
        field(n, n * 101, HOLES[n]).save(f"{out_dir}/pic/{n + 100}.agipic")
    for n in (46, 47):
        behind_fence(n, n * 101, HOLES[n]).save(f"{out_dir}/pic/{n + 100}.agipic")
