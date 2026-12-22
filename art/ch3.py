"""Blackout, chapter 3: Day 4 "The Other Side" (rooms 22-27).

Pics: 122 the day's title card, 22 the far bank at first light (the
upturned boat, the river, the city smoking beyond it), 23 the low road
under flood water (the cars are the way across), 24 the abandoned
ambulance on the road up, 25 Pump Lane (chalk on the doors, the pump, the
window), 26 the old railway line (the freight car with the chalk sign, the
signal), 27 / 127 / 227 the film: the line at dusk, in the night, at first
light under the hill.
Views: 90 the old man at his window (0 behind the glass, 1 at the open
window: 2 cels, talking), 91 things (0 the ambulance's rear door shut /
open, 1 the jug on its string, 2 the chalk warning on the pump's trough,
3 the stub of chalk), 92 the film's little walker (0: 4 cels, a man with a
dog on his chest, in silhouette), 93 Murphy limping as a follower (four
loops: heroes' view 73 loop 7, its mirror, and the front and back walks).
Figures by hand: art/ch3_figs.py. Spots: the constants below (the logic
imports them).
"""
import math
import random
import numpy as np
from agi import *          # noqa: F401,F403
import gib3kit as K
from kit import text, paste
import ch3_figs as F

# ---------------------------------------------------------------- spots
# 22 the bank
TOP22 = 113                    # feet from here down
BOAT22 = (20, 68, 130)         # the upturned boat: x1, x2, base
PRINTS22 = (84, 106)           # where the footprints are clearest
# 23 the low road
TOP23 = 114
FLOOD_L, FLOOD_R = 37, 121     # Mitchell's x (his left side) may not be between these
BASE23 = 158                   # the base of the cars that make the bridge
SEDAN23 = 40                   # x of the sedan (40 wide), the pickup follows (48 wide)
PICKUP23 = 80
# the way over the cars, west to east: Mitchell's (x, y) from point to point
WAY23 = [(26, 158), (37, 147), (48, 135), (58, 135), (68, 146), (82, 143), (94, 143),
         (102, 129), (107, 129), (118, 144), (131, 158)]
# 24 the ambulance
TOP24 = 119
AMB24 = (46, 124)              # the ambulance: x of its rear (60 wide), base
DOOR24 = (36, 120)             # the rear door object (bottom-left)
REAR24 = 58                    # near the rear doors: tx below this
# 25 Pump Lane
TOP25 = 114
PUMP25 = (66, 121)             # the pump: x, base (with the trough: 22 wide)
WIN25 = (92, 26, 104, 48)      # the old man's window, upstairs
MAN25 = (93, 48)              # the man object (bottom-left)
JUG25 = (98, 97)              # the jug when it hangs at chest height
JUG_TOP = 50                   # ... and when it is pulled up
STEP25 = (57, 112)             # the stub of chalk on the step of number 12
WARN25 = (67, 120)             # the chalk warning (object) on the trough
# 26 the railway
TOP26 = 136
CAR26 = (0, 62)                # the freight car (x range): the chalk sign is on it
DOWN26 = (76, 148)             # where Murphy lies down
# 27 the film
WALK27 = 118                   # the top of the embankment: the walker's feet
HILL227 = (118, 70)            # the practice on the hill (pic 227)

SKIP = 255


def free(p, draw, base, foot=None, pri=None):
    """A free-standing thing: its own pixels get its band, plus a footprint."""
    lay = Layer(SKIP)
    draw(lay)
    m = lay.a != SKIP
    p.vis.a[m] = lay.a[m]
    p.pri.a[m] = band(base) if pri is None else pri
    if foot:
        p.pri.rect(*foot, 0)
    return m


def outlined(v, draw, ol=BLACK):
    """Draw on a layer of its own, put a black outline round it, paste."""
    lay = Layer(SKIP)
    draw(lay)
    m = lay.a != SKIP
    K.outline(lay, m, ol)
    m = lay.a != SKIP
    v.a[m] = lay.a[m]
    return m


def btext(v, x, y, s, c, kx=2, ky=3, gap=1):
    """The tiny capitals, enlarged."""
    from kit import F3
    for ch in s:
        g = F3[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    v.rect(x + i * kx, y + j * ky, x + i * kx + kx - 1, y + j * ky + ky - 1, c)
        x += 3 * kx + gap * kx
    return x


def cloud(v, cx, cy, w, c=WHITE, sh=LGREY, seed=0):
    """A flat-bottomed cloud: a few lumps, a shadow along the bottom."""
    rnd = random.Random(seed)
    lay = Layer(SKIP)
    n = max(3, w // 7)
    for i in range(n):
        x = cx - w // 2 + (i + 0.5) * w / n
        r = rnd.uniform(0.5, 1.0) * (1 - abs(i - (n - 1) / 2) / n) * w / 4 + 2
        lay.ellipse(round(x), cy, round(r * 1.2), round(r), c)
    lay.a[cy + 1:, :] = SKIP
    m = lay.a != SKIP
    v.a[m] = c
    if sh is not None:
        v.hline(cx - w // 2 + 2, cx + w // 2 - 2, cy, sh)


def tree(v, x, base, h, rx, ry, cols, seed, bark=(BLACK, BROWN, BROWN), lean=0, n=10):
    """A tree: a curving trunk and a lumpy crown lit from the upper left."""
    rnd = random.Random(seed)
    top = base - h
    K.trunk(v, [(x, base), (x + lean * 0.3, base - h * 0.4), (x + lean, top + ry * 0.6)],
            max(1.5, h / 22), 1.0, list(bark))
    for dx, dy in ((-rx * 0.5, ry * 0.4), (rx * 0.45, ry * 0.2)):
        v.line(round(x + lean * 0.8), round(top + ry * 1.3), round(x + lean + dx),
               round(top + ry + dy - 2), bark[0])
    K.lumps(v, K.canopy(rnd, x + lean, top + ry * 0.7, rx, ry, n=n, flat=0.3), list(cols))


def bush(v, cx, base, rx, ry, cols, seed):
    rnd = random.Random(seed)
    blobs = K.canopy(rnd, cx, base - ry * 0.6, rx, ry, n=8, flat=0.8)
    m = K.lumps(v, blobs, list(cols), clip=K.YY <= base)
    return m


def pole(v, x, base, h, arm=6, c=BROWN):
    """A utility pole with a cross-arm (dead lines hang from it)."""
    v.rect(x, base - h, x + 1, base, c)
    v.vline(x + 2, base - h, base, BLACK)
    v.rect(x - arm, base - h + 3, x + arm + 1, base - h + 4, c)
    v.hline(x - arm, x + arm + 1, base - h + 5, BLACK)
    for dx in (-arm, arm):
        v.px(x + dx, base - h + 2, LGREY)


def wire(v, x1, y1, x2, y2, sag=5, c=BLACK):
    n = abs(x2 - x1)
    for i in range(n + 1):
        t = i / max(1, n)
        v.px(round(x1 + (x2 - x1) * t), round(y1 + (y2 - y1) * t + sag * 4 * t * (1 - t)), c)


# ------------------------------------------------------------- vehicles
def sedan(lay, x, base, body, dark, left=False, door_open=False):
    """A car from the side, 40 x 24, nose to the right (left=True: mirrored)."""
    l = Layer(SKIP)
    l.rect(1, 12, 38, 19, body)                              # the body
    l.rect(0, 14, 39, 18, body)
    l.poly([(8, 12), (13, 2), (27, 2), (33, 12)], body)      # the cabin
    l.poly([(10, 11), (14, 4), (19, 4), (19, 11)], CYAN)     # glass
    l.poly([(21, 11), (21, 4), (26, 4), (31, 11)], CYAN)
    l.line(11, 10, 14, 5, WHITE)
    l.line(22, 10, 24, 5, WHITE)
    l.hline(2, 37, 12, WHITE if body != WHITE else LGREY)    # the light along the top
    l.hline(13, 27, 2, WHITE if body != WHITE else LGREY)
    l.rect(0, 17, 39, 19, dark)                              # the sill in shadow
    l.vline(20, 12, 17, dark)                                # the door seam
    l.hline(22, 24, 14, dark)                                # handle
    l.rect(38, 14, 39, 15, YELLOW)                           # head lamp
    l.rect(0, 14, 0, 15, RED if body != RED else LRED)       # tail lamp
    l.rect(37, 18, 39, 19, LGREY)                            # bumpers
    l.rect(0, 18, 2, 19, LGREY)
    for wx in (8, 31):
        l.ellipse(wx, 19, 4, 5, BLACK)
        l.ellipse(wx, 19, 1, 2, LGREY)
    if door_open:
        l.poly([(20, 4), (16, 3), (15, 17), (20, 18)], dark)
        l.poly([(19, 5), (17, 5), (16, 11), (19, 11)], CYAN)
    m = l.a != SKIP
    K.outline(l, m, BLACK)
    a = l.a[:26, :42]
    if left:
        a = a[:, ::-1]
    for j in range(a.shape[0]):
        for i in range(a.shape[1]):
            if a[j, i] != SKIP:
                lay.px(x + i - 1 if not left else x + i, base - 24 + j, int(a[j, i]))


def pickup(lay, x, base, body, dark):
    """A pickup truck from the side, 48 x 30, nose to the right."""
    l = Layer(SKIP)
    l.rect(1, 14, 21, 24, body)                              # the bed
    l.rect(1, 14, 21, 15, dark)
    l.rect(21, 3, 36, 24, body)                              # the cab
    l.poly([(36, 4), (40, 13), (36, 13)], body)
    l.rect(36, 13, 47, 24, body)                             # the hood
    l.rect(24, 5, 34, 12, CYAN)                              # glass
    l.poly([(36, 6), (39, 12), (36, 12)], CYAN)
    l.line(25, 11, 29, 6, WHITE)
    l.hline(22, 35, 3, WHITE if body != WHITE else LGREY)
    l.hline(37, 46, 13, WHITE if body != WHITE else LGREY)
    l.rect(1, 22, 47, 24, dark)
    l.vline(22, 14, 21, dark)
    l.vline(35, 13, 21, dark)
    l.hline(31, 33, 15, dark)
    l.rect(46, 15, 47, 17, YELLOW)
    l.rect(1, 16, 1, 18, RED)
    l.rect(45, 23, 47, 24, LGREY)
    l.rect(0, 23, 2, 24, LGREY)
    for wx in (10, 39):
        l.ellipse(wx, 24, 4, 6, BLACK)
        l.ellipse(wx, 24, 1, 2, LGREY)
    m = l.a != SKIP
    K.outline(l, m, BLACK)
    a = l.a[:32, :50]
    for j in range(a.shape[0]):
        for i in range(a.shape[1]):
            if a[j, i] != SKIP:
                lay.px(x + i - 1, base - 30 + j, int(a[j, i]))


def ambulance(lay, x, base):
    """The ambulance from the side, 60 x 52, nose to the right; its rear
    doors (at x) are an object."""
    l = Layer(SKIP)
    l.rect(1, 4, 42, 45, WHITE)                              # the box
    l.rect(42, 16, 51, 45, WHITE)                            # the cab
    l.poly([(42, 16), (42, 11), (49, 11), (54, 25), (51, 25)], WHITE)
    l.rect(51, 25, 59, 45, WHITE)                            # the hood
    l.poly([(44, 13), (48, 13), (52, 24), (44, 24)], CYAN)   # the side glass
    l.line(45, 23, 48, 15, WHITE)
    l.rect(1, 25, 59, 28, LRED)                              # the stripe
    l.rect(1, 29, 59, 29, RED)
    l.rect(1, 42, 59, 45, LGREY)                             # the sill
    l.vline(43, 25, 42, LGREY)                               # the cab door
    l.hline(45, 47, 32, DGREY)
    l.rect(58, 31, 59, 35, YELLOW)
    l.rect(57, 43, 59, 45, DGREY)
    l.rect(0, 43, 2, 45, DGREY)
    l.rect(11, 9, 25, 19, DGREY)                             # the side window, blind
    l.hline(12, 24, 10, LGREY)
    l.vline(18, 9, 19, BLACK)
    l.frame(10, 8, 26, 20, BLACK)
    l.rect(8, 1, 15, 3, BLUE)                                # the dead light bar
    l.rect(16, 1, 23, 3, LGREY)
    l.rect(24, 1, 31, 3, RED)
    text(l, 4, 33, "AMBULANCE", RED)
    for wx in (12, 49):
        l.ellipse(wx, 45, 5, 7, BLACK)
        l.ellipse(wx, 45, 2, 3, LGREY)
        l.px(wx, 45, DGREY)
    l.vline(1, 4, 42, LGREY)                                 # the rear edge in shadow
    l.rect(30, 9, 38, 19, WHITE)                             # a locker door
    l.frame(30, 9, 38, 19, LGREY)
    l.px(32, 14, DGREY)
    m = l.a != SKIP
    K.outline(l, m, BLACK)
    a = l.a[:54, :62]
    for j in range(a.shape[0]):
        for i in range(a.shape[1]):
            if a[j, i] != SKIP:
                lay.px(x + i - 1, base - 52 + j, int(a[j, i]))


# ============================================================== PIC 122
def card_pic():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    x = btext(v, 58, 52, "DAY 4", LGREY, 2, 3)
    v.hline(40, 119, 76, DGREY)
    w = len("THE OTHER SIDE") * 8 - 2
    btext(v, 80 - w // 2, 86, "THE OTHER SIDE", WHITE, 2, 3)
    return p


# =============================================================== PIC 22
def skyline(v, y, seed, c=BLACK, x1=0, x2=159, hmax=22):
    """A far city in silhouette: not one lit window."""
    rnd = random.Random(seed)
    x = x1
    tops = []
    while x <= x2:
        w = rnd.randrange(4, 11)
        h = rnd.choice((5, 7, 8, 10, 12, 14, hmax - 4, hmax))
        v.rect(x, y - h, min(x2, x + w - 1), y, c)
        if h > 12 and rnd.random() < 0.5:
            v.vline(x + w // 2, y - h - 4, y - h, c)        # a mast
        if rnd.random() < 0.3:
            v.rect(x + 1, y - h - 2, x + 3, y - h, c)       # a water tank
        tops.append((x + w // 2, y - h))
        x += w + rnd.choice((0, 0, 1))
    return tops


def smoke(v, x, y, h, c, lean=0.5, w0=1.5, w1=7, seed=0, on=None):
    """A column of smoke leaning with the wind, widening as it rises."""
    rnd = random.Random(seed)
    for i in range(h):
        t = i / h
        cx = x + lean * i + 2.5 * math.sin(i / 5.0 + seed)
        w = w0 + (w1 - w0) * t
        for xx in range(int(cx - w), int(cx + w) + 1):
            yy = y - i
            if 0 <= xx < W and 0 <= yy < H:
                if on is None or v.a[yy, xx] in on:
                    if t < 0.7 or K.dith(1.6 - t * 1.3, xx, yy):
                        v.a[yy, xx] = c


def rowboat(lay, x1, x2, base):
    """The rowing boat, keel up: a long low hull, planks, the patch."""
    w = x2 - x1
    cx = (x1 + x2) / 2
    for x in range(x1, x2 + 1):
        t = (x - cx) / (w / 2)
        top = base - round(15 * (1 - t * t) ** 0.55) - 1
        lay.vline(x, top, base, BROWN)
        lay.px(x, top, YELLOW)
    for k, dy in enumerate((4, 8, 12)):                       # the planks
        for x in range(x1 + 2 + k * 2, x2 - 1 - k * 2):
            t = (x - cx) / (w / 2)
            y = base - round((15 - dy) * (1 - t * t) ** 0.55) - 1
            if lay.a[y, x] == BROWN:
                lay.px(x, y, BLACK if k != 1 else RED)
    lay.hline(x1 + 8, x2 - 8, base - 17, LGREY)              # the keel
    lay.hline(x1 + 7, x2 - 7, base - 16, DGREY)
    lay.rect(x1 + 26, base - 11, x1 + 33, base - 5, LGREY)    # yesterday's patch
    lay.rect(x1 + 27, base - 10, x1 + 32, base - 6, DGREY)
    lay.hline(x1, x2, base, BLACK)
    m = lay.a != SKIP
    K.outline(lay, m, BLACK)


def bank_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    # first light: the night still overhead, a cold pink over the city
    K.bands(v, 0, 50, [(0, BLUE), (15, MAGENTA), (27, LMAGENTA), (37, LRED), (45, YELLOW)],
            trans=5)
    for cx, cy, w in ((30, 12, 34), (118, 20, 44), (70, 31, 26)):
        cloud(v, cx, cy, w, MAGENTA if cy < 25 else LRED, BLUE if cy < 25 else MAGENTA, cx)
    # the city on the far bank, and what burns in it
    tops = skyline(v, 52, 4, DGREY, hmax=20)
    skyline(v, 52, 9, BLACK, hmax=13)
    for (sx, sy), h, lean, sd in ((tops[3], 30, 0.7, 1), (tops[9], 38, 0.6, 2),
                                  (tops[14], 24, 0.8, 3)):
        smoke(v, sx, sy, h, DGREY, lean, seed=sd,
              on=(BLUE, MAGENTA, LMAGENTA, LRED, YELLOW))
    v.px(tops[9][0], tops[9][1], LRED)                       # one fire still shows
    v.px(tops[9][0] + 1, tops[9][1], YELLOW)
    v.hline(0, 159, 53, BLACK)
    # the river: the sky lies on it
    K.bands(v, 54, 99, [(54, YELLOW), (57, LRED), (63, LMAGENTA), (72, LBLUE), (84, BLUE)],
            trans=4)
    K.reflect(v, 30, 54, 70, skip=(BLUE, MAGENTA, LMAGENTA, LRED, YELLOW),
              dark={DGREY: BLUE, BLACK: BLUE}, gap=3)
    rnd = random.Random(22)
    for _ in range(46):
        y = rnd.randrange(60, 98)
        x = rnd.randrange(160)
        v.hline(x, x + 2 + (y - 56) // 7, y, LBLUE if y > 74 else WHITE)
    # a few things the river carries
    v.rect(40, 80, 46, 81, BLACK)
    v.rect(121, 88, 124, 88, BLACK)
    # the mud of the bank, the grass above it
    for x in range(160):
        e = 99 + round(2.0 * math.sin(x / 11.0) + 1.2 * math.sin(x / 4.3 + 1))
        v.vline(x, e, 112, BROWN)
        v.px(x, e, BLACK)
        if x % 3 == 0:
            v.px(x, e + 1, LGREY)
    v.rect(0, 109, 159, 167, GREEN)
    for x in range(160):                                     # where mud turns to grass
        e = 108 + round(1.5 * math.sin(x / 7.0 + 2) + math.sin(x / 2.9))
        v.vline(x, e, 111, GREEN)
        if x % 2:
            v.px(x, e - 1, GREEN)
    K.grass_tufts(v, rnd, 4, 156, 118, 166, 34, c=BLACK, l=LGREEN)
    # the track that leads away from the river (right)
    v.poly([(104, 167), (128, 138), (159, 131), (159, 152), (140, 167)], BROWN)
    v.line(128, 138, 159, 131, BLACK)
    v.line(110, 160, 124, 144, BLACK)
    # the footprints: from the track to the boat and back again
    for i, (x, y) in enumerate(((132, 143), (124, 139), (115, 136), (106, 131), (97, 129),
                                (88, 126), (79, 127), (70, 125))):
        c = BLACK
        v.hline(x, x + 2, y, c)
        v.hline(x + 1, x + 2, y + 1, c)
        v.hline(x + 3, x + 5, y + 5 + (i % 2), c)            # the way back
        v.hline(x + 3, x + 4, y + 6 + (i % 2), c)
    # reeds at the water's edge
    for x0 in (8, 14, 66, 72, 78, 134, 150):
        for k in range(3):
            xx = x0 + k * 2
            hgt = 12 + (xx * 7) % 6
            v.line(xx, 104, xx + (k - 1), 104 - hgt, GREEN)
            v.rect(xx + (k - 1), 104 - hgt - 3, xx + (k - 1), 104 - hgt, BROWN)
    # an old mooring post
    v.rect(96, 88, 98, 104, BROWN)
    v.vline(99, 88, 104, BLACK)
    v.vline(95, 88, 104, BLACK)
    v.hline(96, 98, 87, BLACK)
    v.hline(96, 98, 92, YELLOW)                              # a frayed end of rope
    # the boat, keel up: last night's roof
    x1, x2, base = BOAT22
    free(p, lambda l: rowboat(l, x1, x2, base), base, foot=(x1 + 2, base - 3, x2 - 2, base))
    v.hline(x1 + 4, x2 - 4, base + 1, BLACK)                 # its shadow
    # an oar in the grass
    v.line(x2 + 2, base + 8, x2 + 30, base + 4, YELLOW)
    v.line(x2 + 2, base + 9, x2 + 30, base + 5, BLACK)
    v.rect(x2 + 28, base + 2, x2 + 34, base + 5, YELLOW)
    v.frame(x2 + 28, base + 1, x2 + 35, base + 6, BLACK)
    # brambles shut the bank on the left; a tree by the track
    m = Layer(SKIP)
    bush(m, 3, 138, 11, 16, (BLACK, GREEN, GREEN, LGREEN), 5)
    bush(m, 6, 152, 9, 12, (BLACK, GREEN, GREEN, LGREEN), 6)
    bush(m, 2, 166, 12, 12, (BLACK, GREEN, LGREEN, LGREEN), 7)
    mm = m.a != SKIP
    v.a[mm] = m.a[mm]
    pr.a[mm] = 15
    lay = Layer(SKIP)
    tree(lay, 150, 131, 62, 20, 22, (BROWN, RED, LRED, YELLOW), 8, lean=-6)
    mm = lay.a != SKIP
    v.a[mm] = lay.a[mm]
    pr.a[mm] = band(131)
    pr.rect(147, 129, 153, 131, 0)
    # fallen leaves under it
    for x, y, c in ((138, 135, LRED), (144, 139, YELLOW), (133, 131, YELLOW), (156, 137, LRED),
                    (128, 150, YELLOW), (146, 158, LRED)):
        v.hline(x, x + 1, y, c)
    # control
    pr.hline(0, 159, TOP22 - 1, 0)
    pr.vline(12, TOP22, 167, 0)
    pr.hline(0, 159, 165, 0)
    return p


# =============================================================== PIC 23
def flood_edge(y, right=False):
    if right:
        return 121 + round(2.5 * math.sin(y / 6.0 + 1) + 1.2 * math.sin(y / 2.7))
    return 49 + round(2.5 * math.sin(y / 5.0) + 1.2 * math.sin(y / 2.3 + 2))


def road_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    rnd = random.Random(23)
    K.bands(v, 0, 70, [(0, LBLUE), (22, LCYAN), (50, WHITE)], trans=6)
    cloud(v, 36, 20, 46, WHITE, LCYAN, 1)
    cloud(v, 112, 34, 60, WHITE, LGREY, 2)
    cloud(v, 150, 12, 30, WHITE, LCYAN, 3)
    # far country: a wooded ridge, fields, a line of trees
    K.far_coast(v, 76, 16, CYAN, 3.0)
    K.far_coast(v, 82, 10, GREEN, 1.2, f=(23.0, 7.0, 3.1))
    v.rect(0, 80, 159, 104, LGREEN)
    v.poly([(0, 84), (60, 82), (70, 92), (0, 98)], YELLOW)   # stubble
    v.line(0, 84, 60, 82, GREEN)
    v.line(60, 82, 70, 92, GREEN)
    v.poly([(96, 82), (159, 84), (159, 96), (104, 92)], GREEN)
    for x in range(0, 160, 3):
        if (x // 3) % 4:
            v.px(x, 99 + (x % 2), GREEN)
    # the far side of the dip: the road climbs out to the right
    for cx, h, sd, cols in ((14, 40, 1, (BROWN, RED, LRED, YELLOW)),
                            (140, 46, 2, (GREEN, GREEN, LGREEN, YELLOW)),
                            (120, 30, 3, (BROWN, BROWN, YELLOW, YELLOW))):
        tree(v, cx, 104, h, 13, 14, cols, sd)
    # the guard rail
    v.rect(0, 100, 159, 102, LGREY)
    v.hline(0, 159, 99, BLACK)
    v.hline(0, 159, 103, BLACK)
    v.hline(0, 159, 101, WHITE)
    for x in range(6, 160, 22):
        v.rect(x, 103, x + 1, 109, DGREY)
        v.vline(x + 2, 103, 109, BLACK)
    # the sign that saw it coming
    v.rect(27, 86, 28, 109, DGREY)
    v.vline(29, 90, 109, BLACK)
    sign = Layer(SKIP)
    sign.poly([(28, 68), (39, 79), (28, 90), (17, 79)], YELLOW)
    K.outline(sign, sign.a != SKIP, BLACK)
    mm = sign.a != SKIP
    v.a[mm] = sign.a[mm]
    text(v, 23, 74, "DIP", BLACK)
    v.hline(22, 34, 81, BLACK)
    v.px(24, 82, BLACK)
    v.px(28, 83, BLACK)
    v.px(32, 82, BLACK)
    # the road: one colour, a shadow under the rail, the verge
    v.rect(0, 106, 159, 109, GREEN)
    v.rect(0, 110, 159, 167, DGREY)
    v.hline(0, 159, 110, BLACK)
    for x in range(2, 160, 20):                              # the centre line
        v.rect(x, 138, x + 9, 139, YELLOW)
    v.hline(0, 159, 164, LGREY)
    # the flood
    WATER = BROWN
    for y in range(106, 168):
        a, b = flood_edge(y), flood_edge(y, True)
        v.hline(a, b, y, WATER)
        v.px(a - 1, y, BLACK)
        v.px(b + 1, y, BLACK)
        if y % 2 == 0:
            v.px(a, y, LGREY)
            v.px(b, y, LGREY)
    for _ in range(26):                                      # the sky on it, an oily sheen
        y = rnd.randrange(112, 166)
        x = rnd.randrange(54, 112)
        ln = rnd.randrange(3, 9)
        v.hline(x, x + ln, y, YELLOW if rnd.random() < 0.3 else LGREY)
    for x, y in ((60, 128), (98, 158), (74, 164)):           # fuel on the water
        v.hline(x, x + 5, y, LMAGENTA)
        v.hline(x + 1, x + 6, y + 1, LCYAN)
    v.rect(88, 130, 91, 131, WHITE)                          # a paper cup going nowhere
    v.hline(88, 91, 132, BLACK)
    # the cars behind: nobody gets through there
    back = Layer(SKIP)
    sedan(back, 50, 121, LBLUE, BLUE, left=True, door_open=True)
    sedan(back, 88, 120, YELLOW, BROWN)
    free(p, lambda l: l.a.__setitem__(slice(None), back.a), 121)
    # the two that make the way over
    front = Layer(SKIP)
    sedan(front, SEDAN23, BASE23, RED, BROWN)
    pickup(front, PICKUP23, BASE23, WHITE, LGREY)
    free(p, lambda l: l.a.__setitem__(slice(None), front.a), BASE23)
    # the water stands over their wheels
    for (x1, x2, base) in ((50, 128, 121), (SEDAN23, PICKUP23 + 47, BASE23)):
        for y in range(base - 5, base + 2):
            for x in range(x1 - 2, x2 + 3):
                if flood_edge(y) + 1 < x < flood_edge(y, True) - 1:
                    if y == base - 5 and v.a[y, x] != WATER:
                        v.px(x, y, LGREY if x % 3 else WHITE)
                    elif y > base - 5:
                        v.px(x, y, WATER)
                        pr.px(x, y, 4)
    # footprints for what stands dry
    pr.rect(SEDAN23, BASE23 - 3, flood_edge(BASE23), BASE23, 0)
    pr.rect(flood_edge(BASE23, True), BASE23 - 3, PICKUP23 + 47, BASE23, 0)
    pr.rect(flood_edge(121, True), 118, 128, 121, 0)
    # weeds on the verge in front
    K.grass_tufts(v, rnd, 0, 40, 166, 168, 8, c=GREEN, l=LGREEN)
    # control
    pr.hline(0, 159, TOP23 - 1, 0)
    pr.hline(0, 159, 165, 0)
    return p


# =============================================================== PIC 24
def amb_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    rnd = random.Random(24)
    K.bands(v, 0, 72, [(0, LBLUE), (26, LCYAN), (56, WHITE)], trans=6)
    cloud(v, 24, 30, 40, WHITE, LGREY, 4)
    cloud(v, 96, 14, 52, WHITE, LCYAN, 5)
    cloud(v, 144, 40, 36, WHITE, LGREY, 6)
    # hills, fields in strips, hedges
    K.far_coast(v, 78, 20, CYAN, 0.4, f=(29.0, 9.0, 3.7))
    K.far_coast(v, 84, 9, GREEN, 2.2, f=(19.0, 5.0, 2.9))
    v.rect(0, 82, 159, 112, LGREEN)
    v.poly([(0, 86), (52, 84), (40, 100), (0, 104)], YELLOW)
    v.poly([(58, 84), (112, 85), (124, 98), (50, 100)], GREEN)
    v.poly([(118, 85), (159, 86), (159, 100), (130, 98)], YELLOW)
    for a, b in (((52, 84), (40, 100)), ((58, 84), (50, 100)), ((112, 85), (124, 98)),
                 ((118, 85), (130, 98))):
        v.line(*a, *b, GREEN if v.a[a[1] + 2, a[0] - 3] != GREEN else BLACK)
    for x in range(60, 118, 4):                              # furrows
        v.line(x, 86, x - 4, 98, LGREEN)
    for x in range(0, 160, 6):                               # the hedge along the road
        K.lumps(v, [(x + 3, 104, 5, 4), (x, 105, 4, 3)], [BLACK, GREEN, GREEN, LGREEN],
                clip=K.YY <= 107)
    # the poles and their dead wires, marching up the road
    xs = (10, 58, 108, 156)
    hs = (62, 66, 70, 74)
    for x, h in zip(xs, hs):
        pole(v, x, 108, h)
    for (xa, ha), (xb, hb) in zip(zip(xs, hs), list(zip(xs, hs))[1:]):
        for dx in (-6, 6):
            wire(v, xa + dx, 108 - ha + 2, xb + dx, 108 - hb + 2, 6)
    # one wire is down
    wire(v, 108 + 6, 40, 138, 106, -3)
    # a tree
    tree(v, 132, 108, 50, 15, 16, (BROWN, RED, LRED, YELLOW), 12, lean=4)
    # verge and road
    v.rect(0, 108, 159, 113, GREEN)
    v.hline(0, 159, 114, BLACK)
    v.rect(0, 115, 159, 167, DGREY)
    for x in range(8, 160, 20):
        v.rect(x, 142, x + 9, 143, YELLOW)
    v.hline(0, 159, 164, LGREY)
    K.grass_tufts(v, rnd, 0, 159, 110, 114, 16, c=BLACK, l=LGREEN)
    # skid marks into the verge
    for i in range(26):
        v.px(112 - i, 138 - i * 14 // 26, BLACK)
        v.px(128 - i, 139 - i * 14 // 26, BLACK)
    # the ambulance, half on the grass
    ax, ab = AMB24
    free(p, lambda l: ambulance(l, ax, ab), ab, foot=(ax, ab - 4, ax + 59, ab))
    v.hline(ax + 2, ax + 58, ab + 1, BLACK)
    # what was dropped behind it
    v.rect(22, 133, 27, 135, WHITE)                          # a dressing pack
    v.frame(21, 132, 28, 136, BLACK)
    v.hline(23, 26, 134, LRED)
    v.rect(14, 141, 16, 142, LCYAN)                          # a glove
    v.px(17, 141, LCYAN)
    # a cone on its side
    cone = Layer(SKIP)
    cone.poly([(118, 150), (128, 153), (118, 156)], LRED)
    cone.rect(116, 149, 117, 157, LRED)
    cone.vline(122, 151, 155, WHITE)
    K.outline(cone, cone.a != SKIP, BLACK)
    mm = cone.a != SKIP
    v.a[mm] = cone.a[mm]
    pr.a[mm] = band(157)
    pr.rect(116, 155, 128, 157, 0)
    # control
    pr.hline(0, 159, TOP24 - 1, 0)
    pr.hline(0, 159, 165, 0)
    return p


# =============================================================== PIC 25
def chalk_x(v, x, y, n=0):
    """The mark on a door: a cross, and a tally under it."""
    for i in range(7):
        v.px(x + i // 2 + (i % 2), y + i, WHITE)
        v.px(x + 3 - i // 2, y + i, WHITE)
    for k in range(n):
        v.vline(x - 1 + k * 2, y + 9, y + 12, WHITE)


def house(v, x1, x2, wall, trim, roof, door_c, num, marks, top=10, seed=0, steps=True):
    """A brick row house, two floors: x1..x2, the pavement at y 110."""
    v.rect(x1, top, x2, 109, wall)
    # courses of brick: a few short strokes, no speckle
    rnd = random.Random(seed)
    if wall in (RED, BROWN):
        for _ in range(26):
            x = rnd.randrange(x1 + 2, x2 - 4)
            y = top + 2 + rnd.randrange(0, 32) * 3
            v.hline(x, x + 3, y, BLACK if wall == BROWN else BROWN)
    else:
        for y in range(top + 5, 108, 6):                     # clapboard
            v.hline(x1 + 1, x2 - 1, y, trim)
    v.vline(x1, top, 109, BLACK)
    v.vline(x2, top, 109, BLACK)
    # the roof's edge
    v.rect(x1 - 1, top - 6, x2 + 1, top, roof)
    v.hline(x1 - 1, x2 + 1, top, BLACK)
    v.hline(x1 - 1, x2 + 1, top - 6, BLACK)
    v.hline(x1, x2, top - 5, LGREY if roof == DGREY else trim)
    w = x2 - x1
    # the door (8 wide, 36 high), on the left; a step
    dx = x1 + 6
    v.rect(dx - 1, 72, dx + 10, 109, BLACK)
    v.rect(dx, 73, dx + 9, 109, door_c)
    v.vline(dx, 73, 109, trim if door_c not in (WHITE,) else LGREY)
    v.rect(dx + 2, 76, dx + 7, 80, BLACK)                    # a little dark pane
    v.px(dx + 8, 92, YELLOW)
    if steps:
        v.rect(dx - 3, 108, dx + 12, 111, LGREY)
        v.frame(dx - 4, 107, dx + 13, 112, BLACK)
        v.hline(dx - 3, dx + 12, 108, WHITE)
    text(v, dx + 1, 66, num, WHITE if wall in (RED, BROWN, BLUE) else BLACK)
    if marks is not None:
        chalk_x(v, dx + 3, 83, marks)
    # windows: one down, two up. Dark, every one of them.
    wins = [(x1 + 22, 70, x1 + 22 + 13, 94)]
    wins += [(x1 + 6, top + 16, x1 + 6 + 12, top + 38),
             (x2 - 6 - 14, top + 16, x2 - 6, top + 38)]
    for (a, b, c, d) in wins:
        if c > x2 - 3:
            continue
        v.rect(a - 1, b - 1, c + 1, d + 1, trim)
        v.frame(a - 2, b - 2, c + 2, d + 2, BLACK)
        v.rect(a, b, c, d, DGREY if (a + seed) % 3 else BLACK)
        v.hline(a, c, (b + d) // 2, trim)
        v.vline((a + c) // 2, b, d, trim)
        v.rect(a - 2, d + 2, c + 2, d + 3, trim)             # the sill
        v.hline(a - 2, c + 2, d + 4, BLACK)
    return wins


def hand_pump(lay, x, base):
    """The street's old cast-iron pump and its stone trough (22 x 36)."""
    # the trough
    lay.rect(x + 8, base - 8, x + 21, base, LGREY)
    lay.rect(x + 9, base - 7, x + 20, base - 6, BLUE)        # the water in it
    lay.hline(x + 10, x + 14, base - 7, LCYAN)
    lay.hline(x + 8, x + 21, base - 8, WHITE)
    lay.rect(x + 8, base - 2, x + 21, base, DGREY)
    # the column: slim, on a wider foot
    lay.rect(x + 3, base - 30, x + 5, base, GREEN)
    lay.vline(x + 3, base - 30, base - 4, LGREEN)
    lay.rect(x + 2, base - 4, x + 6, base, GREEN)
    lay.rect(x + 1, base - 1, x + 7, base, GREEN)
    lay.rect(x + 2, base - 32, x + 6, base - 30, GREEN)      # the head
    lay.hline(x + 2, x + 6, base - 32, LGREEN)
    lay.px(x + 4, base - 33, GREEN)
    lay.px(x + 4, base - 34, LGREEN)
    # the spout, a long one over the trough
    lay.rect(x + 6, base - 24, x + 13, base - 23, GREEN)
    lay.hline(x + 6, x + 13, base - 24, LGREEN)
    lay.rect(x + 12, base - 22, x + 13, base - 19, GREEN)
    # the handle: a long lever, up
    lay.line(x + 2, base - 31, x - 5, base - 37, GREEN)
    lay.line(x + 2, base - 30, x - 5, base - 36, GREEN)
    lay.line(x - 5, base - 37, x - 6, base - 22, GREEN)
    lay.rect(x - 7, base - 22, x - 5, base - 19, BLACK)
    m = lay.a != SKIP
    K.outline(lay, m, BLACK)


def lane_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    v.rect(0, 0, 159, 12, LGREY)                             # a flat grey sky
    v.rect(0, 0, 159, 3, WHITE)
    for x in range(160):
        if x % 2:
            v.px(x, 4, WHITE)
    # chimneys
    for x in (20, 62, 104, 146):
        v.rect(x, 0, x + 6, 6, BROWN)
        v.frame(x - 1, -1, x + 7, 6, BLACK)
        v.hline(x - 1, x + 7, 0, DGREY)
    # the row
    house(v, 0, 42, RED, WHITE, DGREY, GREEN, "10", 2, seed=1)
    house(v, 43, 85, LGREY, WHITE, DGREY, BLUE, "12", 1, seed=2)
    wins = house(v, 86, 128, BROWN, YELLOW, DGREY, RED, "14", 3, seed=3)
    house(v, 129, 171, WHITE, LGREY, DGREY, BROWN, "16", None, seed=4)
    # number 16 is boarded up; somebody left in a hurry
    v.rect(135, 86, 146, 88, YELLOW)
    v.frame(134, 85, 147, 89, BLACK)
    v.rect(135, 96, 146, 98, YELLOW)
    v.frame(134, 95, 147, 99, BLACK)
    # the old man's window (upstairs at 14): the sash is up
    a, b, c, d = WIN25
    v.rect(a - 1, b - 1, c + 1, d + 1, YELLOW)
    v.frame(a - 2, b - 2, c + 2, d + 2, BLACK)
    v.rect(a, b, c, d, BLACK)
    v.rect(a, b, c, b + 8, DGREY)                            # the raised sash
    v.hline(a, c, b + 9, YELLOW)
    v.vline((a + c) // 2, b, b + 8, YELLOW)
    v.rect(a - 2, d + 2, c + 2, d + 3, YELLOW)
    v.hline(a - 2, c + 2, d + 4, BLACK)
    # the wall over the window hides the jug's string
    pr.rect(a + 2, 0, c + 4, b + 9, 6)
    # the pavement, the kerb, the street
    v.rect(0, 110, 159, 123, LGREY)
    v.hline(0, 159, 110, DGREY)
    v.hline(0, 159, 111, DGREY)
    for x in range(14, 160, 28):                             # slabs
        v.vline(x, 112, 122, DGREY)
    v.hline(0, 159, 123, WHITE)
    v.hline(0, 159, 124, BLACK)
    v.rect(0, 125, 159, 167, DGREY)
    v.hline(0, 159, 164, LGREY)
    # redraw the steps over the pavement's shadow
    for x1 in (0, 43, 86, 129):
        dx = x1 + 6
        v.rect(dx - 3, 108, dx + 12, 111, LGREY)
        v.frame(dx - 4, 107, dx + 13, 112, BLACK)
        v.hline(dx - 3, dx + 12, 108, WHITE)
    # a drain, a bin on its side, a child's chalk game half washed away
    v.rect(30, 126, 38, 128, BLACK)
    v.hline(31, 37, 127, LGREY)
    for i in range(4):
        v.frame(118 + i * 8, 140, 126 + i * 8, 148, LGREY)
    v.frame(134, 132, 142, 140, LGREY)
    v.frame(134, 148, 142, 156, LGREY)
    # the street sign
    sg = Layer(SKIP)
    sg.rect(42, 62, 43, 121, DGREY)
    sg.rect(29, 56, 57, 64, GREEN)
    text(sg, 31, 58, "PUMP", WHITE)
    text(sg, 48, 58, "LN", WHITE)
    K.outline(sg, sg.a != SKIP, BLACK)
    mm = sg.a != SKIP
    v.a[mm] = sg.a[mm]
    pr.a[mm & (K.YY > 66)] = band(121)
    pr.rect(41, 119, 44, 121, 0)
    # the pump
    px, pb = PUMP25
    free(p, lambda l: hand_pump(l, px, pb), pb, foot=(px - 1, pb - 3, px + 21, pb))
    v.hline(px + 1, px + 22, pb + 1, DGREY)
    # a damp patch round the trough
    v.hline(px + 8, px + 24, pb + 2, DGREY)
    # control
    pr.hline(0, 159, TOP25 - 1, 0)
    pr.hline(0, 159, 165, 0)
    return p


# =============================================================== PIC 26
def freight_car(lay, x1, x2, top, base):
    """An old freight car on the siding, cut by the picture's edge."""
    lay.rect(x1, top, x2, base - 8, RED)
    for x in range(x1 + 4, x2, 6):                           # boards
        lay.vline(x, top + 3, base - 9, BROWN)
    lay.rect(x1, top, x2, top + 2, BROWN)                    # the roof's edge
    lay.hline(x1, x2, top, LGREY)
    lay.rect(x1, base - 10, x2, base - 8, BROWN)
    # the sliding door, a hand's width open
    lay.rect(x1 + 20, top + 6, x1 + 46, base - 11, BROWN)
    lay.frame(x1 + 20, top + 6, x1 + 46, base - 11, BLACK)
    lay.rect(x1 + 44, top + 7, x1 + 46, base - 12, BLACK)
    lay.hline(x1 + 18, x1 + 50, top + 5, DGREY)              # the door rail
    lay.rect(x1 + 40, top + 28, x1 + 41, top + 32, LGREY)    # the hasp
    # rust runs
    for x, y, n in ((x1 + 8, top + 3, 12), (x2 - 6, top + 3, 20), (x1 + 52, top + 3, 9)):
        lay.vline(x, y, y + n, BROWN)
        lay.vline(x + 1, y, y + n // 2, BROWN)
    # the frame and the wheels
    lay.rect(x1, base - 7, x2, base - 5, BLACK)
    for wx in (x1 + 10, x1 + 24, x2 - 12):
        lay.ellipse(wx, base - 2, 4, 5, BLACK)
        lay.ellipse(wx, base - 2, 1, 2, DGREY)
    lay.rect(x2 + 1, base - 9, x2 + 4, base - 6, DGREY)      # the buffer
    lay.vline(x2 + 5, base - 11, base - 4, BLACK)
    lay.vline(x2, top, base - 8, BLACK)
    lay.hline(x1, x2, top - 1, BLACK)


def chalk_sign(v, x, y):
    """MEDICAL HELP / HILL VILLAGE and an arrow, in chalk on the boards."""
    text(v, x, y, "MEDIC", WHITE)
    text(v, x, y + 7, "HELP", WHITE)
    text(v, x, y + 16, "HILL", WHITE)
    for i in range(18):                                      # the arrow, pointing east
        v.px(x + i, y + 26 + (1 if i in (5, 6, 11) else 0), WHITE)
    for i in range(4):
        v.px(x + 17 - i, y + 26 - i, WHITE)
        v.px(x + 17 - i, y + 26 + i, WHITE)
    # a cross, the kind that means help
    v.rect(x + 20, y + 1, x + 20, y + 5, WHITE)
    v.hline(x + 18, x + 22, y + 3, WHITE)


def signal_post(lay, x, base, h):
    lay.rect(x, base - h, x + 1, base, LGREY)
    lay.vline(x + 2, base - h, base, DGREY)
    lay.rect(x - 2, base - 2, x + 4, base, DGREY)
    for y in range(base - h + 10, base - 4, 6):              # the ladder
        lay.hline(x + 3, x + 5, y, DGREY)
    lay.vline(x + 6, base - h + 8, base - 2, DGREY)
    # the arm, hanging: nobody sets it any more
    lay.poly([(x + 2, base - h + 2), (x + 16, base - h + 10), (x + 15, base - h + 13),
              (x + 2, base - h + 6)], RED)
    lay.line(x + 12, base - h + 8, x + 11, base - h + 11, WHITE)
    lay.line(x + 13, base - h + 8, x + 12, base - h + 11, WHITE)
    lay.rect(x - 3, base - h + 1, x - 1, base - h + 7, BLACK)   # the lamp, dark
    lay.px(x - 2, base - h + 3, DGREY)
    lay.rect(x - 1, base - h - 3, x + 2, base - h, DGREY)
    m = lay.a != SKIP
    K.outline(lay, m, BLACK)


def far_village(v, x, y):
    """A handful of roofs and a little tower on the hill, far off."""
    for dx, w, h, c in ((0, 5, 4, WHITE), (6, 4, 3, LGREY), (11, 6, 5, WHITE), (18, 4, 3, WHITE),
                        (-6, 4, 3, LGREY)):
        v.rect(x + dx, y - h, x + dx + w - 1, y, c)
        v.hline(x + dx - 1, x + dx + w, y - h - 1, RED)
        v.hline(x + dx, x + dx + w - 1, y - h - 2, RED)
    v.rect(x + 13, y - 11, x + 14, y - 6, WHITE)
    v.px(x + 13, y - 12, RED)
    v.px(x + 14, y - 12, RED)
    v.px(x + 13, y - 13, RED)


def rail_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    rnd = random.Random(26)
    # late afternoon: the light goes yellow
    K.bands(v, 0, 76, [(0, LBLUE), (20, LCYAN), (44, WHITE), (60, YELLOW)], trans=6)
    cloud(v, 40, 16, 50, WHITE, LCYAN, 7)
    cloud(v, 96, 34, 40, WHITE, YELLOW, 8)
    v.ellipse(26, 54, 4, 7, WHITE)                           # a low white sun
    # the hills to the east, and the village on the highest
    K.far_coast(v, 82, 22, CYAN, 4.4, x1=60, f=(31.0, 11.0, 4.0))
    hill = Layer(SKIP)
    for x in range(84, 160):
        t = (x - 132) / 44.0
        hgt = round(40 * math.exp(-t * t * 1.4))
        hill.vline(x, 96 - hgt, 96, GREEN)
    mm = hill.a != SKIP
    v.a[mm] = GREEN
    for x in range(84, 160):                                 # light on its western side
        col = np.nonzero(mm[:, x])[0]
        if len(col) and x < 132:
            v.px(x, col[0], LGREEN)
            v.px(x, col[0] + 1, LGREEN)
    far_village(v, 124, 56)
    for x, y in ((104, 76), (112, 70), (146, 68), (152, 78), (138, 82)):   # woods on it
        K.lumps(v, [(x, y, 5, 4), (x + 4, y + 1, 4, 3)], [BLACK, GREEN, GREEN, LGREEN], ol=None)
    v.line(122, 58, 112, 96, YELLOW)                         # the lane up
    v.rect(0, 86, 159, 110, LGREEN)                          # the fields below
    v.poly([(0, 88), (48, 86), (60, 100), (0, 104)], YELLOW)
    v.line(48, 86, 60, 100, GREEN)
    for x in range(0, 160, 7):
        K.lumps(v, [(x + 3, 106, 5, 4), (x, 107, 4, 3)], [BLACK, GREEN, GREEN, LGREEN],
                clip=K.YY <= 109)
    # telegraph poles along the line
    xs = (74, 106, 136, 158)
    hs = (58, 50, 44, 40)
    for x, h in zip(xs, hs):
        pole(v, x, 110, h, arm=4)
    for (xa, ha), (xb, hb) in zip(zip(xs, hs), list(zip(xs, hs))[1:]):
        wire(v, xa - 4, 110 - ha + 2, xb - 4, 110 - hb + 2, 4)
        wire(v, xa + 4, 110 - ha + 2, xb + 4, 110 - hb + 2, 4)
    # the freight car on its siding
    x1, x2 = CAR26
    lay = Layer(SKIP)
    freight_car(lay, x1, x2, 46, 112)
    mm = lay.a != SKIP
    v.a[mm] = lay.a[mm]
    # the ballast and the line
    v.rect(0, 110, 159, 133, LGREY)
    v.hline(0, 159, 110, BLACK)
    v.rect(0, 130, 159, 133, DGREY)                          # the bank's shadowed foot
    for x in range(2, 160, 8):                               # sleepers of the siding
        v.rect(x, 112, x + 3, 114, BROWN)
    v.hline(0, 159, 112, WHITE)                              # the siding's near rail
    v.hline(0, 159, 113, BLACK)
    for x in range(0, 160, 7):                               # sleepers of the main line
        v.poly([(x, 119), (x + 3, 119), (x + 1, 128), (x - 2, 128)], BROWN)
        v.line(x + 3, 119, x + 1, 128, BLACK)
    for y in (120, 126):                                     # the rails, still bright
        v.hline(0, 159, y, WHITE)
        v.hline(0, 159, y + 1, BLACK)
    for _ in range(40):                                      # stones
        x, y = rnd.randrange(160), rnd.choice((116, 117, 123, 124, 129))
        if v.a[y, x] == LGREY:
            v.px(x, y, DGREY)
    # weeds between the rails: no train for days, or years
    for x in (18, 52, 90, 131):
        v.line(x, 124, x - 1, 121, GREEN)
        v.line(x + 1, 124, x + 2, 122, GREEN)
    # redraw the car over the siding (its wheels stand on it)
    lay = Layer(SKIP)
    freight_car(lay, x1, x2, 46, 115)
    mm = lay.a != SKIP
    v.a[mm] = lay.a[mm]
    return p, rnd


def rail_pic2():
    p, rnd = rail_pic()
    v, pr = p.vis, p.pri
    x1, x2 = CAR26
    # chalk on the door of the car
    text(v, x1 + 22, 56, "MEDIC", WHITE)
    text(v, x1 + 22, 63, "HELP", WHITE)
    v.rect(x1 + 41, 63, x1 + 41, 67, LRED)
    v.hline(x1 + 39, x1 + 43, 65, LRED)
    text(v, x1 + 22, 72, "HILL", WHITE)
    text(v, x1 + 22, 79, "TOP", WHITE)
    for i in range(20):
        v.px(x1 + 22 + i, 90 + (1 if i in (4, 5, 12) else 0), WHITE)
    for i in range(4):
        v.px(x1 + 41 - i, 90 - i, WHITE)
        v.px(x1 + 41 - i, 90 + i, WHITE)
    # the signal
    lay = Layer(SKIP)
    signal_post(lay, 88, 116, 64)
    mm = lay.a != SKIP
    v.a[mm] = lay.a[mm]
    # the cinder path beside the line: one colour, and the grass in front
    v.rect(0, 134, 159, 167, BROWN)
    v.hline(0, 159, 134, BLACK)
    for x in range(160):
        e = 160 + round(1.5 * math.sin(x / 9.0) + math.sin(x / 3.1))
        v.vline(x, e, 167, GREEN)
        v.px(x, e, BLACK)
    K.grass_tufts(v, rnd, 0, 159, 163, 168, 20, c=BLACK, l=LGREEN)
    for x, y in ((20, 142), (58, 150), (96, 141), (128, 152), (146, 144), (40, 156)):
        v.hline(x, x + 2, y, BLACK)                          # cinders
        v.px(x + 1, y - 1, YELLOW)
    # a mile post
    mp = Layer(SKIP)
    mp.rect(142, 124, 146, 137, WHITE)
    text(mp, 143, 126, "7", BLACK)
    K.outline(mp, mp.a != SKIP, BLACK)
    mm = mp.a != SKIP
    v.a[mm] = mp.a[mm]
    # control
    pr.hline(0, 159, TOP26 - 1, 0)
    pr.hline(0, 159, 158, 0)
    return p


# ======================================================= PICS 27, 127, 227
def bank_line(x, kind):
    """The top of the railway embankment across the film's pictures."""
    if kind == 2:                # the line climbs to the hill on the right
        return WALK27 + 1 - round(22 * max(0.0, (x - 70) / 90.0) ** 1.5)
    return WALK27 + 1 + round(1.2 * math.sin(x / 40.0))


def film_pic(kind):
    """0 dusk, 1 the night, 2 first light under the hill."""
    p = Picture()
    v = p.vis
    rnd = random.Random(270 + kind)
    if kind == 0:
        K.bands(v, 0, 124, [(0, BLUE), (26, MAGENTA), (54, RED), (76, LRED), (98, YELLOW)],
                trans=7)
        v.ellipse(34, 104, 7, 11, WHITE)
        v.ellipse(34, 104, 5, 8, YELLOW)
        for cx, cy, w, c, s in ((104, 40, 60, MAGENTA, BLUE), (40, 62, 44, RED, MAGENTA),
                                (132, 78, 40, LRED, RED), (70, 20, 36, BLUE, None)):
            cloud(v, cx, cy, w, c, s, cx)
        far = (BROWN, BLACK)
    elif kind == 1:
        v.rect(0, 0, 159, 167, BLACK)
        K.bands(v, 60, 124, [(60, BLACK), (84, BLUE)], trans=16)
        K.stars(v, rnd, 70, y2=86, cols=(WHITE, LGREY, LGREY, DGREY, LCYAN))
        for x, y in ((40, 18), (112, 30), (140, 52), (18, 50)):
            K.stars(v, random.Random(x), 1)
            v.px(x, y, WHITE)
            v.px(x + 1, y, LGREY)
        # the moon, a thin one
        m1 = K.ell(118, 26, 6, 10)
        m2 = K.ell(121, 24, 6, 10)
        v.a[m1 & ~m2] = WHITE
        # the Milky Way, now that there is nothing to drown it
        for i in range(150):
            x = rnd.randrange(0, 160)
            y = int(8 + x * 0.34 + rnd.gauss(0, 5))
            if 0 <= y < 70 and v.a[y, x] == BLACK:
                v.px(x, y, DGREY if rnd.random() < 0.7 else LGREY)
        far = (BLACK, BLACK)
    else:
        K.bands(v, 0, 124, [(0, BLUE), (22, LBLUE), (50, LMAGENTA), (72, LRED), (88, YELLOW),
                            (104, WHITE)], trans=7)
        K.stars(v, rnd, 8, y2=18, cols=(WHITE, LGREY))
        for cx, cy, w, c, s in ((30, 44, 50, LBLUE, BLUE), (86, 62, 40, LMAGENTA, LBLUE)):
            cloud(v, cx, cy, w, c, s, cx)
        far = (CYAN, BLUE)
    # far hills
    if kind != 1:
        K.far_coast(v, 120, 26, far[0], 1.0 + kind, f=(27.0, 9.0, 4.0))
    else:
        K.far_coast(v, 120, 26, BLACK, 2.0, f=(27.0, 9.0, 4.0))
    v.rect(0, 114, 159, 122, far[0] if kind != 1 else BLACK)
    # the embankment and the country in front: all in silhouette
    ground = BLACK
    for x in range(160):
        v.vline(x, bank_line(x, kind), 167, ground)
    if kind == 2:
        # the hill, the lane, the little practice on top, a sign with a cross
        hx, hy = HILL227
        for x in range(60, 160):
            y = bank_line(x, kind)
            if x % 2 == 0 and x < 150:
                v.px(x, y + 2, DGREY)
        b = Layer(SKIP)
        b.rect(hx, hy + 12, hx + 22, hy + 27, BLACK)
        b.poly([(hx - 2, hy + 12), (hx + 11, hy + 3), (hx + 24, hy + 12)], BLACK)
        b.rect(hx + 16, hy + 2, hx + 18, hy + 8, BLACK)
        mm = b.a != SKIP
        v.a[mm] = BLACK
        v.rect(hx + 4, hy + 16, hx + 7, hy + 20, YELLOW)     # one window: a candle
        v.px(hx + 5, hy + 18, WHITE)
        v.rect(hx - 12, hy + 14, hx - 12, hy + 30, BLACK)    # the sign post
        v.rect(hx - 16, hy + 12, hx - 8, hy + 19, BLACK)
        v.vline(hx - 12, hy + 13, hy + 18, WHITE)
        v.hline(hx - 14, hx - 10, hy + 15, WHITE)
        tree_sil(v, hx + 34, bank_line(hx + 34, kind), 30, 9)
    # poles along the line, lines sagging between them
    xs = [8, 44, 84, 126] if kind != 2 else [6, 40]
    for x in xs:
        y = bank_line(x, kind)
        v.rect(x, y - 30, x, y, ground)
        v.hline(x - 4, x + 4, y - 27, ground)
        v.hline(x - 3, x + 3, y - 23, ground)
    for xa, xb in zip(xs, xs[1:]):
        wire(v, xa - 4, bank_line(xa, kind) - 27, xb - 4, bank_line(xb, kind) - 27, 4, ground)
        wire(v, xa + 4, bank_line(xa, kind) - 27, xb + 4, bank_line(xb, kind) - 27, 4, ground)
    if kind != 2:
        tree_sil(v, 150, bank_line(150, kind), 34, 11)
        tree_sil(v, 66, bank_line(66, kind), 20, 7)
    # the rails catch what light there is
    c = {0: LRED, 1: BLUE, 2: LGREY}[kind]
    for x in range(160):
        if kind != 2 or x < 150:
            v.px(x, bank_line(x, kind) + 1, c)
    # the foreground: grass heads against the dark
    c2 = {0: BROWN, 1: BLUE, 2: DGREY}[kind]
    for _ in range(40):
        x = rnd.randrange(160)
        y = rnd.randrange(140, 168)
        v.line(x, y, x + rnd.choice((-1, 1)), y - 4, c2)
    if kind == 1:
        # a farm with no light in it, far off
        v.rect(96, 106, 106, 112, BLACK)
    return p


def tree_sil(v, x, base, h, r):
    v.rect(x, base - h, x + 1, base, BLACK)
    rnd = random.Random(x)
    for cx, cy, rx, ry in K.canopy(rnd, x, base - h, r, r * 1.5, n=8):
        v.ellipse(round(cx), round(cy), max(1, round(rx)), max(1, round(ry)), BLACK)


# ---------------------------------------------------------------- views
def view_man():
    return build_view([[F.cel(F.MAN_GLASS)],
                       [F.cel(F.MAN), F.cel(F.MAN, F.MAN_TALK)]],
                      "The old man at his window")


def view_things():
    # 0 the ambulance's rear door: shut (a seam), open (swung out towards us)
    def shut(l):
        l.vline(9, 0, 37, LGREY)
        l.rect(8, 18, 9, 20, DGREY)

    def opened(l):
        l.poly([(9, 0), (1, 3), (1, 42), (9, 39)], WHITE)
        l.poly([(8, 3), (3, 5), (3, 16), (8, 15)], DGREY)
        l.line(1, 25, 9, 23, LRED)
        l.line(1, 26, 9, 24, LRED)
        l.line(1, 27, 9, 25, RED)
        l.rect(2, 20, 3, 21, DGREY)
        l.line(9, 0, 1, 3, BLACK)
        l.vline(0, 3, 42, BLACK)
        l.line(1, 43, 9, 40, BLACK)
        l.vline(9, 0, 39, LGREY)
    door = [K_cel(shut, 10, 44), K_cel(opened, 10, 44)]

    # 1 the jug on its string
    def jug(l):
        l.vline(3, 0, 63, LGREY)
        l.rect(1, 64, 5, 65, LBLUE)
        l.rect(0, 66, 6, 72, LBLUE)
        l.vline(1, 66, 71, WHITE)
        l.hline(1, 5, 63, BLACK)
        l.hline(0, 6, 73, BLACK)
        l.vline(7, 66, 72, BLACK)
        l.px(6, 65, BLACK)
        l.rect(7, 67, 8, 67, BLACK)                          # the handle
        l.rect(8, 68, 8, 70, BLACK)
        l.rect(7, 71, 8, 71, BLACK)
    # 2 the warning, in chalk on the trough
    def warn(l):
        text(l, 0, 0, "BAD", WHITE)
        l.hline(0, 10, 6, WHITE)
    # 3 the stub of chalk
    def stub(l):
        l.hline(0, 2, 0, WHITE)
        l.hline(0, 2, 1, LGREY)
    return build_view([door, [K_cel(jug, 9, 74)], [K_cel(warn, 11, 7)], [K_cel(stub, 3, 2)]],
                      "Ambulance door, jug, chalk warning, chalk")


def K_cel(draw, w, h):
    lay = Layer(SKIP)
    draw(lay)
    cm = {chr(65 + i): i for i in range(16)}
    rows = ["".join(chr(65 + int(lay.a[j, i])) if lay.a[j, i] != SKIP else "." for i in range(w))
            for j in range(h)]
    return Cel(rows, cm)


def view_limp():
    """Murphy limping, as a follower: four loops, so that he turns."""
    import heroes
    right = heroes.murphy_poses()[7]
    walk = heroes.murphy_walk()
    return build_view([right, [c.mirrored() for c in right], walk[2], walk[3]],
                      "Murphy limping (view 73 loop 7, with a left loop)")


def view_walker():
    return build_view([[F.cel(r) for r in F.WALKER]], "The film's walker, in silhouette")


def build(out_dir, preview_dir=None):
    pics = {122: card_pic(), 22: bank_pic(), 23: road_pic(), 24: amb_pic(), 25: lane_pic(),
            26: rail_pic2(), 27: film_pic(0), 127: film_pic(1), 227: film_pic(2)}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=3, with_pri=True)
    views = {90: view_man(), 91: view_things(), 92: view_walker(), 93: view_limp()}
    for n, d in views.items():
        open(f"{out_dir}/view/{n}.agiview", "wb").write(d)
