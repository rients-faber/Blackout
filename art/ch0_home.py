"""Blackout chapter 0: apartment 3A (the kitchen and living room: pics 103
lit at 06:12, 3 by day, 203 towards evening, 6 at night, 106 at first light)
and the bedroom with the bathroom (pics 4, 204). Everything is drawn once in
daylight colours; tone() turns a picture to dusk or night.
"""
import random
import numpy as np
from agi import *          # noqa: F401,F403
from kit import text

# ------------------------------------------------------------------ tones
DUSK = {WHITE: LGREY, LGREY: DGREY, YELLOW: BROWN, LCYAN: CYAN, CYAN: BLUE, LBLUE: BLUE,
        LRED: RED, LGREEN: GREEN, LMAGENTA: MAGENTA, BROWN: BROWN, DGREY: DGREY}
NIGHT = {WHITE: DGREY, LGREY: DGREY, YELLOW: DGREY, LCYAN: BLUE, CYAN: BLACK, LBLUE: BLUE,
         LRED: DGREY, RED: BLACK, LGREEN: DGREY, GREEN: BLACK, LMAGENTA: DGREY,
         MAGENTA: BLACK, BROWN: BLACK, DGREY: BLACK, BLUE: BLACK}


def tone(lay, table, x1=0, x2=159, keep=None):
    """Recolour the columns x1..x2 of a layer (keep: a boolean mask of
    pixels that stay as they are: lamps, a lit window)."""
    a = lay.a
    src = a.copy()
    for c1, c2 in table.items():
        m = src == c1
        m[:, :x1] = False
        m[:, x2 + 1:] = False
        if keep is not None:
            m &= ~keep
        a[m] = c2


def tone_cel(cel, table):
    c = Cel.__new__(Cel)
    c.w, c.h = cel.w, cel.h
    c.pix = [[table.get(p, p) if p is not None else None for p in row] for row in cel.pix]
    return c


def box(v, x1, y1, x2, y2, fill, edge=BLACK):
    v.rect(x1, y1, x2, y2, edge)
    if x2 - x1 > 1 and y2 - y1 > 1:
        v.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, fill)


# ------------------------------------------------------- the room's shape
TL, TR = (14, 36), (140, 36)       # the back wall's corners
FL = 108                           # the back wall's foot
WALK = 116                         # feet stay on or below this row
BOTTOM = 165
LEFT_FOOT = (0, 140)               # where the left wall's foot leaves the screen
RIGHT_FOOT = (159, 151)


def lwall_x(y):
    """x of the left wall's foot on floor row y."""
    return 14 - (y - FL) * 14 / (LEFT_FOOT[1] - FL)


def rwall_x(y):
    return 140 + (y - FL) * 19 / (RIGHT_FOOT[1] - FL)


def shell(p, wall=CYAN, floor=BROWN, ceiling=WHITE):
    """Ceiling, three walls and the floor of a room, with the control lines
    of the walls."""
    v = p.vis
    v.rect(0, 0, 159, 167, floor)
    v.poly([(0, 0), (159, 0), TR, TL], ceiling)                     # ceiling
    v.poly([(0, 0), TL, (14, FL), LEFT_FOOT], wall)                 # left wall
    v.poly([(159, 0), TR, (140, FL), RIGHT_FOOT], wall)             # right wall
    v.rect(TL[0], TL[1], TR[0], FL, wall)                           # back wall
    v.line(0, 0, *TL, BLACK)
    v.line(159, 0, *TR, BLACK)
    v.hline(TL[0], TR[0], TL[1], BLACK)
    v.vline(14, TL[1], FL, BLACK)
    v.vline(140, TR[1], FL, BLACK)
    # skirting boards and the shadow under the back wall
    v.hline(15, 139, FL - 1, WHITE)
    v.hline(15, 139, FL, BLACK)
    v.hline(15, 139, FL + 1, DGREY)
    v.line(14, FL, *LEFT_FOOT, BLACK)
    v.line(140, FL, *RIGHT_FOOT, BLACK)
    v.line(14, FL - 1, 0, LEFT_FOOT[1] - 2, WHITE)
    v.line(140, FL - 1, 159, RIGHT_FOOT[1] - 2, WHITE)


def barriers(p):
    """The control lines, drawn last: the back of the walking area, the two
    side walls' feet, the bottom."""
    c = p.pri
    c.hline(0, 159, WALK - 1, 0)
    c.line(14, FL, LEFT_FOOT[0], LEFT_FOOT[1], 0)
    c.line(13, FL, LEFT_FOOT[0], LEFT_FOOT[1] - 2, 0)
    c.line(140, FL, *RIGHT_FOOT, 0)
    c.line(141, FL, RIGHT_FOOT[0], RIGHT_FOOT[1] - 2, 0)
    c.hline(0, 159, BOTTOM + 1, 0)


def side_door(v, right, y1, y2, leaf, frame=WHITE, top=40):
    """A door in a side wall, seen at a slant: between the floor rows y1
    (far) and y2 (near). Returns its four corners (far-top, near-top,
    near-foot, far-foot)."""
    wx = rwall_x if right else lwall_x
    xa, xb = round(wx(y1)), round(wx(y2))
    # the lintel runs towards the same vanishing height as the wall's top
    ta = y1 - top
    tb = y2 - round(top * (1 + (y2 - y1) / 60))
    q = [(xa, ta), (xb, tb), (xb, y2 - 1), (xa, y1 - 1)]
    v.poly(q, frame)
    s = 1 if right else -1
    q2 = [(xa + s, ta + 2), (xb - s, tb + 3), (xb - s, y2 - 3), (xa + s, y1 - 2)]
    v.poly(q2, leaf)
    for a, b in zip(q, q[1:] + q[:1]):
        v.line(*a, *b, BLACK)
    return q2


# ---------------------------------------------------------------- outside
def night_window(v, x1, y1, x2, y2, lit=True, seed=3):
    """What a window shows before dawn: the block across the street."""
    v.rect(x1, y1, x2, y2, BLUE)
    rnd = random.Random(seed)
    top = y1 + (y2 - y1) // 4
    v.rect(x1, top, x2, y2, BLACK)
    for yy in range(top + 3, y2 - 1, 5):
        for xx in range(x1 + 1, x2 - 1, 4):
            if lit and rnd.random() < 0.55:
                v.rect(xx, yy, xx + 1, yy + 2, rnd.choice((YELLOW, YELLOW, WHITE, BROWN)))
    for _ in range(4):
        v.px(rnd.randrange(x1, x2 + 1), rnd.randrange(y1, top - 1), LGREY)


def day_window(v, x1, y1, x2, y2, sky=LCYAN, wall=LGREY, glass=BLUE, seed=3, glow=None):
    """The same block by day (or at dusk: sky and wall darker; glow = the
    colour of a fire behind the roofs)."""
    v.rect(x1, y1, x2, y2, sky)
    top = y1 + (y2 - y1) // 4
    if glow:
        v.rect(x1, top - 3, x2, top - 1, glow)
    v.rect(x1, top, x2, y2, wall)
    v.hline(x1, x2, top, BLACK)
    for yy in range(top + 3, y2 - 1, 5):
        for xx in range(x1 + 1, x2 - 1, 4):
            v.rect(xx, yy, xx + 1, yy + 2, glass)


def window(v, x1, y1, x2, y2, view):
    """A sash window in the back wall; view(v, x1, y1, x2, y2) paints what
    is seen through it."""
    box(v, x1 - 1, y1 - 1, x2 + 1, y2 + 1, WHITE)
    view(v, x1 + 1, y1 + 1, x2 - 1, y2 - 1)
    v.frame(x1, y1, x2, y2, BLACK)
    mid = (y1 + y2) // 2
    v.hline(x1 + 1, x2 - 1, mid, WHITE)
    v.vline((x1 + x2) // 2, y1 + 1, y2 - 1, WHITE)
    v.rect(x1 - 2, y2 + 2, x2 + 2, y2 + 3, BLACK)          # the sill
    v.hline(x1 - 1, x2 + 1, y2 + 2, WHITE)


# ============================================================ 3: kitchen + living
FRIDGE = (16, 31)
SINK = (33, 46)
TAP = (39, 85)
KWIN = (34, 50, 52, 82)            # the kitchen window (x1, y1, x2, y2)
PHONE = (48, 93)                   # the phone on the counter (object, bottom-left)
TOASTER = (50, 56)
COFFEE = (58, 65)
CUPB = (54, 67)                    # the wall cupboard (crackers)
DRAWER = (52, 64)                  # the drawer (flashlight)
STOVE = (69, 86)
CLOCK = (87, 91)
LWIN = (95, 50, 116, 84)           # the living room window
COUCH = (93, 119)
DESK = (122, 139)
MONITOR = (126, 78, 136, 90)
MOUSE = (136, 92)                  # object spots (bottom-left)
BOTTLE = (123, 92)
CHAIR = (124, 121)                 # the desk chair: left x, base row
BED_DOOR = (116, 134)              # the bedroom door in the left wall (floor rows)
FRONT_DOOR = (118, 142)            # the front door in the right wall (floor rows)
COUNTER_Y = 94                     # the worktop's top row


def fridge(v, open_=False):
    x1, x2 = FRIDGE
    box(v, x1, 76, x2, 113, WHITE)
    v.vline(x2 - 1, 77, 112, LGREY)                        # its shaded side
    v.hline(x1, x2, 88, BLACK)
    v.vline(x1 + 2, 80, 85, DGREY)                         # handles
    v.vline(x1 + 2, 92, 101, DGREY)
    v.rect(x1 + 6, 92, x1 + 9, 97, YELLOW)                 # a takeaway menu
    v.hline(x1 + 7, x1 + 8, 94, RED)
    v.rect(x1 + 11, 94, x1 + 12, 95, LRED)                 # a magnet
    v.px(x1 + 8, 100, LBLUE)
    v.rect(x1, 113, x2, 113, BLACK)


def fridge_open(l, yoghurt=True):
    """The fridge's main door swung open (an object over the picture)."""
    x1, x2 = FRIDGE
    box(l, x1, 88, x2, 113, LGREY)
    for yy in (96, 104):
        l.hline(x1 + 1, x2 - 1, yy, DGREY)
    l.rect(x1 + 2, 91, x1 + 3, 95, BROWN)                  # one beer
    l.px(x1 + 2, 90, BROWN)
    l.rect(x1 + 6, 93, x1 + 9, 95, YELLOW)                 # mustard
    if yoghurt:
        l.rect(x1 + 11, 93, x1 + 13, 95, WHITE)
        l.hline(x1 + 11, x1 + 13, 93, LBLUE)
    l.rect(x1 + 2, 99, x1 + 8, 103, WHITE)                 # the takeaway box
    l.hline(x1 + 2, x1 + 8, 99, RED)
    l.px(x1 + 11, 103, YELLOW)                             # half a lemon
    l.px(x1 + 12, 103, YELLOW)
    l.rect(x1 + 3, 108, x1 + 6, 111, GREEN)                # something that was lettuce
    # the door itself, edge on, swung out to the left
    box(l, x1 - 4, 88, x1, 115, WHITE)
    l.vline(x1 - 2, 92, 110, LGREY)


def counter(v):
    x1, x2 = 32, 68
    v.rect(x1, COUNTER_Y, x2, 113, BLACK)
    v.rect(x1, COUNTER_Y, x2, COUNTER_Y + 1, LGREY)        # the worktop
    v.hline(x1, x2, COUNTER_Y - 1, BLACK)
    v.hline(x1, x2, COUNTER_Y + 2, BLACK)
    # a row of drawers, then doors
    for a, b in ((33, 41), (43, 50), DRAWER, (66, 67)):
        v.rect(a, COUNTER_Y + 3, b, COUNTER_Y + 6, WHITE)
        if b - a > 3:
            v.hline((a + b) // 2 - 1, (a + b) // 2 + 1, COUNTER_Y + 5, DGREY)
    for a, b in ((33, 41), (43, 50), (52, 58), (60, 67)):
        v.rect(a, COUNTER_Y + 8, b, 112, WHITE)
        v.vline(b - 1, COUNTER_Y + 9, 111, LGREY)
        v.px(a + 1, COUNTER_Y + 12, DGREY)
    # the sink and its tap
    v.rect(SINK[0], COUNTER_Y, SINK[1], COUNTER_Y + 1, DGREY)
    v.hline(SINK[0] + 1, SINK[1] - 1, COUNTER_Y, WHITE)
    tx, ty = TAP
    v.vline(tx, ty, COUNTER_Y - 1, BLACK)
    v.vline(tx + 1, ty, COUNTER_Y - 1, LGREY)
    v.hline(tx - 3, tx + 1, ty, BLACK)
    v.hline(tx - 3, tx, ty + 1, LGREY)
    v.px(tx - 3, ty + 2, BLACK)
    v.px(tx + 3, COUNTER_Y - 2, RED)                       # hot and cold
    v.px(tx + 3, COUNTER_Y - 1, BLACK)
    # a mug and yesterday's dishes beside the sink
    v.rect(SINK[1] - 3, COUNTER_Y - 3, SINK[1] - 2, COUNTER_Y - 1, LRED)


def toaster(v, bread=True):
    x1, x2 = TOASTER
    y = COUNTER_Y - 1
    if bread:
        v.rect(x1 + 1, y - 8, x1 + 2, y - 6, BROWN)
        v.rect(x1 + 4, y - 8, x1 + 5, y - 6, BROWN)
        v.px(x1 + 1, y - 8, YELLOW)
        v.px(x1 + 4, y - 8, YELLOW)
    box(v, x1, y - 6, x2, y, LGREY)
    v.hline(x1 + 1, x2 - 1, y - 5, WHITE)
    v.px(x2 - 1, y - 2, BLACK)                             # the lever
    v.px(x2 - 1, y - 3, DGREY)


def coffee_machine(v, on=False):
    x1, x2 = COFFEE
    y = COUNTER_Y - 1
    box(v, x1, y - 12, x2, y, DGREY)
    v.rect(x1 + 1, y - 11, x2 - 1, y - 9, BLACK)
    v.rect(x1 + 1, y - 7, x2 - 3, y - 1, BLACK)            # the bay
    v.rect(x1 + 2, y - 5, x2 - 3, y - 1, LGREY)            # the pot
    v.rect(x1 + 2, y - (4 if on else 2), x2 - 3, y - 1, BROWN)   # coffee: full / a splash
    v.hline(x1 + 2, x2 - 3, y - 6, BLACK)
    v.px(x2 - 1, y - 8, LRED if on else RED)               # the light


def stove(v, on=False, egg=True):
    x1, x2 = STOVE
    box(v, x1, COUNTER_Y - 15, x2, COUNTER_Y - 2, WHITE)   # the panel at the back
    v.rect(x1 + 1, COUNTER_Y - 14, x2 - 1, COUNTER_Y - 8, BLACK)
    if on:
        clock_digits(v, x1 + 2, COUNTER_Y - 14, LGREEN)
    box(v, x1, COUNTER_Y - 1, x2, 113, WHITE)
    v.rect(x1 + 1, COUNTER_Y, x2 - 1, COUNTER_Y + 1, DGREY)   # the hob
    v.hline(x1 + 2, x1 + 7, COUNTER_Y + 1, LRED if on else BLACK)   # the plates
    v.hline(x1 + 10, x1 + 15, COUNTER_Y + 1, BLACK)
    for i in range(4):                                     # knobs
        v.px(x1 + 3 + i * 4, COUNTER_Y + 4, BLACK)
    box(v, x1 + 2, COUNTER_Y + 7, x2 - 2, 111, BLACK)      # the oven door
    v.rect(x1 + 4, COUNTER_Y + 9, x2 - 4, 109, DGREY)
    v.hline(x1 + 3, x2 - 3, COUNTER_Y + 7, LGREY)
    # the pan with the egg, on the left plate; the kettle on the right one
    py = COUNTER_Y
    v.hline(x1 + 1, x1 + 8, py, BLACK)
    v.hline(x1 + 1, x1 + 8, py - 1, BLACK)
    v.hline(x1 - 3, x1, py - 1, BLACK)                     # its handle
    if egg:
        v.hline(x1 + 3, x1 + 6, py - 2, WHITE)
        v.px(x1 + 4, py - 2, YELLOW)
    kx = x1 + 10
    v.rect(kx, py - 5, kx + 5, py, BLACK)
    v.rect(kx + 1, py - 4, kx + 4, py - 1, LGREY)
    v.px(kx + 1, py - 4, WHITE)
    v.hline(kx + 1, kx + 4, py - 6, BLACK)
    v.px(kx + 6, py - 4, BLACK)


def clock_digits(v, x, y, c):
    """06:12 in seven narrow rows (the stove's clock)."""
    rows = ["### ###   # ###",
            "# # #   # #   #",
            "# # ###   # ###",
            "# # # # # # #  ",
            "### ###   # ###"]
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch == "#":
                v.px(x + i, y + 1 + j, c)


def cupboards(v, lit=False):
    box(v, FRIDGE[0], 50, FRIDGE[1], 66, WHITE)            # over the fridge
    v.vline(23, 51, 65, BLACK)
    v.px(22, 62, DGREY)
    v.px(24, 62, DGREY)
    x1, x2 = CUPB
    box(v, x1, 50, x2, 69, WHITE)
    v.vline((x1 + x2) // 2, 51, 68, BLACK)
    v.vline(x2 - 1, 51, 68, LGREY)
    v.px((x1 + x2) // 2 - 1, 65, DGREY)
    v.px((x1 + x2) // 2 + 1, 65, DGREY)
    # the strip light under it: the light over the counter
    v.rect(x1, 70, x2, 71, BLACK)
    v.hline(x1 + 1, x2 - 1, 70, YELLOW if lit else LGREY)
    # the hood over the stove
    v.poly([(STOVE[0] + 4, 60), (STOVE[1] - 4, 60), (STOVE[1], 68), (STOVE[0], 68)], LGREY)
    v.line(STOVE[0] + 4, 60, STOVE[0], 68, BLACK)
    v.line(STOVE[1] - 4, 60, STOVE[1], 68, BLACK)
    v.hline(STOVE[0], STOVE[1], 69, BLACK)
    v.hline(STOVE[0] + 4, STOVE[1] - 4, 59, BLACK)
    v.rect(STOVE[0] + 6, 37, STOVE[1] - 6, 58, LGREY)
    v.vline(STOVE[0] + 5, 37, 59, BLACK)
    v.vline(STOVE[1] - 5, 37, 59, BLACK)


def cupboard_open(l, crackers=True):
    x1, x2 = CUPB
    box(l, x1, 50, x2, 69, DGREY)
    l.hline(x1 + 1, x2 - 1, 60, BLACK)
    l.rect(x1 + 2, 55, x1 + 3, 59, WHITE)                  # two mugs, a jar
    l.rect(x1 + 6, 56, x1 + 7, 59, LBLUE)
    l.rect(x1 + 10, 54, x1 + 11, 59, BROWN)
    if crackers:
        l.rect(x1 + 2, 62, x1 + 7, 68, YELLOW)
        l.hline(x1 + 2, x1 + 7, 64, RED)
    l.rect(x1 + 10, 65, x1 + 11, 68, RED)                  # one can of something
    box(l, x1 - 4, 49, x1, 70, WHITE)                      # the doors, edge on
    box(l, x2, 49, x2 + 4, 70, WHITE)


def drawer_open(l, torch=True):
    a, b = DRAWER
    box(l, a - 1, COUNTER_Y + 3, b + 1, COUNTER_Y + 9, WHITE)
    l.rect(a, COUNTER_Y + 3, b, COUNTER_Y + 5, DGREY)
    if torch:
        l.hline(a + 2, a + 7, COUNTER_Y + 4, YELLOW)
        l.px(a + 8, COUNTER_Y + 4, WHITE)
    l.px(b - 2, COUNTER_Y + 4, LGREY)
    l.hline((a + b) // 2 - 1, (a + b) // 2 + 1, COUNTER_Y + 7, DGREY)


def wall_clock(v):
    x1, x2 = CLOCK
    v.rect(x1 + 1, 56, x2 - 1, 64, BLACK)
    v.rect(x1, 58, x2, 62, BLACK)
    v.rect(x1 + 1, 58, x2 - 1, 62, WHITE)
    v.rect(x1 + 2, 57, x2 - 2, 63, WHITE)
    v.vline(x1 + 2, 60, 62, BLACK)                         # ten past six, more or less
    v.px(x1 + 3, 59, RED)
    v.rect(x1 + 1, 82, x1 + 3, 86, BLACK)                  # the light switch below it
    v.rect(x1 + 2, 83, x1 + 2, 85, WHITE)


def couch(v):
    x1, x2 = COUCH
    v.rect(x1, 90, x2, 113, BLACK)
    v.rect(x1 + 1, 91, x2 - 1, 101, RED)                   # the back
    v.hline(x1 + 1, x2 - 1, 91, LRED)
    v.vline((x1 + x2) // 2, 92, 101, BLACK)
    v.rect(x1 + 1, 103, x2 - 1, 107, RED)                  # the seat
    v.hline(x1 + 4, x2 - 4, 103, LRED)
    v.vline((x1 + x2) // 2, 103, 107, BLACK)
    v.rect(x1 + 1, 109, x2 - 1, 112, RED)
    v.rect(x1 + 1, 97, x1 + 3, 112, RED)                   # the arms
    v.rect(x2 - 3, 97, x2 - 1, 112, RED)
    v.hline(x1 + 1, x1 + 3, 97, LRED)
    v.hline(x2 - 3, x2 - 1, 97, LRED)
    v.vline(x1 + 4, 98, 112, BLACK)
    v.vline(x2 - 4, 98, 112, BLACK)
    v.rect(x1 + 6, 98, x1 + 10, 102, YELLOW)               # a cushion
    v.frame(x1 + 5, 97, x1 + 11, 103, BLACK)
    v.rect(x2 - 12, 100, x2 - 7, 102, DGREY)               # the game controller
    v.px(x2 - 11, 101, LRED)
    v.px(x2 - 8, 101, LGREEN)


def desk(v, screen=None):
    x1, x2 = DESK
    v.rect(x1, 93, x2, 95, BLACK)
    v.hline(x1, x2, 93, BROWN)
    v.hline(x1 + 1, x2 - 1, 94, YELLOW)
    v.rect(x1 + 1, 96, x1 + 2, 113, BLACK)                 # legs
    v.rect(x2 - 2, 96, x2 - 1, 113, BLACK)
    box(v, x2 - 8, 98, x2 - 3, 113, DGREY)                 # the tower under it
    v.px(x2 - 6, 100, LGREEN if screen else BLACK)
    v.hline(x2 - 7, x2 - 4, 103, BLACK)
    mx1, my1, mx2, my2 = MONITOR
    box(v, mx1, my1, mx2, my2 - 2, DGREY)
    v.rect(mx1 + 1, my1 + 1, mx2 - 1, my2 - 3, BLACK)
    if screen:                                             # the game, paused
        v.rect(mx1 + 1, my1 + 1, mx2 - 1, my2 - 3, BLUE)
        v.rect(mx1 + 1, my2 - 5, mx2 - 1, my2 - 3, GREEN)
        v.px(mx1 + 3, my1 + 3, WHITE)
        v.px(mx2 - 3, my1 + 2, YELLOW)
        v.hline(mx1 + 3, mx2 - 3, my1 + 5, WHITE)
    else:
        v.px(mx1 + 2, my1 + 2, DGREY)
    v.rect((mx1 + mx2) // 2, my2 - 1, (mx1 + mx2) // 2 + 1, my2, BLACK)
    v.hline(mx1 + 2, mx2 - 2, my2 + 1, BLACK)
    v.hline(mx1, mx2 - 2, my2 + 2, LGREY)                  # the keyboard


def chair(p):
    """The desk chair, from behind: free-standing, solid."""
    x, y = CHAIR
    lay = Layer(255)
    lay.rect(x + 1, y - 25, x + 9, y - 8, BLACK)
    lay.rect(x + 2, y - 24, x + 8, y - 9, DGREY)
    lay.vline(x + 3, y - 23, y - 10, RED)
    lay.vline(x + 7, y - 23, y - 10, RED)
    lay.rect(x, y - 13, x, y - 9, BLACK)                   # arm rests
    lay.rect(x + 10, y - 13, x + 10, y - 9, BLACK)
    lay.rect(x + 1, y - 8, x + 9, y - 6, BLACK)            # the seat
    lay.vline(x + 5, y - 5, y - 2, BLACK)
    lay.hline(x + 1, x + 9, y - 1, BLACK)
    lay.px(x + 1, y, DGREY)
    lay.px(x + 5, y, DGREY)
    lay.px(x + 9, y, DGREY)
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    p.pri.a[m] = band(y)
    p.pri.rect(x, y - 3, x + 10, y, 0)


def poster(v, x1, y1, x2, y2):
    """A science fiction poster: a rocket leaving a ringed planet."""
    box(v, x1, y1, x2, y2, BLACK)
    v.ellipse(x1 + 5, y2 - 5, 3, 4, MAGENTA)
    v.hline(x1 + 1, x1 + 9, y2 - 5, LMAGENTA)
    v.line(x2 - 3, y1 + 3, x2 - 6, y1 + 9, WHITE)
    v.line(x2 - 4, y1 + 3, x2 - 7, y1 + 9, LGREY)
    v.px(x2 - 3, y1 + 2, RED)
    v.px(x2 - 7, y1 + 10, YELLOW)
    v.px(x2 - 8, y1 + 12, YELLOW)
    for xx, yy in ((x1 + 2, y1 + 2), (x1 + 6, y1 + 5), (x2 - 2, y2 - 3), (x1 + 3, y1 + 8)):
        v.px(xx, yy, WHITE)


def shelf(v, x1, x2, y):
    """A shelf of game boxes."""
    v.hline(x1, x2, y, BLACK)
    v.hline(x1, x2, y + 1, BROWN)
    cols = (RED, LBLUE, YELLOW, GREEN, LMAGENTA, WHITE, LRED, CYAN)
    x = x1 + 1
    i = 0
    while x < x2 - 1:
        h = 5 + (i * 7) % 3
        v.vline(x, y - h, y - 1, cols[i % len(cols)])
        if i % 3 == 0:
            v.vline(x + 1, y - h, y - 1, cols[(i + 3) % len(cols)])
            x += 1
        x += 2 if i % 4 else 1
        i += 1


def litter(v):
    """Flat things on the floor (walked over): a pizza box, a sock, a can."""
    v.poly([(96, 122), (107, 122), (109, 126), (94, 126)], WHITE)
    v.line(96, 122, 94, 126, BLACK)
    v.line(107, 122, 109, 126, BLACK)
    v.hline(94, 109, 127, BLACK)
    v.hline(96, 107, 121, BLACK)
    v.rect(100, 123, 102, 124, RED)
    v.hline(113, 116, 124, LGREY)                          # a can on its side
    v.hline(113, 116, 125, DGREY)
    v.hline(78, 81, 131, WHITE)                            # a sock
    v.px(81, 130, WHITE)
    v.hline(78, 79, 132, DGREY)


def rug(v):
    """A rug in front of the couch (flat: walked over)."""
    q = [(88, 119), (124, 119), (130, 134), (82, 134)]
    v.poly(q, GREEN)
    v.poly([(91, 121), (121, 121), (125, 132), (87, 132)], LGREEN)
    v.poly([(94, 123), (118, 123), (121, 130), (91, 130)], GREEN)
    for a, b in zip(q, q[1:] + q[:1]):
        v.line(*a, *b, BLACK)


TABLE = (24, 58, 152)              # the table in front: x1, x2, the feet's row


def table(p):
    """The table in the foreground, with what a week leaves on it: solid."""
    x1, x2, y = TABLE
    lay = Layer(255)
    lay.poly([(x1 + 3, y - 17), (x2 - 3, y - 17), (x2, y - 12), (x1, y - 12)], YELLOW)
    lay.line(x1 + 3, y - 17, x1, y - 12, BLACK)
    lay.line(x2 - 3, y - 17, x2, y - 12, BLACK)
    lay.hline(x1 + 3, x2 - 3, y - 18, BLACK)
    lay.rect(x1, y - 11, x2, y - 9, BLACK)
    lay.hline(x1 + 1, x2 - 1, y - 10, BROWN)
    for lx in (x1 + 1, x2 - 3):
        lay.rect(lx, y - 8, lx + 2, y, BLACK)
        lay.vline(lx + 1, y - 8, y - 1, BROWN)
    for lx in (x1 + 5, x2 - 7):                            # the far legs
        lay.rect(lx, y - 8, lx + 1, y - 4, BLACK)
    # bottles, a bowl, the mail
    for bx in (x1 + 7, x1 + 10):
        lay.rect(bx, y - 22, bx + 1, y - 15, BLACK)
        lay.vline(bx, y - 20, y - 15, BROWN)
        lay.px(bx, y - 23, BLACK)
    lay.hline(x1 + 16, x1 + 21, y - 16, BLACK)
    lay.hline(x1 + 15, x1 + 22, y - 17, WHITE)
    lay.hline(x1 + 15, x1 + 22, y - 18, BLACK)
    lay.rect(x2 - 11, y - 16, x2 - 6, y - 14, WHITE)
    lay.hline(x2 - 11, x2 - 6, y - 13, BLACK)
    lay.px(x2 - 7, y - 16, RED)
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    p.pri.a[m] = band(y)
    p.pri.rect(x1, y - 5, x2, y, 0)


def pendant(v, x, on):
    v.vline(x, 14, 30, BLACK)
    v.poly([(x - 4, 36), (x + 4, 36), (x + 2, 30), (x - 2, 30)], BLACK)
    v.hline(x - 3, x + 3, 37, YELLOW if on else LGREY)
    v.hline(x - 4, x + 4, 38, BLACK)


def apartment(mode="day", items=True, chain=True):
    """Pic of room 3. mode: 'lit' (06:12, the lamp on, night outside),
    'dark' (the same moment, the power gone), 'day', 'eve', 'night' (a fire
    glows outside), 'dawn'."""
    p = Picture()
    v = p.vis
    lit = mode == "lit"
    shell(p, ceiling=BLUE if mode in ("dark", "night") else WHITE)
    rug(v)
    # the kitchen's tiles behind the counter
    v.rect(32, 72, 86, COUNTER_Y - 1, WHITE)
    for xx in range(38, 86, 6):
        v.vline(xx, 72, COUNTER_Y - 1, LGREY)
    v.hline(32, 86, 82, LGREY)
    v.hline(32, 86, 71, BLACK)
    views = {
        "lit": lambda *a: night_window(*a, lit=True),
        "dark": lambda *a: night_window(*a, lit=False),
        "day": day_window,
        "eve": lambda *a: day_window(*a, sky=LMAGENTA, wall=DGREY, glass=BLACK, glow=LRED),
        "night": lambda *a: day_window(*a, sky=BLACK, wall=BLACK, glass=BLACK, glow=RED),
        "dawn": lambda *a: day_window(*a, sky=LBLUE, wall=DGREY, glass=BLACK),
    }[mode]
    window(v, *KWIN, views)
    window(v, *LWIN, views)
    cupboards(v, lit)
    fridge(v)
    counter(v)
    toaster(v)
    coffee_machine(v, on=lit)
    stove(v, on=lit)
    wall_clock(v)
    couch(v)
    desk(v, screen=lit)
    poster(v, 123, 40, 138, 62)
    shelf(v, 122, 139, 72)
    pendant(v, 106, lit)
    table(p)
    litter(v)
    # the doors in the side walls
    side_door(v, False, *BED_DOOR, BLACK)
    q = side_door(v, True, *FRONT_DOOR, BROWN)
    (xa, ta), (xb, tb), (xb2, yb), (xa2, ya) = q
    v.px(xb - 2, (tb + yb) // 2 + 2, YELLOW)               # the knob
    v.px(xb - 2, (tb + yb) // 2 + 3, BLACK)
    v.px((xa + xb) // 2, (ta + tb) // 2 + 12, BLACK)       # the spyhole
    if chain:
        cy = (tb + yb) // 2 - 4
        v.line(xb - 1, cy, xb + 3, cy + 2, LGREY)
        v.px(xb + 4, cy + 2, BLACK)
    chair(p)
    # what the light does
    if lit:
        # the pool of light on the tiles under the strip
        for xx in range(CUPB[0] - 2, CUPB[1] + 3):
            for yy in range(72, 76):
                if v.a[yy, xx] == WHITE and abs(xx - (CUPB[0] + CUPB[1]) // 2) < 9 - (yy - 72):
                    v.a[yy, xx] = YELLOW
    elif mode in ("dark", "night"):
        keep = np.zeros((H, W), dtype=bool)
        for wx1, wy1, wx2, wy2 in (KWIN, LWIN):
            keep[wy1:wy2 + 1, wx1:wx2 + 1] = True
        tone(v, NIGHT, keep=keep)
        v.a[keep & (v.a == WHITE)] = DGREY
        moonlight(v, KWIN, BLUE)
        moonlight(v, LWIN, BLUE if mode == "dark" else RED)
    elif mode in ("eve", "dawn"):
        keep = np.zeros((H, W), dtype=bool)
        for wx1, wy1, wx2, wy2 in (KWIN, LWIN):
            keep[wy1 + 1:wy2, wx1 + 1:wx2] = True
        tone(v, DUSK, keep=keep)
        v.a[keep & (v.a == WHITE)] = LGREY
    barriers(p)
    return p


def moonlight(v, win, c):
    """The faint light a window throws on the floor of a dark room."""
    x1, _, x2, _ = win
    for y in range(120, 138):
        k = (y - 120) // 3
        for x in range(x1 - 2 - k, x2 + 3 + k):
            if v.a[y, x] == BLACK and (x + y) % 2 == 0 and 0 <= x < W:
                v.a[y, x] = c


# ============================================================ 4: bedroom + bathroom
BED = (18, 56)
SHELF4 = (22, 52, 78)              # x1, x2, y of the shelf over the bed
RADIO = (40, 77)                   # the radio on it (object, bottom-left)
CLOSET = (62, 88)
STUB = (92, 101, 130)              # the wall between bedroom and bathroom: x1, x2, foot
BASIN = (105, 117)
CABINET = (104, 62, 118, 80)       # the mirror cabinet
TOILET = (124, 135)


def bed(v):
    x1, x2 = BED
    box(v, x1, 84, x1 + 3, 113, BROWN)                     # the headboard
    v.rect(x1 + 4, 100, x2, 113, BLACK)
    v.rect(x1 + 4, 101, x2 - 1, 105, WHITE)                # the mattress
    v.rect(x1 + 5, 97, x1 + 13, 101, BLACK)                # the pillow, dented
    v.rect(x1 + 6, 98, x1 + 12, 100, WHITE)
    v.px(x1 + 9, 98, LGREY)
    # the blanket, kicked half off
    v.poly([(x1 + 16, 99), (x2, 100), (x2, 112), (x1 + 22, 112), (x1 + 14, 104)], LBLUE)
    v.line(x1 + 16, 99, x2, 100, BLACK)
    v.line(x1 + 16, 99, x1 + 14, 104, BLACK)
    v.line(x1 + 14, 104, x1 + 22, 112, BLACK)
    v.line(x1 + 20, 102, x1 + 26, 110, BLUE)
    v.line(x1 + 28, 101, x1 + 31, 111, BLUE)
    v.rect(x1 + 4, 106, x1 + 15, 112, BROWN)               # the bed's side
    v.hline(x1 + 4, x2, 113, BLACK)
    v.vline(x2, 100, 113, BLACK)


def closet(v):
    x1, x2 = CLOSET
    box(v, x1, 62, x2, 113, BROWN)
    mid = (x1 + x2) // 2
    v.vline(mid, 63, 112, BLACK)
    v.vline(x1 + 1, 63, 112, YELLOW)
    v.vline(mid + 1, 63, 112, YELLOW)
    v.px(mid - 2, 90, BLACK)
    v.px(mid + 3, 90, BLACK)
    v.hline(x1 - 1, x2 + 1, 61, BLACK)


def closet_open(l, pack=True, clothes=True):
    x1, x2 = CLOSET
    box(l, x1, 62, x2, 113, BLACK)
    l.hline(x1 + 1, x2 - 1, 67, DGREY)                     # the rail
    cols = [LBLUE, WHITE, RED, LGREY, GREEN, WHITE]
    for i, c in enumerate(cols):
        xx = x1 + 3 + i * 4
        if clothes or i not in (2, 3):
            l.rect(xx, 68, xx + 2, 84 + (i * 5) % 7, c)
            l.px(xx + 1, 67, LGREY)
    l.hline(x1 + 1, x2 - 1, 100, DGREY)                    # a shelf low down
    l.rect(x1 + 2, 96, x1 + 9, 99, LGREY)                  # folded things
    l.hline(x1 + 2, x1 + 9, 97, DGREY)
    l.rect(x2 - 8, 105, x2 - 3, 112, BROWN)                # a shoe box
    if pack:                                               # the old backpack
        l.rect(x1 + 3, 103, x1 + 11, 112, BLACK)
        l.rect(x1 + 4, 104, x1 + 10, 111, GREEN)
        l.rect(x1 + 5, 107, x1 + 9, 110, BROWN)
        l.hline(x1 + 5, x1 + 9, 104, LGREEN)
    box(l, x1 - 5, 61, x1, 115, BROWN)                     # the doors, edge on
    box(l, x2, 61, x2 + 5, 115, BROWN)
    l.vline(x1 - 3, 63, 113, YELLOW)
    l.vline(x2 + 2, 63, 113, YELLOW)


def bathroom(v):
    x1 = STUB[1] + 1
    v.rect(x1, 37, 139, FL - 2, WHITE)
    for xx in range(x1 + 5, 140, 8):
        v.vline(xx, 37, FL - 2, LCYAN)
    for yy in range(46, FL - 2, 10):
        v.hline(x1, 139, yy, LCYAN)
    v.hline(x1, 139, 86, CYAN)                             # a border row of tiles
    # basin on a pedestal, mirror cabinet over it
    b1, b2 = BASIN
    v.poly([(b1, 94), (b2, 94), (b2 - 2, 99), (b1 + 2, 99)], WHITE)
    v.line(b1, 94, b1 + 2, 99, BLACK)
    v.line(b2, 94, b2 - 2, 99, BLACK)
    v.hline(b1, b2, 93, BLACK)
    v.hline(b1 + 2, b2 - 2, 100, BLACK)
    box(v, b1 + 4, 100, b2 - 4, 113, WHITE)
    v.vline(b2 - 5, 101, 112, LGREY)
    v.vline((b1 + b2) // 2, 88, 92, BLACK)                 # the tap
    v.hline((b1 + b2) // 2 - 2, (b1 + b2) // 2, 88, BLACK)
    v.px(b2 - 2, 92, LRED)                                 # a toothbrush in a cup
    v.vline(b2 - 2, 89, 91, LGREEN)
    c1, cy1, c2, cy2 = CABINET
    box(v, c1, cy1, c2, cy2, LCYAN)
    v.line(c1 + 3, cy2 - 3, c1 + 7, cy1 + 3, WHITE)
    v.line(c1 + 5, cy2 - 3, c1 + 9, cy1 + 3, WHITE)
    v.vline((c1 + c2) // 2, cy1 + 1, cy2 - 1, BLACK)
    # the toilet
    t1, t2 = TOILET
    box(v, t1 + 1, 86, t2 - 1, 98, WHITE)
    v.vline(t2 - 2, 87, 97, LGREY)
    v.px(t1 + 3, 88, DGREY)
    box(v, t1, 99, t2, 102, WHITE)
    v.poly([(t1 + 1, 103), (t2 - 1, 103), (t2 - 3, 113), (t1 + 3, 113)], WHITE)
    v.line(t1 + 1, 103, t1 + 3, 113, BLACK)
    v.line(t2 - 1, 103, t2 - 3, 113, BLACK)
    v.hline(t1 + 3, t2 - 3, 113, BLACK)
    # a towel on a hook, the roll
    v.rect(137, 78, 139, 92, LRED)
    v.vline(136, 78, 92, BLACK)
    v.px(138, 77, BLACK)
    v.rect(120, 92, 122, 94, WHITE)
    v.frame(119, 91, 123, 95, BLACK)
    # the bath mat (flat)
    v.poly([(104, 119), (122, 119), (125, 126), (102, 126)], LBLUE)
    v.hline(104, 122, 118, BLACK)
    v.hline(102, 125, 127, BLACK)
    v.line(104, 119, 102, 126, BLACK)
    v.line(122, 119, 125, 126, BLACK)


def cabinet_open(l, kit=True):
    c1, cy1, c2, cy2 = CABINET
    box(l, c1, cy1, c2, cy2, WHITE)
    l.hline(c1 + 1, c2 - 1, (cy1 + cy2) // 2, LGREY)
    l.rect(c1 + 2, cy1 + 4, c1 + 3, cy1 + 8, LBLUE)        # aftershave, pills
    l.rect(c1 + 6, cy1 + 5, c1 + 7, cy1 + 8, YELLOW)
    l.px(c1 + 10, cy1 + 8, LRED)
    if kit:
        l.rect(c1 + 2, cy2 - 6, c1 + 9, cy2 - 1, RED)
        l.vline(c1 + 5, cy2 - 5, cy2 - 2, WHITE)
        l.hline(c1 + 4, c1 + 7, cy2 - 4, WHITE)
        l.vline(c1 + 6, cy2 - 5, cy2 - 2, WHITE)
    l.px(c2 - 3, cy2 - 2, LGREY)
    box(l, c1 - 4, cy1 - 1, c1, cy2 + 1, LCYAN)            # the mirror doors, edge on
    box(l, c2, cy1 - 1, c2 + 4, cy2 + 1, LCYAN)


def radio(l, x=None, y=None):
    """The old portable radio (an object on the shelf)."""
    x, y = (x, y) if x is not None else RADIO
    l.rect(x, y - 6, x + 9, y, BLACK)
    l.rect(x + 1, y - 5, x + 8, y - 1, LGREY)
    l.rect(x + 1, y - 5, x + 4, y - 1, DGREY)              # the speaker
    l.hline(x + 6, x + 8, y - 4, WHITE)                    # the dial
    l.px(x + 7, y - 2, RED)
    l.line(x + 8, y - 7, x + 11, y - 12, LGREY)            # the aerial
    l.hline(x + 2, x + 6, y - 7, BLACK)                    # the handle


def stub(p):
    """The wall between bedroom and bathroom comes towards us: we see its end."""
    x1, x2, y = STUB
    top = 36 - round((y - FL) * 36 / 32)
    lay = Layer(255)
    lay.rect(x1, top, x2, y, BLACK)
    lay.rect(x1 + 1, top + 1, x2 - 1, y - 3, CYAN)
    lay.vline(x2 - 1, top + 1, y - 3, BLUE)                # its shaded edge
    lay.rect(x1 + 1, y - 2, x2 - 1, y - 1, WHITE)
    lay.rect(x1 + 4, y - 48, x1 + 6, y - 44, BLACK)        # a light switch
    lay.px(x1 + 5, y - 46, WHITE)
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    p.pri.a[m] = band(y)
    # where it stands on the back wall, and its side running back
    v = p.vis
    v.line(x1, top, x1 - 2, 36, BLACK)
    v.line(x2, top, x2 - 4, 36, BLACK)
    p.pri.rect(x1, WALK, x2, y, 0)


def bedroom(mode="day"):
    p = Picture()
    v = p.vis
    shell(p)
    bathroom(v)
    bed(v)
    closet(v)
    x1, x2, y = SHELF4
    v.hline(x1, x2, y, BLACK)
    v.hline(x1, x2, y + 1, BROWN)
    v.px(x1 + 2, y + 2, BLACK)
    v.px(x2 - 2, y + 2, BLACK)
    for i, c in enumerate((RED, WHITE, GREEN, YELLOW, LMAGENTA)):       # paperbacks
        v.vline(x1 + 2 + i * 2, y - 7 + (i % 2), y - 1, c)
    v.rect(x2 - 5, y - 6, x2 - 3, y - 1, YELLOW)           # a bowling trophy, third place
    v.px(x2 - 4, y - 7, YELLOW)
    v.hline(x2 - 6, x2 - 2, y - 1, BLACK)
    poster(v, 20, 42, 35, 64)
    # blinds, closed
    box(v, 40, 44, 56, 68, WHITE)
    for yy in range(46, 68, 2):
        v.hline(41, 55, yy, LGREY)
    v.vline(57, 45, 60, LGREY)
    # clothes on the floor (flat), slippers' usual place
    v.poly([(30, 138), (44, 136), (50, 141), (38, 145), (28, 143)], LGREY)
    v.line(30, 138, 44, 136, BLACK)
    v.line(44, 136, 50, 141, BLACK)
    v.line(50, 141, 38, 145, BLACK)
    v.line(38, 145, 28, 143, BLACK)
    v.line(28, 143, 30, 138, BLACK)
    v.line(34, 140, 44, 139, DGREY)
    v.rect(60, 150, 66, 152, RED)                          # a T-shirt
    v.hline(59, 67, 153, BLACK)
    pendant(v, 54, False)
    stub(p)
    if mode == "eve":
        tone(v, DUSK)
    barriers(p)
    p.pri.rect(STUB[0], WALK, STUB[1], STUB[2], 0)
    return p
