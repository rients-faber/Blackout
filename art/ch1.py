"""Blackout, chapter 1: Day 2, "Two Survivors" (rooms 7-13).

Pics: 107 the day's title card, 7 the gallery on the third floor at first
light, 8 apartment 3B (Eli), 9 the street in front of the building, 10 the
avenue (the cop, the fight, the market), 11 the looted supermarket, 12 the
staff room in the dark, 112 the same by flashlight, 13 the loading dock at
dusk (film).
Views: 20 Murphy beside Eli (0 looks right, 1 looks left), 21 Mitchell on
one knee (0 facing right), 22 the blanket (0 folded on the couch, 1 over
Eli), 23 street people (0 the woman hauling a cart, 1 the man who calls),
24 the avenue (0 the cop, 1 the cop talking, 2 the two men and the cart),
25 things (0 the cans under the shelf, 1 the dog food, 2 the broom, 3 the
open locker, 4 the open drawer, 5 the open cupboard), 26 a smoke column.
Figures by hand: art/ch1_figs.py. Spots: the constants below (the logic,
tools/gen_ch1.py, imports them).
"""
import math
import random
import numpy as np
from agi import *          # noqa: F401,F403
import kit
from kit import text, paste
import ch1_figs as F

# ------------------------------------------------------------------- spots
# 7 the gallery
FL7 = 122                      # feet from here ...
BOT7 = 146                     # ... down to here
DOOR_3A = (14, 32)             # x range of the doors in the wall
DOOR_3B = (86, 104)
END7 = 134                     # the building's corner; the stairs beyond
SMOKE7 = (146, 92)
# 8 apartment 3B
FL8 = 106
DOOR8 = (36, 54)               # the front door (seen from inside)
COUCH = (78, 120)
BLANKET_AT = (108, 96)         # folded, on the couch's right arm
ELI_AT = (78, 139)             # Eli (bottom-left of his figure)
COVER_AT = (76, 140)           # the blanket over him
DOG_AT = (64, 142)             # where Murphy sits
KNEEL_AT = (32, 142)           # where Mitchell goes down on one knee
LEASH = (62, 70)               # the hooks by the door (x range)
PHOTO8 = (92, 60)
BOOKCASE = (132, 157)
# 9 the street
FL9 = 102
BOT9 = 160
DOOR9 = (42, 62)               # the building's front door
CALLER_AT = (106, 112)
CART_Y = 126                   # the woman's lane
SMOKE9 = (146, 40)
# 10 the avenue
FL10 = 102
BOT10 = 160
MARKET = (60, 92)              # the market's doors (x range)
COP_AT = (42, 140)
PATROL = (4, 48)               # the patrol car (x range), base 150
FIGHT_AT = (116, 128)          # the two men and the cart (object spot)
WARN_X = 96                    # tx beyond this: the warning
DEAD_X = 106                    # tx beyond this (after the warning): the knife
# 11 the supermarket
FL11 = 94
BOT11 = 160
STAFF = (118, 138)             # the STAFF ONLY door
PETS = (6, 58)                 # the pet shelf (x range)
PET_BASE = 130
FALLEN = (72, 118)             # the toppled shelf: its foot, and where it leans
FALLEN_BASE = 142
CANS_AT = (92, 141)            # the cans (object)
FOOD_AT = (50, 129)            # the dog food (object)
CANS_SNIFF = (76, 150)         # where Murphy goes
PET_SNIFF = (60, 136)
COOLERS = (8, 100)
# 12 the staff room
FL12 = 102
DARK_Y = 150                   # in the dark Mitchell stays below this
LOCKERS = (6, 48)
LOCKER_AT = (27, 100)          # the open locker (object)
BOARD12 = (54, 82)
COUNTER = (88, 126)
DRAWER_AT = (91, 90)
CUP_AT = (106, 100)
DOCK = (134, 154)              # the door to the loading dock
BROOM_AT = (2, 132)
TABLE12 = (52, 96)
# 13 the dock
M13 = (66, 150)                # Mitchell and Murphy, seen from behind
D13 = (82, 150)
SMOKE13 = [(22, 74), (90, 70), (126, 76)]


# ----------------------------------------------------------------- helpers
def piece(p, draw, base=None, foot=None, pri=None):
    """Draw on a layer of its own; only its pixels get the priority (of
    base, or pri), plus a priority-0 footprint."""
    lay = Layer(255)
    draw(lay)
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    if pri is None and base is not None:
        pri = band(base)
    if pri is not None:
        p.pri.a[m] = pri
    if foot:
        p.pri.rect(*foot, 0)


def plate(v, x, y, s, fg=BLACK, bg=WHITE, edge=BLACK):
    w = len(s) * 4 + 2
    v.rect(x, y, x + w, y + 8, edge)
    v.rect(x + 1, y + 1, x + w - 1, y + 7, bg)
    text(v, x + 2, y + 2, s, fg)
    return x + w


def bigtext(v, x, y, s, c, sx=2, sy=2):
    """kit's 3x5 capitals, enlarged."""
    for ch in s:
        g = kit.F3[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    v.rect(x + i * sx, y + j * sy, x + i * sx + sx - 1, y + j * sy + sy - 1, c)
        x += 4 * sx
    return x


def brick(v, x1, y1, x2, y2, c=RED, m=BROWN, course=6, joint=12):
    """A brick wall: one colour, thin courses, a joint here and there."""
    v.rect(x1, y1, x2, y2, c)
    k = 0
    for y in range(y1 + course - 1, y2 + 1, course):
        v.hline(x1, x2, y, m)
        k += 1
        for x in range(x1 + (k * 5) % joint, x2 + 1, joint):
            v.vline(x, y - course + 1, y - 1, m)


def seam(v, x1, x2, y, c1, c2, h=2):
    """A short dither between two bands of sky."""
    for yy in range(y, y + h):
        for x in range(x1, x2 + 1):
            v.px(x, yy, c1 if (x + yy) % 2 == 0 else c2)


def sky(v, x1, x2, bands):
    """bands = [(y1, y2, colour), ...] top to bottom, dithered seams."""
    for i, (y1, y2, c) in enumerate(bands):
        v.rect(x1, y1, x2, y2, c)
        if i:
            seam(v, x1, x2, y1 - 1, bands[i - 1][2], c)


def skyline(v, x1, x2, base, seed, c=DGREY, hmin=10, hmax=34, wmin=5, wmax=11):
    """Far buildings as a flat silhouette: no window is lit."""
    rnd = random.Random(seed)
    x = x1
    while x <= x2:
        w = rnd.randint(wmin, wmax)
        h = rnd.randint(hmin, hmax)
        v.rect(x, base - h, min(x2, x + w - 1), base, c)
        if rnd.random() < 0.3 and w > 6:                 # a water tank, a mast
            v.rect(x + 2, base - h - 3, x + 4, base - h, c)
        x += w


def smoke_col(l, x, base, h, k=0, c1=DGREY, c2=LGREY, lean=0.25):
    """A column of smoke leaning with the wind; k = the animation phase."""
    for j in range(h):
        y = base - j
        w = 1.5 + j * 0.11 + math.sin((j + k * 5) / 4.0) * 1.2
        cx = x + j * lean + math.sin((j + k * 5) / 7.0) * 2.0
        l.hline(round(cx - w), round(cx + w), y, c1)
        if w > 2.4:
            l.hline(round(cx - w) + 1, round(cx) - 0, y, c2)


def window(v, x1, y1, x2, y2, glass=BLACK, frame=LGREY, blind=None, bars=True):
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    v.rect(x1, y1, x2, y2, frame)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, glass)
    if blind is not None:
        for y in range(y1 + 2, y1 + 2 + blind, 2):
            v.hline(x1 + 1, x2 - 1, y, DGREY)
    if bars:
        v.vline((x1 + x2) // 2, y1, y2, frame)
    v.hline(x1 - 2, x2 + 2, y2 + 2, BLACK)
    v.hline(x1 - 1, x2 + 1, y2 + 1, WHITE)


def front_of_sky(p, snap, x1, y1, x2, y2, pri=5):
    """Whatever was drawn over the sky since snap (a copy of the visual
    layer) gets a priority, so that smoke (priority 4) rises behind it."""
    a = p.vis.a[y1:y2 + 1, x1:x2 + 1]
    m = a != snap[y1:y2 + 1, x1:x2 + 1]
    sub = p.pri.a[y1:y2 + 1, x1:x2 + 1]
    sub[m & (sub == 4)] = pri


def railing(p, x1, x2, top, bottom, step=6, c=DGREY, pri=15):
    """A steel railing seen from in front: a top rail and thin bars."""
    v = p.vis
    for x in range(x1 + 2, x2 + 1, step):
        v.vline(x, top, bottom, c)
        if pri is not None:
            p.pri.vline(x, top, bottom, pri)
    v.rect(x1, top - 1, x2, top + 1, BLACK)
    v.hline(x1, x2, top, LGREY)
    if pri is not None:
        p.pri.rect(x1, top - 1, x2, top + 1, pri)


def wheel(l, cx, cy, rx=3, ry=5):
    l.ellipse(cx, cy, rx, ry, BLACK)
    l.ellipse(cx, cy, rx - 2, ry - 3, LGREY)


def car(l, x, base, c, c2, flip=False, dent=None, lights=None, door=False):
    """A car from the side, 42 wide and 24 high, nose to the right (flip:
    to the left). c body, c2 its shade. dent = "nose": the front crumpled.
    lights = a roof bar's colours (the patrol car)."""
    lay = Layer(255)
    top = base - 23
    body = [(1, base - 4), (1, base - 12), (5, base - 14), (11, top), (27, top),
            (33, base - 14), (40, base - 12), (41, base - 4)]
    if dent == "nose":
        body = [(1, base - 4), (1, base - 12), (5, base - 14), (11, top), (27, top),
                (32, base - 14), (36, base - 15), (35, base - 10), (38, base - 8),
                (37, base - 4)]
    lay.poly(body, c)
    lay.rect(1, base - 7, 41 if dent != "nose" else 37, base - 4, c2)
    # the glass
    lay.poly([(8, base - 14), (12, top + 2), (18, top + 2), (18, base - 14)], BLACK)
    lay.poly([(20, base - 14), (20, top + 2), (26, top + 2), (31, base - 14)], BLACK)
    lay.line(13, top + 3, 16, top + 3, DGREY)
    lay.line(21, top + 3, 24, top + 3, DGREY)
    lay.vline(19, top + 1, base - 5, BLACK)                 # the door seam
    lay.hline(21, 23, base - 12, BLACK)                     # the handle
    # the outline
    for a, b in zip(body, body[1:] + body[:1]):
        lay.line(*a, *b, BLACK)
    if dent != "nose":
        lay.rect(40, base - 11, 41, base - 9, YELLOW)       # head lamp (dead)
    lay.rect(1, base - 11, 1, base - 9, RED)
    wheel(lay, 9, base - 4)
    wheel(lay, 32 if dent != "nose" else 31, base - 4)
    if lights:
        lay.rect(15, top - 3, 23, top - 1, BLACK)
        lay.rect(16, top - 2, 18, top - 1, lights[0])
        lay.rect(20, top - 2, 22, top - 1, lights[1])
    a = lay.a[:, :44]
    if flip:
        a = a[:, ::-1]
    for (yy, xx) in zip(*np.nonzero(a != 255)):
        l.px(x + int(xx), int(yy), int(a[yy, xx]))
    return lay


def car_rear(l, x, base, c, c2):
    """A car from behind, 18 wide and 24 high."""
    top = base - 23
    l.rect(x + 2, top, x + 15, base - 13, BLACK)
    l.rect(x + 3, top + 1, x + 14, base - 13, c)
    l.rect(x + 4, top + 3, x + 13, base - 14, BLACK)        # the rear window
    l.line(x + 5, top + 4, x + 8, top + 4, DGREY)
    l.rect(x, base - 13, x + 17, base - 3, BLACK)
    l.rect(x + 1, base - 12, x + 16, base - 4, c)
    l.rect(x + 1, base - 7, x + 16, base - 4, c2)
    l.rect(x + 1, base - 11, x + 3, base - 9, RED)
    l.rect(x + 14, base - 11, x + 16, base - 9, RED)
    l.rect(x + 6, base - 8, x + 11, base - 6, WHITE)        # the plate
    l.rect(x + 1, base - 3, x + 4, base, BLACK)
    l.rect(x + 13, base - 3, x + 16, base, BLACK)


def tree(l, x, base, h=58, c=GREEN, c2=LGREEN, c3=YELLOW, seed=3):
    """A street tree: a thin trunk, a crown in lumps, the first leaves
    turning."""
    rnd = random.Random(seed)
    l.rect(x - 1, base - h + 18, x + 1, base, BLACK)
    l.vline(x, base - h + 18, base, BROWN)
    lumps = [(x, base - h + 12, 9, 13), (x - 6, base - h + 18, 6, 9),
             (x + 6, base - h + 17, 6, 10), (x - 2, base - h + 6, 6, 8),
             (x + 3, base - h + 8, 6, 9)]
    for cx, cy, rx, ry in lumps:
        l.ellipse(cx, cy, rx + 1, ry + 1, BLACK)
    for cx, cy, rx, ry in lumps:
        l.ellipse(cx, cy, rx, ry, c)
    for cx, cy, rx, ry in lumps:                         # light from the right
        l.ellipse(cx + 2, cy - 2, max(1, rx - 3), max(2, ry - 4), c2)
    for _ in range(7):
        cx, cy, rx, ry = rnd.choice(lumps)
        l.rect(cx + rnd.randint(-3, 3), cy + rnd.randint(-2, 5),
               cx + rnd.randint(-3, 3) + 1, cy + rnd.randint(-2, 5), c3)


def facade_windows(v, xs, y1, y2, w=14):
    for x in xs:
        window(v, x, y1, x + w, y2, blind=6)


def hydrant(l, x, base):
    l.rect(x, base - 8, x + 4, base, BLACK)
    l.rect(x + 1, base - 7, x + 3, base - 1, RED)
    l.rect(x - 1, base - 5, x + 5, base - 4, BLACK)
    l.px(x + 2, base - 6, LRED)


# ======================================================= 107: the title card
def card_pic():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    w = 5 * 12 - 3
    bigtext(v, 80 - w // 2, 54, "DAY 2", WHITE, 3, 4)
    v.hline(40, 119, 82, DGREY)
    s = "TWO SURVIVORS"
    w = len(s) * 8 - 2
    bigtext(v, 80 - w // 2, 92, s, LGREY, 2, 2)
    return p


# ============================================================ 7: the gallery
def dawn(v, x1, x2, y2=118):
    sky(v, x1, x2, [(0, 26, BLUE), (27, 50, MAGENTA), (51, 72, LMAGENTA), (73, 90, LRED),
                    (91, y2, YELLOW)])


def gallery_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall_top, wall = 60, FL7 - 4                  # the wall of the third floor
    # ---- beyond the building's corner: the city at first light
    dawn(v, END7, 159)
    snap = v.a.copy()
    skyline(v, END7, 159, 118, 7, DGREY, 12, 40)
    skyline(v, END7, 159, 118, 9, BLACK, 6, 20)
    # ---- the fourth floor above: wall, railing, the slab's edge
    brick(v, 0, 0, END7 - 1, 30, RED, BROWN, 6, 14)
    for x1 in (22, 92):                           # two doors up there, cut off
        v.rect(x1, 0, x1 + 20, 30, BLACK)
        v.rect(x1 + 1, 0, x1 + 19, 30, DGREY)
    for x in range(2, END7 + 22, 6):              # its railing
        v.vline(x, 14, 34, BLACK)
    v.rect(0, 12, END7 + 24, 13, BLACK)
    v.rect(0, 34, END7 + 25, 44, LGREY)           # the slab's edge
    v.hline(0, END7 + 25, 34, WHITE)
    v.hline(0, END7 + 25, 44, BLACK)
    v.hline(0, END7 + 25, 33, BLACK)
    v.vline(END7 + 25, 33, 44, BLACK)
    v.rect(0, 45, END7 + 22, wall_top - 1, DGREY)      # its underside, in shadow
    v.hline(0, END7 + 22, wall_top - 1, BLACK)
    v.rect(60, 47, 70, 50, BLACK)                 # a dead lamp
    v.rect(61, 48, 69, 49, LGREY)
    # ---- the wall of the third floor
    brick(v, 0, wall_top, END7 - 1, wall, RED, BROWN, 6, 14)
    v.vline(END7 - 1, wall_top, wall, BLACK)
    v.vline(END7 - 2, wall_top, wall, LRED)       # the corner catches the light
    # 3A: Mitchell's own door, shut
    a1, a2 = DOOR_3A
    v.rect(a1 - 2, 74, a2 + 2, wall, BLACK)
    v.rect(a1 - 1, 75, a2 + 1, wall, LGREY)
    v.rect(a1, 76, a2, wall, BLUE)
    v.rect(a1 + 3, 80, a2 - 3, 94, BLACK)
    v.rect(a1 + 4, 81, a2 - 4, 93, BLUE)
    v.rect(a1 + 3, 98, a2 - 3, 114, BLACK)
    v.rect(a1 + 4, 99, a2 - 4, 113, BLUE)
    v.vline(a2, 76, wall, LBLUE)
    v.rect(a2 - 3, 96, a2 - 2, 97, YELLOW)        # the knob
    plate(v, a1 + 4, 64, "3A", BLACK, WHITE)
    window(v, 44, 78, 66, 102, blind=8)           # his kitchen window
    v.rect(4, 100, 8, 108, BLACK)                 # a bell and a name
    v.rect(5, 101, 7, 104, WHITE)
    # 3B: broken open
    b1, b2 = DOOR_3B
    v.rect(b1 - 2, 74, b2 + 2, wall, BLACK)
    v.rect(b1 - 1, 75, b2 + 1, wall, LGREY)
    v.rect(b1, 76, b2, wall, BLACK)               # the dark inside
    # the door hangs inwards from its left hinge, seen nearly edge on
    v.poly([(b1, 76), (b1 + 8, 79), (b1 + 8, wall - 3), (b1, wall)], BLUE)
    v.line(b1 + 8, 79, b1 + 8, wall - 3, BLACK)
    v.line(b1 + 1, 77, b1 + 8, 79, BLACK)
    v.vline(b1 + 4, 82, wall - 6, BLACK)
    # the lock side of the frame: torn out, pale new wood
    for y, n in ((92, 2), (94, 4), (96, 5), (98, 3), (100, 4), (102, 2)):
        v.hline(b2 - n + 1, b2 + 1, y, YELLOW)
        v.hline(b2 - n + 1, b2 + 1, y + 1, BROWN)
    v.px(b2 - 5, 95, YELLOW)
    v.px(b2 - 6, 99, YELLOW)
    plate(v, b1 + 6, 64, "3B", BLACK, WHITE)
    window(v, 112, 78, 128, 102, blind=4)
    # a doormat, kicked aside; splinters on the concrete
    v.rect(b1 - 1, wall + 1, b2 + 1, wall + 1, BLACK)
    # ---- the walkway
    v.rect(0, FL7 - 3, 159, 167, LGREY)
    v.rect(0, FL7 - 3, END7 - 1, FL7 - 2, DGREY)  # the shadow under the wall
    v.hline(0, END7 - 1, FL7 - 4, BLACK)
    v.poly([(b1 + 4, FL7 + 1), (b2 + 6, FL7 + 1), (b2 + 9, FL7 + 5), (b1 + 7, FL7 + 5)], BROWN)
    v.line(b1 + 4, FL7 + 1, b2 + 6, FL7 + 1, BLACK)
    v.line(b1 + 7, FL7 + 5, b2 + 9, FL7 + 5, BLACK)
    for x, y in ((b2 + 14, FL7 + 3), (b2 + 18, FL7 + 8), (b1 - 6, FL7 + 4)):
        v.hline(x, x + 2, y, YELLOW)
    v.vline(40, FL7 - 1, BOT7 + 4, DGREY)         # joints in the concrete
    v.vline(END7, FL7 - 1, BOT7 + 4, DGREY)
    # ---- the landing and the stairs down, beyond the corner
    for x in range(END7 + 3, 160, 6):             # the far railing
        v.vline(x, 100, FL7 - 4, BLACK)
    v.rect(END7, 99, 159, 100, BLACK)
    v.hline(END7, 159, FL7 - 4, BLACK)
    plate(v, END7 + 1, 62, "STAIRS", BLACK, YELLOW)
    v.vline(END7 + 4, 45, 62, BLACK)
    v.vline(END7 + 22, 45, 62, BLACK)
    for i in range(3):                            # an arrow down
        v.hline(END7 + 11 + i, END7 + 15 - i, 73 + i, BLACK)
    v.vline(END7 + 13, 71, 73, BLACK)
    # ---- the slab's front edge, the floor below in shadow
    v.rect(0, BOT7 + 5, 159, BOT7 + 12, LGREY)
    v.hline(0, 159, BOT7 + 5, WHITE)
    v.hline(0, 159, BOT7 + 4, BLACK)
    v.hline(0, 159, BOT7 + 13, BLACK)
    v.rect(0, BOT7 + 14, 159, 167, DGREY)
    brick(v, 0, BOT7 + 18, 159, 167, BROWN, BLACK, 6, 14)
    pr.rect(0, BOT7 + 4, 159, 167, 15)
    # the railing in front, the stairs' handrail going down at the right
    railing(p, 0, 146, BOT7 - 15, BOT7 + 4, 6, DGREY, 15)
    v.line(146, BOT7 - 15, 159, BOT7 - 4, BLACK)
    v.line(146, BOT7 - 14, 159, BOT7 - 3, LGREY)
    pr.line(146, BOT7 - 15, 159, BOT7 - 4, 15)
    pr.line(146, BOT7 - 14, 159, BOT7 - 3, 15)
    front_of_sky(p, snap, END7, 0, 159, FL7 - 5)
    # ---- control
    pr.hline(0, 159, FL7 - 1, 0)
    pr.hline(0, 159, BOT7 + 1, 0)
    return p


# ========================================================== 8: apartment 3B
def couch(l, x1, x2, base):
    top = base - 22
    l.rect(x1, top, x2, base - 1, BLACK)
    l.rect(x1 + 1, top + 1, x2 - 1, base - 11, CYAN)          # the back
    l.hline(x1 + 1, x2 - 1, top + 1, LCYAN)
    mid = (x1 + x2) // 2
    l.vline(mid, top + 1, base - 11, BLACK)
    l.rect(x1 + 1, base - 10, x2 - 1, base - 5, LCYAN)        # the seat
    l.hline(x1 + 1, x2 - 1, base - 11, BLACK)
    l.vline(mid, base - 10, base - 5, BLACK)
    l.rect(x1 + 1, base - 4, x2 - 1, base - 2, CYAN)
    l.hline(x1 + 1, x2 - 1, base - 5, BLACK)
    for x in (x1, x2 - 6):                                    # the arms
        l.rect(x, base - 15, x + 6, base - 1, BLACK)
        l.rect(x + 1, base - 14, x + 5, base - 2, CYAN)
        l.hline(x + 1, x + 5, base - 14, LCYAN)
    l.rect(x1 + 1, base, x1 + 2, base + 1, BLACK)
    l.rect(x2 - 2, base, x2 - 1, base + 1, BLACK)
    # a cushion
    l.rect(x1 + 9, base - 17, x1 + 18, base - 10, BLACK)
    l.rect(x1 + 10, base - 16, x1 + 17, base - 11, YELLOW)


def bookcase(l, x1, x2, base, top):
    l.rect(x1, top, x2, base, BLACK)
    l.rect(x1 + 1, top + 1, x2 - 1, base - 1, BROWN)
    rnd = random.Random(5)
    cols = (RED, BLUE, GREEN, LGREY, YELLOW, CYAN, MAGENTA, WHITE)
    y = top + 2
    k = 0
    while y + 12 < base:
        l.rect(x1 + 2, y, x2 - 2, y + 11, BLACK)
        if k in (0, 1):                                   # the shelves still full
            x = x1 + 2
            while x < x2 - 3:
                h = rnd.randint(7, 10)
                w = rnd.choice((1, 1, 2))
                l.rect(x, y + 11 - h, min(x2 - 2, x + w), y + 11, rnd.choice(cols))
                x += w + 1
        elif k == 2:                                      # half swept out
            for x in (x1 + 3, x1 + 5, x1 + 8):
                l.rect(x, y + 3, x + 1, y + 11, rnd.choice(cols))
            l.rect(x2 - 12, y + 8, x2 - 4, y + 9, LGREY)
            l.rect(x2 - 11, y + 10, x2 - 3, y + 11, RED)
        y += 13
        k += 1


def chair_down(l, x, base):
    """A wooden chair on its side."""
    l.rect(x, base - 9, x + 13, base - 7, BLACK)
    l.hline(x + 1, x + 12, base - 8, YELLOW)
    l.rect(x, base - 9, x + 2, base, BLACK)
    l.vline(x + 1, base - 8, base - 1, YELLOW)
    l.rect(x + 11, base - 9, x + 13, base - 2, BLACK)
    l.vline(x + 12, base - 8, base - 3, YELLOW)
    l.rect(x + 2, base - 2, x + 22, base, BLACK)
    l.hline(x + 3, x + 21, base - 1, YELLOW)
    l.rect(x + 20, base - 6, x + 22, base, BLACK)
    l.vline(x + 21, base - 5, base - 1, YELLOW)


def flat_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL8 - 2
    v.rect(0, 0, 159, 13, LGREY)                           # the ceiling
    v.hline(0, 159, 13, BLACK)
    v.rect(0, 14, 159, wall, LGREY)                        # pale old wallpaper
    for x in range(6, 160, 10):
        v.vline(x, 18, wall - 6, WHITE)
    v.rect(0, 14, 159, 16, WHITE)
    v.hline(0, 159, 17, BLACK)
    v.rect(0, wall - 4, 159, wall, WHITE)                  # the skirting
    v.hline(0, 159, wall - 5, BLACK)
    v.rect(76, 14, 84, 20, BLACK)                          # a dead ceiling lamp
    v.rect(74, 21, 86, 26, BLACK)
    v.rect(75, 22, 85, 25, LGREY)
    # the window to the gallery, the curtains nearly shut
    v.rect(3, 47, 27, 87, BLACK)
    v.rect(4, 48, 26, 86, WHITE)
    v.rect(5, 49, 25, 85, YELLOW)                          # first light
    v.rect(5, 70, 25, 85, LRED)
    seam(v, 5, 25, 69, YELLOW, LRED)
    v.hline(5, 25, 78, DGREY)                              # the gallery's rail
    for x in range(7, 25, 4):
        v.vline(x, 78, 85, DGREY)
    for x1, x2 in ((5, 12), (17, 25)):                     # the curtains
        v.rect(x1, 49, x2, 85, BROWN)
        for x in range(x1 + 1, x2, 3):
            v.vline(x, 49, 85, BLACK)
    v.rect(2, 45, 28, 46, BLACK)
    v.hline(2, 28, 88, BLACK)
    v.hline(3, 27, 87, WHITE)
    # the front door, hanging open: the gallery and the morning outside
    d1, d2 = DOOR8
    v.rect(d1 - 2, 60, d2 + 2, wall, BLACK)
    v.rect(d1 - 1, 61, d2 + 1, wall, WHITE)
    v.rect(d1, 62, d2, wall, YELLOW)
    v.rect(d1, 62, d2, 70, LMAGENTA)
    v.rect(d1, 71, d2, 82, LRED)
    seam(v, d1, d2, 70, LMAGENTA, LRED)
    seam(v, d1, d2, 82, LRED, YELLOW)
    skyline(v, d1, d2, 96, 4, DGREY, 4, 12, 4, 7)
    v.rect(d1, 96, d2, wall, LGREY)                        # the gallery's floor
    v.hline(d1, d2, 88, BLACK)                             # its railing
    for x in range(d1 + 2, d2, 4):
        v.vline(x, 88, 97, BLACK)
    # the door itself, swung in against the wall on the right
    v.poly([(d2 - 6, 64), (d2, 62), (d2, wall), (d2 - 6, wall - 3)], BROWN)
    v.line(d2 - 6, 64, d2 - 6, wall - 3, BLACK)
    v.line(d2 - 6, 64, d2, 62, BLACK)
    v.px(d2 - 5, 84, YELLOW)
    for y, n in ((80, 2), (82, 3), (84, 4), (86, 2)):      # the frame, torn
        v.hline(d1 - 1, d1 - 1 + n, y, YELLOW)
    # coat hooks, a coat, the leash
    l1, l2 = LEASH
    v.rect(l1 - 1, 56, l2 + 9, 58, BLACK)
    v.hline(l1, l2 + 8, 57, YELLOW)
    for x in (l1 + 1, l1 + 6, l1 + 12):
        v.rect(x, 58, x + 1, 60, BLACK)
    v.vline(l1 + 1, 60, 80, RED)                           # the leash: a red loop
    v.vline(l1 + 3, 60, 80, RED)
    v.hline(l1 + 1, l1 + 3, 81, RED)
    v.rect(l1 + 1, 82, l1 + 3, 84, LGREY)
    v.poly([(l1 + 9, 60), (l1 + 16, 60), (l1 + 18, 90), (l1 + 7, 90)], BLACK)
    v.poly([(l1 + 10, 61), (l1 + 15, 61), (l1 + 17, 89), (l1 + 8, 89)], DGREY)
    v.vline(l1 + 13, 62, 89, BLACK)
    # a framed photograph over the couch: a water wheel among trees
    fx, fy = PHOTO8
    v.rect(fx - 1, fy - 1, fx + 17, fy + 13, BLACK)
    v.rect(fx, fy, fx + 16, fy + 12, YELLOW)
    v.rect(fx + 1, fy + 1, fx + 15, fy + 11, LGREEN)
    v.rect(fx + 1, fy + 1, fx + 15, fy + 4, LCYAN)
    v.rect(fx + 2, fy + 4, fx + 8, fy + 10, BROWN)         # the mill
    v.line(fx + 1, fy + 4, fx + 5, fy + 2, RED)
    v.line(fx + 5, fy + 2, fx + 9, fy + 4, RED)
    v.ellipse(fx + 11, fy + 8, 2, 3, BLACK)                # the wheel
    v.px(fx + 11, fy + 8, LGREY)
    v.hline(fx + 1, fx + 15, fy + 11, BLUE)
    # another frame, crooked
    v.poly([(132, 30), (143, 28), (144, 40), (133, 42)], BLACK)
    v.poly([(134, 32), (142, 30), (142, 39), (134, 40)], LGREY)
    # ---- the floor: boards, one colour
    v.rect(0, FL8 - 1, 159, 167, BROWN)
    v.rect(0, FL8 - 1, 159, FL8, BLACK)
    # the morning comes in through the door and lies across the floor
    lightp = [(d1 + 1, FL8 + 1), (d2 - 6, FL8 + 1), (d2 + 14, FL8 + 26), (d1 + 12, FL8 + 26)]
    lay = Layer(255)
    lay.poly(lightp, 1)
    m = lay.a == 1
    ys, xs = np.nonzero(m)
    for y, x in zip(ys, xs):
        if (x + y) % 2 == 0:
            v.a[y, x] = YELLOW
    # the rug
    v.rect(50, 126, 126, 152, BLACK)
    v.rect(51, 127, 125, 151, BLUE)
    v.frame(54, 129, 122, 149, LCYAN)
    # ---- furniture
    c1, c2 = COUCH
    piece(p, lambda l: couch(l, c1, c2, FL8 + 4), FL8 + 4, (c1, FL8, c2, FL8 + 5))
    b1, b2 = BOOKCASE
    piece(p, lambda l: bookcase(l, b1, b2, FL8 + 2, 46), FL8 + 2, (b1, FL8, b2, FL8 + 3))
    # books on the floor in front of it
    def books(l):
        l.rect(134, FL8 + 8, 142, FL8 + 10, BLACK)
        l.hline(135, 141, FL8 + 9, BLUE)
        l.poly([(144, FL8 + 12), (152, FL8 + 10), (153, FL8 + 13), (145, FL8 + 15)], BLACK)
        l.line(145, FL8 + 13, 151, FL8 + 11, WHITE)
        l.rect(128, FL8 + 14, 135, FL8 + 16, BLACK)
        l.hline(129, 134, FL8 + 15, GREEN)
    piece(p, books, FL8 + 4)
    # a small table and a lamp left of the couch... the lamp is on the floor
    def side_table(l):
        l.rect(c2 + 1, FL8 - 12, c2 + 5, FL8 + 3, BLACK)
    # the chair on its side, a drawer emptied on the floor
    piece(p, lambda l: chair_down(l, 124, 160), 160, (124, 157, 146, 161))

    def drawer(l):
        l.rect(8, 149, 28, 157, BLACK)
        l.rect(9, 150, 27, 156, YELLOW)
        l.rect(11, 151, 25, 154, BROWN)
        l.rect(17, 156, 19, 156, BLACK)
        l.rect(31, 157, 37, 158, WHITE)                    # papers
        l.rect(20, 160, 27, 161, WHITE)
        l.rect(33, 151, 36, 152, LGREY)
    piece(p, drawer, 158, (8, 152, 28, 157))
    # ---- Eli, on the rug
    ex, ey = ELI_AT
    lay = Layer(255)
    F.put(lay, F.norm(F.ELI), ex, ey - len(F.ELI) + 1)
    m = lay.a != 255
    v.a[m] = lay.a[m]
    pr.a[m] = band(ey)
    pr.rect(ex + 2, ey - 4, ex + 23, ey - 1, 0)
    # ---- control
    pr.hline(0, 159, FL8 - 1, 0)
    pr.hline(0, 159, 164, 0)
    return p


# ============================================================ 9: the street
def daysky(v, x1, x2, y2):
    sky(v, x1, x2, [(0, 30, LBLUE), (31, y2, LCYAN)])


def glass_door(v, x1, x2, y1, y2, split=True, glass=BLACK):
    v.rect(x1 - 2, y1 - 2, x2 + 2, y2, BLACK)
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2, LGREY)
    v.rect(x1, y1, x2, y2, glass)
    if split:
        mid = (x1 + x2) // 2
        v.vline(mid, y1, y2, LGREY)
        v.rect(mid - 2, (y1 + y2) // 2, mid - 2, (y1 + y2) // 2 + 4, WHITE)
        v.rect(mid + 2, (y1 + y2) // 2, mid + 2, (y1 + y2) // 2 + 4, WHITE)
    v.line(x1 + 2, y1 + 8, x1 + 5, y1 + 3, DGREY)          # a dull reflection


def pavement(p, fl, curb):
    """Sidewalk, kerb and the street: each one colour."""
    v = p.vis
    v.rect(0, fl - 3, 159, curb, LGREY)
    v.rect(0, fl - 3, 159, fl - 2, DGREY)                  # shadow under the wall
    v.hline(0, 159, fl - 4, BLACK)
    for x in range(18, 160, 28):
        v.line(x, fl - 1, x - 3, curb, DGREY)              # joints
    v.hline(0, 159, curb + 1, WHITE)
    v.hline(0, 159, curb + 2, BLACK)
    v.rect(0, curb + 3, 159, 167, DGREY)


def street_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL9 - 4
    # the cross street at the right: sky, the city, smoke
    daysky(v, 138, 159, wall)
    snap = v.a.copy()
    skyline(v, 138, 159, wall, 21, LGREY, 30, 60, 6, 10)
    skyline(v, 138, 159, wall, 23, DGREY, 12, 34, 5, 9)
    # our building: brick, the first floor's windows cut off at the top
    brick(v, 0, 0, 99, wall, RED, BROWN, 6, 14)
    v.rect(0, 30, 99, 34, LGREY)                           # a concrete band
    v.hline(0, 99, 29, BLACK)
    v.hline(0, 99, 35, BLACK)
    v.hline(0, 99, 30, WHITE)
    facade_windows(v, (6, 30, 54, 78), 4, 24)
    window(v, 6, 50, 30, 80, blind=10)
    window(v, 72, 50, 94, 80, blind=18)
    d1, d2 = DOOR9
    v.rect(d1 - 6, 40, d2 + 6, 45, BLACK)                  # the canopy
    v.rect(d1 - 5, 41, d2 + 5, 43, LGREY)
    v.hline(d1 - 5, d2 + 5, 41, WHITE)
    glass_door(v, d1, d2, 50, wall)
    plate(v, d1 - 3, 30, "APARTMENTS", BLACK, WHITE)
    v.rect(d2 + 5, 62, d2 + 9, 76, BLACK)                  # the dead intercom
    v.rect(d2 + 6, 63, d2 + 8, 66, DGREY)
    for y in (68, 70, 72, 74):
        v.hline(d2 + 6, d2 + 8, y, LGREY)
    v.vline(99, 0, wall, BLACK)
    # the next building: concrete, a shuttered laundry
    v.rect(100, 0, 137, wall, LGREY)
    v.vline(100, 0, wall, WHITE)
    v.vline(137, 0, wall, BLACK)
    v.hline(100, 137, 34, BLACK)
    facade_windows(v, (104, 122), 6, 26, 10)
    v.rect(103, 40, 134, 48, BLACK)
    v.rect(104, 41, 133, 47, BLUE)
    text(v, 106, 42, "LAUNDRY", WHITE)
    v.rect(104, 52, 133, wall, BLACK)                      # its roll shutter
    for y in range(53, wall, 3):
        v.hline(105, 132, y, DGREY)
        v.hline(105, 132, y + 1, LGREY)
    # the ground
    curb = FL9 + 12
    pavement(p, FL9, curb)
    # the crossing at the right: stripes, faded
    for y in range(curb + 6, 166, 9):
        v.rect(118, y, 152, y + 3, LGREY)
    # the centre line
    for x in range(4, 110, 22):
        v.rect(x, 142, x + 10, 143, YELLOW)
    # a street tree in its square of earth, a hydrant, the dead traffic light
    piece(p, lambda l: tree(l, 84, FL9 + 6), FL9 + 6, (82, FL9 + 4, 87, FL9 + 7))
    v.rect(80, FL9 + 6, 89, FL9 + 8, BROWN)
    piece(p, lambda l: hydrant(l, 24, FL9 + 8), FL9 + 8, (24, FL9 + 6, 29, FL9 + 9))

    def light(l):
        l.rect(141, 30, 142, curb - 1, BLACK)
        l.vline(141, 48, curb - 1, DGREY)
        l.rect(137, 22, 146, 48, BLACK)
        for y in (26, 34, 42):
            l.ellipse(141, y, 2, 3, DGREY)
        l.rect(136, 21, 147, 22, BLACK)
    piece(p, light, curb, (140, curb - 3, 144, curb))
    # the crash on the crossing: one car into the side of another
    def crash(l):
        car(l, 104, 150, LBLUE, BLUE, dent=None)
        l.line(122, 138, 126, 145, BLACK)                  # the buckled door
        l.line(123, 138, 127, 145, DGREY)
    piece(p, crash, 150, (106, 145, 144, 151))
    piece(p, lambda l: car_rear(l, 118, 166, YELLOW, BROWN), 166, (118, 160, 136, 167))
    v.hline(111, 117, 156, WHITE)                          # glass on the road
    v.px(140, 158, WHITE)
    v.px(138, 154, LCYAN)
    v.px(114, 160, LCYAN)
    # an abandoned car at the kerb, its door left open
    def left_car(l):
        car(l, 2, 138, LGREY, DGREY, flip=True)
    piece(p, left_car, 138, (4, 133, 42, 139))
    front_of_sky(p, snap, 138, 0, 159, wall)
    pr.hline(0, 159, FL9 - 1, 0)
    pr.hline(0, 159, BOT9 + 2, 0)
    return p


# =========================================================== 10: the avenue
def broken_glass(v, x1, y1, x2, y2, seed=2, inside=BLACK):
    """A smashed shop window: a dark hole with teeth of glass left."""
    rnd = random.Random(seed)
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    v.rect(x1, y1, x2, y2, inside)
    x = x1
    while x < x2:                                          # shards from the top
        w = rnd.randint(3, 6)
        h = rnd.randint(4, 12)
        v.poly([(x, y1), (min(x2, x + w), y1), (x + w // 2, y1 + h)], LCYAN)
        v.line(x, y1, x + w // 2, y1 + h, WHITE)
        x += w + rnd.randint(0, 3)
    x = x1
    while x < x2:                                          # and from the sill
        w = rnd.randint(3, 6)
        h = rnd.randint(2, 7)
        v.poly([(x, y2), (min(x2, x + w), y2), (x + w // 2, y2 - h)], LCYAN)
        x += w + rnd.randint(1, 5)


def avenue_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL10 - 4
    # the shops' upper floor: one long concrete front, dark windows
    v.rect(0, 0, 159, 30, LGREY)
    v.hline(0, 159, 30, BLACK)
    facade_windows(v, (4, 26, 48, 70, 92, 114, 136), 4, 22, 12)
    # left: a TV and radio shop, the window smashed
    v.rect(0, 31, 53, wall, DGREY)
    v.rect(2, 34, 50, 43, BLACK)
    v.rect(3, 35, 49, 42, YELLOW)
    text(v, 5, 36, "TV + RADIO", BLACK)
    broken_glass(v, 4, 50, 36, 86, 3)
    for x in (9, 21):                                      # empty stands inside
        v.rect(x, 76, x + 8, 86, DGREY)
        v.hline(x, x + 8, 76, LGREY)
    v.rect(22, 68, 28, 75, BLACK)                          # one TV nobody wanted
    v.rect(23, 69, 27, 74, DGREY)
    v.rect(40, 52, 50, wall, BLACK)                        # its door, kicked in
    v.rect(41, 53, 49, wall, BROWN)
    v.poly([(41, 53), (46, 56), (46, wall - 2), (41, wall)], DGREY)
    v.vline(53, 31, wall, BLACK)
    # centre: the market
    m1, m2 = MARKET
    v.rect(54, 31, 103, wall, WHITE)
    v.rect(54, 31, 103, 46, GREEN)
    v.hline(54, 103, 47, BLACK)
    w = bigtext(v, 59, 34, "FOOD", WHITE, 1, 2)
    bigtext(v, w + 3, 34, "MARKET", WHITE, 1, 2)
    v.rect(m1 - 2, 54, m2 + 2, wall, BLACK)
    v.rect(m1 - 1, 55, m2 + 1, wall, LGREY)
    v.rect(m1, 56, m2, wall, BLACK)                        # the dark inside
    mid = (m1 + m2) // 2
    # the left door is still in its rail, cracked; the right one is gone
    v.rect(m1, 56, mid - 4, wall, BLUE)
    v.vline(mid - 4, 56, wall, LGREY)
    v.line(m1 + 2, 60, m1 + 8, 74, LCYAN)
    v.line(m1 + 8, 74, m1 + 5, 86, LCYAN)
    v.line(m1 + 8, 74, m1 + 12, 80, LCYAN)
    for x in (mid + 2, mid + 8):                           # shelves seen inside
        v.rect(x, 70, x + 3, wall - 1, DGREY)
    v.hline(m1, m2, 56, LGREY)
    v.rect(95, 60, 101, 84, BLACK)                         # opening hours
    v.rect(96, 61, 100, 83, WHITE)
    for y in range(64, 82, 3):
        v.hline(97, 99, y, DGREY)
    v.vline(103, 31, wall, BLACK)
    # right: a pharmacy, the shutter torn half up
    v.rect(104, 31, 159, wall, LGREY)
    v.rect(108, 34, 152, 43, BLACK)
    v.rect(109, 35, 151, 42, WHITE)
    text(v, 113, 36, "PHARMACY", RED)
    v.rect(145, 36, 149, 40, RED)
    v.rect(146, 37, 148, 39, WHITE)
    v.rect(108, 50, 152, wall, BLACK)
    for y in range(51, 76, 3):
        v.hline(109, 151, y, DGREY)
        v.hline(109, 151, y + 1, WHITE)
    v.poly([(109, 76), (151, 70), (151, 76)], BLACK)       # bent upwards
    v.line(109, 76, 151, 70, WHITE)
    v.rect(112, 86, 124, wall - 1, DGREY)                  # bare shelves behind
    v.rect(130, 82, 146, wall - 1, DGREY)
    v.hline(130, 146, 88, LGREY)
    # the ground
    curb = FL10 + 12
    pavement(p, FL10, curb)
    for x in range(2, 160, 26):
        v.rect(x, 152, x + 12, 153, WHITE)                 # lane marks
    # carts left outside the market
    def carts(l):
        F.put(l, F.norm(F.CART), 92, FL10 - 17)
    piece(p, carts, FL10 + 1, (95, FL10 - 1, 108, FL10 + 2))
    # litter: flattened boxes, a shoe
    v.rect(64, FL10 + 5, 74, FL10 + 6, BROWN)
    v.rect(20, 124, 27, 125, BROWN)
    v.rect(140, 148, 146, 149, WHITE)
    # the patrol car, dead in the road
    x1, x2 = PATROL

    def patrol(l):
        lay = car(l, x1, 152, WHITE, LGREY, lights=(RED, BLUE))
        l.rect(x1 + 20, 152 - 13, x1 + 30, 152 - 8, BLACK)   # the dark door panel
        l.rect(x1 + 21, 152 - 12, x1 + 29, 152 - 9, BLUE)
    piece(p, patrol, 152, (x1 + 2, 147, x2 - 4, 153))
    pr.hline(0, 159, FL10 - 1, 0)
    pr.hline(0, 159, BOT10 + 2, 0)
    return p


# ====================================================== 11: the supermarket
def shelf_unit(l, x1, x2, base, h=30, things=(), sign=None):
    """A gondola seen from the front: steel, four boards, nearly bare."""
    top = base - h
    l.rect(x1, top, x2, base, BLACK)
    l.rect(x1 + 1, top + 1, x2 - 1, base - 1, DGREY)
    for k in range(4):
        y = top + 7 + k * 7
        l.hline(x1 + 1, x2 - 1, y, WHITE)
        l.hline(x1 + 1, x2 - 1, y + 1, BLACK)
    for (x, k, w, hh, c) in things:
        y = top + 7 + k * 7
        l.rect(x, y - hh - 1, x + w, y - 1, BLACK)
        l.rect(x, y - hh, x + w - 1, y - 1, c)
    l.rect(x1, base - 2, x2, base, BLACK)
    if sign:
        w = len(sign) * 4 + 2
        cx = (x1 + x2) // 2
        l.vline(cx - w // 2 + 2, top - 22, top - 14, BLACK)
        l.vline(cx + w // 2 - 2, top - 22, top - 14, BLACK)
        l.rect(cx - w // 2, top - 14, cx + w // 2, top - 6, BLACK)
        l.rect(cx - w // 2 + 1, top - 13, cx + w // 2 - 1, top - 7, YELLOW)
        text(l, cx - w // 2 + 2, top - 12, sign, BLACK)


def leaning_shelf(l, xa, ya, xb, yb, t=9):
    """The toppled gondola: one end on the floor at (xa, ya), the other come
    to rest on its neighbour's top at (xb, yb). Under it, a dark gap."""
    l.poly([(xa + 4, ya), (xb, ya), (xb, yb + 2)], BLACK)        # the gap
    l.poly([(xa, ya), (xb, yb), (xb, yb - t), (xa - 3, ya - t + 2)], BLACK)
    l.poly([(xa + 1, ya - 2), (xb - 1, yb - 2), (xb - 1, yb - t + 2), (xa - 1, ya - t + 3)],
           DGREY)
    n = 4
    for k in range(1, n + 1):                                    # its boards
        x = xa + (xb - xa) * k // (n + 1)
        y = ya + (yb - ya) * k // (n + 1)
        l.line(x, y - 2, x - 1, y - t + 2, WHITE)
        l.line(x + 1, y - 2, x, y - t + 2, BLACK)
    l.line(xa - 2, ya - t + 2, xb - 1, yb - t + 1, WHITE)        # the lit edge
    l.line(xa, ya, xb, yb, BLACK)


def wet_sign(l, x, base):
    l.poly([(x + 3, base - 13), (x + 5, base - 13), (x + 8, base), (x, base)], BLACK)
    l.poly([(x + 3, base - 11), (x + 5, base - 11), (x + 6, base - 1), (x + 2, base - 1)], YELLOW)
    l.vline(x + 4, base - 9, base - 5, BLACK)
    l.px(x + 4, base - 3, BLACK)


def cart_down(l, x, base):
    """A shopping cart on its side."""
    l.rect(x, base - 9, x + 17, base, BLACK)
    l.rect(x + 1, base - 8, x + 16, base - 1, LGREY)
    for xx in range(x + 3, x + 16, 3):
        l.vline(xx, base - 8, base - 1, BLACK)
    l.hline(x + 1, x + 16, base - 5, BLACK)
    l.rect(x + 17, base - 9, x + 20, base - 8, BLACK)
    l.rect(x + 17, base - 2, x + 20, base - 1, BLACK)
    l.rect(x - 3, base - 10, x - 1, base - 9, BLACK)


def cooler(v, x1, x2, y1, y2, n, things):
    v.rect(x1, y1, x2, y2, BLACK)
    w = (x2 - x1) // n
    for k in range(n):
        a = x1 + k * w + 1
        b = a + w - 2
        v.rect(a, y1 + 1, b, y2 - 1, WHITE)                # the frame
        v.rect(a + 1, y1 + 2, b - 1, y2 - 2, BLUE)         # dark glass
        for j in range(4):                                 # the racks behind it
            y = y1 + 10 + j * 9
            v.hline(a + 1, b - 1, y, BLACK)
            for (kk, jj, xx, ww, hh, c) in things:
                if kk == k and jj == j:
                    v.rect(a + xx, y - hh, a + xx + ww - 1, y - 1, c)
        v.rect(b - 2, (y1 + y2) // 2 - 4, b - 2, (y1 + y2) // 2 + 4, LGREY)   # handle
        v.line(a + 2, y1 + 8, a + 5, y1 + 3, LBLUE)        # a dull shine


def market_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL11 - 4
    v.rect(0, 0, 159, 10, BLACK)                           # the ceiling, unlit
    v.hline(0, 159, 10, BLACK)
    for x in (10, 62, 114):                                # dead strip lights
        v.rect(x, 3, x + 32, 6, DGREY)
        v.hline(x + 1, x + 31, 4, LGREY)
    v.rect(0, 11, 159, wall, DGREY)
    v.rect(0, 11, 159, 26, GREEN)                          # the sign band
    v.hline(0, 159, 27, BLACK)
    v.hline(0, 159, 11, LGREEN)
    c1, c2 = COOLERS
    text(v, c1 + 8, 16, "DAIRY", WHITE)
    text(v, c1 + 50, 16, "MEAT", WHITE)
    text(v, c1 + 74, 16, "FISH", WHITE)
    things = [(0, 0, 3, 3, 6, WHITE), (0, 0, 8, 3, 6, WHITE), (0, 1, 4, 3, 6, WHITE),
              (1, 0, 3, 4, 4, YELLOW), (1, 2, 6, 3, 6, WHITE), (2, 1, 3, 6, 3, LRED),
              (2, 2, 5, 6, 3, RED), (3, 1, 2, 6, 3, LRED), (4, 2, 4, 5, 3, LGREY),
              (5, 0, 3, 5, 3, LGREY)]
    cooler(v, c1, c2, 34, wall, 6, things)
    # the STAFF ONLY door
    s1, s2 = STAFF
    v.rect(s1 - 2, 46, s2 + 2, wall, BLACK)
    v.rect(s1 - 1, 47, s2 + 1, wall, WHITE)
    v.rect(s1, 48, s2, wall, BLACK)                        # it stands open: dark
    v.poly([(s1, 48), (s1 + 6, 51), (s1 + 6, wall - 3), (s1, wall)], BROWN)
    v.line(s1 + 6, 51, s1 + 6, wall - 3, BLACK)
    plate(v, s1 - 9, 34, "STAFF ONLY", WHITE, RED)
    # a notice on the wall, a fire extinguisher
    v.rect(146, 50, 156, 64, BLACK)
    v.rect(147, 51, 155, 63, WHITE)
    for y in (54, 57, 60):
        v.hline(149, 153, y, DGREY)
    v.rect(107, 66, 111, 80, BLACK)
    v.rect(108, 67, 110, 79, RED)
    v.rect(108, 64, 109, 66, BLACK)
    # the floor: one colour, the shadow of the back wall
    v.rect(0, FL11 - 3, 159, 167, LGREY)
    v.rect(0, FL11 - 3, 159, FL11 - 2, DGREY)
    v.hline(0, 159, FL11 - 4, BLACK)
    # daylight from the doors behind us lies on the floor in front
    v.poly([(52, 167), (66, 152), (106, 152), (120, 167)], WHITE)
    # litter
    for (x, y, w, c) in ((70, 104, 8, BROWN), (28, 144, 6, WHITE), (146, 104, 5, BROWN),
                         (62, 146, 4, RED), (124, 158, 7, WHITE)):
        v.rect(x, y, x + w, y + 1, c)
        v.hline(x, x + w, y + 2, DGREY)
    # the pet shelf (still standing)
    p1, p2 = PETS
    pet = [(p1 + 6, 0, 5, 4, RED), (p1 + 30, 1, 4, 3, YELLOW), (p1 + 12, 2, 7, 2, WHITE),
           (p1 + 40, 3, 5, 3, CYAN)]
    piece(p, lambda l: shelf_unit(l, p1, p2, PET_BASE, 32, pet, "PETS"), PET_BASE,
          (p1, PET_BASE - 3, p2, PET_BASE + 1))
    # the canned food shelf, swept bare, and its neighbour toppled against it
    f1, f2 = FALLEN
    piece(p, lambda l: shelf_unit(l, f2, 158, FALLEN_BASE, 32, [(f2 + 20, 3, 4, 3, WHITE)],
                                  "CANS"),
          FALLEN_BASE, (f2, FALLEN_BASE - 3, 159, FALLEN_BASE + 1))
    piece(p, lambda l: leaning_shelf(l, f1, FALLEN_BASE, f2, FALLEN_BASE - 30), FALLEN_BASE,
          (f1 - 2, FALLEN_BASE - 4, f2, FALLEN_BASE + 1))
    v.rect(f1 - 14, FALLEN_BASE + 6, f1 - 2, FALLEN_BASE + 7, BLACK)   # a loose board
    v.hline(f1 - 13, f1 - 3, FALLEN_BASE + 6, WHITE)
    # a wet-floor sign, still standing; a cart on its side
    piece(p, lambda l: wet_sign(l, 70, 124), 124, (70, 122, 78, 125))
    piece(p, lambda l: cart_down(l, 128, 160), 160, (126, 156, 148, 161))
    # the checkout in front, at the left
    def checkout(l):
        l.rect(0, 150, 46, 167, BLACK)
        l.rect(0, 151, 45, 167, DGREY)
        l.rect(0, 151, 45, 153, BLACK)                     # the belt
        l.rect(30, 138, 42, 150, BLACK)                    # the register
        l.rect(31, 139, 41, 144, DGREY)
        l.rect(32, 140, 40, 143, BLACK)
        l.rect(31, 146, 41, 149, LGREY)
        l.rect(4, 157, 22, 163, BLACK)
        text(l, 6, 158, "CASH", YELLOW)
    piece(p, checkout, pri=15)
    pr.rect(0, 147, 46, 167, 0)
    pr.hline(0, 159, FL11 - 1, 0)
    return p


# ======================================================= 12: the staff room
DARKER = {WHITE: LGREY, LGREY: DGREY, DGREY: BLACK, YELLOW: BROWN, BROWN: BLACK,
          LRED: RED, RED: BLACK, LBLUE: BLUE, BLUE: BLACK, LGREEN: GREEN, GREEN: BLACK,
          LCYAN: CYAN, CYAN: BLUE, LMAGENTA: MAGENTA, MAGENTA: BLACK, BLACK: BLACK}


def staff_base():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL12 - 4
    v.rect(0, 0, 159, 12, LGREY)
    v.hline(0, 159, 12, BLACK)
    v.rect(58, 4, 100, 7, BLACK)
    v.rect(59, 5, 99, 6, WHITE)
    v.rect(0, 13, 159, wall, WHITE)                        # pale paint
    v.rect(0, 74, 159, wall, LGREY)
    v.hline(0, 159, 73, DGREY)
    # the lockers
    l1, l2 = LOCKERS
    v.rect(l1, 58, l2, wall, BLACK)
    n = 6
    for k in range(n):
        a = l1 + 1 + k * 7
        v.rect(a, 59, a + 5, wall - 1, CYAN)
        v.vline(a, 59, wall - 1, LCYAN)
        for y in (62, 64, 66):
            v.hline(a + 1, a + 4, y, BLACK)
        v.rect(a + 4, 78, a + 4, 81, BLACK)
        v.rect(a + 1, 70, a + 3, 71, WHITE)                # a name tag
    v.rect(l1 + 4, 52, l1 + 14, 57, BLACK)                 # a box on top
    v.rect(l1 + 5, 53, l1 + 13, 57, BROWN)
    # the notice board
    b1, b2 = BOARD12
    v.rect(b1, 36, b2, 62, BLACK)
    v.rect(b1 + 1, 37, b2 - 1, 61, BROWN)
    v.rect(b1 + 3, 39, b1 + 15, 55, WHITE)                 # the rota
    for y in range(42, 54, 3):
        v.hline(b1 + 4, b1 + 14, y, DGREY)
    v.vline(b1 + 8, 40, 54, DGREY)
    v.rect(b1 + 18, 40, b1 + 25, 47, YELLOW)
    v.rect(b1 + 18, 50, b1 + 26, 58, LRED)
    v.px(b1 + 9, 39, RED)
    v.px(b1 + 21, 40, RED)
    v.ellipse(b1 + 14, 24, 4, 6, BLACK)                    # a clock, stopped
    v.ellipse(b1 + 14, 24, 3, 5, WHITE)
    v.vline(b1 + 14, 20, 24, BLACK)
    v.hline(b1 + 14, b1 + 16, 24, BLACK)
    # the kitchen counter: a sink, a microwave, a drawer, a cupboard
    c1, c2 = COUNTER
    v.rect(c1, 78, c2, wall, BLACK)
    v.rect(c1 + 1, 79, c2 - 1, 81, WHITE)                  # the worktop
    v.rect(c1 + 1, 82, c2 - 1, wall - 1, BROWN)
    v.hline(c1 + 1, c2 - 1, 82, BLACK)
    for a, b in ((c1 + 2, c1 + 15), (c1 + 17, c1 + 36)):
        v.frame(a, 84, b, 90, BLACK)                       # drawers
        v.hline((a + b) // 2 - 1, (a + b) // 2 + 1, 87, YELLOW)
    v.frame(c1 + 2, 92, c1 + 15, wall - 2, BLACK)
    v.frame(c1 + 17, 92, c1 + 26, wall - 2, BLACK)         # the cupboard's doors
    v.frame(c1 + 27, 92, c1 + 36, wall - 2, BLACK)
    v.px(c1 + 25, 95, YELLOW)
    v.px(c1 + 28, 95, YELLOW)
    v.rect(c1 + 20, 60, c1 + 36, 77, BLACK)                # the microwave
    v.rect(c1 + 21, 61, c1 + 35, 76, WHITE)
    v.rect(c1 + 22, 63, c1 + 31, 74, BLACK)
    v.rect(c1 + 33, 63, c1 + 34, 66, DGREY)
    v.rect(c1 + 4, 74, c1 + 6, 78, BLACK)                  # the tap
    v.hline(c1 + 5, c1 + 9, 73, BLACK)
    v.vline(c1 + 5, 74, 77, LGREY)
    v.rect(c1 + 3, 79, c1 + 14, 80, LGREY)                 # the sink
    v.rect(c1 + 9, 62, c1 + 15, 71, BLACK)                 # a calendar
    v.rect(c1 + 10, 63, c1 + 14, 70, WHITE)
    v.hline(c1 + 10, c1 + 14, 64, RED)
    # the door to the dock
    d1, d2 = DOCK
    v.rect(d1 - 2, 52, d2 + 2, wall, BLACK)
    v.rect(d1 - 1, 53, d2 + 1, wall, WHITE)
    v.rect(d1, 54, d2, wall, DGREY)
    v.vline(d1, 54, wall, LGREY)
    v.rect(d1 + 2, 76, d2 - 2, 78, BLACK)                  # the push bar
    v.hline(d1 + 3, d2 - 3, 77, WHITE)
    plate(v, d1, 40, "DOCK", WHITE, GREEN)
    # the floor: lino, one colour
    v.rect(0, FL12 - 3, 159, 167, CYAN)
    v.rect(0, FL12 - 3, 159, FL12 - 2, BLUE)
    v.hline(0, 159, FL12 - 4, BLACK)
    # the table and two chairs
    t1, t2 = TABLE12

    def table(l):
        l.rect(t1, 124, t2, 127, BLACK)
        l.hline(t1 + 1, t2 - 1, 125, WHITE)
        l.hline(t1 + 1, t2 - 1, 126, LGREY)
        for x in (t1 + 2, t2 - 4):
            l.rect(x, 128, x + 2, 142, BLACK)
            l.vline(x + 1, 128, 141, LGREY)
        l.rect(t1 + 8, 120, t1 + 11, 123, BLACK)            # a mug
        l.rect(t1 + 9, 121, t1 + 10, 123, RED)
        l.rect(t1 + 20, 122, t1 + 32, 123, BLACK)           # a magazine
        l.hline(t1 + 21, t1 + 31, 122, LMAGENTA)
    piece(p, table, 142, (t1, 137, t2, 143))

    def chair(l, x, base, back_left):
        l.rect(x, base - 10, x + 9, base - 8, BLACK)
        l.hline(x + 1, x + 8, base - 9, LRED)
        for xx in (x, x + 8):
            l.rect(xx, base - 8, xx + 1, base, BLACK)
        bx = x if back_left else x + 8
        l.rect(bx, base - 24, bx + 1, base - 10, BLACK)
        l.rect(bx - (0 if back_left else 2), base - 24, bx + (3 if back_left else 1), base - 17,
               BLACK)
        l.rect(bx + (1 if back_left else -1), base - 23, bx + (2 if back_left else 0), base - 18,
               LRED)
    piece(p, lambda l: chair(l, t1 - 14, 140, True), 140, (t1 - 14, 137, t1 - 4, 141))
    piece(p, lambda l: chair(l, t2 + 5, 144, False), 144, (t2 + 5, 141, t2 + 15, 145))
    # a mop bucket in the corner where the broom stands
    def bucket(l):
        l.poly([(10, 124), (22, 124), (20, 134), (12, 134)], BLACK)
        l.poly([(12, 125), (20, 125), (19, 133), (13, 133)], YELLOW)
        l.hline(11, 21, 124, BLACK)
    piece(p, bucket, 134, (10, 131, 22, 135))
    pr.hline(0, 159, FL12 - 1, 0)
    pr.hline(0, 159, 164, 0)
    return p


def staff_pic(lit):
    """The staff room by flashlight (lit) or with only the daylight that
    falls in through the door behind us."""
    p = staff_base()
    a = p.vis.a
    dark1 = np.vectorize(DARKER.get)(a).astype(np.uint8)
    dark2 = np.vectorize(DARKER.get)(dark1).astype(np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    if lit:
        d = ((xx - 78) / 66.0) ** 2 + ((yy - 80) / 78.0) ** 2
        out = a.copy()
        ring = (d > 1.0) & (d <= 1.12)
        outer = d > 1.12
        out[outer] = dark1[outer]
        chk = ((xx + yy) % 2 == 0)
        out[ring & chk] = dark1[ring & chk]
    else:
        out = dark2.copy()
        # what little light the doorway lets in: the floor in front of us
        door = (yy > DARK_Y - 2) & (np.abs(xx - 80) < 34 + (yy - DARK_Y) * 2)
        out[door] = dark1[door]
        edge = (dark2 == BLACK) & (dark1 != BLACK) & (yy <= DARK_Y - 2)
        out[edge & ((xx + yy) % 2 == 0) & (yy > 100)] = BLACK
        p.pri.hline(0, 159, DARK_Y, 0)
    p.vis.a = out
    return p


# ==================================================== 13: the loading dock
def dock_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    hor = 84
    sky(v, 0, 159, [(0, 22, BLUE), (23, 40, MAGENTA), (41, 56, RED), (57, 70, LRED),
                    (71, hor, YELLOW)])
    # the city against the last light: not one window lit
    snap = v.a.copy()
    skyline(v, 0, 159, hor, 31, DGREY, 14, 46, 6, 12)
    skyline(v, 0, 159, hor, 33, BLACK, 8, 30, 5, 11)
    # a fire somewhere behind the roofs
    front_of_sky(p, snap, 0, 0, 159, hor)
    # the yard: asphalt, four bays, nothing in them
    v.rect(0, hor + 1, 159, 126, BLACK)
    v.hline(0, 159, hor, BLACK)
    for k, x in enumerate((30, 62, 94, 126)):              # the bays' lines
        v.line(x, 126, 80 + (x - 80) * 5 // 8, hor + 4, BROWN)
    v.line(158, 126, 80 + 78 * 5 // 8, hor + 4, BROWN)
    for k, x in enumerate((40, 72, 104, 136)):
        text(v, x, 116, str(k + 1), BROWN)
    v.rect(20, 100, 27, 101, DGREY)                        # a pallet board, litter
    v.rect(118, 96, 122, 97, DGREY)
    # the dock we stand on: concrete, a hazard edge
    v.rect(0, 127, 159, 167, DGREY)
    v.hline(0, 159, 126, LGREY)
    for x in range(-8, 160, 8):
        v.poly([(x, 131), (x + 4, 127), (x + 7, 127), (x + 3, 131)], BROWN)
        v.poly([(x + 4, 131), (x + 8, 127), (x + 11, 127), (x + 7, 131)], BLACK)
    v.hline(0, 159, 132, BLACK)
    # the market's back wall at the left: a roll door, a dead lamp
    def wall_(l):
        l.rect(0, 40, 34, 150, BLACK)
        brick(l, 0, 40, 33, 149, BROWN, BLACK, 6, 14)
        l.rect(4, 78, 28, 149, BLACK)
        for y in range(79, 149, 3):
            l.hline(5, 27, y, DGREY)
            l.hline(5, 27, y + 1, LGREY)
        l.rect(10, 60, 22, 68, BLACK)
        text(l, 12, 62, "IN", WHITE)
        l.rect(30, 70, 36, 74, BLACK)
        l.rect(31, 71, 35, 73, DGREY)
    piece(p, wall_, 150, (0, 146, 34, 151))
    # a dumpster down in the yard, pallets on the dock
    v.rect(124, 100, 154, 118, BLACK)
    v.rect(125, 101, 153, 117, GREEN)
    v.rect(125, 101, 153, 104, BLACK)
    v.hline(126, 152, 102, DGREY)
    v.hline(125, 153, 110, BLACK)

    def stuff(l):
        for y in range(146, 162, 4):
            l.rect(112, y, 140, y + 1, BLACK)
            l.hline(113, 139, y, BROWN)
            for x in (113, 125, 137):
                l.rect(x, y + 2, x + 2, y + 3, BLACK)
    piece(p, stuff, 162)
    return p


# ================================================================== views
def flat_cel(rows):
    return F.cel(rows)


def view_dog():
    """Murphy beside Eli (art/heroes' own poses): 0 sitting with his head
    down, facing Eli; 1 sitting, looking left at Mitchell."""
    return build_view([[kit.murphy_pose(3, 0)], [kit.murphy_pose(0, 0).mirrored()]],
                      "Murphy beside Eli")


def view_blanket():
    return build_view([[F.cel(F.FOLDED)], [F.cel(F.BLANKET)]], "Eli's blanket")


def woman_cels():
    """A woman hauling a loaded cart, walking left (the cart goes first)."""
    c = dict(H="n", T="m", t="M", L="b", S="k")
    draws = []
    for legs in ("a", "b", "c", "b"):
        def d(lay, legs=legs):
            w = F.side(legs, "out", **c)
            w[1] = "...kHHHHHkk.."                      # her hair tied back
            w[2] = "..kHHHHHHHHk."
            for j in range(17, 20):                     # a long coat
                w[j] = "..kTTTTTTTk.."
            w = [r[::-1] for r in F.norm(w)]            # she faces left
            F.put(lay, w, 37, 10)
            F.put(lay, [r[::-1] for r in F.norm(F.CART)], 20, 24)
            F.put(lay, [r[::-1] for r in F.norm(F.LOAD)], 20, 21)
        draws.append(d)
    cels, spot = kit.cel_of(draws)
    return cels


def view_people():
    call = F.front(F.CALL_UP, **F.CALLER)
    idle = F.front(None, **F.CALLER)
    look = F.front({4: ".kkFFFkFFk."}, **F.CALLER)
    return build_view([woman_cels(),
                       [F.cel(idle), F.cel(look), F.cel(call), F.cel(call), F.cel(idle),
                        F.cel(call), F.cel(call), F.cel(look)]],
                      "A woman with a cart; the man who keeps calling")


def fight_cels():
    """Two men and one cart. They pull; nobody lets go."""
    a = dict(H="k", T="r", t="R", L="d", S="k")
    b = dict(H="y", T="c", t="C", L="n", S="k")
    draws = []
    for k in range(2):
        def d(l, k=k):
            left = F.norm(F.side("a" if k == 0 else "c", "out", **a))
            right = [r[::-1] for r in F.norm(F.side("c" if k == 0 else "a", "out", **b))]
            dx = k * 2                               # the cart goes his way, then back
            F.put(l, F.norm(F.LOAD), 50 + dx, 68)
            F.put(l, F.norm(F.CART), 50 + dx, 71)
            l.rect(49 + dx, 71, 53 + dx, 73, 255)    # no handle: four hands on the rim
            F.put(l, left, 38 + dx, 60)
            F.put(l, right, 66 + dx, 60)
        draws.append(d)
    cels, spot = kit.cel_of(draws)
    return cels


def view_avenue():
    cop = F.front(F.COP_SWAP, **F.COP)

    def sw(extra):
        d = dict(F.COP_SWAP)
        d.update(extra)
        return F.cel(F.front(d, **F.COP))
    down = dict(F.COP_SWAP)
    idle = [F.cel(cop), F.cel(cop), F.cel(cop), sw(F.COP_BLINK), F.cel(cop), F.cel(cop)]
    talk = [F.cel(cop), sw(F.COP_TALK)]
    return build_view([idle, talk, fight_cels()], "The cop; the fight over a cart")


def view_things():
    cans = ["..kkkk.....",
            ".krrrrk.kkk",
            ".kwwwwkkyyyk",
            ".krrrrkkgggk",
            "..kkkk.kkkk"]
    food = ["kkkkkkk",
            "kyyyyyk",
            "kyrrryk",
            "kyrwryk",
            "kyyyyyk",
            "kyyyyyk",
            "kkkkkkk"]
    broom = ["..kk....",
             "..kyk...",
             "...kyk..",
             "...kyk..",
             "....kyk.",
             "....kyk.",
             "....kyk.",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             ".....kyk",
             "....kkykk",
             "...krrrrrk",
             "...kRRRRRk",
             "...kRkRkRk",
             "...kRkRkRk",
             "...kRkRkRk"]
    # the locker door swung open: the dark inside, a shelf, a bar of chocolate
    locker = ["kkkkkkkkkkk",
              "kkkkkkkCcck"] + ["kkkkkkkCcck"] * 10 + [
              "kllllllCcck",
              "kkkkkkkCcck",
              "kknnnnkCcck",
              "kknyynkCcck",
              "kknnnnkCcck"] + ["kkkkkkkCcck"] * 20 + [
              "kkkkkkkCcck",
              "kkkkkkkkkkk"]
    locker2 = [r.replace("nnnn", "kkkk").replace("nyyn", "kkkk") for r in locker]
    drawer = ["kkkkkkkkkkkkkk",
              "knnnnnnnnnnnnk",
              "kkkkkkkkkkkkkk",
              "kyyyyyyyyyyyyk",
              "kyyyyykkyyyyyk",
              "kkkkkkkkkkkkkk"]
    cup = ["kkkkkkkkkkkkkkkkkkkk",
           "kkkkkkkkkkkkkkkkkkkk"] + ["kkkkkkkkkkkkkkkkkkkk"] * 2 + [
           "kkkkkkkBkkkkkkkkkkkk",
           "kkkkkkBwBkkkkkkkkkkk",
           "kkkkkkBCBkkkkkkkkkkk",
           "kkkkkkBCBkkkkkkkkkkk",
           "kkkkkkBCBkkkkkkkkkkk",
           "kllllllllllllllllllk",
           "kkkkkkkkkkkkkkkkkkkk"]
    cup2 = [r.replace("B", "k").replace("w", "k").replace("C", "k") for r in cup]
    return build_view([[F.cel(cans)], [F.cel(food)], [F.cel(broom)],
                       [F.cel(locker), F.cel(locker2)], [F.cel(drawer)],
                       [F.cel(cup), F.cel(cup2)]], "Things of day 2")


def view_smoke():
    """0 a column over the roofs (dusk: dark), 1 a thin far one (day)."""
    big, _ = kit.cel_of([lambda l, k=k: smoke_col(l, 60, 120, 40, k, BLACK, DGREY)
                         for k in range(4)])
    far, _ = kit.cel_of([lambda l, k=k: smoke_col(l, 60, 120, 30, k, DGREY, LGREY, 0.18)
                         for k in range(4)])
    return build_view([big, far], "A column of smoke")


def build(out_dir, preview_dir=None):
    pics = {107: card_pic(), 7: gallery_pic(), 8: flat_pic(), 9: street_pic(),
            10: avenue_pic(), 11: market_pic(), 12: staff_pic(False), 112: staff_pic(True),
            13: dock_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2, with_pri=True)
    views = {20: view_dog(), 22: view_blanket(), 23: view_people(),
             24: view_avenue(), 25: view_things(), 26: view_smoke()}
    for n, d in views.items():
        open(f"{out_dir}/view/{n}.agiview", "wb").write(d)
