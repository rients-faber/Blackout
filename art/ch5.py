"""Blackout, chapter 5: Day 6, "What Comes After Tomorrow?" (rooms 34-39).

The quiet chapter: the country in early autumn.

Pics: 134 the day's title card, 34 the road down the valley (utility poles
with birds on the dead wires, an abandoned car, the signpost), 35 the gate
of the allotments and the board "TAKE A SHARE. PLANT TWO." (135 the gate
open), 36 the plots, the shed and the rain barrel, 37 the corner under the
old apple tree with the crates, 137 the open tin in close-up, 38 the
stream and the farm (138 with the plank across), 39 the road along the
river towards evening, 139 the mill in sight (small and far: Alder Mill
among the alders, the wheel standing still).
Views: 130 birds (0 a flock flying, 2 cels), 131 the allotments (0 the
shed's open door: cel = seeds taken + 2 x trowel taken; 1 the vegetable
bed full / after the share; 2 the planted bed dry / watered), 132 the
corner (0 the crates stacked / pulled aside, 1 the patch: turned earth /
the hole with the tin / the tin open, 2 flying dirt), 133 the stream (0
the plank on the grass, 1 chimney smoke, 2 the far figure at the farm:
standing / waving).
Spots: the constants below (tools/gen_ch5.py imports them).
"""
import math
import random

import numpy as np

from agi import *          # noqa: F401,F403
import gib3kit as G
import kit
from kit import text, paste, cel_of
import ch5_kit as K
from ch5_kit import piece, btext, YY, XX

# ---------------------------------------------------------------- spots
# 34 the road
ROAD34 = 122                   # first row of the road (feet from here down)
BOTTOM = 158                   # feet stay above this in the road rooms
SIGN34 = (98, 122)             # the signpost (x range to stand in)
CAR34 = (50, 94)               # the car on the verge (x range)
BIRDS34 = (150, 30)            # the flock starts here
# 35 the gate
ROAD35 = 126
GATE35 = (70, 92)              # the gate (x range of the opening)
BOARD35 = (16, 62)             # the board (x range)
# 36 the plots
FL36 = 128                     # first walking row
SHED36 = (22, 58)              # the shed front (x range); the door inside it
DOOR36 = (32, 48)
BARREL36 = (63, 73)
VEG36 = (80, 102)              # the bed with the last vegetables (x range)
BED36 = (106, 128)             # the empty bed
BEAN36 = (132, 156)
# 37 the corner
FL37 = 128
CRATES37 = (66, 94)            # the crates (x range) at the foot of the hedge
PATCH37 = (68, 92)             # the dug patch under them (x range)
MURPHY37 = (50, 131)           # where Murphy stands and scratches (his spot)
# 38 the stream
FL38 = 128
BANK_L, BANK_R = 66, 92        # the stream's banks at the plank (x)
PLANK_Y = 143                  # feet row on the plank
PLANK38 = (16, 152)            # the plank lying on the grass (object spot)
FARM38 = (106, 62)             # the farmhouse door (the far figure)


def card_pic():
    """The day's title card: white on black, in front of everything."""
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    p.pri.rect(0, 0, 159, 167, 15)
    x = 80 - (5 * 8 - 2) // 2
    btext(v, x, 58, "DAY 6", WHITE, kx=2, ky=4)
    v.hline(44, 115, 84, DGREY)
    s = "WHAT COMES AFTER TOMORROW?"
    btext(v, 80 - len(s) * 2, 92, s, LGREY, kx=1, ky=2)
    return p


# ------------------------------------------------------------ small things
def pole(v, x, base, h, arm=7, c=BROWN, ol=BLACK):
    """A wooden utility pole with a cross-arm and insulators. Returns the
    two wire ends (left, right)."""
    top = base - h
    w = 1 if h > 50 else 0
    v.rect(x - w - 1, top, x + w + 1, base, ol)
    v.rect(x - w, top + 1, x + w, base, c)
    if w:
        v.vline(x - w, top + 1, base, YELLOW if False else c)
        v.vline(x + w, top + 1, base, ol if False else c)
    ay = top + max(3, h // 12)
    v.rect(x - arm, ay - 1, x + arm, ay + 1, ol)
    v.hline(x - arm + 1, x + arm - 1, ay, c)
    for dx in (-arm + 1, arm - 1):
        v.px(x + dx, ay - 2, LGREY)
    return (x - arm + 1, ay - 2), (x + arm - 1, ay - 2)


def wire(v, a, b, sag, c=BLACK):
    """A sagging wire between two points. Returns its points."""
    n = max(abs(b[0] - a[0]), 2)
    out = []
    for i in range(n + 1):
        t = i / n
        x = a[0] + (b[0] - a[0]) * t
        y = a[1] + (b[1] - a[1]) * t + sag * 4 * t * (1 - t)
        v.px(int(round(x)), int(round(y)), c)
        out.append((int(round(x)), int(round(y))))
    return out


def bird_on(v, x, y, c=BLACK):
    v.px(x, y - 1, c)
    v.px(x, y - 2, c)
    v.px(x + 1, y - 2, c)


def car(v, x, base, body=BLUE, light=LBLUE):
    """An ordinary sedan from the side, nose to the right, at Mitchell's
    scale (about 44 wide, 27 high), the driver's door standing open."""
    lay = Layer(255)
    lay.poly([(x + 9, base - 16), (x + 14, base - 26), (x + 30, base - 26), (x + 36, base - 16)],
             body)
    lay.rect(x, base - 16, x + 43, base - 5, body)
    lay.rect(x + 1, base - 17, x + 42, base - 16, body)
    lay.hline(x + 2, x + 41, base - 15, light)
    m = lay.a != 255
    v.a[m] = lay.a[m]
    G.outline(v, m)
    # windows
    v.poly([(x + 12, base - 18), (x + 15, base - 24), (x + 21, base - 24), (x + 21, base - 18)],
           CYAN)
    v.poly([(x + 24, base - 18), (x + 24, base - 24), (x + 29, base - 24), (x + 33, base - 18)],
           CYAN)
    v.line(x + 13, base - 19, x + 15, base - 23, LCYAN)
    v.line(x + 25, base - 19, x + 25, base - 23, LCYAN)
    v.vline(x + 22, base - 17, base - 6, BLACK)          # the door seams
    v.vline(x + 11, base - 15, base - 6, BLACK)
    v.rect(x + 42, base - 14, x + 43, base - 12, YELLOW)   # headlight, dead
    v.rect(x, base - 14, x, base - 11, RED)
    v.hline(x, x + 43, base - 6, BLACK)
    v.rect(x, base - 5, x + 43, base - 4, DGREY)         # the sill and bumpers
    for wx in (x + 9, x + 35):
        m = G.ell(wx, base - 5, 4, 6)
        v.a[m] = BLACK
        m = G.ell(wx, base - 5, 2, 3)
        v.a[m] = LGREY
        v.px(wx, base - 5, DGREY)
    # the open door, seen edge on, and the dark of the cabin behind it
    v.rect(x + 23, base - 17, x + 24, base - 6, BLACK)
    v.rect(x + 25, base - 23, x + 26, base - 6, BLACK)
    v.vline(x + 26, base - 22, base - 7, light)
    # dust and a few leaves on the roof and the hood
    v.hline(x + 16, x + 28, base - 26, LGREY)
    v.px(x + 18, base - 27, YELLOW)
    v.px(x + 27, base - 27, LRED)
    v.px(x + 39, base - 18, YELLOW)


def road(p, y1, front=160, rnd=None, dashes=True):
    """The country road across the screen: asphalt in one colour, worn
    edges, a faded centre line, a grass verge in front (priority 15)."""
    v = p.vis
    v.rect(0, y1, 159, 167, LGREY)
    v.hline(0, 159, y1, DGREY)
    v.hline(0, 159, y1 + 1, WHITE)
    if dashes:
        y = (y1 + front) // 2 + 1
        for x in range(6, 160, 28):
            v.hline(x, x + 11, y, YELLOW)
    rnd = rnd or random.Random(5)
    for _ in range(7):                       # a few cracks
        x, y = rnd.randrange(8, 150), rnd.randrange(y1 + 6, front - 6)
        for i in range(rnd.randrange(4, 9)):
            v.px(x + i, y + (i // 3) % 2, DGREY)
    # the near verge
    for x in range(160):
        h = int(round(1.5 * math.sin(x / 7.0) + 1.0 * math.sin(x / 2.9)))
        v.vline(x, front + h, 167, GREEN)
        v.px(x, front + h, BLACK)
        p.pri.vline(x, front + h, 167, 15)
    K.tufts(v, rnd, 2, 158, front + 4, 167, 26, c=LGREEN, l=LGREEN)
    K.leaves(v, rnd, 2, 158, front + 3, 167, 14, on=(GREEN,))


# ------------------------------------------------------------- 34: the road
def road_pic():
    p = Picture()
    v = p.vis
    rnd = random.Random(34)
    hy = 46
    K.sky_day(v, hy + 6)
    K.cloud(v, 38, 16, 22, 6)
    K.cloud(v, 112, 28, 26, 7)
    K.cloud(v, 146, 10, 12, 4)
    K.cloud(v, 70, 40, 14, 3)
    # hills: far and hazy, then nearer and green
    K.ridge(v, hy + 4, 14, CYAN, 1.3, top=None, f=(31.0, 11.0, 4.1))
    for x in range(160):                     # haze: the far ridge fades at its foot
        for y in range(hy - 2, hy + 5):
            if v.a[y, x] == CYAN and G.dith((y - hy + 3) / 8.0, x, y):
                v.a[y, x] = LCYAN
    K.ridge(v, hy + 10, 10, GREEN, 4.0, top=None, f=(19.0, 7.3, 3.1), y2=hy + 12)
    for x in range(3, 160, 7):               # woods on the nearer ridge
        y = hy + 10
        while v.a[y - 1, x] == GREEN:
            y -= 1
        c = rnd.choice([GREEN, GREEN, BROWN, GREEN])
        if c == BROWN:
            v.rect(x, y - 1, x + 1, y, BROWN)
            v.px(x, y - 1, YELLOW)
    # the valley floor: fields in patches, seen from above
    v.rect(0, hy + 10, 159, 110, LGREEN)
    van = (96, hy - 30)
    K.field(v, [(0, 62), (40, 60), (34, 72), (0, 76)], YELLOW, 7, BROWN, van)
    K.field(v, [(44, 60), (84, 59), (86, 70), (38, 72)], GREEN)
    K.field(v, [(88, 59), (126, 60), (136, 70), (90, 70)], BROWN, 8, BLACK, van)
    K.field(v, [(130, 60), (159, 61), (159, 71), (140, 70)], YELLOW, 5, BROWN, van)
    K.field(v, [(0, 79), (30, 75), (26, 90), (0, 94)], GREEN)
    K.field(v, [(34, 75), (88, 73), (92, 88), (30, 90)], YELLOW, 9, BROWN, (96, 10))
    K.field(v, [(140, 74), (159, 74), (159, 89), (148, 88)], BROWN, 4, BLACK, (96, 10))
    # the river down the valley, a bright thread
    pts = G.bez([(159, 80), (128, 78), (118, 74), (100, 72), (96, 66), (120, 62), (112, 58)], 80)
    for i, (x, y) in enumerate(pts):
        w = 2 if i < 30 else 1 if i < 60 else 0
        v.hline(int(x) - w, int(x) + w, int(round(y)), LCYAN)
        v.px(int(x) - w - 1, int(round(y)), GREEN)
    for i in range(0, 60, 9):
        x, y = pts[i]
        v.px(int(x), int(round(y)), WHITE)
    # hedgerows and small trees between the fields
    for (x1, x2, y) in ((0, 40, 60), (44, 126, 59), (0, 30, 77), (34, 88, 74), (130, 159, 61)):
        for x in range(x1, x2, 3):
            yy = y + (x - x1) * 0 + (x % 2)
            v.hline(x, x + 1, yy, GREEN)
            v.px(x, yy - 1, GREEN)
    for (x, y, c) in ((42, 62, K.TURNING), (86, 60, K.SUMMER), (128, 61, K.RUST),
                      (32, 78, K.SUMMER), (90, 76, K.GOLD), (12, 60, K.SUMMER),
                      (150, 63, K.SUMMER), (64, 60, K.RUST), (120, 92, K.TURNING),
                      (136, 96, K.SUMMER)):
        K.tree(v, rnd, x, y + 2, 9, 4, c, n=4)
    # a dead tractor in the stubble
    v.rect(64, 80, 70, 83, RED)
    v.rect(68, 77, 70, 80, RED)
    v.px(69, 78, LCYAN)
    v.rect(63, 83, 65, 85, BLACK)
    v.rect(68, 82, 71, 85, BLACK)
    v.px(69, 83, DGREY)
    # the near slope and the verge behind the road
    v.rect(0, 106, 159, ROAD34 - 1, GREEN)
    for x in range(160):
        h = int(round(2.5 * math.sin(x / 23.0 + 1) + 1.2 * math.sin(x / 6.0)))
        v.vline(x, 103 + h, 108, GREEN)
        v.px(x, 103 + h, BLACK)
    K.tufts(v, rnd, 2, 158, 108, ROAD34 - 1, 30, c=LGREEN, l=LGREEN)
    K.leaves(v, rnd, 2, 158, 108, ROAD34 - 1, 10, on=(GREEN,))
    # a big tree on the left, turning
    K.tree(v, rnd, 8, 119, 112, 27, K.TURNING, n=16)
    lv = random.Random(3)
    K.leaves(v, lv, 0, 36, 110, 120, 14, on=(GREEN,))
    # the line of utility poles down the road, the wires dead
    a1, b1 = pole(v, 42, 117, 92, arm=9)
    a2, b2 = pole(v, 100, 111, 52, arm=6)
    a3, b3 = pole(v, 142, 106, 32, arm=4)
    w1 = wire(v, b1, b2, 5)
    w1b = wire(v, a1, a2, 6)
    wire(v, b2, b3, 3)
    wire(v, a2, a3, 3)
    wire(v, b3, (159, b3[1] + 3), 1)
    # a broken wire hangs from the far pole
    G.curve(v, [a3, (a3[0] - 4, a3[1] + 12), (a3[0] - 2, a3[1] + 20)], BLACK)
    # birds on the wires: they have them to themselves now
    for i in (9, 12, 15, 19, 26, 29, 37, 40, 43):
        if i < len(w1):
            bird_on(v, *w1[i])
    for i in (22, 25, 33, 47):
        if i < len(w1b):
            bird_on(v, *w1b[i])
    # the fence along the verge
    K.fence(v, 0, 159, 115, h=8, gap=13, rails=2)
    # the abandoned car, half on the verge, the driver's door open
    car(v, CAR34[0], 120)
    # the signpost
    sx = SIGN34[0] + 6
    v.rect(sx - 1, 82, sx + 1, 120, BLACK)
    v.vline(sx, 83, 119, LGREY)
    for (y, s) in ((84, "ALDER MILL"), (93, "GARDENS")):
        w = len(s) * 4 + 3
        v.rect(sx + 1, y - 1, sx + 2 + w, y + 7, BLACK)
        v.rect(sx + 2, y, sx + 1 + w, y + 6, WHITE)
        text(v, sx + 4, y + 1, s, BLACK)
        for k in range(4):                              # the arrow's point
            v.vline(sx + 3 + w + k, y - 1 + k, y + 7 - k, BLACK)
        for k in range(3):
            v.vline(sx + 2 + w + k, y + 1 + k, y + 5 - k, WHITE)
    road(p, ROAD34, rnd=rnd)
    lv = random.Random(8)
    K.leaves(v, lv, 0, 60, ROAD34 + 2, 150, 12, on=(LGREY,))
    p.pri.hline(0, 159, ROAD34 - 1, 0)
    p.pri.hline(0, 159, BOTTOM + 1, 0)
    return p


# ------------------------------------------------------- garden furniture
def shed(v, x1, x2, base, h, door=None, c=BROWN, roof=DGREY, open_=False, light=YELLOW):
    """A garden shed, front on: plank walls, a felt roof with an overhang,
    a door. (x1..x2 the wall, h the wall's height; the roof on top.)"""
    top = base - h
    rh = max(4, (x2 - x1) // 5)
    v.poly([(x1 - 3, top), ((x1 + x2) // 2, top - rh), (x2 + 3, top)], roof)
    v.line(x1 - 3, top, (x1 + x2) // 2, top - rh, BLACK)
    v.line((x1 + x2) // 2, top - rh, x2 + 3, top, BLACK)
    v.line(x1 - 2, top - 1, (x1 + x2) // 2, top - rh + 1, LGREY)
    v.rect(x1, top, x2, base, c)
    v.hline(x1 - 3, x2 + 3, top, BLACK)
    v.hline(x1, x2, top + 1, BLACK)               # the eaves' shadow
    v.vline(x1 - 1, top, base, BLACK)
    v.vline(x2 + 1, top, base, BLACK)
    for x in range(x1 + 4, x2, 4):                # planks
        v.vline(x, top + 2, base, BLACK if (x - x1) % 8 == 0 else RED)
    v.vline(x1, top + 2, base, light)
    if door:
        d1, d2 = door
        v.rect(d1 - 1, top + 5, d2 + 1, base, BLACK)
        v.rect(d1, top + 6, d2, base, BLACK if open_ else c)
        if not open_:
            v.vline(d1, top + 6, base, light)
            v.line(d1 + 1, top + 7, d2 - 1, base - 1, RED)     # the brace
            v.hline(d1 + 1, d2 - 1, top + 9, RED)
            v.hline(d1 + 1, d2 - 1, base - 4, RED)
            v.rect(d2 - 2, (top + base) // 2, d2 - 1, (top + base) // 2 + 1, LGREY)


def teepee(v, x, base, h, vine=GREEN, dry=BROWN, n=3):
    """Bean poles tied at the top, the vines drying."""
    for k in range(-n, n + 1):
        dx = k * 2
        v.line(x + dx, base, x, base - h, BROWN)
    v.px(x, base - h - 1, BROWN)
    v.px(x - 1, base - h - 2, BROWN)
    v.px(x + 1, base - h - 2, BROWN)
    rnd = random.Random(x)
    for k in range(-n, n + 1):                   # the vines wind up the poles
        for yy in range(base - 2, base - h + 3, -2):
            t = (base - yy) / h
            xx = int(round(x + k * 2 * (1 - t)))
            c = vine if rnd.random() < 0.7 else dry
            v.px(xx, yy, c)
            if rnd.random() < 0.5:
                v.px(xx + (1 if k >= 0 else -1), yy, LGREEN if c == vine else YELLOW)


def sunflower(v, x, base, h, droop=1):
    """A sunflower gone to seed, its head hanging."""
    v.vline(x, base - h + 2, base, GREEN)
    v.px(x + droop, base - h + 1, GREEN)
    hx, hy = x + droop * 2, base - h + 2
    v.rect(hx - 1, hy - 1, hx + 1, hy + 2, YELLOW)
    v.rect(hx, hy, hx, hy + 1, BROWN)
    v.px(hx - 2, hy, YELLOW)
    v.px(hx + 2, hy + 1, YELLOW)
    for dy in (h // 3, h // 2 + 1):
        v.hline(x - 2, x - 1, base - dy, GREEN)
        v.hline(x + 1, x + 2, base - dy - 2, GREEN)


def bed_rows(v, x1, x2, y1, y2, soil=BROWN, crop=None, n=4, edge=BLACK):
    """A bed seen from the front and a little above: dark soil, a plank
    border, rows running away from us."""
    sk = 3
    v.poly([(x1 + sk, y1), (x2 - sk, y1), (x2, y2), (x1, y2)], soil)
    v.line(x1 + sk, y1, x1, y2, edge)
    v.line(x2 - sk, y1, x2, y2, edge)
    v.hline(x1 + sk, x2 - sk, y1, edge)
    v.hline(x1, x2, y2, edge)
    v.hline(x1, x2, y2 + 1, YELLOW)                # the plank border, lit
    v.hline(x1, x2, y2 + 2, BROWN)
    v.hline(x1, x2, y2 + 3, edge)
    if crop:
        for k in range(n):
            xb = x1 + (x2 - x1) * (k + 0.5) / n
            xt = x1 + sk + (x2 - x1 - 2 * sk) * (k + 0.5) / n
            for y in range(y1 + 2, y2 - 1, 2):
                t = (y - y1) / (y2 - y1)
                crop(v, int(round(xt + (xb - xt) * t)), y, k)


def apples(v, m, rnd, n, c=RED, l=LRED):
    ys, xs = np.nonzero(m)
    for _ in range(n):
        k = rnd.randrange(len(ys))
        x, y = xs[k], ys[k]
        if m[min(167, y + 1), x] and m[y, min(159, x + 1)]:
            v.px(x, y, c)
            v.px(x + 1, y, c)
            v.px(x, y + 1, c)
            v.px(x + 1, y + 1, c)
            v.px(x, y, l)


def five_bar(v, x1, x2, base, h=20, c=BROWN, light=YELLOW):
    """A wooden field gate, shut."""
    top = base - h
    v.rect(x1, top, x1 + 1, base, c)
    v.rect(x2 - 1, top, x2, base, c)
    for k in range(5):
        y = top + 1 + k * (h - 3) // 4
        v.hline(x1, x2, y, c)
        v.hline(x1, x2, y + 1, BLACK)
    v.line(x1 + 2, base - 2, x2 - 2, top + 2, c)
    v.line(x1 + 2, base - 1, x2 - 2, top + 3, BLACK)
    v.vline(x1 - 1, top, base, BLACK)
    v.vline(x2 + 1, top, base, BLACK)
    v.hline(x1, x2, top, light)


# ------------------------------------------------------------ 35: the gate
def gate_pic(open_=False):
    p = Picture()
    v = p.vis
    rnd = random.Random(35)
    hy = 50
    K.sky_day(v, hy + 4)
    K.cloud(v, 122, 14, 24, 6)
    K.cloud(v, 30, 26, 18, 5)
    K.cloud(v, 84, 38, 12, 3)
    K.ridge(v, hy + 2, 12, CYAN, 2.2, f=(37.0, 13.0, 5.0))
    K.ridge(v, hy + 8, 7, GREEN, 0.7, f=(21.0, 8.0, 3.3), y2=hy + 10)
    # the gardens beyond the hedge: grass, beds in rows, a line of trees
    v.rect(0, hy + 8, 159, ROAD35 - 1, LGREEN)
    for (x, h, r, c) in ((6, 30, 9, K.SUMMER), (30, 24, 8, K.RUST), (52, 34, 11, K.TURNING),
                         (150, 28, 9, K.GOLD), (100, 26, 8, K.SUMMER)):
        K.tree(v, rnd, x, hy + 14, h, r, c, n=7)
    K.bushline(v, rnd, 0, 159, hy + 18, 8, K.SUMMER, step=6)
    for i, (y1, y2) in enumerate(((72, 76), (80, 86), (91, 99))):   # beds across
        for k, x in enumerate(range(-6, 160, 34 + i * 8)):
            w = 24 + i * 8
            c = (BROWN, GREEN, BROWN, YELLOW)[(k + i) % 4]
            v.poly([(x + 3, y1), (x + w - 3, y1), (x + w, y2), (x, y2)], c)
            v.hline(x, x + w, y2 + 1, BLACK)
            if c == BROWN:
                for xx in range(x + 4, x + w - 2, 4):
                    v.line(xx, y1 + 1, xx - 1, y2 - 1, BLACK)
    # sheds, bean poles, sunflowers: what a hundred weekends built
    shed(v, 98, 120, 94, 20, door=(105, 113))
    shed(v, 20, 36, 80, 12, door=(25, 30), c=RED, roof=LGREY, light=LRED)
    teepee(v, 58, 90, 20)
    teepee(v, 70, 84, 14)
    teepee(v, 44, 100, 18)
    for x in (124, 129, 133):
        sunflower(v, x, 102, 20 + (x % 3) * 2, droop=1 if x % 2 else -1)
    # an old apple tree inside, right of the gate
    m = K.tree(v, rnd, 140, 112, 64, 22, [GREEN, GREEN, LGREEN, YELLOW], n=14, lean=1)
    apples(v, m, rnd, 12)
    # the hedge and the gate posts
    g1, g2 = GATE35
    base = ROAD35 - 4
    v.rect(0, base - 2, 159, ROAD35 - 1, GREEN)                    # the verge
    for x in range(160):
        v.px(x, base - 2 + (x // 3) % 2, GREEN)
    K.bushline(v, rnd, 0, g1 - 6, base, 20, [GREEN, GREEN, GREEN, LGREEN], step=9)
    K.bushline(v, rnd, g2 + 8, 162, base, 20, [GREEN, GREEN, GREEN, LGREEN], step=9)
    v.rect(g1 - 4, base - 20, g2 + 4, base, LGREEN)                # the gateway
    v.poly([(g1 + 3, base), (g2 - 3, base), (g2 - 8, base - 14), (g1 + 8, base - 14)], LGREY)
    v.line(g1 + 3, base, g1 + 8, base - 14, DGREY)
    v.line(g2 - 3, base, g2 - 8, base - 14, DGREY)
    v.poly([(g1 - 1, ROAD35 - 1), (g2 + 1, ROAD35 - 1), (g2 - 2, base), (g1 + 2, base)], LGREY)
    for gx in (g1 - 4, g2 + 1):                                    # the posts
        v.rect(gx - 1, base - 25, gx + 4, base + 1, BLACK)
        v.rect(gx, base - 24, gx + 3, base, BROWN)
        v.vline(gx, base - 24, base, YELLOW)
        v.hline(gx - 1, gx + 4, base - 26, BLACK)
    if open_:
        # swung inward on the left post: seen nearly edge on
        v.poly([(g1, base - 21), (g1 + 6, base - 25), (g1 + 6, base - 9), (g1, base - 1)], BROWN)
        for k in range(5):
            v.line(g1, base - 20 + k * 5, g1 + 6, base - 24 + k * 4, BLACK)
        v.vline(g1 + 7, base - 26, base - 9, BLACK)
        v.vline(g1 + 6, base - 25, base - 9, YELLOW)
    else:
        five_bar(v, g1, g2, base, 20)
        # the loop of wire over the post that keeps it shut
        v.rect(g2 - 2, base - 22, g2 + 3, base - 19, LGREY)
        v.rect(g2 - 1, base - 21, g2 + 2, base - 20, BROWN)
    # the board, hand-painted, on two posts in front of the hedge
    b1, b2 = BOARD35
    for bx in (b1 + 5, b2 - 6):
        v.rect(bx - 1, 60, bx + 2, base + 1, BLACK)
        v.rect(bx, 61, bx + 1, base, BROWN)
    v.rect(b1 - 1, 55, b2 + 1, 97, BLACK)
    v.rect(b1, 56, b2, 96, WHITE)
    v.hline(b1, b2, 96, LGREY)
    v.vline(b2, 56, 96, LGREY)
    for (y, s_, c) in ((60, "TAKE A", BLACK), (72, "SHARE.", BLACK), (85, "PLANT TWO.", RED)):
        x = (b1 + b2) // 2 - len(s_) * 2
        for i, ch in enumerate(s_):                 # by hand: no two letters level
            btext(v, x + i * 4, y + (i * 7 + len(s_)) % 3 % 2, ch, c, kx=1, ky=2)
    for bx in (b1 + 2, b2 - 2):                      # nails
        v.px(bx, 58, DGREY)
        v.px(bx, 94, DGREY)
    road(p, ROAD35, rnd=rnd)
    K.leaves(v, random.Random(9), 90, 159, ROAD35 + 2, 150, 16, on=(LGREY,))
    pr = p.pri
    pr.hline(0, 159, ROAD35 - 1, 0)
    pr.hline(0, 159, BOTTOM + 1, 0)
    if open_:
        pr.hline(g1 - 2, g2 + 2, ROAD35 - 1, 4)
        pr.vline(g1 - 3, base - 8, ROAD35 - 1, 0)
        pr.vline(g2 + 3, base - 8, ROAD35 - 1, 0)
        pr.hline(g1 - 3, g2 + 3, base - 8, 0)
    return p


# ----------------------------------------------------------- 36: the plots
SHED_H = 44                    # the shed's wall height in 36
BED_Y = (107, 121)             # the three front beds: back and front edge


def carrot(v, x, y, k):
    """A carrot top / a chard leaf in a row (crop() of bed_rows)."""
    if k % 2 == 0:
        v.px(x, y, LGREEN)
        v.px(x - 1, y - 1, GREEN)
        v.px(x + 1, y - 1, LGREEN)
    else:
        v.px(x, y, RED)
        v.px(x, y - 1, GREEN)
        v.px(x + 1, y - 2, GREEN)


def barrel(v, x1, x2, base, h, c=BLUE, l=LBLUE):
    """A rain barrel under the shed's gutter, a lid of water on top."""
    v.rect(x1, base - h, x2, base, c)
    v.vline(x1 + 1, base - h + 1, base - 1, l)
    v.vline(x1 - 1, base - h + 1, base - 1, BLACK)
    v.vline(x2 + 1, base - h + 1, base - 1, BLACK)
    v.hline(x1, x2, base, BLACK)
    for y in (base - h + 5, base - 6):
        v.hline(x1, x2, y, BLACK)
    m = G.ell((x1 + x2) / 2, base - h, (x2 - x1) / 2 + 0.5, 2)
    v.a[m] = LCYAN
    G.outline(v, m)
    v.px((x1 + x2) // 2, base - h, WHITE)


def watering_can(v, x, base, c=LGREY, d=DGREY):
    v.rect(x, base - 6, x + 5, base, c)
    v.vline(x + 5, base - 6, base, d)
    v.rect(x - 1, base - 7, x + 6, base - 7, BLACK)
    v.vline(x - 1, base - 6, base, BLACK)
    v.vline(x + 6, base - 6, base, BLACK)
    v.hline(x, x + 5, base + 1, BLACK)
    v.line(x + 7, base - 2, x + 10, base - 7, BLACK)      # the spout
    v.line(x + 7, base - 3, x + 10, base - 8, c)
    v.rect(x + 10, base - 9, x + 11, base - 7, d)
    v.line(x - 2, base - 6, x - 4, base - 3, BLACK)       # the handle
    v.line(x - 4, base - 3, x - 2, base - 1, BLACK)


def wheelbarrow(v, x, base):
    v.poly([(x, base - 7), (x + 11, base - 7), (x + 9, base - 3), (x + 2, base - 3)], LGREY)
    v.line(x, base - 7, x + 2, base - 3, BLACK)
    v.line(x + 11, base - 7, x + 9, base - 3, BLACK)
    v.hline(x, x + 11, base - 8, BLACK)
    v.hline(x + 2, x + 9, base - 2, BLACK)
    v.line(x + 11, base - 6, x + 16, base - 8, BROWN)     # the handles
    v.rect(x, base - 2, x + 2, base, BLACK)
    v.px(x + 1, base - 1, DGREY)
    v.vline(x + 9, base - 2, base, BLACK)


def pumpkin(v, x, base, r=3):
    m = G.ell(x, base - r, r, r * 1.3)
    v.a[m] = LRED
    G.outline(v, m)
    v.vline(x, base - 2 * r, base - 1, RED)
    v.px(x - 1, base - r - 1, YELLOW)
    v.px(x, base - 2 * r - 2, GREEN)


def plots_pic():
    p = Picture()
    v = p.vis
    rnd = random.Random(36)
    hy = 40
    K.sky_day(v, hy + 4)
    K.cloud(v, 54, 12, 22, 5)
    K.cloud(v, 126, 24, 20, 5)
    K.ridge(v, hy + 2, 10, CYAN, 0.4, f=(33.0, 12.0, 5.0))
    K.ridge(v, hy + 8, 6, GREEN, 3.1, f=(21.0, 8.0, 3.3), y2=hy + 10)
    v.rect(0, hy + 8, 159, 167, LGREEN)
    # the far hedge and the trees behind it
    for (x, h, r, c) in ((70, 30, 10, K.TURNING), (96, 24, 8, K.SUMMER), (124, 34, 12, K.RUST),
                         (152, 26, 9, K.SUMMER)):
        K.tree(v, rnd, x, hy + 16, h, r, c, n=7)
    K.bushline(v, rnd, 0, 162, hy + 20, 9, [GREEN, GREEN, LGREEN], step=6)
    # plots further back: beds across, most of them bare
    for i, (y1, y2) in enumerate(((66, 70), (76, 82), (89, 97))):
        for k, x in enumerate(range(58 - i * 4, 160, 30 + i * 8)):
            w = 22 + i * 8
            c = (BROWN, BROWN, GREEN, BROWN)[(k + i * 3) % 4]
            v.poly([(x + 3, y1), (x + w - 3, y1), (x + w, y2), (x, y2)], c)
            v.hline(x, x + w, y2 + 1, BLACK)
            if c == BROWN:
                for xx in range(x + 4, x + w - 2, 4):
                    v.line(xx, y1 + 1, xx - 1, y2 - 1, BLACK)
    shed(v, 132, 150, 70, 12, door=(138, 143), c=RED, roof=LGREY, light=LRED)
    teepee(v, 78, 76, 12)
    teepee(v, 112, 88, 16)
    for x in (64, 68, 73):
        sunflower(v, x, 90, 15 + (x % 3) * 2, droop=1 if x % 2 else -1)
    wheelbarrow(v, 128, 100)
    pumpkin(v, 122, 104, 3)
    pumpkin(v, 116, 103, 2)
    pumpkin(v, 152, 86, 2)
    # a washing line of seed heads drying between two poles
    v.vline(84, 92, 104, BROWN)
    v.vline(106, 92, 104, BROWN)
    wire(v, (84, 93), (106, 93), 1, DGREY)
    for x in range(87, 105, 4):
        v.vline(x, 95, 97, YELLOW)
        v.px(x, 98, BROWN)
    # the shed, big and near, its rain barrel and the watering can
    s1, s2 = SHED36
    shed(v, s1, s2, FL36 - 2, SHED_H, door=DOOR36)
    v.rect(s1 + 3, FL36 - SHED_H + 6, s1 + 7, FL36 - SHED_H + 14, BLACK)    # a little window
    v.rect(s1 + 4, FL36 - SHED_H + 7, s1 + 6, FL36 - SHED_H + 13, CYAN)
    v.px(s1 + 4, FL36 - SHED_H + 8, WHITE)
    v.line(s2 + 3, FL36 - SHED_H - 1, s2 + 8, FL36 - SHED_H + 1, DGREY)     # the gutter's spout
    v.vline(s2 + 8, FL36 - SHED_H + 1, FL36 - 26, DGREY)
    barrel(v, BARREL36[0], BARREL36[1], FL36 - 2, 22)
    watering_can(v, s1 - 13, FL36 - 3)
    # a tree behind the shed, its leaves on the roof
    K.tree(v, random.Random(4), 10, 70, 62, 20, [GREEN, LGREEN, LGREEN, YELLOW], n=12)
    shed(v, s1, s2, FL36 - 2, SHED_H, door=DOOR36)
    v.rect(s1 + 3, FL36 - SHED_H + 6, s1 + 7, FL36 - SHED_H + 14, BLACK)
    v.rect(s1 + 4, FL36 - SHED_H + 7, s1 + 6, FL36 - SHED_H + 13, CYAN)
    v.px(s1 + 4, FL36 - SHED_H + 8, WHITE)
    K.leaves(v, random.Random(2), s1, s2, FL36 - SHED_H - 6, FL36 - SHED_H - 1, 8,
             on=(DGREY,))
    # the three beds at the path
    y1, y2 = BED_Y
    bed_rows(v, VEG36[0], VEG36[1], y1, y2)
    bed_rows(v, BED36[0], BED36[1], y1, y2)
    bed_rows(v, BEAN36[0], BEAN36[1], y1, y2)
    teepee(v, BEAN36[0] + 8, y2 - 2, 34, n=2)
    teepee(v, BEAN36[0] + 18, y2 - 4, 30, n=2)
    # the grass we walk on: one colour, a trodden gravel path to the gate
    v.poly([(66, 167), (98, 167), (92, 150), (72, 150)], LGREY)
    v.line(66, 167, 72, 150, DGREY)
    v.line(98, 167, 92, 150, DGREY)
    v.hline(72, 92, 150, DGREY)
    K.tufts(v, rnd, 2, 158, FL36 + 4, 166, 34, c=GREEN, l=GREEN, on=(LGREEN,))
    K.leaves(v, rnd, 0, 60, FL36 + 2, 166, 16, on=(LGREEN,))
    v.hline(0, 159, FL36 - 1, GREEN)                 # a shadow strip under the beds
    for (x1, x2) in (VEG36, BED36, BEAN36, (s1, s2), BARREL36):
        v.hline(x1 - 1, x2 + 1, FL36 - 1, BLACK)
        v.hline(x1, x2 + 2, FL36, GREEN)
    # rhubarb in the near corners, in front of everything
    def rhubarb(l, cx, base, flip=1):
        for k, (dx, dy, r) in enumerate(((-9, -6, 6), (0, -11, 7), (9, -5, 6), (-3, -2, 5))):
            m = G.ell(cx + dx * flip, base + dy, r, r * 0.9)
            l.a[m] = GREEN
            G.outline(l, m)
            l.line(cx, base + 2, cx + dx * flip, base + dy, LGREEN)
            l.px(cx, base + 1, RED)
    piece(p, lambda l: rhubarb(l, 10, 166), 15)
    piece(p, lambda l: rhubarb(l, 150, 167, -1), 15)
    pr = p.pri
    pr.hline(0, 159, FL36 - 1, 0)
    return p


def view_garden():
    """View 131: 0 the shed's open door (cel = seeds taken + 2 x trowel
    taken), 1 the vegetable bed (full / after a share), 2 the planted bed
    (dry / watered)."""
    d1, d2 = DOOR36
    top = FL36 - 2 - SHED_H + 6
    base = FL36 - 2

    def door(l, seeds, trowel):
        l.rect(d1, top, d2, base, BLACK)
        l.rect(d1, base - 2, d2, base, DGREY)             # the floor inside
        l.hline(d1, d2, top + 12, BROWN)                   # two shelves
        l.hline(d1, d2, top + 22, BROWN)
        l.rect(d1 + 9, top + 6, d1 + 12, top + 11, RED)    # flower pots
        l.rect(d1 + 13, top + 8, d1 + 15, top + 11, RED)
        l.hline(d1 + 9, d1 + 12, top + 6, LRED)
        l.rect(d1 + 10, top + 25, d1 + 15, base - 3, DGREY)   # a sack
        l.hline(d1 + 11, d1 + 14, top + 24, LGREY)
        if seeds:                                          # the biscuit tin of packets
            l.rect(d1 + 8, top + 17, d1 + 14, top + 21, LGREY)
            l.hline(d1 + 8, d1 + 14, top + 17, WHITE)
            l.px(d1 + 9, top + 16, YELLOW)
            l.px(d1 + 11, top + 16, LGREEN)
            l.px(d1 + 13, top + 16, LRED)
            l.px(d1 + 10, top + 15, WHITE)
            l.px(d1 + 12, top + 15, WHITE)
        if trowel:                                         # on its nail
            l.px(d1 + 3, top + 3, LGREY)
            l.vline(d1 + 3, top + 4, top + 6, BROWN)
            l.rect(d1 + 2, top + 7, d1 + 4, top + 10, LGREY)
            l.px(d1 + 3, top + 11, LGREY)
        # the door itself, swung out to the left, edge on
        l.rect(d1 - 3, top - 1, d1 - 1, base, BROWN)
        l.vline(d1 - 3, top - 1, base, YELLOW)
        l.vline(d1 - 4, top - 1, base, BLACK)
    doors, spot_d = cel_of([lambda l, a=a, b=b: door(l, a, b)
                            for (a, b) in ((1, 1), (0, 1), (1, 0), (0, 0))])
    y1, y2 = BED_Y

    def veg(l, full):
        def crop(v, x, y, k):
            if full or (k in (0, 3) and y > y1 + 5):
                carrot(v, x, y, k)
        bed_rows(l, VEG36[0], VEG36[1], y1, y2, crop=crop)
    vegs, spot_v = cel_of([lambda l: veg(l, True), lambda l: veg(l, False)])

    def planted(l, wet):
        bed_rows(l, BED36[0], BED36[1], y1, y2)
        for k in (1, 2):                                   # two rows
            xb = BED36[0] + (BED36[1] - BED36[0]) * k / 3.0
            xt = BED36[0] + 3 + (BED36[1] - BED36[0] - 6) * k / 3.0
            for y in range(y1 + 2, y2 - 1):
                t = (y - y1) / (y2 - y1)
                x = int(round(xt + (xb - xt) * t))
                l.px(x, y, BLACK if wet else RED)
                if wet and y % 3 == 0:
                    l.px(x + 1, y, LCYAN)
            xm = int(round(xb))
            l.vline(xm, y2 - 6, y2 - 1, YELLOW)            # the packet on a stick
            l.rect(xm - 1, y2 - 9, xm + 1, y2 - 6, WHITE)
            l.px(xm, y2 - 8, LGREEN if k == 1 else LRED)
    plants, spot_p = cel_of([lambda l: planted(l, False), lambda l: planted(l, True)])
    return build_view([doors, vegs, plants]), {"door": spot_d, "veg": spot_v, "bed": spot_p}


# ---------------------------------------------------------- 37: the corner
def crate(v, x, base, w=14, h=8, c=BROWN, l=YELLOW):
    """An apple crate: slats with gaps, corner posts."""
    v.rect(x, base - h, x + w, base, BLACK)
    for k, y in enumerate(range(base - h + 1, base, 3)):
        v.hline(x + 1, x + w - 1, y, l if k == 0 else c)
        v.hline(x + 1, x + w - 1, y + 1, c)
    v.vline(x + 1, base - h + 1, base - 1, c)
    v.vline(x + w - 1, base - h + 1, base - 1, c)
    v.vline(x + w // 2, base - h + 1, base - 1, c)


def crates(l, moved):
    """Three old apple crates: stacked over the patch, or pulled aside."""
    x1 = CRATES37[0]
    if not moved:
        crate(l, x1, 126)
        crate(l, x1 + 14, 126)
        crate(l, x1 + 6, 117, c=BROWN, l=LRED)
    else:
        crate(l, x1 - 22, 126)
        crate(l, x1 - 14, 117, c=BROWN, l=LRED)
        l.poly([(x1 - 6, 126), (x1 - 2, 113), (x1 + 2, 114), (x1 - 2, 126)], BROWN)   # one on end
        l.line(x1 - 6, 126, x1 - 2, 113, BLACK)
        l.line(x1 + 2, 114, x1 - 2, 126, BLACK)
        l.line(x1 - 2, 113, x1 + 2, 114, BLACK)
        l.line(x1 - 4, 122, x1, 118, YELLOW)


def patch(l, stage):
    """Under the crates: turned earth / the hole with the tin / the tin
    open."""
    x1, x2 = PATCH37
    m = G.ell((x1 + x2) / 2, 122, (x2 - x1) / 2, 4)
    l.a[m] = BROWN
    G.outline(l, m)
    if stage == 0:
        for x in range(x1 + 3, x2 - 2, 4):
            l.px(x, 121 + (x // 4) % 3, BLACK)
            l.px(x + 1, 123 - (x // 4) % 2, RED)
        return
    m = G.ell((x1 + x2) / 2, 122, (x2 - x1) / 2 - 3, 3)
    l.a[m] = BLACK
    cx = (x1 + x2) // 2
    for (x, y) in ((x1 + 1, 118), (x2 - 3, 118), (x1 - 1, 124), (x2, 125)):   # thrown-up earth
        l.rect(x, y, x + 2, y + 1, BROWN)
        l.px(x + 1, y - 1, RED)
    l.rect(cx - 6, 120, cx + 6, 123, LGREY)              # the tin
    l.hline(cx - 6, cx + 6, 120, WHITE)
    l.hline(cx - 6, cx + 6, 124, DGREY)
    if stage == 1:
        l.hline(cx - 5, cx + 5, 121, DGREY)              # the taped seam of the lid
    else:
        l.rect(cx - 5, 121, cx + 5, 122, BLACK)          # open
        l.rect(cx - 4, 121, cx - 1, 122, YELLOW)
        l.rect(cx + 1, 121, cx + 3, 122, BROWN)
        l.poly([(cx + 8, 118), (cx + 15, 116), (cx + 16, 118), (cx + 9, 120)], LGREY)   # the lid


def view_corner():
    """View 132: 0 the crates (stacked / pulled aside), 1 the patch (turned
    earth / the tin in its hole / the tin open), 2 flying dirt."""
    c, spot_c = cel_of([lambda l: crates(l, False), lambda l: crates(l, True)])
    h, spot_h = cel_of([lambda l, k=k: patch(l, k) for k in range(3)])

    def dirt(l, k):
        for i, (dx, dy) in enumerate(((0, 0), (3, -2), (6, -1), (2, -4), (7, -4), (5, -6))):
            if (i + k) % 3 != 2:
                l.px(60 + dx + k, 126 + dy - (k if i > 2 else 0), BROWN)
        l.px(60 + 2 * k, 121 - k, RED)
    d, spot_d = cel_of([lambda l, k=k: dirt(l, k) for k in range(3)])
    return build_view([c, h, d]), {"crates": spot_c, "patch": spot_h, "dirt": spot_d}


def bathtub(v, x, base):
    """An old bathtub sunk in the grass, planted with herbs."""
    v.rect(x, base - 9, x + 26, base - 2, WHITE)
    v.rect(x + 2, base - 1, x + 24, base, WHITE)
    v.hline(x - 1, x + 27, base - 10, BLACK)
    v.hline(x - 1, x + 27, base - 9, LGREY)
    v.vline(x - 1, base - 9, base - 2, BLACK)
    v.vline(x + 27, base - 9, base - 2, BLACK)
    v.hline(x + 2, x + 24, base + 1, BLACK)
    v.px(x, base - 1, BLACK)
    v.px(x + 1, base, BLACK)
    v.px(x + 26, base - 1, BLACK)
    v.px(x + 25, base, BLACK)
    v.vline(x + 25, base - 8, base - 2, LGREY)
    v.rect(x + 9, base - 6, x + 10, base - 3, BROWN)      # a rust run
    for i in range(x + 1, x + 26, 2):                     # herbs gone woody
        hh = 3 + (i * 7) % 5
        v.vline(i, base - 10 - hh, base - 11, GREEN)
        v.px(i + (i % 3 - 1), base - 11 - hh, LGREEN if i % 4 else LMAGENTA)


def compost(v, x1, x2, base):
    """A compost bay knocked up from pallets, a fork left in the heap."""
    m = G.ell((x1 + x2) / 2, base - 9, (x2 - x1) / 2 - 2, 9) & (YY <= base)
    v.a[m] = BROWN
    G.outline(v, m)
    for k in range(6):
        v.px(x1 + 6 + k * 5, base - 14 + (k * 3) % 5, (YELLOW, GREEN, RED)[k % 3])
    for x in range(x1, x2 + 1, 5):                        # the pallet in front
        v.rect(x, base - 12, x + 2, base, BROWN)
        v.vline(x - 1, base - 12, base, BLACK)
        v.vline(x + 3, base - 12, base, BLACK)
        v.px(x, base - 12, YELLOW)
    for y in (base - 10, base - 3):
        v.hline(x1, x2 + 2, y, BROWN)
        v.hline(x1, x2 + 2, y + 1, BLACK)
    fx = x1 + 12                                          # the fork
    v.line(fx, base - 34, fx + 4, base - 16, BROWN)
    v.hline(fx - 2, fx + 2, base - 35, BROWN)
    v.px(fx - 2, base - 34, BROWN)
    v.px(fx + 2, base - 34, BROWN)
    for dx in (3, 4, 5):
        v.vline(fx + dx, base - 16, base - 13, LGREY)


def corner_pic():
    p = Picture()
    v = p.vis
    rnd = random.Random(37)
    K.sky_day(v, 62)
    K.cloud(v, 30, 12, 20, 5)
    K.cloud(v, 60, 34, 14, 4)
    K.ridge(v, 62, 12, CYAN, 5.0, f=(33.0, 12.0, 5.0))
    K.ridge(v, 70, 8, GREEN, 2.0, f=(21.0, 8.0, 3.3), y2=72)
    v.rect(0, 70, 159, 167, LGREEN)
    # tall hedges meet in the corner: the back one and one down the right
    K.tree(v, rnd, 26, 84, 46, 16, K.RUST, n=9)
    K.tree(v, rnd, 58, 82, 36, 12, K.SUMMER, n=8)
    K.tree(v, rnd, 150, 74, 40, 14, K.GOLD, n=8)
    K.bushline(v, rnd, -4, 164, 112, 34, [GREEN, GREEN, GREEN, LGREEN], step=8)
    v.rect(0, 112, 159, 113, GREEN)                       # the hedge's shadow on the grass
    v.hline(0, 159, 112, BLACK)
    # the old apple tree: thick, leaning, propped
    tr = random.Random(5)
    mt, _ = G.trunk(v, [(108, 126), (104, 104), (116, 84), (110, 62)], 5, 3, [BROWN, BROWN])
    v.a[mt & np.roll(~mt, -1, axis=1)] = BLACK
    for (y, x) in ((118, 106), (106, 106), (94, 110), (82, 113)):        # bark
        v.line(x, y, x + 2, y - 4, BLACK)
    G.curve(v, [(112, 80), (96, 66), (84, 62)], BROWN, w=1)
    G.curve(v, [(112, 76), (128, 62), (142, 60)], BROWN, w=1)
    G.outline(v, v.a == 255)
    blobs = G.canopy(tr, 110, 42, 50, 36, n=22, lump=0.36, flat=0.5)
    mc = G.lumps(v, blobs, [GREEN, GREEN, LGREEN, LGREEN, YELLOW])
    apples(v, mc, tr, 16)
    v.line(94, 126, 100, 98, BROWN)                        # the prop under the bough
    v.line(95, 126, 101, 98, BLACK)
    # a ladder against the tree
    for dx in (0, 7):
        v.line(118 + dx, 126, 124 + dx, 78, YELLOW)
        v.line(119 + dx, 126, 125 + dx, 78, BROWN)
    for k in range(1, 9):
        y = 126 - k * 5
        x = 118 + (126 - y) * 6 // 48
        v.hline(x + 1, x + 7, y, BROWN)
    compost(v, 4, 34, 126)
    bathtub(v, 130, 127)
    # windfalls and leaves on the grass (one colour)
    K.tufts(v, rnd, 2, 150, FL37 + 4, 166, 26, c=GREEN, l=GREEN, on=(LGREEN,))
    K.leaves(v, rnd, 40, 150, 114, 166, 46, on=(LGREEN,))
    for _ in range(14):
        x, y = rnd.randrange(70, 146), rnd.randrange(116, 164)
        if v.a[y, x] == LGREEN and v.a[y + 1, x + 1] == LGREEN:
            v.rect(x, y, x + 1, y + 1, RED)
            v.px(x, y, LRED)
    # brambles close the corner on the right
    lay = Layer(255)
    br = random.Random(11)
    blobs = [(150 + br.uniform(-8, 10), 136 + k * 5 + br.uniform(-2, 2), br.uniform(7, 10),
              br.uniform(6, 9)) for k in range(8)]
    mb = G.lumps(lay, blobs, [GREEN, GREEN, GREEN, LGREEN])
    mk = lay.a != 255
    v.a[mk] = lay.a[mk]
    for _ in range(18):
        ys, xs = np.nonzero(mb)
        k = br.randrange(len(ys))
        v.px(xs[k], ys[k], br.choice((RED, BLACK, MAGENTA)))
    pr = p.pri
    pr.a[mk & (YY >= FL37)] = 0
    pr.hline(0, 159, FL37 - 1, 0)

    return p


def cog(v, cx, cy, r, teeth=12, c=YELLOW, d=BROWN, ol=BLACK, ky=1.7):
    """A wooden cog wheel seen flat on: teeth all round, a square eye."""
    dx = (XX - cx)
    dy = (YY - cy) / ky
    rr = np.hypot(dx, dy)
    th = np.arctan2(dy, dx)
    tooth = np.sin(th * teeth) > 0.1
    m = (rr <= r * 0.82) | ((rr <= r) & tooth)
    v.a[m] = c
    G.outline(v, m, ol)
    ring = (rr > r * 0.66) & (rr <= r * 0.72)
    v.a[ring & m] = d
    v.a[m & (rr > r * 0.82) & (np.sin(th * teeth) < 0.35)] = d     # the teeth's shadow side
    for k in range(4):                                             # grain
        yy = int(cy + (k - 1.5) * r * ky * 0.3)
        for x in range(int(cx - r * 0.6), int(cx + r * 0.6)):
            if m[yy, x] and (x + k) % 5 and rr[yy, x] < r * 0.62:
                v.a[yy, x] = d if (x // 7 + k) % 3 == 0 else c
    e = r * 0.2
    v.rect(int(cx - e), int(cy - e * ky), int(cx + e), int(cy + e * ky), ol)
    v.rect(int(cx - e) + 1, int(cy - e * ky) + 1, int(cx + e), int(cy + e * ky), DGREY)
    return m


def tin_pic():
    """Pic 137: the open tin in its hole, from above."""
    p = Picture()
    v = p.vis
    rnd = random.Random(137)
    v.rect(0, 0, 159, 167, BROWN)
    # grass round the hole, the earth thrown up
    for x in range(160):
        h = int(16 + 5 * math.sin(x / 9.0) + 3 * math.sin(x / 3.1))
        v.vline(x, 0, h, LGREEN)
        v.px(x, h, GREEN)
        h2 = int(158 + 4 * math.sin(x / 11.0 + 1) + 2 * math.sin(x / 4.0))
        v.vline(x, h2, 167, LGREEN)
        v.px(x, h2, GREEN)
    K.tufts(v, rnd, 2, 158, 3, 12, 22, c=GREEN, l=GREEN, on=(LGREEN,))
    K.leaves(v, rnd, 0, 159, 2, 14, 14, on=(LGREEN,))
    for _ in range(60):                                   # clods
        x, y = rnd.randrange(2, 156), rnd.randrange(24, 154)
        v.hline(x, x + rnd.randrange(1, 4), y, RED if rnd.random() < 0.6 else BLACK)
    m = G.ell(80, 90, 70, 58)                             # the hole
    v.a[m] = BLACK
    m2 = G.ell(80, 92, 66, 53)
    v.a[m2 & ((XX + YY) % 2 == 0) & (YY > 120)] = BROWN
    # the tin: square, grey, the lid's tape hanging off
    x1, y1, x2, y2 = 34, 46, 126, 138
    v.rect(x1 - 2, y1 - 3, x2 + 2, y2 + 3, BLACK)
    v.rect(x1 - 1, y1 - 2, x2 + 1, y2 + 2, LGREY)
    v.rect(x1 - 1, y1 - 2, x2 + 1, y1 - 1, WHITE)
    v.rect(x1 - 1, y1 - 2, x1, y2 + 2, WHITE)
    v.rect(x1 + 2, y1 + 3, x2 - 2, y2 - 3, BLACK)
    v.rect(x1 + 3, y1 + 4, x2 - 3, y2 - 4, DGREY)
    v.rect(x1 + 3, y1 + 4, x2 - 3, y1 + 9, BLACK)         # the rim's shadow inside
    v.rect(x2 - 6, y1 + 4, x2 - 3, y2 - 4, BLACK)
    # the bag of oats
    bag = [(42, 62), (50, 56), (76, 58), (80, 70), (78, 124), (70, 130), (46, 128), (40, 118)]
    lay = Layer(255)
    lay.poly(bag, WHITE)
    mb = lay.a != 255
    v.a[mb] = WHITE
    G.outline(v, mb)
    v.a[mb & (XX > 72)] = LGREY
    v.a[mb & (YY > 122)] = LGREY
    for y in range(60, 126, 9):                            # the weave
        for x in range(44, 78, 2):
            if mb[y, x]:
                v.px(x, y, LGREY)
    v.rect(52, 52, 66, 58, WHITE)                          # the tied neck
    G.outline(v, (XX >= 52) & (XX <= 66) & (YY >= 52) & (YY <= 58))
    v.hline(50, 68, 59, BROWN)
    v.hline(50, 68, 60, BROWN)
    v.line(68, 60, 73, 66, BROWN)
    text(v, 47, 84, "DRIED", BLACK)
    btext(v, 46, 93, "OATS", BLACK, kx=2, ky=2)
    # the cog, half out of its oiled cloth
    cl = [(84, 70), (122, 66), (124, 128), (86, 130)]
    lay = Layer(255)
    lay.poly(cl, CYAN)
    mcl = lay.a != 255
    v.a[mcl] = CYAN
    G.outline(v, mcl)
    for k in range(5):
        v.line(88 + k * 7, 124, 92 + k * 7, 112, BLUE)
    cog(v, 103, 94, 15)
    v.poly([(84, 112), (124, 106), (124, 128), (86, 130)], CYAN)       # the cloth's fold over it
    v.line(84, 112, 124, 106, BLACK)
    v.line(86, 117, 122, 112, LCYAN)
    for k in range(4):
        v.line(90 + k * 9, 127, 93 + k * 9, 116, BLUE)
    # the note, folded once, on top
    nt = [(68, 116), (104, 111), (107, 130), (71, 136)]
    lay = Layer(255)
    lay.poly(nt, WHITE)
    mn = lay.a != 255
    v.a[mn] = WHITE
    G.outline(v, mn)
    v.line(86, 114, 89, 133, LGREY)                        # the fold
    for k in range(4):
        y = 119 + k * 4
        v.line(72, y + 1, 84, y - 1, BLUE)
        v.line(90, y - 2, 102 - (k == 3) * 6, y - 4, BLUE)
    # the lid in the grass, the tape still on it
    ld = [(118, 18), (156, 22), (152, 44), (114, 40)]
    lay = Layer(255)
    lay.poly(ld, LGREY)
    ml = lay.a != 255
    v.a[ml] = LGREY
    G.outline(v, ml)
    v.line(120, 21, 154, 25, WHITE)
    v.line(116, 38, 150, 42, DGREY)
    v.line(126, 20, 122, 40, YELLOW)
    v.line(127, 20, 123, 40, YELLOW)
    # the trowel, dropped in the earth
    m = G.ell(16, 148, 7, 5)
    v.a[m] = LGREY
    G.outline(v, m)
    v.line(11, 148, 20, 146, WHITE)
    v.line(22, 146, 30, 142, BLACK)
    v.line(22, 147, 30, 143, DGREY)
    v.rect(30, 140, 42, 143, BROWN)
    G.outline(v, (XX >= 30) & (XX <= 42) & (YY >= 140) & (YY <= 143))
    v.hline(30, 42, 140, YELLOW)
    p.pri.rect(0, 0, 159, 167, 15)
    return p


# ---------------------------------------------------------- 38: the stream
def stream_x(y):
    """The stream's left and right bank at row y (it widens towards us)."""
    t = max(0.0, (y - 70) / 98.0)
    cx = 78 + 10 * math.sin(t * 3.4 + 0.4) * (1 - t * 0.5)
    w = 2 + 15 * t ** 1.3
    return cx - w, cx + w


def farmhouse(v, x, base):
    """A white clapboard farmhouse with a porch, far off; a red barn."""
    v.rect(x, base - 14, x + 22, base, WHITE)
    for y in range(base - 12, base, 3):
        v.hline(x, x + 22, y, LGREY)
    v.poly([(x - 2, base - 14), (x + 11, base - 22), (x + 24, base - 14)], DGREY)
    v.line(x - 2, base - 14, x + 11, base - 22, BLACK)
    v.line(x + 11, base - 22, x + 24, base - 14, BLACK)
    v.hline(x - 2, x + 24, base - 14, BLACK)
    v.vline(x - 1, base - 14, base, BLACK)
    v.vline(x + 23, base - 14, base, BLACK)
    v.rect(x + 16, base - 25, x + 18, base - 18, RED)       # the chimney
    v.hline(x + 15, x + 19, base - 26, BLACK)
    v.rect(x + 3, base - 11, x + 6, base - 6, BLUE)         # dark windows
    v.rect(x + 16, base - 11, x + 19, base - 6, BLUE)
    v.rect(x + 9, base - 9, x + 12, base, BROWN)            # the door
    v.hline(x - 3, x + 25, base - 5, BLACK)                 # the porch roof
    v.hline(x - 3, x + 25, base - 4, LGREY)
    for px_ in (x - 3, x + 7, x + 14, x + 25):
        v.vline(px_, base - 4, base, WHITE)
    v.hline(x - 4, x + 26, base + 1, BLACK)
    # the barn
    bx = x + 34
    v.rect(bx, base - 16, bx + 18, base, RED)
    v.poly([(bx - 1, base - 16), (bx + 4, base - 23), (bx + 14, base - 23), (bx + 19, base - 16)],
           DGREY)
    v.line(bx - 1, base - 16, bx + 4, base - 23, BLACK)
    v.line(bx + 14, base - 23, bx + 19, base - 16, BLACK)
    v.hline(bx + 4, bx + 14, base - 23, BLACK)
    v.hline(bx - 1, bx + 19, base - 16, BLACK)
    v.vline(bx - 1, base - 16, base, BLACK)
    v.vline(bx + 19, base - 16, base, BLACK)
    v.rect(bx + 6, base - 9, bx + 12, base, BLACK)
    v.line(bx + 6, base - 9, bx + 12, base, WHITE)
    v.line(bx + 12, base - 9, bx + 6, base, WHITE)
    v.rect(bx + 8, base - 14, bx + 10, base - 12, BLACK)
    v.hline(bx - 2, bx + 20, base + 1, BLACK)
    v.rect(bx + 22, base - 20, bx + 26, base, LGREY)        # the silo
    v.vline(bx + 26, base - 20, base, DGREY)
    v.vline(bx + 21, base - 20, base, BLACK)
    v.vline(bx + 27, base - 20, base, BLACK)
    m = G.ell(bx + 24, base - 20, 3, 3) & (YY <= base - 20)
    v.a[m] = LGREY
    G.outline(v, m)


SCARECROW = [
    "    kkkkk    ",
    "   kyyyyyk   ",
    "  kkkkkkkkk  ",
    "    kwwwk    ",
    "    kwkwk    ",
    "    kwwwk    ",
    "kkkkkrrrkkkkk",
    "byrrrrrrrrryb",
    "kkkkrrrrrkkkk",
    "y  krrrrrk  y",
    "   krrrrrk   ",
    "   krrkrrk   ",
    "   kbbkbbk   ",
    "   kbbkbbk   ",
    "    yk ky    ",
    "     kbk     ",
    "      b      ",
    "      b      ",
    "      b      ",
]
SCARE_C = {"k": BLACK, "y": YELLOW, "w": WHITE, "r": RED, "b": BROWN}

HERON = [
    "   kw ",
    "  ywwk",
    "   kw ",
    "   wk ",
    "  kw  ",
    " kwwk ",
    "kwwgwk",
    "kwggk ",
    " kkk  ",
    "  y   ",
    "  y   ",
    "  y   ",
]
HERON_C = {"k": BLACK, "w": WHITE, "g": LGREY, "y": YELLOW}


def stream_pic(plank=False):
    p = Picture()
    v = p.vis
    rnd = random.Random(38)
    hy = 44
    K.sky_day(v, hy + 6)
    K.cloud(v, 30, 14, 24, 6)
    K.cloud(v, 96, 26, 16, 4)
    K.cloud(v, 140, 12, 14, 4)
    K.ridge(v, hy + 4, 14, CYAN, 3.3, f=(35.0, 12.0, 5.0))
    for x in range(160):
        for y in range(hy - 2, hy + 5):
            if v.a[y, x] == CYAN and G.dith((y - hy + 3) / 8.0, x, y):
                v.a[y, x] = LCYAN
    K.ridge(v, hy + 12, 9, GREEN, 6.0, f=(19.0, 7.3, 3.1), y2=hy + 14)
    v.rect(0, hy + 12, 159, 167, LGREEN)
    # the far side: a stubble field with a scarecrow, the farm, its trees
    K.field(v, [(0, 60), (60, 58), (56, 84), (0, 92)], YELLOW, 12, BROWN, (70, 30))
    for (x, h, r, c) in ((90, 28, 9, K.SUMMER), (156, 36, 11, K.RUST), (124, 26, 8, K.GOLD)):
        K.tree(v, rnd, x, 64, h, r, c, n=7)
    fx = FARM38[0] - 10
    farmhouse(v, fx, FARM38[1])
    K.fence(v, 94, 159, 76, h=5, gap=9, rails=2)
    v.sprite(24, 62, SCARECROW, SCARE_C)
    bird_on(v, 25, 69)
    bird_on(v, 35, 69)
    bird_on(v, 30, 62)
    # the meadow between: a hedge line, cattle-less
    K.bushline(v, rnd, 100, 162, 96, 7, [GREEN, GREEN, LGREEN], step=5)
    K.bushline(v, rnd, -2, 50, 100, 7, [GREEN, GREEN, LGREEN], step=5)
    # the stream, from the hills to our feet
    for y in range(66, 168):
        a, b = stream_x(y)
        a, b = int(round(a)), int(round(b))
        v.hline(a, b, y, CYAN if y > 110 else LCYAN)
        v.px(a - 1, y, BLACK)
        v.px(b + 1, y, BLACK)
        v.px(a - 2, y, GREEN)
        v.px(b + 2, y, GREEN)
        if y > 110:
            v.px(a, y, BLUE)
            v.px(a + 1, y, BLUE if y % 2 else CYAN)
    for _ in range(46):                                    # ripples, glints
        y = rnd.randrange(72, 166)
        a, b = stream_x(y)
        if b - a < 5:
            continue
        x = rnd.randrange(int(a) + 2, int(b) - 2)
        ln = 1 + (y - 70) // 30
        v.hline(x, min(int(b) - 1, x + ln), y, WHITE if rnd.random() < 0.5 else LCYAN)
    for (y, dx) in ((124, 0.3), (136, 0.7), (150, 0.45), (160, 0.2)):     # stones
        a, b = stream_x(y)
        x = int(a + (b - a) * dx)
        m = G.ell(x, y, 2 + (y - 120) // 20, 1.5 + (y - 120) // 30)
        v.a[m] = LGREY
        G.outline(v, m)
        v.px(x, y + 1, DGREY)
    # alders and willows along the water, further up
    for (y, side, h, r, c) in ((82, -1, 30, 8, K.TURNING), (100, -1, 44, 12, K.SUMMER)):
        a, b = stream_x(y)
        K.tree(v, rnd, int(a - 8) if side < 0 else int(b + 9), y + 4, h, r, c, n=8, lean=side * 0.6)
    a, b = stream_x(122)
    v.sprite(int(b) - 6, 111, HERON, HERON_C)               # a heron, fishing, in no hurry
    # the footpath on both banks and what is left of the bridge
    aL, bR = BANK_L, BANK_R
    v.rect(0, PLANK_Y - 8, aL - 3, PLANK_Y + 3, LGREY)
    v.rect(bR + 3, PLANK_Y - 8, 159, PLANK_Y + 3, LGREY)
    for (x1, x2) in ((0, aL - 3), (bR + 3, 159)):
        for x in range(x1, x2 + 1):
            h = int(round(math.sin(x / 6.0)))
            v.px(x, PLANK_Y - 9 + h, DGREY)
            v.px(x, PLANK_Y + 4 + h, DGREY)
            if h > 0:
                v.px(x, PLANK_Y - 8, LGREEN)
            if h < 0:
                v.px(x, PLANK_Y + 3, LGREEN)
    for (x, side) in ((aL - 5, -1), (bR + 3, 1)):          # the bridge's posts
        for y in (PLANK_Y - 10, PLANK_Y + 6):
            v.rect(x, y - 9, x + 2, y, BROWN)
            v.vline(x, y - 9, y, YELLOW)
            G.outline(v, (XX >= x) & (XX <= x + 2) & (YY >= y - 9) & (YY <= y))
    # one broken beam still hangs from the far post
    v.line(bR + 2, PLANK_Y - 12, bR - 8, PLANK_Y - 5, BROWN)
    v.line(bR + 2, PLANK_Y - 11, bR - 8, PLANK_Y - 4, BLACK)
    if plank:
        v.rect(aL - 6, PLANK_Y - 3, bR + 6, PLANK_Y, YELLOW)
        v.hline(aL - 6, bR + 6, PLANK_Y - 1, BROWN)
        v.hline(aL - 6, bR + 6, PLANK_Y + 1, BLACK)
        v.hline(aL - 6, bR + 6, PLANK_Y - 4, BLACK)
        v.vline(aL - 7, PLANK_Y - 3, PLANK_Y, BLACK)
        v.vline(bR + 7, PLANK_Y - 3, PLANK_Y, BLACK)
        v.hline(aL + 2, bR - 2, PLANK_Y + 3, BLUE)         # its shadow on the water
    K.tufts(v, rnd, 2, 158, FL38 + 2, 166, 40, c=GREEN, l=GREEN, on=(LGREEN,))
    K.leaves(v, rnd, 0, 159, 104, 166, 22, on=(LGREEN,))
    K.leaves(v, rnd, 0, 159, 102, 132, 26, cols=(WHITE, YELLOW, LMAGENTA), on=(LGREEN,))
    # reeds at the water's edge, near us, in front of everything
    def reeds(l, x, base, n=6, flip=1):
        for k in range(n):
            xx = x + k * 2 * flip
            hh = 14 + (k * 5) % 9
            l.line(xx, base, xx + flip * (k % 3), base - hh, GREEN)
            if k % 2 == 0:
                l.rect(xx + flip * (k % 3), base - hh - 4, xx + flip * (k % 3), base - hh, BROWN)
    a, b = stream_x(166)
    piece(p, lambda l: reeds(l, int(a) - 14, 167, 7), 15)
    piece(p, lambda l: reeds(l, int(b) + 14, 167, 6, -1), 15)
    # control: the back of the meadow, the banks (a gap where the plank lies)
    pr = p.pri
    pr.hline(0, 159, FL38 - 1, 0)
    for y in range(FL38 - 1, 168):
        a, b = stream_x(y)
        if plank and PLANK_Y - 2 <= y <= PLANK_Y + 1:
            continue
        pr.hline(int(round(a)) - 2, int(round(a)) - 1, y, 0)
        pr.hline(int(round(b)) + 1, int(round(b)) + 2, y, 0)
    return p


def view_stream():
    """View 133: 0 the plank on the grass, 1 chimney smoke (3 cels), 2 the
    far figure in the farm's door (standing / an arm up)."""
    px_, py_ = PLANK38

    def plank(l):
        l.poly([(px_, py_ - 3), (px_ + 30, py_ - 7), (px_ + 31, py_ - 4), (px_ + 1, py_)], YELLOW)
        l.line(px_, py_ - 3, px_ + 30, py_ - 7, BLACK)
        l.line(px_ + 1, py_, px_ + 31, py_ - 4, BLACK)
        l.line(px_, py_ - 3, px_ + 1, py_, BLACK)
        l.line(px_ + 30, py_ - 7, px_ + 31, py_ - 4, BLACK)
        l.line(px_ + 3, py_ - 2, px_ + 28, py_ - 5, BROWN)
    pl, spot_p = cel_of([plank])
    cx, cy = FARM38[0] + 7, FARM38[1] - 27

    def smoke(l, k):
        for i in range(5):
            x = cx + int(round(2 * math.sin((i + k) * 1.3))) + i // 2
            y = cy - i * 3 - k
            l.hline(x, x + 1 + (i > 2), y, WHITE if (i + k) % 3 else LGREY)
            l.px(x + 1, y - 1, LGREY)
    sm, spot_s = cel_of([lambda l, k=k: smoke(l, k) for k in range(3)])
    dx, dy = FARM38[0] + 1, FARM38[1]

    def figure(l, wave):
        l.px(dx, dy - 7, LRED)                 # a face
        l.px(dx, dy - 8, DGREY)
        l.vline(dx, dy - 6, dy - 3, LBLUE)     # an apron
        l.px(dx - 1, dy - 5, LBLUE)
        l.vline(dx, dy - 2, dy, DGREY)
        if wave:
            l.px(dx + 1, dy - 7, LRED)
            l.px(dx + 1, dy - 8, LRED)
            l.px(dx + 1, dy - 9, LRED)
        else:
            l.px(dx + 1, dy - 5, LBLUE)
            l.px(dx + 1, dy - 4, LRED)
    fg, spot_f = cel_of([lambda l: figure(l, 0), lambda l: figure(l, 1)])
    return build_view([pl, sm, fg]), {"plank": spot_p, "smoke": spot_s, "figure": spot_f}


BIRD_UP = ["k   k", " k k ", "  k  "]
BIRD_DN = ["  k  ", " kkk ", "k   k"]


def view_birds():
    """View 130: 0 a small flock flying (2 cels), 1 the same, dark for the
    evening sky."""
    spots = ((0, 4), (9, 0), (16, 6), (25, 2), (31, 8))

    def flock(l, k):
        for i, (x, y) in enumerate(spots):
            l.sprite(40 + x, 40 + y, BIRD_UP if (i + k) % 2 else BIRD_DN, {"k": BLACK})
    c, _ = cel_of([lambda l, k=k: flock(l, k) for k in range(2)])
    return build_view([c])


# ------------------------------------------------- 39: the film's pictures
def sunset(v, hy, late=False):
    if late:
        stops = [(0, BLUE), (14, MAGENTA), (30, LMAGENTA), (hy - 14, LRED), (hy - 4, YELLOW)]
    else:
        stops = [(0, LCYAN), (hy - 30, WHITE), (hy - 16, YELLOW), (hy - 3, LRED)]
    G.bands(v, 0, hy, stops, trans=7)


def streak(v, x1, x2, y, c, c2=None):
    """A long evening cloud: thin, pointed at both ends."""
    n = x2 - x1
    for i in range(n + 1):
        t = i / n
        h = int(round(2.4 * math.sin(math.pi * t) ** 0.7))
        v.vline(x1 + i, y - h, y, c)
        if c2 is not None and h:
            v.px(x1 + i, y, c2)


def evening_pic():
    """Pic 39: the road along the river towards evening."""
    p = Picture()
    v = p.vis
    rnd = random.Random(39)
    hy = 62
    sunset(v, hy)
    m = G.ell(40, hy - 6, 6, 10)                           # the low sun
    v.a[m] = WHITE
    v.a[G.ell(40, hy - 6, 8, 13) & ~m & (v.a != WHITE)] = YELLOW
    streak(v, 60, 120, 18, WHITE, LGREY)
    streak(v, 8, 50, 30, WHITE, YELLOW)
    streak(v, 84, 156, 40, YELLOW, LRED)
    streak(v, 20, 70, 47, LRED, MAGENTA)
    K.ridge(v, hy + 2, 11, MAGENTA, 0.9, f=(37.0, 13.0, 5.0), y2=hy + 12)
    K.ridge(v, hy + 9, 8, GREEN, 4.4, f=(23.0, 8.0, 3.3), y2=hy + 12)
    v.rect(0, hy + 9, 159, 167, GREEN)
    # the valley in the last full light: fields, hedges, the river
    van = (40, 20)
    K.field(v, [(0, 76), (46, 73), (40, 90), (0, 96)], YELLOW, 8, BROWN, van)
    K.field(v, [(52, 73), (104, 74), (112, 90), (46, 90)], LGREEN)
    K.field(v, [(110, 74), (159, 76), (159, 92), (118, 90)], YELLOW, 8, BROWN, (120, 20))
    K.field(v, [(0, 100), (40, 94), (44, 108), (0, 112)], LGREEN)
    pts = G.bez([(0, 122), (40, 116), (70, 100), (110, 98), (128, 86), (100, 78), (118, 72)], 120)
    for i, (x, y) in enumerate(pts):
        w = 5 if i < 30 else 3 if i < 60 else 2 if i < 90 else 1
        xi, yi = int(x), int(round(y))
        v.hline(xi - w, xi + w, yi, YELLOW if i < 75 else WHITE)
        v.hline(xi - w, xi + w, yi + 1, LRED if i < 75 else YELLOW)
        v.px(xi - w - 1, yi, BLACK)
        v.px(xi + w + 1, yi + 1, BLACK)
    for i in range(4, 75, 7):
        x, y = pts[i]
        v.hline(int(x) - 1, int(x) + 1, int(round(y)), WHITE)
    for (x, y, h, r, c) in ((58, 96, 22, 7, K.RUST), (88, 94, 16, 5, K.DARK), (126, 96, 26, 8, K.GOLD),
                            (150, 100, 30, 10, K.DARK), (20, 96, 14, 5, K.DARK),
                            (106, 78, 9, 4, K.DARK), (70, 76, 8, 4, K.RUST)):
        K.tree(v, rnd, x, y, h, r, c, n=6)
        G.shadow(v, x + r + 6, y, r + 6, 1.5, on=(GREEN, LGREEN, YELLOW), c=BLACK, lvl=0.8)
    # the near rise and the road along it, in shadow already
    for x in range(160):
        h = int(round(126 + 4 * math.sin(x / 31.0 + 2) + 1.5 * math.sin(x / 9.0)))
        v.vline(x, h, 167, GREEN)
        v.px(x, h, BLACK)
        v.px(x, h + 1, LGREEN)
    v.rect(0, 140, 159, 154, BROWN)
    for x in range(160):
        h = int(round(math.sin(x / 8.0)))
        v.px(x, 140 + h, BLACK)
        v.px(x, 154 + h, BLACK)
    for x in range(0, 160, 3):                             # wheel ruts
        v.px(x, 145, RED)
        v.px(x + 1, 150, RED)
    K.tufts(v, rnd, 2, 158, 158, 167, 26, c=LGREEN, l=LGREEN)
    K.tufts(v, rnd, 2, 158, 132, 139, 20, c=LGREEN, l=LGREEN, on=(GREEN,))
    # a tree by the road, nearly a silhouette, and a fence going with us
    lay = Layer(255)
    K.tree(lay, random.Random(7), 136, 140, 96, 26, [BLACK, GREEN, GREEN, YELLOW], n=14, lean=-1,
           trunk_c=(BLACK, BLACK))
    piece(p, lambda l: l.a.__setitem__(slice(None), lay.a), 4)
    K.fence(v, 0, 108, 139, h=7, gap=14, rails=2, post=BLACK, rail=BLACK)
    return p


def mill(v, x, base):
    """Alder Mill, small and far: a stone ground floor, a timber storey, a
    steep roof with a hole in it, the wheel standing still at its side, the
    miller's house beside it. (x = the mill's left wall; chapter 6 draws it
    up close.)"""
    # the wheel in its race, left of the wall
    wx, wy = x - 6, base - 9
    ring = G.ell(wx, wy, 6, 10) & ~G.ell(wx, wy, 4.2, 7.4)
    v.a[G.ell(wx, wy, 6, 10)] = BLACK
    v.a[ring] = BROWN
    for k in range(4):
        a = k * math.pi / 4
        v.line(int(round(wx - 5 * math.cos(a))), int(round(wy - 9 * math.sin(a))),
               int(round(wx + 5 * math.cos(a))), int(round(wy + 9 * math.sin(a))), BROWN)
    v.px(wx, wy, YELLOW)
    G.outline(v, G.ell(wx, wy, 6, 10))
    v.hline(wx - 12, wx + 5, base + 2, LCYAN)              # the race, hardly moving
    v.hline(wx - 12, wx - 2, base + 1, BROWN)              # the launder (the wooden trough)
    v.vline(wx - 8, base + 1, base + 4, BROWN)
    # the mill: stone below, timber above
    v.rect(x, base - 14, x + 22, base, LGREY)
    for y in range(base - 11, base, 4):
        v.hline(x, x + 22, y, DGREY)
        for xx in range(x + 2 + (y % 8), x + 22, 6):
            v.vline(xx, y - 3, y - 1, DGREY)
    v.rect(x - 1, base - 27, x + 23, base - 15, BROWN)
    for xx in range(x - 1, x + 24, 6):
        v.vline(xx, base - 27, base - 15, BLACK)
    v.hline(x - 1, x + 23, base - 21, BLACK)
    v.hline(x - 2, x + 24, base - 14, BLACK)
    v.rect(x + 9, base - 8, x + 13, base, BLACK)           # the door, shut and dark
    v.rect(x + 3, base - 25, x + 5, base - 22, BLACK)      # dark windows
    v.rect(x + 16, base - 25, x + 18, base - 22, BLACK)
    v.rect(x + 16, base - 10, x + 18, base - 6, BLACK)
    # the roof: steep, tiles gone in a patch
    roof = [(x - 3, base - 27), (x + 4, base - 42), (x + 18, base - 42), (x + 25, base - 27)]
    lay = Layer(255)
    lay.poly(roof, RED)
    m = lay.a != 255
    v.a[m] = RED
    for y in range(base - 40, base - 27, 3):
        v.a[m & (YY == y)] = BROWN
    G.outline(v, m)
    v.rect(x + 12, base - 37, x + 17, base - 32, BLACK)    # the hole
    v.hline(x + 12, x + 17, base - 35, BROWN)
    v.px(x + 11, base - 33, BLACK)
    v.px(x + 18, base - 36, BLACK)
    v.vline(x - 1, base - 27, base, BLACK)
    v.vline(x + 23, base - 27, base, BLACK)
    # the miller's house: low, whitewashed, a cold chimney
    hx = x + 28
    v.rect(hx, base - 10, hx + 16, base, WHITE)
    v.poly([(hx - 2, base - 10), (hx + 3, base - 18), (hx + 13, base - 18), (hx + 18, base - 10)],
           DGREY)
    v.line(hx - 2, base - 10, hx + 3, base - 18, BLACK)
    v.line(hx + 13, base - 18, hx + 18, base - 10, BLACK)
    v.hline(hx + 3, hx + 13, base - 18, BLACK)
    v.hline(hx - 2, hx + 18, base - 10, BLACK)
    v.vline(hx - 1, base - 10, base, BLACK)
    v.vline(hx + 17, base - 10, base, BLACK)
    v.rect(hx + 11, base - 22, hx + 12, base - 17, RED)
    v.hline(hx + 10, hx + 13, base - 23, BLACK)
    v.rect(hx + 3, base - 7, hx + 5, base - 4, BLACK)
    v.rect(hx + 11, base - 7, hx + 13, base - 4, BLACK)
    v.rect(hx + 7, base - 6, hx + 9, base, BROWN)
    v.hline(x - 3, hx + 18, base + 1, BLACK)


def mill_pic():
    """Pic 139: towards evening the mill comes in sight."""
    p = Picture()
    v = p.vis
    rnd = random.Random(139)
    hy = 58
    sunset(v, hy, late=True)
    streak(v, 10, 70, 16, MAGENTA, None)
    streak(v, 60, 150, 28, LMAGENTA, MAGENTA)
    streak(v, 20, 96, 40, LRED, MAGENTA)
    streak(v, 96, 158, 48, YELLOW, LRED)
    v.px(134, 8, WHITE)                                    # the first star
    v.px(22, 5, LGREY)
    K.ridge(v, hy + 2, 12, BLUE, 2.6, f=(37.0, 13.0, 5.0), y2=hy + 12)
    crest = K.ridge(v, hy + 10, 9, GREEN, 5.2, f=(23.0, 8.0, 3.3), y2=hy + 12)
    for x in range(0, 160, 2):                             # the last light on the crest
        v.px(x, crest[x], LGREEN)
    v.rect(0, hy + 10, 159, 167, GREEN)
    # the valley floor: meadows, the river in the sky's colours
    K.field(v, [(118, 72), (159, 73), (159, 84), (126, 84)], BROWN, 6, BLACK, (90, 30))
    pts = G.bez([(159, 126), (120, 124), (84, 116), (40, 112), (10, 100), (30, 84), (70, 80),
                 (96, 76)], 140)
    for i, (x, y) in enumerate(pts):
        w = 7 if i < 40 else 5 if i < 70 else 3 if i < 100 else 1
        xi, yi = int(x), int(round(y))
        v.hline(xi - w, xi + w, yi, LMAGENTA)
        v.hline(xi - w, xi + w, yi + 1, MAGENTA if i < 100 else LMAGENTA)
        v.px(xi - w - 1, yi, BLACK)
        v.px(xi + w + 1, yi + 1, BLACK)
    for i in range(3, 100, 6):
        x, y = pts[i]
        v.hline(int(x) - 2, int(x) + 1, int(round(y)), YELLOW)
    # alders along the water, dark against it; the mill among them
    al = [BLACK, BLACK, BLACK, GREEN]
    for (x, y, h, r) in ((74, 100, 34, 9), (126, 102, 40, 11), (144, 106, 36, 10),
                         (60, 104, 26, 8)):
        K.tree(v, rnd, x, y, h, r, al, n=8, trunk_c=(BLACK, BLACK))
    mill(v, 92, 106)
    for (x, y, h, r) in ((68, 116, 20, 6), (154, 112, 30, 9), (30, 96, 22, 7), (12, 118, 30, 9)):
        K.tree(v, rnd, x, y, h, r, al, n=7, trunk_c=(BLACK, BLACK))
    # the track down to it
    G.curve(v, [(70, 134), (96, 126), (112, 118), (104, 108)], BROWN, w=1)
    # the crest we stand on: nearly night here already
    for x in range(160):
        h = int(round(136 + 5 * math.sin(x / 27.0 + 0.6) + 1.5 * math.sin(x / 7.0)))
        v.vline(x, h, 167, BLACK)
        v.px(x, h - 1, GREEN)
    v.poly([(52, 167), (92, 167), (80, 138), (68, 138)], DGREY)       # the track at our feet
    gr = random.Random(2)
    K.tufts(v, gr, 2, 158, 142, 167, 60, c=GREEN, l=GREEN, on=(BLACK,))
    return p


def build(out_dir, preview_dir=None):
    pics = {134: card_pic(), 34: road_pic(), 35: gate_pic(), 135: gate_pic(True),
            36: plots_pic(), 37: corner_pic(), 137: tin_pic(),
            38: stream_pic(), 138: stream_pic(True), 39: evening_pic(), 139: mill_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=3, with_pri=True)
    views = {130: view_birds(), 131: view_garden()[0], 132: view_corner()[0],
             133: view_stream()[0]}
    for n, d in views.items():
        open(f"{out_dir}/view/{n}.agiview", "wb").write(d)
    sounds(out_dir)


def spots():
    """Where the views' cels go (bottom-left corners): for the logic."""
    d = {}
    d.update(view_garden()[1])
    d.update(view_corner()[1])
    d.update(view_stream()[1])
    return d


def sounds(out_dir):
    """45 birdsong (a few phrases), 46 the evening tune of the film, 47 a
    spade in earth."""
    def notes(sq):
        return [(n, float(u)) for n, u in (t.split(":") for t in sq.split())]
    chirp = notes("E7:1 G7:1 E7:1 R:3 A6:1 C7:1 A6:1 C7:1 R:5 G7:1 E7:1 G7:2 R:4 "
                  "D7:1 F7:1 D7:1 R:6 E7:1 G7:1 E7:1 G7:1 R:2")
    far = notes("R:9 C6:2 R:10 C6:2 A5:3 R:12 C6:2 R:6")
    open(f"{out_dir}/sound/45.agisound", "wb").write(build_sound([
        tone_voice(chirp, 0, 5, vol=5, gap=1), tone_voice(far, 1, 5, vol=9, gap=1)]))
    mel = notes("G4:2 C5:2 E5:3 D5:1 C5:2 A4:2 G4:4 "
                "A4:2 C5:2 F5:3 E5:1 D5:4 R:2 G4:2 "
                "C5:2 E5:2 G5:3 F5:1 E5:2 C5:2 A4:4 "
                "F4:2 A4:2 D5:3 C5:1 B4:2 G4:2 C5:6 R:2")
    bass = notes("C3:8 A2:8 F3:8 G3:8 C3:8 A2:8 F3:8 G3:4 C3:4")
    open(f"{out_dir}/sound/46.agisound", "wb").write(build_sound([
        tone_voice(mel, 0, 16, vol=3), tone_voice(bass, 1, 16, vol=8)]))
    open(f"{out_dir}/sound/47.agisound", "wb").write(build_sound([
        b"\xFF\xFF", b"\xFF\xFF", b"\xFF\xFF",
        noise_voice([(3, 4 | 1, 4), (5, 4 | 2, 9), (8, 0, 15), (3, 4 | 1, 5), (5, 4 | 2, 10),
                     (8, 0, 15), (3, 4 | 1, 4), (6, 4 | 2, 9)])]))
