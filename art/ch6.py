"""Blackout, chapter 6: Day 7 "Alder Mill", the endings, Day 90 (rooms 40-49).

Pics: 240 the title card DAY 7, 40 the mill and the miller's house among the
trees (evening), 41 inside the mill (the gears), 42 the wheel, the race and
the sluice, 43 the miller's kitchen (evening light), 44 the same by
lamplight (the meal; 45 the choice uses it too), 246 / 46 / 146 ending A
(card, the roof mended together, the garden), 247 / 47 / 147 ending B (card,
the first sack and twelve bowls, twenty chairs by winter), 248 / 48 / 148
the epilogue (card DAY 90, the mill at work, the same going dark), 49 the
end card. Views 150-169: see ch6_figs.py. Sounds 50-54.

The spots below are what tools/gen_ch6.py imports.
"""
import math
import random

import numpy as np

from agi import *          # noqa: F401,F403
import kit
from kit import text, paste
from ch6_kit import (big, centred, outline, lay2cel, cels, stamp, put, canopy, tree, bush,
                     grass_tufts, stone_wall, planks, window, wheel, wheel_cels)

# ------------------------------------------------------------------ spots
WRX, WRY = 22, 38                     # the water wheel's radii (view 150)
# 40 the mill among the trees
GROUND40 = 120                        # the foot of the buildings
WALK40 = (124, 163)                   # Mitchell's feet between these rows
WHEEL40 = (128, 80)                   # the wheel's centre
HOUSE_DOOR = (16, 29)                 # x range of the miller's door
MILL_DOOR = (66, 79)                  # x range of the mill's door
MURPHY40 = (82, 126)                  # where Murphy waits, by the mill door
SMOKE40 = (31, 47)                    # the chimney's top (smoke: bottom-left of the cel)
# 42 the wheel, the race, the sluice
WHEEL42 = (64, 76)
WALK42 = (128, 156)                   # below 156: the river bank
RIVER42 = 157
DAM_TOP = 40                          # the row Mitchell stands on, up on the dam
DAM_X = 120                           # where he stands at the crank
STEPS42 = (108, 128)                  # tx range of the foot of the steps (ty < 134)


def wheel_spot(c):
    """position() of view 150 for a wheel centred at c."""
    return (c[0] - WRX - 1, c[1] + WRY + 1)


# ------------------------------------------------------------ the mill
def sky(v, season, y2=80):
    if season == 0:                    # towards evening, day 7
        v.rect(0, 0, 159, y2, LCYAN)
        v.rect(0, 30, 159, y2, YELLOW)
        v.dither(0, 28, 159, 29, LCYAN, YELLOW)
        v.rect(0, 52, 159, y2, LRED)
        v.dither(0, 50, 159, 51, YELLOW, LRED)
        v.ellipse(46, 44, 6, 9, WHITE)          # the low sun
    elif season == 1:                  # a clear day
        v.rect(0, 0, 159, y2, LCYAN)
        for cx, cy, r in ((30, 14, 12), (52, 18, 9), (140, 10, 10), (122, 13, 7)):
            v.ellipse(cx, cy, r, 3, WHITE)
            v.ellipse(cx + 3, cy - 2, r // 2, 3, WHITE)
    elif season == 2:                  # day 90: a pale cold morning
        v.rect(0, 0, 159, y2, LCYAN)
        v.rect(0, 0, 159, 12, LBLUE)
        v.dither(0, 13, 159, 14, LBLUE, LCYAN)
        v.rect(0, 46, 159, y2, WHITE)
        v.dither(0, 44, 159, 45, LCYAN, WHITE)
    else:                              # night
        v.rect(0, 0, 159, y2, BLACK)
        kit.stars(v, 7, 50, 0, 50)


LEAVES = {0: [(GREEN, LGREEN)] * 5 + [(BROWN, YELLOW)],
          1: [(GREEN, LGREEN), (GREEN, LGREEN), (BROWN, YELLOW), (RED, LRED), (GREEN, LGREEN),
              (BROWN, YELLOW)],
          2: [(BROWN, YELLOW), (BROWN, LRED), (BROWN, YELLOW)]}


def bare_tree(v, cx, base, h, seed):
    """A tree that has dropped its leaves: trunk and a fan of branches."""
    rnd = random.Random(seed)
    lay = Layer(255)
    lay.poly([(cx - 3, base), (cx - 1, base - h // 2), (cx + 1, base - h // 2), (cx + 3, base)],
             BROWN)

    def branch(x, y, ang, ln, depth):
        x2, y2 = x + math.cos(ang) * ln * 0.55, y - math.sin(ang) * ln
        lay.line(int(x), int(y), int(x2), int(y2), BROWN if depth < 2 else BLACK)
        if depth < 3:
            for da in (-0.5, 0.45):
                branch(x2, y2, ang + da + rnd.uniform(-0.15, 0.15), ln * 0.62, depth + 1)
    for a0 in (1.2, 1.57, 1.95):
        branch(cx, base - h // 2, a0, h * 0.3, 0)
    m = lay.a != 255
    v.a[m] = lay.a[m]


def backdrop(v, season, y2=122):
    """Sky, the far wood, the big trees the mill hides among."""
    sky(v, season)
    rnd = random.Random(40 + season)
    lv = LEAVES[season]
    # the far wood: flat, one dark line of crowns
    far = GREEN if season < 2 else BROWN
    for x in range(-6, 170, 11):
        r = rnd.randrange(8, 12)
        lay = Layer(255)
        lay.ellipse(x, 66 - rnd.randrange(0, 8), r, r + 6, far)
        outline(lay)
        m = lay.a != 255
        v.a[m] = lay.a[m]
    v.rect(0, 70, 159, y2, far)
    # big trees right behind the buildings
    for cx, h, w, s in ((92, 122, 60, 5), (136, 118, 50, 8), (8, 92, 40, 11),
                        (62, 120, 44, 14), (50, 100, 34, 3), (156, 112, 40, 16)):
        if season == 2 and s in (3, 8, 14, 16):
            bare_tree(v, cx, 122, h, s)
        else:
            leaf, light = lv[s % len(lv)]
            tree(v, cx, 122, h, w, s, leaf, light)


def roof_slates(v, pts, holes, mended, snow=False):
    """The mill's roof: dark slate, courses, and what the years did to it.
    holes: [(x1, y1, x2, y2)] open to the rafters; mended: pale new slates."""
    lay = Layer(255)
    lay.poly(pts, DGREY)
    m = lay.a != 255
    ys = [p[1] for p in pts]
    for y in range(min(ys) + 4, max(ys), 5):
        for x in range(0, 160):
            if m[y, x]:
                lay.a[y, x] = BLACK
    for (x1, y1, x2, y2) in holes:
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                if m[y, x]:
                    # a ragged hole: rafters across the dark
                    lay.a[y, x] = BROWN if (x - x1) % 5 == 2 else BLACK
    for (x1, y1, x2, y2) in mended:
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                if m[y, x]:
                    lay.a[y, x] = LGREY if (y - y1) % 5 != 4 else DGREY
    outline(lay)
    mm = lay.a != 255
    v.a[mm] = lay.a[mm]
    # moss along the eaves, on the old slates only
    if not mended and holes:
        for x in range(min(p[0] for p in pts) + 6, max(p[0] for p in pts) - 4, 9):
            v.hline(x, x + 3, max(ys) - 2, GREEN)


def mill_building(p, roof=0, lit=False, pit_water=False):
    """ALDER MILL: stone below and at the wheel's end, boards above, slate
    on top. roof 0 = as they find it, 1 = half mended, 2 = mended."""
    v = p.vis
    g = GROUND40
    x1, x2 = 58, 154
    # walls
    planks(v, x1, 32, 102, 72, 6)
    stone_wall(v, x1, 72, x2, g, 7)
    stone_wall(v, 102, 32, x2, 72, 9)
    v.vline(102, 32, 72, BLACK)
    v.hline(x1, 102, 72, BLACK)
    v.hline(x1, 101, 73, DGREY)
    v.vline(x1 - 1, 32, g, BLACK)
    v.vline(x2 + 1, 32, g, BLACK)
    v.vline(x1, 32, g, WHITE if False else v.a[40, x1])
    # the loading hatch and its hoist beam
    v.rect(72, 42, 84, 62, BLACK)
    v.rect(73, 43, 83, 61, BROWN)
    v.vline(78, 43, 61, BLACK)
    v.hline(73, 83, 52, BLACK)
    v.rect(74, 36, 92, 37, BLACK)
    v.vline(91, 38, 44, DGREY)
    v.px(91, 45, BLACK)
    # the roof
    pts = [(54, 33), (158, 33), (146, 12), (66, 12)]
    if roof == 0:
        roof_slates(v, pts, [(74, 15, 86, 21), (108, 21, 124, 28), (134, 14, 140, 18)], [])
    elif roof == 1:
        roof_slates(v, pts, [(108, 21, 124, 28)], [(73, 14, 87, 22), (133, 13, 141, 19)])
    else:
        roof_slates(v, pts, [], [(73, 14, 87, 22), (107, 20, 125, 29), (133, 13, 141, 19)])
    v.hline(53, 159, 33, BLACK)
    v.hline(54, 158, 34, BLACK)
    # the sign
    v.rect(60, 75, 102, 82, BLACK)
    v.rect(61, 76, 101, 81, WHITE)
    text(v, 62, 77, "ALDER MILL", BLACK)
    # the door (two steps of stone), the window
    a, b = MILL_DOOR
    v.rect(a - 1, 85, b + 1, g, BLACK)
    v.rect(a, 86, b, g, BROWN)
    for x in (a + 4, a + 9):
        v.vline(x, 86, g, BLACK)
    v.hline(a, b, 93, DGREY)
    v.hline(a, b, 112, DGREY)
    v.rect(b - 2, 102, b - 1, 104, YELLOW if lit else DGREY)
    v.rect(a - 3, g - 1, b + 3, g + 1, LGREY)
    v.hline(a - 3, b + 3, g + 2, DGREY)
    window(v, 87, 88, 97, 102, YELLOW if lit else BLACK, WHITE)
    # the wheel's end: the axle hole, the pit
    cx, cy = WHEEL40
    v.rect(cx - 3, cy - 4, cx + 3, cy + 4, BLACK)
    v.rect(102, 112, x2, g + 2, BLACK)
    if pit_water:
        v.rect(103, 117, x2 - 1, g + 2, BLUE)
        v.hline(103, x2 - 1, 117, LCYAN)
    v.rect(100, g + 3, x2 + 2, g + 4, LGREY)
    v.hline(100, x2 + 2, g + 5, DGREY)
    # the race: a wooden trough on trestles, in from the right
    v.rect(131, 37, 159, 43, BLACK)
    v.rect(132, 38, 159, 42, BROWN)
    v.hline(132, 159, 40, BLACK)
    if pit_water:
        v.hline(131, 159, 38, LCYAN)
    for x in (156,):
        v.rect(x, 44, x + 2, g + 2, BROWN)
        v.vline(x - 1, 44, g + 2, BLACK)
        v.vline(x + 3, 44, g + 2, BLACK)


def cottage(p, lit=False, smoke=False):
    """The miller's house: white plaster in a timber frame, red tiles."""
    v = p.vis
    g = GROUND40
    v.rect(0, 82, 44, g, WHITE)
    v.vline(45, 80, g, BLACK)
    for x in (10, 34):
        v.vline(x, 82, g, BROWN)
    v.hline(0, 44, 84, BROWN)
    v.line(34, 106, 44, 84, BROWN)
    v.rect(0, g - 3, 44, g, LGREY)
    v.hline(0, 44, g - 4, DGREY)
    # the roof
    lay = Layer(255)
    lay.poly([(0, 58), (40, 58), (49, 82), (0, 82)], RED)
    for y in range(62, 82, 4):
        lay.a[y, :][lay.a[y, :] == RED] = BROWN
    outline(lay)
    m = lay.a != 255
    v.a[m] = lay.a[m]
    v.hline(0, 49, 83, BLACK)
    # chimney
    v.rect(29, 46, 37, 60, BLACK)
    v.rect(30, 47, 36, 60, LGREY)
    v.hline(30, 36, 51, DGREY)
    v.hline(30, 36, 56, DGREY)
    v.rect(28, 45, 38, 46, BLACK)
    # door and window
    a, b = HOUSE_DOOR
    v.rect(a - 1, 87, b + 1, g, BLACK)
    v.rect(a, 88, b, g, GREEN)
    v.vline((a + b) // 2, 88, g, BLACK)
    v.rect(b - 2, 104, b - 1, 106, YELLOW)
    v.rect(a - 2, g - 1, b + 2, g + 1, LGREY)
    v.hline(a - 2, b + 2, g + 2, DGREY)
    window(v, 35, 92, 43, 104, YELLOW if lit else BLACK, WHITE)
    # ivy up the corner
    if not lit:
        lay = Layer(255)
        canopy(lay, 2, 104, 7, 16, 31, GREEN, LGREEN, lumps=6)
        lay.a[g - 3:, :] = 255
        m = lay.a != 255
        v.a[m] = lay.a[m]


def ground40(p, season=0, garden=False):
    v, pr = p.vis, p.pri
    g = GROUND40
    grass = GREEN
    v.rect(0, g + 1, 159, 167, grass)
    v.hline(0, 159, g + 1, BLACK)
    # the path: one colour, from the bottom up to both doors and off right
    v.poly([(0, 127), (159, 127), (159, 136), (104, 137), (112, 167), (60, 167), (66, 137),
            (0, 136)], BROWN)
    v.rect(MILL_DOOR[0] - 1, g + 3, MILL_DOOR[1] + 1, 127, BROWN)
    v.rect(HOUSE_DOOR[0] - 1, g + 3, HOUSE_DOOR[1] + 1, 127, BROWN)
    grass_tufts(v, 4 + season, 34, 2, 140, 158, 166, LGREEN,
                avoid=lambda x, y: v.a[y, x] != grass or v.a[y - 2, x] != grass)
    grass_tufts(v, 9, 10, 2, 124, 158, 126, LGREEN,
                avoid=lambda x, y: v.a[y, x] != grass or v.a[y - 2, x] != grass)
    for x, y in ((70, 150), (96, 144), (84, 160), (30, 131), (130, 133), (90, 131)):
        v.hline(x, x + 1, y, LGREY)                 # a few pebbles


def mill_pic(roof=0, season=0, lit=False, pit_water=False, walls=True):
    """The master picture of Alder Mill (40, 46, 48)."""
    p = Picture()
    v, pr = p.vis, p.pri
    backdrop(v, season)
    cottage(p, lit)
    mill_building(p, roof, lit, pit_water)
    ground40(p, season)
    if walls:
        # where he can walk: the line under the buildings, the bushes in front
        pr.hline(0, 159, WALK40[0] - 1, 0)
    return p


def front_bushes(p, season=0):
    v, pr = p.vis, p.pri
    leaf, light = (GREEN, LGREEN) if season < 2 else (BROWN, YELLOW)
    for cx, w, h, s in ((6, 34, 26, 21), (152, 36, 30, 23)):
        lay = Layer(255)
        bush(lay, cx, 172, w, h, s, leaf, light)
        m = lay.a != 255
        v.a[m] = lay.a[m]
        pr.a[m] = 15


def pic40():
    p = mill_pic(0, 0)
    front_bushes(p)
    return p


# ---------------------------------------------------------------- 42
RACE42 = (70, 118, 33, 39)            # the trough: x1, x2, top, bottom
GATE42 = (138, 40)                    # the gate board (view 151 loop 4): bottom-left
CRANK42 = (132, 28)                   # the crank (loop 5)
DEBRIS42 = (100, 39)                  # the branches jammed in the race (loop 6)
FALL42 = (62, 46)                     # the water coming off the spout (loop 2)
PIT42 = (37, 125)                     # the water in the pit (loop 3)
LADDER42 = (104, 122)                 # x range of the ladder's foot


def pic42():
    """The wheel's own wall, the race on its trestles, the dam and the
    sluice, the river along the bottom."""
    p = Picture()
    v, pr = p.vis, p.pri
    sky(v, 0)
    # trees over the dam and the pond
    for x in range(100, 170, 11):
        lay = Layer(255)
        lay.ellipse(x, 30, 9, 15, GREEN)
        outline(lay)
        m = lay.a != 255
        v.a[m] = lay.a[m]
    tree(v, 148, 60, 62, 40, 6)
    tree(v, 116, 70, 58, 30, 9)
    v.rect(96, 44, 159, 126, GREEN)
    # the pond behind the dam: a strip of still water under the trees
    v.rect(126, 34, 159, 40, LBLUE)
    v.hline(126, 159, 34, BLACK)
    v.hline(140, 152, 36, WHITE)
    v.hline(130, 136, 38, WHITE)
    # the mill's gable: stone, to the top
    stone_wall(v, 0, 0, 96, 126, 12)
    v.vline(97, 0, 126, BLACK)
    window(v, 14, 14, 24, 30, BLACK, WHITE)
    cx, cy = WHEEL42
    v.rect(cx - 3, cy - 4, cx + 3, cy + 4, BLACK)
    for x, y in ((6, 60), (30, 100)):                           # moss in the joints
        v.hline(x, x + 4, y, GREEN)
    lay = Layer(255)                                            # ivy down the corner
    canopy(lay, 92, 6, 9, 16, 44, GREEN, LGREEN, lumps=6)
    canopy(lay, 95, 24, 5, 9, 45, GREEN, LGREEN, lumps=5)
    lay.a[:, 97:] = 255
    m = lay.a != 255
    v.a[m] = lay.a[m]
    # the pit and the tail race off to the left, stone kerbs
    v.rect(0, 114, 104, 126, BLACK)
    v.rect(0, 112, 34, 113, LGREY)
    v.hline(0, 34, 114, DGREY)
    v.rect(0, 126, 106, 128, LGREY)
    v.hline(0, 106, 129, DGREY)
    v.vline(105, 112, 126, LGREY)
    v.vline(106, 112, 129, BLACK)
    # the dam: an earth bank faced with stone
    stone_wall(v, 118, 44, 159, 126, 15)
    v.rect(118, 41, 159, 44, GREEN)
    v.hline(118, 159, 40, BLACK)
    v.vline(117, 41, 126, BLACK)
    for x in (124, 150, 156):
        v.px(x, 39, LGREEN)
        v.px(x + 1, 38, LGREEN)
    # the sluice: two posts, a beam, the screw
    for x in (136, 150):
        v.rect(x - 1, 5, x + 2, 40, BLACK)
        v.rect(x, 6, x + 1, 40, BROWN)
    v.rect(133, 3, 153, 7, BLACK)
    v.rect(134, 4, 152, 6, BROWN)
    v.vline(143, 7, 22, DGREY)
    v.vline(144, 7, 22, BLACK)
    # the race: a trough of boards on two trestles, from the gate to the wheel
    x1, x2, top, bot = RACE42
    for x in (96,):
        v.rect(x - 1, bot, x + 3, 126, BLACK)
        v.rect(x, bot, x + 2, 126, BROWN)
        v.line(x - 6, bot + 12, x + 1, bot + 1, BLACK)
        v.line(x + 8, bot + 12, x + 1, bot + 1, BLACK)
    v.line(x1 + 4, bot + 1, x1 - 6, bot + 16, BLACK)            # a strut to the wall
    v.line(x1 + 5, bot + 1, x1 - 5, bot + 16, BROWN)
    v.rect(x1 - 1, top - 1, x2, bot + 1, BLACK)
    v.rect(x1, top, x2, bot, BROWN)
    v.hline(x1, x2, top + 2, BLACK)
    v.hline(x1, x2, bot - 1, BLACK)
    v.rect(x2, 41, x2 + 12, 43, BROWN)                            # the plank over the cut in the dam
    v.hline(x2, x2 + 12, 44, BLACK)
    for x in range(x1 + 9, x2 - 2, 13):
        v.vline(x, top, bot, BLACK)
    v.rect(x1 - 3, top + 2, x1 - 1, bot + 1, BLACK)             # the spout's lip
    # the ladder up the dam
    a, b = LADDER42
    for dx in (0, 6):
        v.line(a + dx, 127, a + 9 + dx, 40, BROWN)
        v.line(a + dx + 1, 127, a + 10 + dx, 40, BLACK)
    for y in range(48, 126, 7):
        xx = a + (127 - y) * 9 // 87
        v.hline(xx + 1, xx + 6, y, BROWN)
    # the ground, the path, the river along the bottom
    v.rect(0, 130, 159, 167, GREEN)
    v.rect(107, 127, 159, 130, GREEN)
    v.hline(107, 159, 126, BLACK)
    v.poly([(0, 134), (100, 133), (120, 130), (126, 138), (100, 142), (0, 144)], BROWN)
    grass_tufts(v, 6, 16, 2, 147, 158, 155, LGREEN,
                avoid=lambda x, y: v.a[y, x] != GREEN or v.a[y - 2, x] != GREEN)
    v.rect(0, 160, 159, 167, BLUE)
    v.hline(0, 159, 159, BLACK)
    for x, y, w in ((8, 162, 10), (40, 165, 14), (78, 163, 8), (104, 166, 12), (132, 162, 10),
                    (60, 161, 5)):
        v.hline(x, x + w, y, LBLUE)
    for x in (20, 24, 92, 140, 146):                            # reeds
        v.vline(x, 150, 159, GREEN)
        v.vline(x + 1, 152, 159, LGREEN)
        v.rect(x, 148, x, 150, BROWN)
    pr.hline(0, 159, WALK42[0] - 1, 0)
    return p


# ---------------------------------------------------------------- 41
PITWHEEL = (120, 72)                  # the pit wheel's centre (view 152)
PRX, PRY = 20, 34
COG41 = (99, 86)                      # the broken cog's seat (view 153 loop 0)
LANTERN41 = (87, 79)                  # the lantern gear (loop 1)
BRAKE41 = (58, 96)                    # the brake lever (loop 2)
MALLET41 = (30, 88)                   # the mallet on its nail (loop 3)
GREASE41 = (15, 70)                   # the pot on the shelf (loop 4)
NOTES41 = (44, 66, 54, 84)            # the miller's notes on the post
WALK41 = (126, 160)


def pic41():
    """Inside the mill: the stone wall, the pit wheel on the water wheel's
    axle, the lantern gear on the upright shaft, the stones' casing above,
    the meal bin, the miller's notes."""
    p = Picture()
    v, pr = p.vis, p.pri
    stone_wall(v, 0, 0, 159, 122, 21)
    # the ceiling: joists and the floor above
    v.rect(0, 0, 159, 9, BROWN)
    v.hline(0, 159, 10, BLACK)
    for x in range(8, 160, 22):
        v.rect(x, 0, x + 5, 12, BROWN)
        v.vline(x - 1, 0, 12, BLACK)
        v.vline(x + 6, 0, 12, BLACK)
        v.hline(x, x + 5, 13, BLACK)
    # a window: the evening outside
    v.rect(28, 24, 46, 48, BLACK)
    v.rect(30, 26, 44, 46, YELLOW)
    v.rect(30, 38, 44, 46, LRED)
    v.rect(30, 42, 44, 46, GREEN)
    v.vline(37, 26, 46, BLACK)
    v.hline(30, 44, 36, BLACK)
    v.poly([(26, 49), (48, 49), (50, 52), (24, 52)], LGREY)
    v.hline(24, 50, 53, DGREY)
    # the light it throws on the floor comes later (the floor is one colour)
    # the axle in from the right wall, its bearing block
    cx, cy = PITWHEEL
    v.rect(cx, cy - 3, 159, cy + 3, BLACK)
    v.rect(cx, cy - 2, 159, cy + 2, BROWN)
    v.rect(146, cy + 4, 159, 122, BLACK)
    v.rect(147, cy + 5, 159, 122, BROWN)
    v.hline(147, 159, cy + 12, BLACK)
    # the upright shaft: from its footstep bearing to the ceiling
    lx, ly = LANTERN41
    sx = lx + 5
    v.rect(sx - 1, 13, sx + 3, 118, BLACK)
    v.rect(sx, 13, sx + 2, 118, BROWN)
    v.rect(sx - 5, 116, sx + 7, 122, BLACK)
    v.rect(sx - 4, 117, sx + 6, 121, DGREY)
    # the stones' casing (the tun) on its frame, the hopper, the chute
    v.rect(52, 14, 84, 30, BLACK)
    v.rect(53, 15, 83, 29, BROWN)
    for x in range(58, 83, 6):
        v.vline(x, 15, 29, BLACK)
    v.hline(53, 83, 19, DGREY)
    v.hline(53, 83, 26, DGREY)
    v.poly([(70, 30), (78, 30), (72, 58), (66, 58)], BLACK)       # the meal chute
    v.poly([(71, 31), (77, 31), (71, 57), (67, 57)], BROWN)
    # the meal bin under it
    v.rect(56, 58, 80, 60, BLACK)
    # the post with the miller's notes
    a, b, c, d = NOTES41
    v.rect(a + 3, 13, a + 9, 122, BLACK)
    v.rect(a + 4, 13, a + 8, 122, BROWN)
    v.rect(a, b, c + 2, d, BLACK)
    v.rect(a + 1, b + 1, c + 1, d - 1, WHITE)
    for y in range(b + 3, d - 2, 3):
        v.hline(a + 2, c - (y % 2) * 2, y, DGREY)
    v.px(a + 6, b + 1, RED)
    v.rect(a + 2, d - 6, a + 7, d - 3, LGREY)                      # a little drawing of a cog
    # the shelf (the grease pot is an object), nails for tools
    v.rect(8, 71, 28, 72, BLACK)
    v.rect(8, 70, 28, 70, BROWN)
    v.line(10, 73, 10, 78, BLACK)
    v.line(26, 73, 26, 78, BLACK)
    v.px(32, 70, BLACK)
    # the floor: boards in one colour, a shadow strip under the wall
    v.rect(0, 122, 159, 167, BROWN)
    v.rect(0, 122, 159, 124, BLACK)
    for y, xs in ((136, (30, 110)), (148, (70, 140)), (160, (20, 96))):
        for x in xs:
            v.hline(x, x + 22, y, BLACK)
    # sacks and the meal bin stand on the floor (solid)
    lay = Layer(255)
    lay.rect(54, 100, 82, 121, BROWN)
    lay.rect(54, 100, 82, 102, YELLOW)
    lay.vline(63, 103, 121, BLACK)
    lay.vline(73, 103, 121, BLACK)
    lay.hline(54, 82, 112, BLACK)
    outline(lay)
    stamp(p, lay, None)
    for (x, y, w, h, c) in ((14, 117, 9, 8, LGREY), (5, 131, 10, 10, WHITE),
                            (24, 132, 9, 9, WHITE)):
        lay = Layer(255)
        lay.ellipse(x + w // 2 + 2, y - h, w - 1, h, c)
        lay.rect(x - w // 2 + 3, y - h, x + w + w // 2 + 1, y, c)
        lay.rect(x + w // 2, y - 2 * h - 3, x + w // 2 + 4, y - 2 * h, c)       # the tied neck
        lay.hline(x + w // 2, x + w // 2 + 4, y - 2 * h, BROWN)
        outline(lay)
        stamp(p, lay, band(132))
    text(v, 4, 123, "FLOUR", DGREY)
    pr.rect(0, 126, 40, 133, 0)
    # a lantern on a hook (dark: no oil)
    v.vline(108, 13, 20, BLACK)
    v.rect(106, 21, 110, 28, BLACK)
    v.rect(107, 22, 109, 27, DGREY)
    pr.hline(0, 159, WALK41[0] - 1, 0)
    return p


# ---------------------------------------------------------------- 43 / 44
TABLE43 = (58, 100, 130, 146)         # the table: x1, x2, top row, the legs' foot
STOVE43 = (6, 34)
CUPB43 = (120, 152)                   # the cupboard's x range
CUPDOOR43 = (121, 121)                # the open door + what is inside (view 154 loop 0)
BLANKET43 = (102, 105)                 # folded on the bench (loop 1)
BASKET43 = (38, 132)                  # the basket by the stove (loop 2)
FIRE43 = (13, 106)                    # the stove's fire door glowing (loop 3)
STEAM43 = (15, 76)                    # the pot on the stove (loop 4)
BOWL43 = (52, 150)                    # Murphy's bowl on the floor (loop 5)
PHOTO43 = (112, 132)                  # where the photo lands (loop 6)
LAMP43 = (82, 121)                    # the lamp's flame on the table (loop 7)
CHAIR44 = (16, 156)                   # Mitchell's chair, pulled to the stove (film 44)
WALK43 = (126, 162)
DIM = {WHITE: LGREY, LGREY: DGREY, YELLOW: BROWN, LRED: RED, LGREEN: GREEN, LCYAN: CYAN,
       LBLUE: BLUE, LMAGENTA: MAGENTA}


def dim(p, light=None):
    """The picture in the dark: every light colour one step down, except
    inside the pool(s) of light: [(cx, cy, rx, ry)]; a dithered seam."""
    a = p.vis.a
    out = a.copy()
    for y in range(H):
        for x in range(W):
            k = 9.0
            for (cx, cy, rx, ry) in (light or []):
                k = min(k, ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2)
            c = int(a[y, x])
            if k > 1.0 and not (k < 1.25 and (x + y) % 2 == 0):
                out[y, x] = DIM.get(c, c)
    p.vis.a = out
    return p


def chair(lay, x, y, back=True, side=0):
    """A kitchen chair, feet at row y. back: seen from the front, its back
    behind the seat; side: -1/1 a chair seen side on, facing that way."""
    if side:
        bx = x if side > 0 else x + 8
        lay.rect(bx, y - 26, bx + 1, y, BROWN)
        lay.rect(x, y - 13, x + 9, y - 11, BROWN)
        fx = x + 8 if side > 0 else x
        lay.rect(fx, y - 11, fx + 1, y, BROWN)
        lay.hline(x + 1, x + 8, y - 5, BROWN)
        for yy in (y - 23, y - 19):
            lay.hline(bx, bx + 1, yy, BLACK)
    else:
        lay.rect(x, y - 26, x + 1, y, BROWN)
        lay.rect(x + 9, y - 26, x + 10, y, BROWN)
        lay.rect(x, y - 26, x + 10, y - 24, BROWN)
        lay.rect(x, y - 20, x + 10, y - 19, BROWN)
        lay.rect(x, y - 13, x + 10, y - 11, BROWN)


def kitchen(evening=True, night=False, long_table=False, snow=False):
    """The miller's kitchen: plaster and beams, the stove, the window, the
    bench, the cupboard, the table and its chairs."""
    p = Picture()
    v, pr = p.vis, p.pri
    v.rect(0, 0, 159, 122, WHITE)
    # beams
    v.rect(0, 0, 159, 7, BROWN)
    v.hline(0, 159, 8, BLACK)
    for x in (0, 50, 154):
        v.rect(x, 9, x + 5, 122, BROWN)
        v.vline(x - 1, 9, 122, BLACK)
        v.vline(x + 6, 9, 122, BLACK)
    # the window, a checked curtain
    v.rect(64, 36, 96, 70, BLACK)
    v.rect(66, 38, 94, 68, BROWN)
    if night:
        v.rect(67, 39, 93, 67, BLUE)
        if snow:
            v.rect(67, 62, 93, 67, WHITE)
            for x, y in ((70, 44), (76, 52), (84, 42), (90, 56), (80, 60), (72, 58), (88, 48)):
                v.px(x, y, WHITE)
        else:
            for x, y in ((72, 44), (86, 48), (90, 41)):
                v.px(x, y, WHITE)
    elif evening:
        v.rect(67, 39, 93, 67, YELLOW)
        v.rect(67, 52, 93, 67, LRED)
        v.dither(67, 50, 93, 51, YELLOW, LRED)
        lay = Layer(255)
        lay.ellipse(90, 62, 9, 12, GREEN)
        lay.ellipse(70, 66, 7, 7, GREEN)
        lay.a[:, :67] = 255
        lay.a[:, 94:] = 255
        lay.a[68:, :] = 255
        outline(lay)
        lay.a[:, :67] = 255
        lay.a[:, 94:] = 255
        lay.a[68:, :] = 255
        m = lay.a != 255
        v.a[m] = lay.a[m]
    else:
        v.rect(67, 39, 93, 67, LCYAN)
        v.rect(67, 58, 93, 67, GREEN)
        v.ellipse(74, 46, 5, 2, WHITE)
    v.vline(80, 38, 68, BROWN)
    v.hline(66, 94, 52, BROWN)
    for x1 in (60, 92):
        for y in range(34, 62):
            for x in range(x1, x1 + 9):
                v.px(x, y, RED if ((x - x1) // 2 + (y - 34) // 3) % 2 == 0 else WHITE)
        v.vline(x1 - 1, 34, 61, BLACK)
        v.vline(x1 + 9, 34, 61, BLACK)
        v.hline(x1, x1 + 8, 62, BLACK)
    v.rect(58, 32, 102, 33, BLACK)
    v.poly([(62, 71), (98, 71), (100, 74), (60, 74)], BROWN)
    v.hline(60, 100, 75, BLACK)
    # the stove: black iron, a pipe to the ceiling, a pot on top
    a, b = STOVE43
    v.rect(a + 10, 9, a + 16, 80, BLACK)
    v.vline(a + 12, 9, 79, DGREY)
    v.rect(a, 80, b, 122, BLACK)
    v.rect(a + 1, 81, b - 1, 83, DGREY)
    v.frame(a + 3, 88, b - 3, 110, DGREY)
    v.rect(a + 6, 98, a + 18, 107, DGREY)           # the fire door
    v.rect(a + 7, 99, a + 17, 106, BLACK)
    v.rect(b - 7, 100, b - 6, 104, LGREY)
    v.rect(a + 2, 122, a + 4, 125, BLACK)
    v.rect(b - 4, 122, b - 2, 125, BLACK)
    v.rect(a + 5, 72, a + 19, 80, BROWN)            # the pot
    v.frame(a + 5, 72, a + 19, 80, BLACK)
    v.hline(a + 6, a + 18, 73, YELLOW)
    v.hline(a + 3, a + 21, 71, BLACK)
    # firewood beside it
    for i, (x, y) in enumerate(((38, 119), (43, 119), (40, 114), (45, 114), (42, 109))):
        v.rect(x, y - 4, x + 5, y, BLACK)
        v.rect(x + 1, y - 3, x + 4, y - 1, YELLOW)
        v.px(x + 2, y - 2, BROWN)
    # the shelf with jars and the matches
    v.rect(104, 60, 118, 61, BROWN)
    v.hline(104, 118, 62, BLACK)
    v.rect(106, 53, 109, 59, LCYAN)
    v.frame(105, 52, 110, 60, BLACK)
    v.rect(112, 55, 115, 59, RED)
    v.frame(111, 54, 116, 60, BLACK)
    # the cupboard: a tall dresser
    a, b = CUPB43
    v.rect(a, 40, b, 122, BLACK)
    v.rect(a + 1, 41, b - 1, 121, BROWN)
    v.rect(a - 2, 38, b + 2, 40, BLACK)
    v.hline(a + 1, b - 1, 82, BLACK)
    v.vline((a + b) // 2, 41, 121, BLACK)
    for x in (a + 3, (a + b) // 2 + 3):
        v.frame(x, 45, x + (b - a) // 2 - 6, 78, BLACK)
        v.frame(x, 86, x + (b - a) // 2 - 6, 117, BLACK)
    v.rect((a + b) // 2 - 3, 60, (a + b) // 2 - 2, 63, YELLOW)
    v.rect((a + b) // 2 + 2, 60, (a + b) // 2 + 3, 63, YELLOW)
    v.rect((a + b) // 2 - 3, 100, (a + b) // 2 - 2, 103, YELLOW)
    v.rect((a + b) // 2 + 2, 100, (a + b) // 2 + 3, 103, YELLOW)
    # the blanket chest under the shelf
    v.rect(101, 106, 117, 122, BLACK)
    v.rect(102, 107, 116, 121, BROWN)
    v.hline(102, 116, 110, BLACK)
    v.rect(108, 111, 110, 113, YELLOW)
    # the floor: stone flags in one colour, the shadow under the wall
    v.rect(0, 123, 159, 167, DGREY)
    v.rect(0, 123, 159, 124, BLACK)
    # a rag rug by the door (the bottom of the screen)
    v.rect(64, 162, 96, 167, RED)
    v.hline(64, 96, 164, YELLOW)
    v.hline(63, 97, 161, BLACK)
    pr.hline(0, 159, WALK43[0] - 1, 0)
    # the table and its chairs, free-standing
    x1, x2, top, foot = TABLE43
    if long_table:
        x1, x2 = 30, 132
    back = Layer(255)
    n = 2 if not long_table else 6
    for i in range(n):
        cx_ = x1 + 6 + i * ((x2 - x1 - 22) // max(1, n - 1))
        chair(back, cx_, foot - 8)
    outline(back)
    stamp(p, back, band(foot - 8))
    lay = Layer(255)
    lay.rect(x1, top, x2, top + 3, BROWN)
    lay.hline(x1, x2, top, YELLOW)
    lay.rect(x1 + 2, top + 4, x2 - 2, top + 6, BROWN)
    for x in (x1 + 3, x2 - 5):
        lay.rect(x, top + 7, x + 2, foot, BROWN)
    if not long_table:
        # Doctor Vale's message, and the lamp
        lay.poly([(x1 + 8, top - 1), (x1 + 17, top - 1), (x1 + 15, top + 1), (x1 + 6, top + 1)], WHITE)
        lx, ly = LAMP43
        lay.rect(lx - 2, ly - 2, lx + 3, ly, BROWN)
        lay.rect(lx - 1, ly - 9, lx + 2, ly - 3, LCYAN if not night else YELLOW)
        lay.rect(lx - 1, ly - 11, lx + 2, ly - 10, BROWN)
    outline(lay)
    stamp(p, lay, band(foot))
    side = Layer(255)
    chair(side, x1 - 12, foot - 2, side=1)
    chair(side, x2 + 3, foot - 2, side=-1)
    outline(side)
    stamp(p, side, band(foot - 2))
    pr.rect(x1 - 12, foot - 10, x2 + 12, foot, 0)
    return p


def pic43():
    return kitchen(evening=True)


def pic44():
    """The same kitchen by lamplight: the lamp on the table, the stove's
    glow, night at the window."""
    p = kitchen(night=True)
    lx, ly = LAMP43
    return dim(p, [(lx, ly - 4, 62, 84), (STOVE43[0] + 14, 104, 34, 60)])




# ------------------------------------------------------- cards and endings
WHEEL49 = (80, 50)


def card(lines, sub=None):
    """A title card: white capitals on black. lines = [(text, sx, sy)]."""
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    h = sum(5 * sy + 6 for _, _, sy in lines) - 6
    y = 76 - h // 2
    for i, (t, sx, sy) in enumerate(lines):
        centred(v, y, t, WHITE if i == 0 else LGREY, sx, sy, gap=sx)
        y += 5 * sy + 6
        if i == 0 and len(lines) > 1:
            v.hline(50, 109, y - 3, DGREY)
            y += 2
    return p


def pic240():
    return card([("DAY 7", 3, 4), ("ALDER MILL", 2, 2)])


def pic246():
    return card([("A PLACE CALLED HOME", 1, 2)])


def pic247():
    return card([("A SEAT AT THE TABLE", 1, 2)])


def pic248():
    return card([("DAY 90", 3, 4), ("THREE MONTHS LATER", 1, 1)])


def pic49():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    centred(v, 100, "THE GRID NEVER CAME BACK.", LGREY)
    centred(v, 110, "THE MILL DID.", WHITE)
    centred(v, 126, "BLACKOUT", WHITE, 4, 5, gap=3)
    return p


# ending A: the roof, mended together
LADDER46 = (93, 122)                  # the ladder's foot against the mill
ROOFER46 = (72, 27)                   # kneeling on the slates (view 164 loop 0)
LADMAN46 = (90, 84)                   # on the ladder (loop 1)
CART46 = (22, 152)
BEDS = ((4, 142, 56, 164), (108, 142, 156, 164))      # the garden's two beds


def handcart(p, x, y):
    lay = Layer(255)
    lay.rect(x, y - 12, x + 22, y - 6, BROWN)
    lay.hline(x, x + 22, y - 9, BLACK)
    lay.line(x + 22, y - 10, x + 31, y - 14, BROWN)
    lay.ellipse(x + 3, y - 14, 4, 4, WHITE)                 # sacks
    lay.ellipse(x + 11, y - 15, 4, 5, WHITE)
    lay.ellipse(x + 18, y - 14, 4, 4, YELLOW)
    lay.ellipse(x + 11, y - 3, 4, 6, DGREY)                 # the wheel
    lay.ellipse(x + 11, y - 3, 2, 3, LGREY)
    outline(lay)
    stamp(p, lay, band(y))


def beds(p, shoots=True):
    v = p.vis
    for (x1, y1, x2, y2) in BEDS:
        v.rect(x1, y1, x2, y2, BROWN)
        v.frame(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
        for y in range(y1 + 4, y2, 6):
            v.hline(x1 + 1, x2 - 1, y + 2, BLACK)
            if shoots:
                for x in range(x1 + 3, x2 - 1, 5):
                    v.px(x, y, LGREEN)
                    v.px(x + 1, y - 1, LGREEN)
                    v.px(x - 1, y - 1, GREEN)


def pic46():
    """Ending A: neighbours on the roof, grain at the door."""
    p = mill_pic(1, 1, pit_water=True, walls=False)
    v = p.vis
    a, b = LADDER46
    for dx in (0, 6):
        v.line(a + dx, b, a + dx + 4, 30, BROWN)
        v.line(a + dx + 1, b, a + dx + 5, 30, BLACK)
    for y in range(36, b - 2, 7):
        xx = a + (b - y) * 4 // 92
        v.hline(xx + 1, xx + 6, y, BROWN)
    handcart(p, *CART46)
    # new slates stacked by the door, a bucket
    for i in range(4):
        v.rect(50, 121 - i * 2, 56, 122 - i * 2, LGREY)
        v.hline(50, 56, 122 - i * 2, DGREY)
    return p


def pic146():
    """Ending A, later: the roof whole, the garden dug and sown."""
    p = mill_pic(2, 1, pit_water=True, walls=False)
    beds(p)
    v = p.vis
    v.vline(60, 132, 150, BROWN)                            # the spade, left in the ground
    v.rect(59, 148, 61, 154, LGREY)
    v.hline(58, 62, 132, BROWN)
    return p


def pic48(dark=False):
    """Day 90: the wheel turning, smoke, bread, the land worked."""
    p = mill_pic(2, 2, lit=True, pit_water=True, walls=False)
    beds(p, shoots=True)
    v = p.vis
    # a second chimney's worth of life: the mill's bake oven, built on
    v.rect(47, 100, 57, 120, BLACK)
    v.rect(48, 101, 56, 120, LGREY)
    v.rect(50, 110, 54, 116, BLACK)
    v.rect(51, 112, 53, 116, LRED)
    v.rect(50, 92, 54, 100, BLACK)
    v.rect(51, 93, 53, 100, LGREY)
    # loaves cooling on a board by the door
    v.rect(84, 117, 96, 118, BROWN)
    for x in (85, 89, 93):
        v.rect(x, 115, x + 2, 116, YELLOW)
    v.hline(84, 96, 119, BLACK)
    if dark:
        dim(p)
        dim(p)
    return p


OVEN48 = (48, 91)                     # smoke from the bake oven
MITCH48 = (74, 150)                   # where he stands, looking out
MURPH48 = (90, 151)

# ending B
VALE47 = (52, 158)
ANA47 = (92, 160)
SEATS147 = [(34, "old"), (47, "woman"), (60, "vale"), (73, "mitchell"), (86, "ana"),
            (99, "farmer"), (112, "young")]
CANDLES147 = ((52, 127), (106, 127))


def pic47():
    return kitchen(evening=False)


def pic147():
    """By winter: twenty chairs. The long table, everybody at it."""
    import ch6_figs
    p = kitchen(night=True, long_table=True, snow=True)
    v, pr = p.vis, p.pri
    top = TABLE43[2]
    # the far side: faces
    for x, who in SEATS147:
        if who == "mitchell":
            c = ch6_figs.bearded(kit.mitchell_cel(2, 0), 2)
            rows = c.pix[:17]
            for j, r in enumerate(rows):
                for i, col in enumerate(r):
                    if col is not None:
                        v.px(x + i - (c.w - 11) // 2, top - 16 + j, col)
        else:
            c = ch6_figs.bust(who, 17)
            paste(v, c, x, top)
    # the table again, in front of them, laid: twelve bowls and more
    x1, x2 = 30, 132
    v.rect(x1 - 1, top - 1, x2 + 1, top + 4, BLACK)
    v.rect(x1, top, x2, top + 3, BROWN)
    v.hline(x1, x2, top, YELLOW)
    for x in range(x1 + 5, x2 - 4, 9):
        v.rect(x, top - 2, x + 4, top - 1, WHITE)
        v.hline(x, x + 4, top, LGREY)
    for (cx_, cy_) in CANDLES147:
        v.rect(cx_, cy_, cx_ + 1, cy_ + 2, WHITE)
    v.rect(76, top - 5, 86, top - 1, BROWN)                  # the loaf
    v.hline(77, 85, top - 5, YELLOW)
    v.frame(75, top - 6, 87, top, BLACK)
    # the near side: backs, on their chairs
    backs = [(28, BLUE, BROWN), (41, RED, YELLOW), (54, GREEN, BLACK), (67, DGREY, LGREY),
             (80, MAGENTA, BROWN), (93, CYAN, BLACK), (106, BROWN, YELLOW), (119, BLUE, RED)]
    for x, coat, hair in backs:
        top = TABLE43[2] + 9
        lay = Layer(255)
        lay.rect(x + 2, top + 2, x + 8, top + 8, hair)
        lay.rect(x + 3, top + 1, x + 7, top + 1, hair)
        lay.rect(x + 4, top + 9, x + 6, top + 9, LRED)
        lay.rect(x, top + 10, x + 10, top + 22, coat)
        lay.rect(x + 1, top + 10, x + 9, top + 10, coat)
        outline(lay)
        lay.rect(x - 1, top + 16, x + 11, top + 17, BROWN)   # the chair's back rail
        lay.rect(x - 1, top + 16, x, top + 30, BROWN)
        lay.rect(x + 10, top + 16, x + 11, top + 30, BROWN)
        lay.rect(x - 1, top + 23, x + 11, top + 24, BROWN)
        outline(lay)
        m = lay.a != 255
        v.a[m] = lay.a[m]
    top = TABLE43[2]
    # the two at the ends
    for x, who in ((14, "boy"), (135, "bald")):
        c = ch6_figs.bust(who, 15)
        paste(v, c, x, top + 6)
        v.rect(x - 1, top + 7, x + 11, top + 8, BROWN)
        v.rect(x - 1, top + 9, x, top + 24, BROWN)
        v.rect(x + 10, top + 9, x + 11, top + 24, BROWN)
    pools = [(cx_, cy_ - 8, 50, 76) for (cx_, cy_) in CANDLES147] + [(STOVE43[0] + 14, 104, 30, 50)]
    return dim(p, pools)




def build(out_dir, preview_dir=None):
    import ch6_figs
    pics = {40: pic40(), 41: pic41(), 42: pic42(), 43: pic43(), 44: pic44(), 240: pic240(),
            246: pic246(), 46: pic46(), 146: pic146(), 247: pic247(), 47: pic47(),
            147: pic147(), 248: pic248(), 48: pic48(), 148: pic48(True), 49: pic49()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png")
    ch6_figs.build(out_dir, preview_dir)


SEAT44 = (44, 144)                    # Mitchell on the table's left chair (view 157)
BOWL44 = (34, 158)                    # Murphy's bowl, the evening of day 7
MURPHY44 = (45, 158)                  # where he eats
