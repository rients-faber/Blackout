"""VIEW 71: Stanley in the white heat-proof space suit of the scrap planet
(after the author's picture): a round white helmet with a cyan-rimmed
visor (his face behind it), grey ear pieces, a grey backpack, grey gloves
and boots, a dark outline. Built from his uniform walk cycles (stanley.py):
the body is recoloured and the head is swapped for a helmet.

Loops as for Stanley: 0 right, 1 left, 2 front, 3 back.
"""

from agi import *
from stanley import FRONT_FRAMES, SIDE_FRAMES, BACK_FRAMES

SUIT = {"W": WHITE, "L": LGREY, "D": DGREY, "B": LCYAN, "h": BROWN, "s": LRED,
        "r": RED, "k": BLACK, "o": BLACK, "G": DGREY}

HELMET_FRONT = [
    "...WWWWW...",
    ".WWWWWWWWW.",
    "WWBBBBBBBWW",
    "WBhhhhhhhBW",
    "GBhssssshBG",
    "GBsksssksBG",
    "WBsssrsssBW",
    "WBBsrrrsBBW",
    ".WBBBBBBBW.",
    "..LLLLLLL..",
]

HELMET_BACK = [
    "...WWWWW...",
    ".WWWWWWWWW.",
    "WWWWWWWWWWW",
    "GWWWWWWWWWG",
    "GWWWWWWWWWG",
    "WWWWWWWWWWW",
    "WWWWWWWWWLW",
    ".WWWWWWWLW.",
    "..LLLLLLL..",
]

HELMET_SIDE = [
    "..WWWWWW..",
    ".WWWWWWWW.",
    "WWWWWWBBBW",
    "WWWWWBhhhB",
    "WGGWWBsksB",
    "WGGWWBsssB",
    "WWWWWBsrsB",
    "WWWWWWBBBW",
    ".WWWWWWWW.",
    "..LLLLLL..",
]

PAD = 3


def pad(rows, top):
    w = max(len(r) for r in rows) + 2 * PAD
    out = ["." * w] * top
    for r in rows:
        out.append(("." * PAD + r).ljust(w, "."))
    return [list(r) for r in out]


def torso_start(rows):
    for y, r in enumerate(rows):
        if any(c in "gdPp" for c in r):
            return y
    return 0


def recolour(g, start):
    """Uniform to suit: cloth white, shadows light grey, belt dark grey,
    hands below the neck become gloves, shoes become boots."""
    h = len(g)
    feet = h - 6
    for y in range(start, h):
        for x, c in enumerate(g[y]):
            if c in "gpP":
                g[y][x] = "W"
            elif c == "d":
                g[y][x] = "L"
            elif c == "W":
                g[y][x] = "L"
            elif c in "sr":
                g[y][x] = "D"
            elif c == "k":
                g[y][x] = "L" if y >= feet - 3 else "D"


def put_helmet(g, start, helmet, cx):
    """Clear the head above the torso and stamp the helmet, its collar
    row on the top row of the torso."""
    for y in range(0, start):
        g[y] = ["."] * len(g[y])
    hh, hw = len(helmet), len(helmet[0])
    y0 = start - hh + 1
    x0 = cx - hw // 2
    for j, row in enumerate(helmet):
        for i, c in enumerate(row):
            if c != "." and 0 <= y0 + j < len(g) and 0 <= x0 + i < len(g[0]):
                g[y0 + j][x0 + i] = c


def outline(g):
    h, w = len(g), len(g[0])
    out = [r[:] for r in g]
    for y in range(h):
        for x in range(w):
            if g[y][x] == ".":
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < w and 0 <= yy < h and g[yy][xx] not in ".o":
                        out[y][x] = "o"
                        break
    return out


def trim(g):
    rows = ["".join(r) for r in g]
    while rows and set(rows[0]) == {"."}:
        rows.pop(0)
    return rows


def head_centre(rows, start):
    xs = [x for r in rows[:start] for x, c in enumerate(r) if c != "."]
    return (min(xs) + max(xs)) // 2 if xs else len(rows[0]) // 2


def suit_frame(rows, helmet, backpack=None):
    start0 = torso_start(rows)
    cx = head_centre(rows, start0) + PAD
    g = pad(rows, top=3)
    start = start0 + 3
    recolour(g, start)
    if backpack:
        backpack(g, start)
    put_helmet(g, start, helmet, cx)
    return trim(outline(g))


def side_pack(g, start):
    """The backpack, on his back (the left when he faces right)."""
    xs = [x for x, c in enumerate(g[start + 2]) if c != "."]
    if not xs:
        return
    x0 = min(xs) - 2
    for y in range(start + 1, start + 9):
        for x in (x0, x0 + 1):
            if g[y][x] == ".":
                g[y][x] = "L"
        g[y][x0] = "D" if y in (start + 1, start + 8) else g[y][x0]


def back_pack(g, start):
    xs = [x for x, c in enumerate(g[start + 2]) if c != "."]
    if not xs:
        return
    cx = (min(xs) + max(xs)) // 2
    for y in range(start + 1, start + 9):
        for x in range(cx - 3, cx + 4):
            g[y][x] = "L"
    for x in (cx - 2, cx, cx + 2):
        for y in range(start + 4, start + 7):
            g[y][x] = "D"


def front_extras(g, start):
    """A grey chest panel."""
    xs = [x for x, c in enumerate(g[start + 3]) if c != "."]
    cx = (min(xs) + max(xs)) // 2
    for x in range(cx - 2, cx + 3):
        g[start + 3][x] = "L"
        g[start + 4][x] = "L"
    g[start + 4][cx] = "D"


def suit_loops():
    side = [Cel(suit_frame(f, HELMET_SIDE, side_pack), SUIT) for f in SIDE_FRAMES]
    front = [Cel(suit_frame(f, HELMET_FRONT, front_extras), SUIT) for f in FRONT_FRAMES]
    back = [Cel(suit_frame(f, HELMET_BACK, back_pack), SUIT) for f in BACK_FRAMES]
    return [side, [c.mirrored() for c in side], front, back]


def build(out_dir, preview_dir=None):
    loops = suit_loops()
    open(f"{out_dir}/view/71.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels([c for l in loops for c in l], f"{preview_dir}/stanley71.png", scale=5)
