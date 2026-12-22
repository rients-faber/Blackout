"""PIC 3: Stanley's sleeping cabin, a cutaway of the back of the ship.

The tube is rounded off at the back (left, with the engine) and runs on to
the right towards the bathroom. Inside: the cryo chamber, a window, a table
with the fishbowl, and a front row of clutter that Stanley walks behind.
"""

import math

from agi import *
from cutaway import back_wall, doorway, hull, outline_rect, rust_drip, space

HULL_T, HULL_B = 50, 136
IN_L, IN_R = 22, 150
CEIL, WALL_B, FLOOR_F = 60, 106, 125

POD_X1, POD_X2, POD_TOP = 26, 48, 64
WINDOW = (64, 68, 96, 93)
TABLE = (99, WALL_B)
BASKET = (70, 124)
CHAIR = (98, 124)
PLANT = (126, 124)


def cryo_pod(p):
    v = p.vis
    x1, x2, top, bot = POD_X1, POD_X2, POD_TOP, WALL_B
    v.rect(x1 - 1, top + 3, x2 + 1, bot, BLACK)
    v.rect(x1 + 1, top - 1, x2 - 1, top + 3, BLACK)
    v.rect(x1, top + 4, x2, bot - 1, LGREY)
    v.rect(x1 + 2, top, x2 - 2, top + 4, LGREY)
    v.vline(x1, top + 4, bot - 1, WHITE)
    v.hline(x1 + 2, x2 - 2, top, WHITE)
    v.vline(x2, top + 4, bot - 1, DGREY)
    v.rect(x1 + 4, top + 7, x2 - 4, bot - 4, BLACK)     # glass recess
    v.rect(x1, bot - 3, x2, bot - 1, DGREY)
    for x in range(x1 + 2, x2 - 1, 4):
        v.px(x, bot - 2, LCYAN)
    for x in range(x1 + 6, x2 - 5, 3):                  # little status lights
        v.px(x, top + 3, LGREEN if x % 2 else RED)
    # side control panel with the EMERGENCY THAW button
    outline_rect(v, x2 + 1, 78, x2 + 6, 94, LGREY)
    v.rect(x2 + 3, 84, x2 + 4, 86, RED)
    v.hline(x2 + 2, x2 + 5, 81, YELLOW)
    v.hline(x2 + 2, x2 + 5, 90, YELLOW)


POD2_X1, POD2_X2 = 114, 136


def cryo_pod2(p):
    """The second cryo chamber: open, empty, and has been for a long time."""
    v = p.vis
    x1, x2, top, bot = POD2_X1, POD2_X2, POD_TOP, WALL_B
    v.rect(x1 - 1, top + 3, x2 + 1, bot, BLACK)
    v.rect(x1 + 1, top - 1, x2 - 1, top + 3, BLACK)
    v.rect(x1, top + 4, x2, bot - 1, LGREY)
    v.rect(x1 + 2, top, x2 - 2, top + 4, LGREY)
    v.vline(x1, top + 4, bot - 1, WHITE)
    v.hline(x1 + 2, x2 - 2, top, WHITE)
    v.vline(x2, top + 4, bot - 1, DGREY)
    # the empty inside: a little frost left in the corners, no glass
    v.rect(x1 + 4, top + 7, x2 - 4, bot - 4, DGREY)
    v.rect(x1 + 5, top + 8, x2 - 5, bot - 5, BLACK)
    for dx, dy in ((5, 8), (6, 8), (5, 9), (x2 - x1 - 5, 8), (x2 - x1 - 6, 8), (5, bot - top - 5),
                   (x2 - x1 - 5, bot - top - 5), (6, bot - top - 5)):
        v.px(x1 + dx, top + dy, LCYAN)
    v.rect(x1, bot - 3, x2, bot - 1, DGREY)
    # status lights: all red, one blinking (well, it would if it could)
    for x in range(x1 + 6, x2 - 5, 3):
        v.px(x, top + 3, RED)
    # a little display on the front: "OPEN"
    outline_rect(v, x1 + 6, bot - 3, x2 - 6, bot - 1, BLACK)
    v.hline(x1 + 8, x2 - 8, bot - 2, LRED)


def window(p):
    v = p.vis
    x1, y1, x2, y2 = WINDOW
    v.rect(x1 - 3, y1 - 3, x2 + 3, y2 + 3, BLACK)
    v.rect(x1 - 2, y1 - 2, x2 + 2, y2 + 2, LGREY)
    v.hline(x1 - 2, x2 + 2, y1 - 2, WHITE)
    v.vline(x1 - 2, y1 - 2, y2 + 2, WHITE)
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    for x, y, c in ((70, 72, WHITE), (88, 71, LGREY), (76, 88, DGREY), (92, 84, WHITE),
                    (67, 81, LGREY), (84, 90, WHITE)):
        v.px(x, y, c)
    rust_drip(v, x2 + 1, y2 + 3, 5)


def calendar(p):
    v = p.vis
    x, y = 100, 66
    outline_rect(v, x - 1, y - 1, x + 11, y + 13, WHITE)
    v.rect(x + 1, y + 1, x + 9, y + 6, LCYAN)
    v.rect(x + 3, y + 2, x + 6, y + 5, BROWN)      # the puppy
    v.px(x + 4, y + 3, BLACK)
    v.px(x + 7, y + 5, BROWN)
    for yy in (y + 8, y + 10):
        v.hline(x + 1, x + 9, yy, LGREY)
    v.px(x + 9, y + 10, RED)


def poster(p):
    """Faded travel poster: a desert sun and a lonely cactus."""
    v = p.vis
    x1, y1, x2, y2 = 123, 67, 137, 87
    outline_rect(v, x1 - 1, y1 - 1, x2 + 1, y2 + 1, LCYAN)
    v.ellipse(133, 72, 1, 3, YELLOW)
    v.rect(x1, 80, x2, y2, YELLOW)
    v.hline(x1, x2, 80, BROWN)
    v.rect(127, 73, 127, 82, GREEN)
    v.rect(125, 75, 125, 77, GREEN)
    v.rect(129, 74, 129, 76, GREEN)
    v.px(126, 77, GREEN)
    v.px(128, 76, GREEN)
    v.hline(x1 + 1, x2 - 1, y1 + 1, RED)


def table(p):
    """Little table against the wall, with the empty fishbowl."""
    v = p.vis
    x, base = TABLE
    v.rect(x - 1, base - 15, x + 13, base - 12, BLACK)
    v.rect(x, base - 14, x + 12, base - 13, BROWN)
    v.hline(x, x + 12, base - 14, YELLOW)
    for lx in (x + 1, x + 11):
        v.rect(lx, base - 11, lx, base - 1, BROWN)
    cx, cy = x + 6, base - 21
    v.ellipse(cx, cy, 5, 6, BLACK)
    v.ellipse(cx, cy, 4, 5, LCYAN)
    v.ellipse(cx, cy + 1, 3, 3, CYAN)
    v.hline(cx - 3, cx + 3, cy - 2, LCYAN)
    v.hline(cx - 2, cx + 2, cy - 6, BLACK)
    v.px(cx - 2, cy - 3, WHITE)
    v.px(cx + 1, cy + 3, GREEN)     # a lonely bit of weed


def cables(p):
    v = p.vis
    for x0, x1, sag, c in ((30, 58, 6, LMAGENTA), (62, 98, 5, LGREEN), (100, 140, 7, YELLOW)):
        for x in range(x0, x1 + 1):
            t = (x - x0) / (x1 - x0)
            v.px(x, round(CEIL + 4 + sag * math.sin(math.pi * t)), c)
    v.rect(78, CEIL + 4, 82, CEIL + 5, BLACK)       # lamp mount


def chair(p):
    """An office chair seen from the front: red upholstery, armrests, a gas
    lift and a five-star base on castors."""
    v, pr = p.vis, p.pri
    x, base = CHAIR
    pri = band(base)

    def part(x1, y1, x2, y2, c):
        v.rect(x1, y1, x2, y2, c)
        pr.rect(x1, y1, x2, y2, pri)

    # backrest, rounded at the top
    part(x + 4, base - 28, x + 14, base - 28, BLACK)
    part(x + 3, base - 27, x + 15, base - 14, BLACK)
    part(x + 5, base - 27, x + 13, base - 27, RED)
    part(x + 4, base - 26, x + 14, base - 15, RED)
    v.vline(x + 5, base - 26, base - 16, LRED)
    v.hline(x + 6, x + 12, base - 26, LRED)
    v.vline(x + 13, base - 25, base - 15, BROWN)
    # armrests on posts
    for ax in (x, x + 15):
        part(ax, base - 17, ax + 3, base - 15, BLACK)
        part(ax + 1, base - 16, ax + 2, base - 16, RED)
        part(ax + 1, base - 14, ax + 2, base - 11, BLACK)
    # seat cushion
    part(x + 2, base - 13, x + 16, base - 9, BLACK)
    part(x + 3, base - 12, x + 15, base - 10, RED)
    v.hline(x + 3, x + 15, base - 12, LRED)
    # gas lift with its little lever
    part(x + 8, base - 8, x + 10, base - 4, BLACK)
    v.vline(x + 9, base - 8, base - 5, DGREY)
    part(x + 4, base - 7, x + 7, base - 7, BLACK)
    v.px(x + 4, base - 8, RED)
    # five-star base and castors
    part(x + 2, base - 3, x + 16, base - 3, BLACK)
    for wx in (x + 1, x + 8, x + 15):
        part(wx, base - 2, wx + 2, base, BLACK)
        v.px(wx + 1, base - 1, LBLUE)
    pr.rect(x + 1, base - 5, x + 17, base, 0)       # footprint: walk around it


def plant(p):
    """Very dead plant in a pot."""
    v, pr = p.vis, p.pri
    x, base = PLANT
    pri = band(base)
    stems = [((x + 6, base - 12), (x + 1, base - 28)), ((x + 6, base - 12), (x + 11, base - 26)),
             ((x + 6, base - 12), (x + 7, base - 31)), ((x + 5, base - 12), (x - 1, base - 19))]
    for (a, b), (c, d) in stems:
        v.line(a, b, c, d, BROWN)
        pr.line(a, b, c, d, pri)
    for lx, ly in ((x, base - 21), (x + 10, base - 23), (x + 8, base - 28), (x + 2, base - 25),
                   (x + 4, base - 17), (x + 1, base - 28), (x + 11, base - 26), (x + 7, base - 31)):
        v.rect(lx, ly, lx + 1, ly + 1, YELLOW if (lx + ly) % 2 else BROWN)
        pr.rect(lx, ly, lx + 1, ly + 1, pri)
    pot = [(x, base - 12), (x + 12, base - 12), (x + 11, base), (x + 1, base)]
    v.poly(pot, BLACK)
    inner = [(x + 1, base - 11), (x + 11, base - 11), (x + 10, base - 1), (x + 2, base - 1)]
    v.poly(inner, RED)
    pr.poly(pot, pri)
    v.hline(x + 1, x + 11, base - 11, LRED)
    v.hline(x + 2, x + 10, base - 6, BROWN)
    pr.rect(x, base - 6, x + 12, base, 0)


def basket(p):
    """Overflowing waste basket with crumpled paper."""
    v, pr = p.vis, p.pri
    x, base = BASKET
    pri = band(base)
    body = [(x, base - 12), (x + 11, base - 12), (x + 10, base), (x + 1, base)]
    v.poly(body, BLACK)
    v.poly([(x + 1, base - 11), (x + 10, base - 11), (x + 9, base - 1), (x + 2, base - 1)], LGREY)
    pr.poly(body, pri)
    for i in range(x + 3, x + 10, 2):
        v.vline(i, base - 10, base - 2, DGREY)
    for bx, by in ((x + 1, base - 15), (x + 5, base - 16), (x + 8, base - 14)):
        v.rect(bx, by, bx + 2, by + 2, BLACK)
        v.rect(bx, by, bx + 1, by + 1, WHITE)
        pr.rect(bx, by, bx + 2, by + 2, pri)
    pr.rect(x, base - 6, x + 11, base, 0)


def floor_junk(p):
    v = p.vis
    # the red rug, right in front of the cryo chamber
    x1, x2 = POD_X1 - 1, POD_X2 + 1
    v.poly([(x1 + 1, 108), (x2 - 1, 108), (x2 + 1, 114), (x1 - 1, 114)], BLACK)
    v.poly([(x1 + 2, 109), (x2 - 2, 109), (x2, 113), (x1, 113)], RED)
    v.hline(x1 + 4, x2 - 4, 111, LRED)
    for x in range(x1, x2 + 1, 2):
        v.px(x, 115, LRED)                     # the fringe
    # an empty pizza box: a flat brown cardboard box, its lid ajar
    v.poly([(83, 118), (95, 118), (96, 123), (82, 123)], BLACK)
    v.poly([(84, 119), (94, 119), (95, 122), (83, 122)], BROWN)
    v.hline(84, 94, 119, YELLOW)
    v.rect(87, 120, 90, 121, LRED)             # the logo
    # a pair of socks
    v.rect(52, 109, 56, 110, WHITE)
    v.rect(55, 107, 56, 109, WHITE)
    v.rect(58, 111, 62, 112, WHITE)
    # a mouldy mug next to the chair
    v.rect(117, 119, 121, 123, BLACK)
    v.rect(118, 120, 120, 122, WHITE)
    v.px(119, 120, GREEN)


def build(out_dir, preview_dir=None):
    p = Picture()
    space(p, 11)
    hull(p, HULL_T, HULL_B, (IN_L, CEIL, IN_R, FLOOR_F), left_cap=True)
    back_wall(p, IN_L, IN_R, CEIL, WALL_B, FLOOR_F, seams=(57, 104, 140))
    # the rounded back end of the cabin, and the doorway on the right
    for y in range(CEIL + 5, WALL_B):
        v_ = p.vis
        v_.hline(IN_L, IN_L + 2, y, BLUE)
        v_.px(IN_L + 3, y, BLACK)
    p.pri.vline(IN_L + 5, WALL_B, FLOOR_F + 1, 0)
    p.pri.vline(IN_R - 1, WALL_B, FLOOR_F + 1, 0)
    doorway(p, 142, IN_R, CEIL, WALL_B + 6)
    v = p.vis
    v.vline(141, CEIL + 5, FLOOR_F, BLACK)
    for x, y, n in ((40, 96, 6), (60, 97, 4), (118, 96, 7), (134, 97, 5)):
        rust_drip(v, x, y, n)
    cables(p)
    cryo_pod(p)
    window(p)
    calendar(p)
    cryo_pod2(p)
    table(p)
    floor_junk(p)
    chair(p)
    plant(p)
    basket(p)
    p.save(f"{out_dir}/pic/3.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic3.png", scale=2)
