"""Scenes of the game as still pictures: a picture with its figures pasted
in at the spots the logic puts them (tools/make_story_pdf.py uses it).

scene(pic, objs) -> PIL image. objs = [(view, loop, cel, x, y[, priority])],
x/y the bottom-left corner as in position(). Priorities work as in the
game: a figure is hidden by picture pixels of a higher priority.
room_objs(room) reads a room's logic and returns what its new_room block
draws."""
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, HERE)
import agi                                           # noqa: E402

_views = {}
_pics = {}


def decode_view(data):
    loops = []
    for i in range(data[2]):
        lo = data[5 + 2 * i] | data[6 + 2 * i] << 8
        cels = []
        for j in range(data[lo]):
            co = lo + (data[lo + 1 + 2 * j] | data[lo + 2 + 2 * j] << 8)
            w, h, t = data[co], data[co + 1], data[co + 2] & 15
            p = co + 3
            rows = []
            for _ in range(h):
                row = []
                while data[p]:
                    b = data[p]
                    row += [b >> 4] * (b & 15)
                    p += 1
                p += 1
                row += [t] * (w - len(row))
                rows.append([None if c == t else c for c in row[:w]])
            cels.append(rows)
        loops.append(cels)
    return loops


def view(n):
    if n not in _views:
        with open(os.path.join(ROOT, "src", "view", f"{n}.agiview"), "rb") as f:
            _views[n] = decode_view(f.read())
    return _views[n]


def pic(n):
    if n not in _pics:
        with open(os.path.join(ROOT, "src", "pic", f"{n}.agipic"), "rb") as f:
            _pics[n] = agi.decode_pic(f.read())
    return _pics[n]


def cel_image(v, lp=0, cl=0, scale=4, flip=False):
    """One cel on a transparent background, pixels twice as wide as tall."""
    c = view(v)[lp][cl]
    im = Image.new("RGBA", (len(c[0]), len(c)), (0, 0, 0, 0))
    for y, r in enumerate(c):
        for x, p in enumerate(r):
            if p is not None:
                im.putpixel((x, y), agi.EGA[p] + (255,))
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im.resize((im.width * 2 * scale, round(im.height * 1.2 * scale)), Image.NEAREST)


def scene(n, objs=(), scale=3):
    vis, pri = pic(n)
    vis = vis.copy()
    eff = pri.copy()                    # control pixels take the priority below them
    for x in range(agi.W):
        last = 4
        for y in range(agi.H - 1, -1, -1):
            if pri[y, x] < 3:
                eff[y, x] = last
            else:
                last = pri[y, x]
    todo = []
    for o in objs:
        v, lp, cl, x, y = o[:5]
        p = o[5] if len(o) > 5 and o[5] is not None else agi.band(y)
        todo.append((p, y, v, lp, cl, x))
    for p, y, v, lp, cl, x in sorted(todo):
        c = view(v)[lp][cl]
        h = len(c)
        for j, r in enumerate(c):
            yy = y - h + 1 + j
            for i, col in enumerate(r):
                xx = x + i
                if col is not None and 0 <= xx < agi.W and 0 <= yy < agi.H and p >= eff[yy, xx]:
                    vis[yy, xx] = col
    im = Image.new("RGB", (agi.W, agi.H))
    im.putdata([agi.EGA[c] for c in vis.flatten()])
    return im.resize((agi.W * 2 * scale, round(agi.H * 1.2 * scale)), Image.NEAREST)


def room_objs(room):
    """What a room's new_room block draws: {name: (view, loop, cel, x, y, pri)}."""
    src = open(os.path.join(ROOT, "scripts", f"{room}.agilogic")).read()
    i = src.find("if (new_room)")
    if i < 0:
        return {}
    depth, j = 0, src.index("{", i)
    k = j
    while True:
        if src[k] == "{":
            depth += 1
        elif src[k] == "}":
            depth -= 1
            if depth == 0:
                break
        k += 1
    defs = dict(re.findall(r"#define\s+(\w+)\s+(o\d+)", src))
    st, drawn = {}, []
    depth = 0
    for ln in src[j:k].split("\n"):
        depth += ln.count("{") - ln.count("}")
        m = re.match(r"\s*(set\.view|set\.loop|set\.cel|set\.priority|position|draw)\((\w+)(?:, (\d+))?(?:, (\d+))?\)", ln)
        if not m:
            continue
        op, name, a, b = m.groups()
        d = st.setdefault(name, {})
        top = depth <= 1 or op in ("draw",)
        if op == "set.view" and "v" not in d:
            d["v"] = int(a)
        elif op == "set.loop" and "l" not in d:
            d["l"] = int(a)
        elif op == "set.cel" and top and "c" not in d:
            d["c"] = int(a)
        elif op == "set.priority" and "p" not in d:
            d["p"] = int(a)
        elif op == "position" and "x" not in d and b is not None:
            d["x"], d["y"] = int(a), int(b)
        elif op == "draw" and name not in drawn:
            drawn.append(name)
    out = {}
    for name in drawn:
        d = st.get(name, {})
        if "v" in d and "x" in d:
            out[name] = (d["v"], d.get("l", 0), d.get("c", 0), d["x"], d["y"], d.get("p"))
    return out


if __name__ == "__main__":
    for r in sys.argv[1:]:
        print(r, room_objs(int(r)))
