"""PIC 7: the jungle planet where Stanley's ship comes down: a swamp at
night, in the jungle look of the author's reference pictures (see
jungle.py): a pale moon, lilac fog, giant tree-mushrooms with glowing
turquoise gills, a swamp of glowing turquoise water on the right, purple
moss, glowing pink mushrooms, ferns and curling vines.

The ship's parachutes snag on the canopies of three tree-mushrooms (left,
middle, right) and the ship is left dangling. Below the hatch grows a
giant, soft pink flower. A trail leads off south, out of the bottom of
the screen, to the next field (room 8), from where Stanley sees the ship
blow up (view 61, room8_arrival).

VIEW 58: the ship. 0 tilted, 1 under three parachutes, 2 hanging from the
         parachutes caught in the tree and the mushrooms.
VIEW 59: Stanley hanging from the hatch by his fingertips (legs swinging).
"""

import math
import random

from agi import *
from jungle import *
from room2_space import SHIP, SHIP_MAP
from stanley import FRONT_LEGS, FRONT_TOP, UNIFORM

GROUND = 140          # the jungle floor starts here (the horizon)
SCALE = 3             # the ship down here is right next to Stanley
WATER_Y = 118         # the surface of the swamp

# the ship hanging under the caps (cel 2 of view 58), bottom-left corner
HANG_X, HANG_Y = 30, 82
SHIP_W = max(len(r) for r in SHIP) * SCALE
SHIP_H = len(SHIP) * SCALE
# where the three parachutes are snagged: (x, y) of each canopy's top-left
SNAGS = [(12, 16), (52, 40), (98, 30)]
HATCH_X = 54          # Stanley hangs from here (left edge of his sprite)
FLOWER = (59, 150)    # centre of the giant flower that breaks his fall
HANG_CEL_X = min([HANG_X - 2] + [x for x, _ in SNAGS])   # left edge of cel 2
CHUTE_PRI = 6         # fixed priority of the ship; drips at 7 cover the chutes


# the three giant tree-mushrooms; the parachutes snag on their canopies
LEFT_TREE = (14, 22, 24, 140, 6)      # cx, canopy top, rx, base, trunk width
MID_TREE = (62, 46, 14, 118, 2)
BIG_TREE = (128, 36, 30, 122, 7)
SHORE = [(60, WATER_Y), (159, WATER_Y), (159, 150), (150, 154), (128, 152), (104, 148),
         (88, 140), (70, 132), (62, 124)]
SOUTH_TRAIL = [(36, 160), (84, 160), (80, 167), (40, 167)]
SOUTH_GAP = (30, 92)       # where Stanley can leave by the bottom edge
# the parts of the shore line Stanley can't cross
SHORE_LINE = [((62, 124), (70, 132)), ((70, 132), (88, 140)), ((88, 140), (104, 148)),
              ((104, 148), (128, 152)), ((128, 152), (150, 154)), ((150, 154), (159, 150))]


def swamp(p):
    """A still swamp of glowing turquoise water on the right."""
    v, pr = p.vis, p.pri
    rnd = random.Random(41)
    v.poly(SHORE, CYAN)
    for y in range(WATER_Y + 2, 154, 3):
        for x in range(rnd.randint(60, 70), 159, rnd.randint(10, 18)):
            v.hline(x, x + rnd.randint(3, 7), y, LCYAN)
            if rnd.random() < 0.3:
                v.px(x + 2, y, WHITE)
    for x, y, r in ((84, 128, 3), (100, 136, 4), (140, 142, 3), (120, 146, 2), (96, 124, 2)):
        v.ellipse(x, y, r, 1, GREEN)                                       # lily pads
        v.px(x - 1, y - 1, LGREEN)
    # a dark rock in the water with purple moss on top
    v.ellipse(122, 132, 9, 6, BLUE)
    v.ellipse(121, 129, 7, 3, MAGENTA)
    v.hline(116, 126, 127, LMAGENTA)
    v.hline(114, 130, 137, CYAN)
    pr.poly(SHORE, 4)


def ground(p):
    """Purple moss on the bank, a grey stony path to where Stanley lands."""
    v, pr = p.vis, p.pri
    rnd = random.Random(33)
    land = [(0, 124), (62, 124), (70, 132), (88, 140), (104, 148), (128, 152), (150, 154),
            (159, 150), (159, 167), (0, 167)]
    v.poly(land, MAGENTA)
    for y in range(124, 168):
        for x in range(160):
            if v.a[y, x] == MAGENTA and not dith(x, y, 0.35 + 0.6 * (y - 124) / 43):
                v.a[y, x] = BLUE
    # a stony patch where Stanley lands, and a trail leading off south,
    # out of the bottom of the screen
    v.poly([(30, 146), (90, 146), (96, 162), (24, 162)], DGREY)
    v.poly(SOUTH_TRAIL, DGREY)
    for _ in range(50):
        x, y = rnd.randint(20, 96), rnd.randint(124, 161)
        if v.a[y, x] == DGREY:
            v.px(x, y, rnd.choice((LGREY, BLACK, MAGENTA)))
    for y in range(GROUND, 168):
        pr.hline(0, 159, y, band(y))
    # Stanley can't walk into the jungle at the back
    pr.hline(0, 159, GROUND + 1, 0)
    for (xa, ya), (xb, yb) in SHORE_LINE:
        pr.line(xa, ya, xb, yb, 0)
        pr.line(xa, ya + 1, xb, yb + 1, 0)


def near_trail(x, y):
    return 24 <= x <= 96 and y >= 144


def bank_plants(p):
    """Fronds and glowing mushrooms on the bank."""
    v = p.vis
    rnd = random.Random(52)
    for _ in range(26):
        x, y = rnd.randint(2, 56), rnd.randint(126, 146)
        if v.a[y, x] == DGREY or near_trail(x, y):
            continue
        c, rib = rnd.choice(((CYAN, LCYAN), (GREEN, LGREEN), (BROWN, YELLOW), (CYAN, LCYAN)))
        for side in (-1, 1):
            frond(v, x, y, side, rnd.randint(3, 6), c, rib)
    # the mossy bank across the water
    v.poly([(132, 116), (159, 104), (159, 128), (140, 126)], MAGENTA)
    v.line(132, 116, 159, 104, LMAGENTA)
    for x in range(136, 159, 5):
        frond(v, x, 112 + (x * 3) % 7, -1, 5, CYAN, LCYAN)
    glow_mushrooms(p, ((8, 146, 3), (24, 140, 2), (150, 118, 3), (142, 124, 2),
                       (112, 162, 3), (124, 160, 2), (40, 136, 2)))


def build_pic():
    p = Picture()
    sky(p.vis, moon=(146, 12, 11), seed=707)
    fog(p.vis, glows=(), horizon=WATER_Y)
    back_trees(p, ((40, 70, 7), (96, 66, 8), (150, 78, 5), (20, 84, 5)), horizon=WATER_Y)
    jungle_wall(p, openings=(), seed=71, horizon=WATER_Y)
    tree_mushroom(p, *BIG_TREE, pri=4)
    tree_mushroom(p, *MID_TREE, pri=4)
    swamp(p)
    ground(p)
    bank_plants(p)
    tree_mushroom(p, *LEFT_TREE, pri=4)
    vines(p, ((34, 30, 1), (44, 16, -1), (88, 22, 1), (112, 14, -1), (156, 30, -1)), seed=70)
    snag_drips(p)
    giant_flower(p)
    ferns(p, ((4, 167, (105, 85, 65, 45), 0.9, "teal"),
              (152, 167, (95, 115, 135), 0.7, "orange")))
    frame(p.vis, seed=79)
    # the barrier at the back once more (the glowing mushrooms' priority
    # covered a bit of it)
    p.pri.hline(0, 159, GROUND + 1, 0)
    return p


def leaf(v, x, y, side, n, c, vein):
    pts = [(x, y), (x + side * n // 2, y - n // 3), (x + side * n, y), (x + side * n // 2, y + n // 4)]
    v.poly(pts, c)
    v.line(x, y, x + side * n, y, vein)


def flower(v, cx, cy, c):
    for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
        v.px(cx + dx, cy + dy, c)
    v.px(cx, cy, YELLOW if c != YELLOW else LRED)


def giant_flower(p):
    """A huge, soft, pink flower right under the ship's hatch: a deep cup
    of petals on a fat stem."""
    v, pr = p.vis, p.pri
    cx, cy = FLOWER
    v.rect(cx - 1, cy, cx + 1, cy + 6, GREEN)
    leaf(v, cx - 1, cy + 4, -1, 10, LGREEN, GREEN)
    leaf(v, cx + 1, cy + 3, 1, 11, LGREEN, GREEN)
    for y in range(cy - 7, cy + 1):
        t = (cy - y) / 7
        w = round(4 + 8 * t ** 0.7)
        v.hline(cx - w - 1, cx + w + 1, y, MAGENTA)
        v.hline(cx - w, cx + w, y, LMAGENTA)
    for dx, h in ((-12, 13), (-6, 15), (0, 16), (6, 15), (12, 13)):
        for k in range(h - 7):
            y = cy - 7 - k
            x = cx + dx + (dx // 6) * (k // 3)
            w = max(0, 2 - k // 3)
            v.hline(x - w - 1, x + w + 1, y, MAGENTA)
            v.hline(x - w, x + w, y, LMAGENTA)
    v.hline(cx - 10, cx + 10, cy - 7, MAGENTA)
    for dx in (-4, -1, 2, 5):
        v.vline(cx + dx, cy - 10, cy - 8, YELLOW)
    v.vline(cx - 3, cy - 5, cy - 1, WHITE)
    pr.rect(cx - 12, cy - 2, cx + 12, cy, 0)


def snag_drips(p):
    """Drips and moss hanging in front of the snagged parachutes."""
    v, pr = p.vis, p.pri
    rnd = random.Random(77)
    for sx, sy in SNAGS:
        for i in range(0, 13, 2):
            n = rnd.randint(2, 6)
            c = rnd.choice((GREEN, LGREEN)) if sx < 20 else rnd.choice((LCYAN, CYAN, GREEN))
            v.vline(sx + i, sy, sy + n, c)
            pr.a[sy:sy + n + 1, sx + i] = CHUTE_PRI + 1


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/7.agipic")
    ship = ship_cels()
    hang = hanging_stanley()
    open(f"{out_dir}/view/58.agiview", "wb").write(build_view([ship]))
    open(f"{out_dir}/view/59.agiview", "wb").write(build_view([hang]))
    if preview_dir:
        p.preview(f"{preview_dir}/pic7.png", scale=2)
        preview_cels(ship + hang, f"{preview_dir}/views_landing.png", scale=3)
        q = Picture()
        q.vis.a[:] = p.vis.a
        stamp(q.vis, HANG_CEL_X, HANG_Y, ship[2])
        stamp(q.vis, HATCH_X, HANG_Y + hang[0].h, hang[0])
        q.preview(f"{preview_dir}/landing_mock.png", scale=3, with_pri=False)
        with open(f"{preview_dir}/landing_positions.txt", "w") as f:
            f.write(f"hang cel bottom-left {HANG_CEL_X} {HANG_Y}\n")
            f.write(f"dangler {HATCH_X} {HANG_Y + hang[0].h}\n")
            f.write(f"flower {FLOWER}\n")


def stamp(layer, x, bottom, cel):
    for j, row in enumerate(cel.pix):
        for i, c in enumerate(row):
            if c is not None:
                layer.px(x + i, bottom - cel.h + 1 + j, c)


# ---------------------------------------------------------------------------
# Views
# ---------------------------------------------------------------------------

CHUTE = [
    ".......RRWWRR.......",
    "....RRRWWWWRRRWW....",
    "..WWRRRWWWWRRRWWRR..",
    ".WWWRRRWWWWRRRWWRRR.",
    "RWWWRRRWWWWRRRWWRRRW",
    "RWWWRRRWWWWRRRWWRRRW",
    "k..k...k..k...k...k.",
]

CRUMPLED = [
    "....RRW..........",
    "..RRRWWWRR.......",
    ".WRRRWWWRRRWW....",
    "RWWRRWW.RRRWWRR..",
    ".WWRRRWWWRRWWRRR.",
    "..WRR.WWWRRRW.RRW",
    "...RRWWW..RWWRR..",
    "....RW.....WR....",
    ".....k......k....",
]


def scaled_ship():
    w = SHIP_W
    rows = []
    for r in SHIP:
        line = "".join(ch * SCALE for ch in r).ljust(w, ".")
        rows += [line] * SCALE
    return rows


def ship_cels():
    hull = scaled_ship()
    w = SHIP_W
    # tilted, nose down
    tilted = [["."] * w for _ in range(len(hull) + 8)]
    for x in range(w):
        dy = x * 8 // w
        for y, row in enumerate(hull):
            if row[x] != ".":
                tilted[y + dy][x] = row[x]
    # under three open parachutes
    lines = 16
    cw = len(CHUTE[0])
    grid = [["."] * w for _ in range(len(CHUTE) + lines + len(hull))]
    xs = [0, (w - cw) // 2, w - cw]
    for sx in xs:
        for j, r in enumerate(CHUTE):
            for i, ch in enumerate(r):
                if ch != ".":
                    grid[j][sx + i] = ch
    top = len(CHUTE)
    anchor = w // 2
    for sx in xs:
        for t in range(lines):
            x = round(sx + cw // 2 + (anchor - sx - cw // 2) * t / lines)
            grid[top + t][x] = "k"
    for j, r in enumerate(hull):
        for i, ch in enumerate(r):
            if ch != ".":
                grid[top + lines + j][i] = ch
    # hanging: the canopies caught in the trees, lines taut, ship level
    x0 = HANG_CEL_X
    top_y = min(y for _, y in SNAGS)
    hw = max(HANG_X - x0 + SHIP_W + 1, max(x for x, _ in SNAGS) - x0 + len(CRUMPLED[0]))
    hh = HANG_Y - top_y + 1
    hang = [["."] * hw for _ in range(hh)]
    ship_top = hh - SHIP_H
    for j, r in enumerate(hull):
        for i, ch in enumerate(r):
            if ch != ".":
                hang[ship_top + j][HANG_X - x0 + i] = ch
    # the open hatch in the belly
    hx = HATCH_X - x0
    for i in range(-1, 13):
        hang[hh - 1][hx + i] = "k"
    ship_anchor = (HANG_X - x0 + SHIP_W // 2, ship_top + 2)
    for sx, sy in SNAGS:
        cx, cy = sx - x0, sy - top_y
        for j, r in enumerate(CRUMPLED):
            for i, ch in enumerate(r):
                if ch != ".":
                    hang[cy + j][cx + i] = ch
        a = (cx + 4, cy + len(CRUMPLED))
        n = max(abs(ship_anchor[0] - a[0]), abs(ship_anchor[1] - a[1]))
        for t in range(n + 1):
            x = round(a[0] + (ship_anchor[0] - a[0]) * t / n)
            y = round(a[1] + (ship_anchor[1] - a[1]) * t / n)
            if hang[y][x] == ".":
                hang[y][x] = "k"
    cmap = dict(SHIP_MAP, R=LRED, W=WHITE, k=BLACK)
    return [Cel(["".join(r) for r in tilted], cmap), Cel(["".join(r) for r in grid], cmap),
            Cel(["".join(r) for r in hang], cmap)]


def hanging_stanley():
    """Stanley hanging from the hatch by his fingertips, from the front: arms
    straight up beside his head, legs dangling (no arms left at his sides:
    the author's drawing). Two cels to kick his legs about."""
    arms = [".s.......s."] * 2 + [".p.......p."] * 3
    head = []
    for r in FRONT_TOP[:8]:
        row = list(r.ljust(11, "."))
        row[1] = row[9] = "p"
        row[0] = row[10] = "."
        head.append("".join(row))
    torso = head + [
        ".pgggggggp.",
        "..ggggggg..",
        "..ggWgggg..",
        "..ggggggg..",
        "..ggggggg..",
        "..ggggggg..",
        "..ggggggg..",
        "..dddrddd..",
        "...gggggg..",
        "...gggggg..",
    ]
    cels = []
    for legs in (FRONT_LEGS["stand"], FRONT_LEGS["left"]):
        rows = arms + torso + legs
        rows = [r.ljust(11, ".") for r in rows]
        cels.append(Cel(rows, UNIFORM))
    return cels
