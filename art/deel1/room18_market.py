"""PIC 18: the night market (row 2, col 2 on the author's map). Stalls with
striped awnings, strings of lanterns, cages full of strange animals, and in
the middle the stall of the poacher Vendo Grabbz: "VENDO'S RARE CRITTERS".
Next to his counter stands the cage with Plum the monkey.

Exits: left (room 19), right (room 21), down to the street at the front
(room 16).

VIEW 69: Vendo Grabbz, the poacher: fat, four arms, a monocle on an eye
  stalk; seen behind his counter (from the waist up).
  0 idle (rubbing his four hands), 1 talking, 2 the front bars of Plum's
  cage (one cel; erased when the cage opens).
"""

import math
import random

from agi import *
from city import *
from city import BACK_WALK, hedge, leaf_mass
import city
from jungle import dith

FRONT = (68, 92)                  # the street down to room 16
MB = 124                          # the foot of the stalls (just behind the walk)
COUNTER = (64, 98, 104, 124)      # x0, top, x1, bottom of Vendo's counter
CAGE = (108, 96, 126, 124)        # Plum's cage
VENDO_POS = (70, 116)             # where Vendo stands (bottom-left of view 69)
PLUM_POS = (111, 122)             # Plum in his cage
BARS_POS = (108, 124)


def awning(v, x0, x1, y, c1, c2):
    """A striped awning over a stall, with a scalloped edge."""
    for x in range(x0, x1 + 1):
        c = c1 if ((x - x0) // 3) % 2 == 0 else c2
        v.vline(x, y, y + 5, c)
        if (x - x0) % 3 == 1:
            v.px(x, y + 6, c)
    v.hline(x0, x1, y - 1, BLACK)


def stall(p, x0, x1, top, c1, c2, sign=None, sign_c=YELLOW):
    v, pr = p.vis, p.pri
    awning(v, x0, x1, top, c1, c2)
    v.vline(x0, top + 6, MB + 4, BROWN)
    v.vline(x1, top + 6, MB + 4, BROWN)
    v.rect(x0 + 1, top + 7, x1 - 1, MB - 8, DGREY)
    v.rect(x0, MB - 7, x1, MB + 4, BROWN)
    v.hline(x0, x1, MB - 7, YELLOW)
    v.frame(x0, MB - 7, x1, MB + 4, BLACK)
    if sign:
        neon_sign(p, x0 + 1, top - 11, sign, sign_c)


def small_cage(v, x0, y0, w, h, creature):
    """A little cage with a creature in it."""
    v.rect(x0, y0, x0 + w, y0 + h, BLACK)
    if creature == "bird":
        v.ellipse(x0 + w // 2, y0 + h // 2, 2, 2, LRED)
        v.px(x0 + w // 2 + 2, y0 + h // 2 - 1, YELLOW)
        v.px(x0 + w // 2 - 1, y0 + h // 2 - 1, WHITE)
    elif creature == "tentacles":
        for k in range(3):
            v.line(x0 + 2 + k * 2, y0 + h - 1, x0 + 3 + k * 2, y0 + 3, LGREEN)
        v.px(x0 + 4, y0 + 3, WHITE)
    elif creature == "eyes":
        for k in range(0, w - 2, 3):
            v.px(x0 + 2 + k, y0 + 3 + (k % 2), YELLOW)
    elif creature == "blob":
        v.ellipse(x0 + w // 2, y0 + h - 3, 3, 2, LCYAN)
        v.px(x0 + w // 2, y0 + h - 4, BLACK)
    for x in range(x0, x0 + w + 1, 2):
        v.vline(x, y0, y0 + h, LGREY)
    v.hline(x0, x0 + w, y0, LGREY)
    v.hline(x0, x0 + w, y0 + h, LGREY)


def lanterns(v, seed=1818):
    rnd = random.Random(seed)
    for (xa, ya), (xb, yb) in (((0, 40), (60, 50)), ((60, 50), (110, 42)), ((110, 42), (159, 52))):
        n = max(abs(xb - xa), 1)
        for i in range(n + 1):
            x = xa + i
            y = round(ya + (yb - ya) * i / n + 3 * (1 - ((2 * i / n) - 1) ** 2))
            v.px(x, y, DGREY)
            if i % 7 == 3:
                c = rnd.choice((YELLOW, LRED, LMAGENTA, LCYAN, LGREEN))
                v.rect(x - 1, y + 1, x + 1, y + 3, c)
                v.px(x, y + 2, WHITE)


def vendo_stall(p):
    """Vendo's stall: a big sign, shelves of cages behind, the counter in
    front (which hides his legs)."""
    v, pr = p.vis, p.pri
    x0, top, x1, bottom = COUNTER
    awning(v, x0 - 6, x1 + 26, 72, LMAGENTA, WHITE)
    neon_sign(p, x0 - 4, 58, "VENDO'S CRITTERS", LMAGENTA)
    v.vline(x0 - 6, 78, MB + 4, BROWN)
    v.vline(x1 + 26, 78, MB + 4, BROWN)
    v.rect(x0 - 5, 79, x1 + 25, MB, DGREY)
    for i, kind in enumerate(("bird", "eyes", "tentacles", "blob")):
        small_cage(v, x0 - 4 + i * 10, 80, 8, 8, kind)
    # the counter
    v.rect(x0, top, x1, bottom, BROWN)
    v.frame(x0, top, x1, bottom, BLACK)
    v.hline(x0, x1, top + 1, YELLOW)
    for x in range(x0 + 4, x1 - 2, 8):
        v.rect(x, top + 5, x + 4, bottom - 3, RED)
        v.frame(x, top + 5, x + 4, bottom - 3, BLACK)
    pr.rect(x0, top, x1, bottom, band(bottom + 6))


def plum_cage(p):
    """The back and frame of Plum's cage (the front bars are an object, so
    they can open)."""
    v, pr = p.vis, p.pri
    x0, y0, x1, y1 = CAGE
    v.rect(x0, y0, x1, y1, BLACK)
    v.rect(x0 + 1, y1 - 2, x1 - 1, y1, BROWN)              # straw
    for x in range(x0 + 2, x1 - 1, 3):
        v.px(x, y1 - 3, YELLOW)
    v.frame(x0, y0, x1, y1, LGREY)
    v.hline(x0 - 1, x1 + 1, y0 - 1, DGREY)
    v.rect(x0 + 6, y0 - 4, x1 - 6, y0 - 2, DGREY)          # a handle on top
    v.rect(x0 - 1, y1 + 1, x1 + 1, y1 + 3, BROWN)          # on a crate
    v.frame(x0 - 1, y1 + 1, x1 + 1, y1 + 3, BLACK)
    pr.rect(x0 - 1, y1 + 1, x1 + 1, y1 + 3, band(y1 + 6))


def market_hall(v):
    """The market hall behind the stalls, in the manner of the author's
    sunny references: cream stucco, a white cornice, tall blue windows, its
    name in big letters along the top."""
    v.rect(0, 40, 159, HORIZON, YELLOW)
    v.hline(0, 159, 40, BLACK)
    v.rect(0, 41, 159, 44, WHITE)
    v.hline(0, 159, 45, BLACK)
    for x in range(6, 160, 22):
        v.rect(x, 54, x + 10, HORIZON - 4, BLACK)
        v.rect(x + 1, 55, x + 9, HORIZON - 4, LCYAN)
        v.vline(x + 5, 55, HORIZON - 4, BLUE)
        v.ellipse(x + 5, 55, 5, 3, LCYAN)
        v.line(x + 2, HORIZON - 8, x + 7, 58, WHITE)
    w = len("NIGHT AND DAY MARKET") * 4 - 1
    v.rect(80 - w // 2 - 3, 46, 80 + w // 2 + 3, 53, WHITE)
    v.frame(80 - w // 2 - 3, 46, 80 + w // 2 + 3, 53, BLACK)
    text(v, 80 - w // 2, 48, "NIGHT AND DAY MARKET", RED)


def market_backdrop(p):
    """(Draft, city.JUNGLE.) No market hall: a few city buildings at the
    back, half hidden behind a wall of jungle bushes and tree-mushrooms,
    the same jungle as just outside town."""
    building(p, 0, 26, 44, BLUE, style="plain", seed=1830)
    building(p, 40, 64, 30, CYAN, style="glass", seed=1831)
    building(p, 92, 118, 38, DGREY, style="round", seed=1832)
    building(p, 128, 159, 48, BLUE, style="plain", seed=1833)
    leaf_mass(p, 0, 159, 66, HORIZON + 2, 1834, moss=False)


def build_pic():
    p = Picture()
    night_sky(p.vis, moon=(24, 14, 11), seed=1818)
    far_towers(p, seed=1819)
    if city.JUNGLE:
        market_backdrop(p)
    else:
        market_hall(p.vis)
    promenade(p, calm=True)
    stall(p, 2, 40, 76, LRED, WHITE, "FRUIT", LGREEN)
    stall(p, 136, 158, 78, YELLOW, BROWN, "PETS", LCYAN)
    small_cage(p.vis, 6, 92, 10, 10, "eyes")
    small_cage(p.vis, 20, 94, 8, 8, "bird")
    small_cage(p.vis, 140, 96, 8, 10, "tentacles")
    # fruit on the fruit stall: Gulpfruits, Puffplums, Dozeberries
    for i, c in enumerate((YELLOW, LMAGENTA, LBLUE, YELLOW, LMAGENTA, LGREEN)):
        p.vis.ellipse(6 + i * 6, MB - 10, 2, 2, c)
    hedge(p, 44, 58, 108, 1820)
    hedge(p, 128, 134, 110, 1821)
    vendo_stall(p)
    plum_cage(p)
    lamp(p, 40, 150)
    lamp(p, 130, 150)
    front_planters(p, gaps=[FRONT], seed=1822)
    walls(p, left=False, right=True)
    # a rope on little posts in front of the stalls keeps customers (and
    # Stanley) at arm's length from the cages
    v, pr = p.vis, p.pri
    for x in range(4, 158, 14):
        v.rect(x, 126, x + 1, 133, DGREY)
        v.px(x, 125, YELLOW)
        v.px(x + 1, 125, YELLOW)
        if x + 14 < 158:
            for k in range(2, 14):
                v.px(x + k, 128 + round(2 * math.sin(math.pi * k / 14)), LRED)
    for y in range(125, 134):
        for x in range(160):
            if v.a[y, x] in (DGREY, YELLOW, LRED) and y > 126:
                pr.a[y, x] = band(133)
    pr.hline(0, 159, 133, 0)
    open_front(p, *FRONT)
    frame(p.vis)
    return p


# ---------------------------------------------------------------------------
# VIEW 69: Vendo Grabbz
# ---------------------------------------------------------------------------

VENDO_MAP = {"k": BLACK, "g": GREEN, "G": LGREEN, "s": DGREY, "S": LGREY, "y": YELLOW,
             "w": WHITE, "r": RED, "R": LRED, "c": LCYAN, "o": BROWN}

VENDO_HEAD = [
    "..........w.....",
    ".........w.w....",
    "..........w.....",
    "..........k.....",
    ".........k......",
    "....kkkkk.......",
    "..kkGGGGGkk.....",
    ".kGGGgggggGk....",
    "kGgggkkggggGk...",
    "kgggkwykgggggk..",
    "kgggkkkkggggggk.",
    "kggggggggggggk..",
    "kgggRRRRRRggggk.",
    ".kggrkwkwrgggk..",
    "..kgggggggggk...",
]

VENDO_BODY = [
    "..kssssyssssssk.",
    ".kssssyysssssssk",
    "kssssyysssssssssk",
    "ksssyysssssssssssk",
    "kssyyssssssssssssk",
    "ksssssssssssssssk",
]


def vendo(talking, arms):
    """Vendo from the waist up: a big green head with an eye on a stalk
    (and a monocle on it), a fat body in a grey suit with a gold chain,
    four arms."""
    w = 26
    rows = [("....." + r).ljust(w, ".") for r in VENDO_HEAD]
    if talking:
        rows[12] = (".....kgggrkkkkrrggggk.").ljust(w, ".")
        rows[13] = (".....kgggrRRRRrgggk..").ljust(w, ".")
    body = [("....." + r).ljust(w, ".") for r in VENDO_BODY]
    rows += body
    grid = [list(r) for r in rows]
    top = len(VENDO_HEAD)
    # four arms: two on each side, upper and lower
    for (row, side, up) in ((0, -1, arms[0]), (3, -1, arms[1]), (0, 1, arms[2]),
                            (3, 1, arms[3])):
        y = top + row
        x = 5 if side < 0 else 21
        pts = [(x - 2 * side * 0, y)]
        for k in range(1, 5):
            xx = x + side * k
            yy = y - (k if up else -k // 2)
            if 0 <= yy < len(grid) and 0 <= xx < w:
                grid[yy][xx] = "g"
                if 0 <= yy + 1 < len(grid):
                    grid[yy + 1][xx] = "k" if grid[yy + 1][xx] == "." else grid[yy + 1][xx]
        hx, hy = x + side * 5, y - (5 if up else -2)
        if 0 <= hy < len(grid) and 0 <= hx < w:
            grid[hy][hx] = "G"
            if 0 <= hx + side < w:
                grid[hy][hx + side] = "G"
    return Cel(["".join(r) for r in grid], VENDO_MAP)


BARS = []
for _y in range(CAGE[3] - CAGE[1] + 1):
    if _y in (0, CAGE[3] - CAGE[1]):
        BARS.append("l" * (CAGE[2] - CAGE[0] + 1))
    else:
        BARS.append("".join("l" if (x % 3 == 0) else "." for x in range(CAGE[2] - CAGE[0] + 1)))


def tall(cel, f=1.8):
    """Stretch a cel vertically (Vendo is a big fellow)."""
    h = round(cel.h * f)
    c = Cel.__new__(Cel)
    c.w, c.h = cel.w, h
    c.pix = [list(cel.pix[min(cel.h - 1, int(y / f))]) for y in range(h)]
    return c


def view69():
    idle = [tall(vendo(False, (False, False, False, False))),
            tall(vendo(False, (True, False, False, True)))]
    talk = [tall(vendo(True, (True, True, False, False))),
            tall(vendo(False, (False, False, True, True)))]
    bars = [Cel(BARS, {"l": LGREY})]
    return [pad_cels(idle), pad_cels(talk), bars]


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/18.agipic")
    loops = view69()
    open(f"{out_dir}/view/69.agiview", "wb").write(build_view(loops))
    if preview_dir:
        p.preview(f"{preview_dir}/pic18.png", scale=2)
        preview_cels([c for l in loops for c in l], f"{preview_dir}/views_vendo.png", scale=5)
        q = Picture()
        q.vis.a[:] = p.vis.a
        for cel, (x, y) in ((loops[0][0], VENDO_POS), (loops[2][0], BARS_POS)):
            for j, row in enumerate(cel.pix):
                for i, c in enumerate(row):
                    if c is not None:
                        q.vis.px(x + i, y - cel.h + 1 + j, c)
        q.preview(f"{preview_dir}/market_mock.png", scale=3, with_pri=False)
