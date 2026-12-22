"""Blackout, chapter 4: Day 5, "A Little Kindness" (rooms 28-33).

Pics: 28 the practice on the hill at sunrise, 128 the day's title card,
29 the treatment room, 30 the yard with the hand pump, 31 the kennels and
the goat pen, 32 the kitchen by candle light, 33 the valley from the hill.
Views: 110 Doctor Vale (0 stand/talk/blink, 1 at work, 2 waving),
111 things (0 the open front door, 1 unused, 2 Murphy asleep
on the jacket, 3 the bucket: empty / full, 4 the pump handle: up / middle / down,
5 the water from the spout, 6 the water in the dogs' trough, 7 the candle
flame, 8 the bread, 9 the mill key, 10 water in the goats' trough),
112 animals (0 the white goat, 1 the brown goat, 2 the shy dog cowering,
3 the shy dog sitting up).
Sounds: 40 the pump, 41 a knock on the door.
Doctor Vale for other chapters: vale_cel(pose) (see ch4_figs.vale_cel).
Spots: the constants below (the logic imports them).
"""
import math
import random
from agi import *          # noqa: F401,F403
from kit import text, paste
import ch4_figs as F
from ch4_figs import vale_cel       # noqa: F401  (for other chapters)

# ---------------------------------------------------------------- spots
# 28 the front of the practice
FL28 = 114                       # feet from here down
DOOR28 = (60, 73)                # the front door (x range), sill at y 110
DOOR_OBJ = (60, 110)             # the open door object (bottom-left)
VALE28 = (62, 110)               # Vale in the doorway
SIGN28 = (114, 158)              # the sign on its post (x range)
# 29 the treatment room
FL29 = 112
YARD_DOOR = (10, 26)             # x range on the back wall
KIT_DOOR = (136, 152)
TABLE = (58, 102)                # the examination table (x range)
TABLE_TOP = 124
VALE29 = (80, 135)               # behind the table
MURPHY_T = (64, 124)             # Murphy on the table
BED = (122, 162)                 # Murphy asleep on the jacket
# 30 the yard
FL30 = 120
DOOR30 = (16, 31)                # the back door of the house
BARREL = (50, 65)                # the rain barrel (x range)
PUMP = (92, 98)                  # the pump's body (x range)
PUMP_BASE = 128
HANDLE = (81, 116)               # the handle object (bottom-left)
STREAM = (102, 126)              # the water object
SPOUT_BUCKET = (99, 131)         # the bucket under the spout
PUMPER = (68, 130)               # Mitchell at the handle (view 72 loop 5)
POST_BUCKET = (131, 108)         # the bucket upside down on the fence post
# 31 the kennels and the goat pen
FL31 = 110
KENNELS = [(20, 44), (46, 70), (72, 96)]    # x ranges
SHY = (75, 103)                  # the shy dog object
TROUGH = (30, 66)                # the dogs' trough (x range), y 112..118
TROUGH_W = (32, 115)             # its water object
PEN_X = 104                      # the pen: x from here
PEN_Y = 146                      # the rail's foot
GOAT_A = (110, 138)
GOAT_B = (134, 130)
GTROUGH = (108, 124)             # the goats' trough on the rail (x range)
GTROUGH_W = (109, 141)
HAY = (132, 159)                 # the bales (x range)
# 32 the kitchen
FL32 = 112
KTABLE = (58, 108)
VALE32 = (40, 136)
CANDLE = (83, 113)               # the flame object
BREAD = (92, 119)
# 33 the valley
ROAD33 = [(70, 167), (74, 150), (84, 136), (90, 128)]     # the walk down
# the leaving film, on pic 28
OUT28 = (61, 118)


def piece(p, draw, pri=None, foot=None):
    """Draw on a layer of its own; only its pixels get the priority."""
    lay = Layer(255)
    draw(lay)
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    if pri is not None:
        p.pri.a[m] = pri
    if foot:
        p.pri.rect(*foot, 0)


def bands(v, rows, x1=0, x2=159):
    """A sky in flat bands: rows = [(y from, colour), ...] top down; two
    dithered rows on every seam."""
    for i, (y, c) in enumerate(rows):
        y2 = rows[i + 1][0] - 1 if i + 1 < len(rows) else None
        if y2 is None:
            break
        v.rect(x1, y, x2, y2, c)
        if i + 2 < len(rows) or True:
            nxt = rows[i + 1][1]
            if nxt is not None and i + 1 < len(rows) - 1:
                for yy in (y2 - 1, y2):
                    for x in range(x1, x2 + 1):
                        if (x + yy) % 2 == 0 and (yy == y2 or x % 4 == yy % 4):
                            v.px(x, yy, nxt)


def ridge(v, y0, amp, c, seed, base, x1=0, x2=159, step=20):
    """A line of hills: a smooth random ridge filled down to base."""
    rnd = random.Random(seed)
    pts = [rnd.uniform(-1, 1) for _ in range((x2 - x1) // step + 3)]
    for x in range(x1, x2 + 1):
        i, f = divmod((x - x1) / step, 1)
        i = int(i)
        f = (1 - math.cos(f * math.pi)) / 2
        y = round(y0 + amp * (pts[i] * (1 - f) + pts[i + 1] * f))
        v.vline(x, y, base, c)


def cloud(v, x, y, w, c=WHITE, under=LGREY):
    v.ellipse(x, y, w, 3, c)
    v.ellipse(x - w // 2, y - 2, w // 3, 3, c)
    v.ellipse(x + w // 4, y - 3, w // 3, 4, c)
    v.hline(x - w + 2, x + w - 2, y + 3, under)


def boards(v, x1, y1, x2, y2, c=WHITE, seam=LGREY, step=5):
    v.rect(x1, y1, x2, y2, c)
    for y in range(y1 + step - 1, y2, step):
        v.hline(x1, x2, y, seam)


def planks(v, x1, y1, x2, y2, c=BROWN, seam=BLACK, step=9, seed=3):
    """A wall of upright planks."""
    rnd = random.Random(seed)
    v.rect(x1, y1, x2, y2, c)
    for x in range(x1 + step - 1, x2, step):
        v.vline(x, y1, y2, seam)
        if rnd.random() < 0.5:          # a nail or a knot
            v.px(x - 4, rnd.randrange(y1 + 6, y2 - 6), seam)


def window(v, x1, y1, x2, y2, glass=BLACK, frame=WHITE, bars=True):
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    v.rect(x1, y1, x2, y2, frame)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, glass)
    if bars:
        v.vline((x1 + x2) // 2, y1, y2, frame)
        v.hline(x1, x2, (y1 + y2) // 2, frame)


def tree(v, x, base, h, seed, cols=(GREEN, LGREEN), trunk=BLACK):
    """A tree: a trunk and a crown of flat lumps, lit from the upper right.
    cols = (shade, light)."""
    rnd = random.Random(seed)
    v.rect(x - max(0, h // 24), base - h // 2, x + max(0, h // 24), base, trunk)
    cy = base - h * 2 // 3
    r0 = max(2, h // 5)
    lumps = [(x + round(r0 * 1.1 * math.cos(a)), cy + round(r0 * 1.3 * math.sin(a)), r0)
             for a in (0, 1.3, 2.5, 3.8, 5.0)] + [(x, cy, r0 + 1)]
    for lx, ly, r in lumps:
        v.ellipse(lx, ly, r, round(r * 1.6), BLACK)
    for lx, ly, r in lumps:
        v.ellipse(lx, ly, r - 1, round(r * 1.6) - 1, cols[0])
    for lx, ly, r in lumps[:1] + lumps[4:]:
        v.ellipse(lx + 1, ly - 2, max(1, r - 2), max(1, round(r * 1.2) - 2), cols[1])


AUTUMN = (BROWN, YELLOW)
RUSSET = (RED, LRED)


def tuft(v, x, y, c=LGREEN):
    v.px(x, y, c)
    v.px(x + 1, y - 1, c)
    v.px(x + 2, y, c)


# ============================================================ 128: title card
def big(v, x, y, s, c, sx=2, sy=3):
    from kit import F3
    for ch in s:
        g = F3[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    v.rect(x + i * sx, y + j * sy, x + i * sx + sx - 1, y + j * sy + sy - 1, c)
        x += 4 * sx


def title_pic():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    big(v, 60, 50, "DAY 5", WHITE, 2, 4)
    v.hline(40, 119, 78, DGREY)
    big(v, 12, 90, "A LITTLE KINDNESS", LGREY, 2, 3)
    return p


# ================================================== 28: the practice, sunrise
def bicycle(l, x, y):
    """An old bicycle leaning on the wall: (x, y) = left, ground."""
    for cx in (x + 4, x + 17):
        for a in range(0, 360, 10):
            l.px(round(cx + 4 * math.cos(math.radians(a))),
                 round(y - 6 + 6 * math.sin(math.radians(a))), BLACK)
        l.px(cx, y - 6, LGREY)
    l.line(x + 4, y - 6, x + 9, y - 14, RED)
    l.line(x + 9, y - 14, x + 16, y - 14, RED)
    l.line(x + 16, y - 14, x + 11, y - 6, RED)
    l.line(x + 11, y - 6, x + 4, y - 6, RED)
    l.line(x + 9, y - 14, x + 11, y - 6, RED)
    l.line(x + 16, y - 14, x + 17, y - 6, RED)
    l.line(x + 16, y - 14, x + 15, y - 18, BLACK)
    l.hline(x + 13, x + 17, y - 18, BLACK)
    l.hline(x + 7, x + 10, y - 16, BLACK)
    l.vline(x + 9, y - 16, y - 14, BLACK)


def practice_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    # the sky at sunrise
    bands(v, [(0, BLUE), (16, LBLUE), (34, LMAGENTA), (50, LRED), (62, YELLOW), (100, None)])
    v.ellipse(134, 76, 9, 15, WHITE)                          # the sun, half up
    for k, y in enumerate((30, 44, 56)):
        cloud(v, 120 - k * 34 + 20, y, 14 - k * 2, (LMAGENTA, LRED, YELLOW)[k],
              (MAGENTA, RED, LRED)[k])
    ridge(v, 72, 5, BLUE, 5, 100, step=26)                    # far hills
    ridge(v, 82, 4, CYAN, 9, 100, step=18)
    # the hill top
    v.rect(0, 92, 159, 167, GREEN)
    ridge(v, 93, 2, GREEN, 4, 100, step=30)
    v.rect(112, 100, 159, 101, BLACK)
    # a tree behind the house
    tree(v, 2, 66, 54, 7, AUTUMN)
    # the house: red roof, white boards
    v.poly([(4, 60), (14, 34), (106, 34), (116, 60)], BLACK)
    v.poly([(6, 59), (15, 36), (105, 36), (114, 59)], RED)
    for y in range(40, 59, 5):
        v.hline(round(15 - (y - 36) * 9 / 23) + 1, round(105 + (y - 36) * 9 / 23) - 1, y, BLACK)
    v.line(100, 37, 109, 58, LRED)                            # the lit edge
    v.rect(84, 22, 92, 36, BLACK)                             # chimney
    v.rect(85, 23, 91, 36, BROWN)
    v.vline(91, 23, 36, LRED)
    v.rect(7, 60, 113, 110, BLACK)
    boards(v, 8, 61, 112, 110)
    v.rect(8, 61, 112, 63, LGREY)                             # shadow under the eaves
    v.vline(112, 61, 110, YELLOW)                             # the corner catches the sun
    # windows (dark: no power anywhere)
    for x1 in (18, 86):
        window(v, x1, 74, x1 + 20, 94, BLACK)
        v.rect(x1 - 2, 96, x1 + 22, 97, BLACK)
        v.rect(x1 - 1, 96, x1 + 21, 96, LGREY)
    v.rect(19, 75, 22, 93, LCYAN)                             # a curtain
    v.rect(104, 75, 105, 93, LCYAN)
    # the porch roof and the door
    d1, d2 = DOOR28
    v.poly([(d1 - 10, 72), (d1 - 6, 66), (d2 + 6, 66), (d2 + 10, 72)], BLACK)
    v.poly([(d1 - 8, 71), (d1 - 5, 67), (d2 + 5, 67), (d2 + 8, 71)], RED)
    v.vline(d1 - 8, 72, 110, BLACK)
    v.vline(d2 + 8, 72, 110, BLACK)
    v.vline(d1 - 7, 72, 110, LGREY)
    v.vline(d2 + 7, 72, 110, LGREY)
    v.rect(d1 - 1, 73, d2 + 1, 110, BLACK)
    v.rect(d1, 74, d2, 110, BROWN)
    v.rect(d1 + 2, 77, d2 - 2, 88, BLACK)                     # the door's window
    v.rect(d1 + 3, 78, d2 - 3, 87, BLUE)
    v.rect(d1 + 2, 92, d2 - 2, 107, BLACK)
    v.rect(d1 + 3, 93, d2 - 3, 106, BROWN)
    v.px(d2 - 1, 92, YELLOW)                                  # the knob
    v.rect(d1 + 4, 80, d2 - 4, 85, WHITE)                     # a card in the window
    v.hline(d1 + 5, d2 - 5, 82, BLACK)
    v.hline(d1 + 5, d2 - 6, 84, BLACK)
    # a paw print over the porch
    v.rect(d1 + 3, 61, d2 - 3, 65, WHITE)
    for dx in (0, 2, 4):
        v.px(d1 + 5 + dx, 62, GREEN)
    v.rect(d1 + 6, 63, d1 + 8, 64, GREEN)
    # the step
    v.rect(d1 - 9, 111, d2 + 9, 113, BLACK)
    v.rect(d1 - 8, 111, d2 + 8, 112, LGREY)
    # a bench under the left window
    v.rect(14, 101, 44, 103, BLACK)
    v.rect(15, 101, 43, 102, BROWN)
    for x in (16, 42):
        v.vline(x, 103, 110, BLACK)
    v.rect(14, 92, 44, 93, BLACK) if False else None
    # the path
    v.poly([(d1 - 4, 114), (d2 + 4, 114), (d2 + 26, 167), (d1 - 22, 167)], BROWN)
    # the fence, the valley side
    for x in range(114, 160, 6):
        v.rect(x, 93, x + 2, 106, BLACK)
        v.rect(x, 94, x + 1, 106, WHITE)
    v.hline(112, 159, 97, BLACK)
    v.hline(112, 159, 98, WHITE)
    v.hline(112, 159, 103, LGREY)
    # the sign on its post
    s1, s2 = SIGN28

    def sign(l):
        l.rect(s1 + 21, 88, s1 + 23, 127, BLACK)
        l.vline(s1 + 22, 89, 126, BROWN)
        l.rect(s1, 90, s2, 110, BLACK)
        l.rect(s1 + 1, 91, s2 - 1, 109, WHITE)
        l.rect(s1 + 1, 91, s2 - 1, 92, LGREY)
        text(l, s1 + 9, 94, "HILLTOP", GREEN)
        text(l, s1 + 3, 101, "VETERINARY", BLACK)
        l.hline(s1 + 3, s2 - 3, 107, RED)
    piece(p, sign, band(127), (s1 + 19, 125, s1 + 25, 127))
    # the long shadow of the post, away from the sun
    v.line(s1 + 19, 128, s1 - 4, 132, BLACK)
    # the bicycle against the wall, flower pots
    piece(p, lambda l: bicycle(l, 84, 111), 8)
    for x in (48, 78):
        v.rect(x, 106, x + 4, 110, BLACK)
        v.rect(x + 1, 107, x + 3, 110, BROWN)
        v.px(x + 1, 104, LRED)
        v.px(x + 3, 105, YELLOW)
        v.px(x + 2, 105, GREEN)
    # grass tufts
    rnd = random.Random(11)
    for _ in range(26):
        x, y = rnd.randrange(2, 156), rnd.randrange(118, 166)
        if not (d1 - 24 < x < d2 + 28):
            tuft(v, x, y)
    # barriers: the house front, with the door's gap; the fence
    pr.hline(0, 159, FL28 - 1, 0)
    return p


# ================================================== 29: the treatment room
def cabinet(v, x1, y1, x2, y2):
    v.rect(x1, y1, x2, y2, BLACK)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, WHITE)
    mid = (x1 + x2) // 2
    v.rect(x1 + 2, y1 + 2, mid - 1, y1 + 40, LCYAN)
    v.rect(mid + 1, y1 + 2, x2 - 2, y1 + 40, LCYAN)
    for y in (y1 + 14, y1 + 27, y1 + 40):
        v.hline(x1 + 2, x2 - 2, y, LGREY)
    v.vline(mid, y1 + 1, y2 - 1, BLACK)
    # what is left: three bottles and a box
    for bx, by, c in ((x1 + 4, y1 + 13, BROWN), (x1 + 8, y1 + 13, BLUE),
                      (mid + 4, y1 + 26, BROWN)):
        v.rect(bx, by - 5, bx + 1, by, c)
        v.px(bx, by - 6, BLACK)
    v.rect(mid + 3, y1 + 35, mid + 9, y1 + 39, WHITE)
    v.px(mid + 6, y1 + 37, RED)
    v.hline(mid + 5, mid + 7, y1 + 37, RED)
    v.vline(mid + 6, y1 + 36, y1 + 38, RED)
    v.line(x1 + 3, y1 + 10, x1 + 7, y1 + 3, WHITE)          # glass shine
    v.hline(x1 + 1, x2 - 1, y1 + 43, BLACK)
    v.px(mid - 2, y1 + 55, BLACK)
    v.px(mid + 2, y1 + 55, BLACK)


def inner_door(v, x1, x2, y2, name, c=BROWN, hi=YELLOW, glass=None):
    v.rect(x1 - 2, y2 - 44, x2 + 2, y2, BLACK)
    v.rect(x1 - 1, y2 - 43, x2 + 1, y2, WHITE)
    v.rect(x1, y2 - 42, x2, y2, BLACK)
    v.rect(x1 + 1, y2 - 41, x2 - 1, y2, c)
    if glass is not None:
        v.rect(x1 + 3, y2 - 38, x2 - 3, y2 - 26, BLACK)
        v.rect(x1 + 4, y2 - 37, x2 - 4, y2 - 27, glass)
    else:
        v.frame(x1 + 3, y2 - 38, x2 - 3, y2 - 24, BLACK)
    v.frame(x1 + 3, y2 - 20, x2 - 3, y2 - 4, BLACK)
    v.px(x2 - 2, y2 - 22, hi)
    w = len(name) * 4 + 2
    cx = (x1 + x2) // 2
    v.rect(cx - w // 2, y2 - 53, cx - w // 2 + w, y2 - 46, BLACK)
    v.rect(cx - w // 2 + 1, y2 - 52, cx - w // 2 + w - 1, y2 - 47, WHITE)
    text(v, cx - w // 2 + 2, y2 - 52, name, BLACK)


def exam_table(l, x1, x2, top, foot):
    l.rect(x1, top, x2, top + 5, BLACK)                    # the steel top
    l.rect(x1 + 1, top + 1, x2 - 1, top + 4, LGREY)
    l.hline(x1 + 1, x2 - 1, top + 1, WHITE)
    l.hline(x1 + 1, x2 - 1, top + 4, DGREY)
    mid = (x1 + x2) // 2
    l.rect(mid - 5, top + 6, mid + 5, foot - 3, BLACK)     # the column
    l.rect(mid - 4, top + 6, mid + 4, foot - 3, DGREY)
    l.vline(mid - 3, top + 6, foot - 3, LGREY)
    l.rect(x1 + 8, foot - 3, x2 - 8, foot, BLACK)          # the foot
    l.rect(x1 + 9, foot - 2, x2 - 9, foot - 1, DGREY)
    l.rect(mid + 7, top + 10, mid + 12, top + 12, BLACK)   # the pedal
    l.px(mid + 6, top + 11, BLACK)


def treatment_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL29 - 3
    v.rect(0, 0, 159, 7, DGREY)                            # ceiling
    v.hline(0, 159, 8, BLACK)
    v.rect(60, 3, 100, 6, BLACK)                           # a dead strip light
    v.rect(61, 4, 99, 5, LGREY)
    v.rect(0, 9, 159, 78, LCYAN)
    v.rect(0, 79, 159, wall, CYAN)                         # the dado
    v.hline(0, 159, 79, BLACK)
    v.hline(0, 159, 80, WHITE)
    # the floor: one colour, a shadow strip under the wall
    v.rect(0, wall + 1, 159, 167, LGREY)
    v.rect(0, wall + 1, 159, wall + 2, DGREY)
    v.hline(0, 159, wall + 1, BLACK)
    # the doors
    y1, y2 = YARD_DOOR
    inner_door(v, y1, y2, wall, "YARD", GREEN, YELLOW, glass=LGREEN)
    v.rect(y1 + 4, wall - 31, y2 - 4, wall - 27, GREEN)    # grass through the glass
    v.rect(y1 + 4, wall - 37, y2 - 4, wall - 32, LBLUE)
    k1, k2 = KIT_DOOR
    inner_door(v, k1, k2, wall, "PRIVATE", BROWN)
    # the medicine cabinet
    cabinet(v, 34, 36, 60, wall)
    # a poster: the dog
    v.rect(66, 24, 88, 58, BLACK)
    v.rect(67, 25, 87, 57, WHITE)
    F.put(v, [".n.........n..", "nnn........n..", "nknn.......n..", "nnnnnnnnnnnn..",
              ".rnnnnnnnnnn..", "...nnnnnnnnn..", "...nn....nn...", "...n.n...n.n..",
              "...n.n...n.n.."], 70, 29)
    text(v, 70, 41, "DOG", BLACK)
    for y in (49, 51, 53):
        v.hline(71, 84, y, LGREY)
    v.px(69, 49, RED)
    v.px(69, 51, BLUE)
    v.px(69, 53, GREEN)
    # the window: morning over the valley
    window(v, 94, 24, 126, 58, LBLUE, WHITE)
    v.rect(95, 44, 109, 57, GREEN)
    v.rect(111, 44, 125, 57, GREEN)
    v.rect(95, 40, 109, 43, CYAN)
    v.rect(111, 42, 125, 43, CYAN)
    v.rect(96, 28, 102, 29, WHITE)
    v.rect(114, 31, 122, 32, WHITE)
    v.rect(92, 60, 128, 61, BLACK)
    v.rect(93, 60, 127, 60, WHITE)
    # the light it throws on the floor
    v.poly([(96, wall + 6), (126, wall + 6), (136, wall + 16), (104, wall + 16)], WHITE)
    v.line(113, wall + 6, 121, wall + 16, LGREY)
    # the counter under the window: a basin, an oil lamp, jars
    v.rect(90, 86, 127, wall, BLACK)
    v.rect(91, 87, 126, wall, WHITE)
    v.rect(91, 87, 126, 89, LGREY)
    v.hline(90, 127, 90, BLACK)
    v.vline(110, 91, wall, BLACK)
    v.px(107, 98, BLACK)
    v.px(113, 98, BLACK)
    v.rect(94, 83, 104, 86, BLACK)                         # the basin
    v.rect(95, 84, 103, 85, LGREY)
    v.rect(98, 78, 99, 83, DGREY)                          # its dry tap
    v.hline(98, 101, 78, DGREY)
    v.rect(113, 79, 117, 86, BLACK)                        # the oil lamp
    v.rect(114, 82, 116, 85, YELLOW)
    v.rect(114, 76, 116, 80, LCYAN)
    v.px(115, 75, BLACK)
    for x, c in ((121, RED), (124, BROWN)):
        v.rect(x, 82, x + 1, 86, c)
        v.px(x, 81, WHITE)
    # the clock: stopped at 6:12
    v.ellipse(18, 30, 6, 10, BLACK)
    v.ellipse(18, 30, 5, 9, WHITE)
    v.vline(18, 30, 36, BLACK)
    v.line(18, 30, 20, 25, BLACK)
    # a stool
    def stool(l):
        l.rect(24, 134, 36, 137, BLACK)
        l.rect(25, 135, 35, 136, RED)
        l.hline(25, 35, 135, LRED)
        for x in (25, 30, 35):
            l.vline(x, 138, 147, BLACK)
        l.hline(25, 35, 143, DGREY)
    piece(p, stool, band(147), (24, 145, 36, 147))
    # the examination table, free-standing
    t1, t2 = TABLE
    piece(p, lambda l: exam_table(l, t1, t2, TABLE_TOP, TABLE_TOP + 20), band(TABLE_TOP + 20),
          (t1 + 6, TABLE_TOP + 16, t2 - 6, TABLE_TOP + 20))
    v.rect(t1 + 6, TABLE_TOP + 21, t2 - 6, TABLE_TOP + 22, DGREY)        # its shadow

    def trolley(l):                                        # the instrument trolley
        x = t2 + 8
        l.rect(x, 121, x + 14, 124, BLACK)
        l.rect(x + 1, 122, x + 13, 123, WHITE)
        l.rect(x, 133, x + 14, 135, BLACK)
        l.hline(x + 1, x + 13, 134, LGREY)
        for lx in (x, x + 14):
            l.vline(lx, 124, 142, BLACK)
            l.px(lx, 143, DGREY)
        l.rect(x + 3, 118, x + 5, 121, LCYAN)              # a kidney dish, a bottle
        l.rect(x + 8, 116, x + 9, 121, BROWN)
        l.px(x + 8, 115, WHITE)
        l.hline(x + 10, x + 12, 120, LGREY)
    piece(p, trolley, band(143), (t2 + 8, 140, t2 + 22, 143))
    pr.hline(0, 159, FL29 - 1, 0)
    return p


# ========================================================== 30: the yard
def barrel(l, x1, x2, top, base):
    l.rect(x1, top + 2, x2, base, BLACK)
    l.rect(x1 + 1, top + 2, x2 - 1, base - 1, BROWN)
    l.vline(x2 - 2, top + 3, base - 2, YELLOW)
    for x in range(x1 + 4, x2 - 2, 4):
        l.vline(x, top + 4, base - 1, BLACK)
    for y in (top + 8, base - 6):
        l.hline(x1, x2, y, BLACK)
        l.hline(x1 + 1, x2 - 1, y + 1, DGREY)
    l.ellipse((x1 + x2) // 2, top + 2, (x2 - x1) // 2, 3, BLACK)
    l.ellipse((x1 + x2) // 2, top + 2, (x2 - x1) // 2 - 1, 2, GREEN)
    l.hline(x1 + 4, x1 + 7, top + 2, LGREEN)


def pump_body(l, x1, x2, base):
    """The hand pump without its handle: red cast iron on a stone slab, the
    spout on the right, the handle's fork on the left of its head."""
    cx = (x1 + x2) // 2
    l.ellipse(cx + 3, base + 2, 16, 5, BLACK)              # the slab
    l.ellipse(cx + 3, base + 1, 15, 4, LGREY)
    l.hline(cx - 8, cx + 14, base + 4, DGREY)
    l.rect(x1, base - 22, x2, base, BLACK)                 # the column
    l.rect(x1 + 1, base - 21, x2 - 1, base, RED)
    l.vline(x2 - 2, base - 20, base - 1, LRED)
    l.rect(x1 - 1, base - 2, x2 + 1, base, BLACK)
    l.rect(x1 - 1, base - 27, x2 + 1, base - 22, BLACK)    # the head
    l.rect(x1, base - 26, x2, base - 23, RED)
    l.hline(x1, x2, base - 26, LRED)
    l.rect(x2, base - 16, x2 + 7, base - 12, BLACK)        # the spout
    l.rect(x2, base - 15, x2 + 6, base - 13, RED)
    l.rect(x2 + 4, base - 12, x2 + 7, base - 10, BLACK)
    l.rect(x1 - 3, base - 26, x1 - 1, base - 22, BLACK)    # the handle's fork
    l.px(x1 - 2, base - 24, LGREY)


def yard_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    bands(v, [(0, LBLUE), (30, LCYAN), (70, None)])
    cloud(v, 96, 14, 16)
    cloud(v, 140, 30, 12)
    cloud(v, 66, 34, 8)
    ridge(v, 52, 5, BLUE, 3, 70, step=30)                  # far hills
    ridge(v, 60, 3, GREEN, 8, 70, step=22)                 # the wooded slope
    v.rect(0, 66, 159, 99, LGREEN)                         # the meadow beyond the fence
    v.poly([(60, 66), (100, 66), (108, 78), (50, 78)], YELLOW)      # a stubble field
    v.poly([(104, 66), (159, 66), (159, 74), (112, 76)], BROWN)     # a ploughed one
    for x, y, s in ((120, 72, 9), (70, 70, 8), (140, 70, 10)):
        tree(v, x, y + 12, 26, s, (AUTUMN, (GREEN, LGREEN), RUSSET)[s % 3])
    # the yard
    v.rect(0, 100, 159, 167, GREEN)
    # the fence along the back
    for x in range(54, 160, 14):
        v.rect(x, 84, x + 2, 104, BLACK)
        v.vline(x + 1, 85, 103, BROWN)
    for y in (88, 96):
        v.rect(50, y, 159, y + 2, BLACK)
        v.hline(50, 159, y + 1, BROWN)
    # the kitchen garden against the fence
    v.rect(66, 104, 122, 110, BLACK)
    v.rect(67, 105, 121, 109, BROWN)
    for x in range(70, 120, 6):
        v.px(x, 105, LGREEN)
        v.px(x + 1, 104, LGREEN)
        v.px(x + 2, 105, GREEN)
    # the back of the house
    v.rect(0, 12, 48, 114, BLACK)
    boards(v, 0, 20, 47, 114)
    v.rect(0, 12, 50, 19, BLACK)
    v.rect(0, 13, 49, 18, RED)
    v.hline(0, 49, 13, LRED)
    v.rect(0, 20, 47, 22, LGREY)
    v.vline(47, 20, 114, YELLOW)
    window(v, 4, 40, 12, 58, BLACK, WHITE, bars=False)
    d1, d2 = DOOR30
    v.rect(d1 - 1, 71, d2 + 1, 114, BLACK)
    v.rect(d1, 72, d2, 114, GREEN)
    v.rect(d1 + 3, 76, d2 - 3, 90, BLACK)
    v.rect(d1 + 4, 77, d2 - 4, 89, BLUE)
    v.frame(d1 + 3, 94, d2 - 3, 110, BLACK)
    v.px(d2 - 2, 92, YELLOW)
    v.rect(d1 - 3, 115, d2 + 3, 117, BLACK)
    v.rect(d1 - 2, 115, d2 + 2, 116, LGREY)
    # the gutter and the downpipe into the barrel
    v.rect(44, 20, 46, 90, BLACK)
    v.vline(45, 20, 90, DGREY)
    v.line(45, 90, 54, 93, BLACK)
    # the washing line: bandages drying
    v.vline(147, 50, 104, BLACK)
    v.vline(148, 50, 104, BROWN)
    v.line(47, 44, 147, 52, BLACK)
    for k, x in enumerate(range(66, 138, 10)):
        y = round(44 + (x - 47) * 8 / 100)
        h = (9, 13, 7, 11, 13, 8, 10, 12)[k]
        v.rect(x, y + 1, x + 4, y + h, BLACK)
        v.rect(x + 1, y + 1, x + 3, y + h - 1, WHITE)
        v.vline(x + 3, y + 2, y + h - 1, LGREY)
    # the stable's corner on the right, and the path to it
    v.poly([(96, 148), (159, 134), (159, 150), (110, 167), (84, 167)], BROWN)
    v.rect(150, 60, 159, 124, BLACK)
    planks(v, 151, 66, 159, 124, BROWN, BLACK, 5)
    v.poly([(146, 66), (159, 56), (159, 66)], BLACK)
    v.poly([(149, 65), (159, 58), (159, 65)], DGREY)
    # the barrel and the pump, free-standing
    b1, b2 = BARREL
    piece(p, lambda l: barrel(l, b1, b2, 92, 122), band(122), (b1, 119, b2, 122))
    v.hline(b1 - 6, b1 - 1, 122, BLACK)                    # its shadow, sun from the right
    u1, u2 = PUMP
    piece(p, lambda l: pump_body(l, u1, u2, PUMP_BASE), band(130), (u1 - 2, 126, u2 + 2, 129))
    # the post where the bucket hangs
    bx, by = POST_BUCKET

    def post(l):
        l.rect(bx + 3, by, bx + 5, by + 16, BLACK)
        l.vline(bx + 4, by + 1, by + 15, BROWN)
    piece(p, post, band(by + 16), (bx + 2, by + 14, bx + 6, by + 16))
    rnd = random.Random(5)
    for _ in range(30):
        x, y = rnd.randrange(2, 150), rnd.randrange(124, 166)
        if p.vis.a[y, x] == GREEN and p.vis.a[y - 1, x + 1] == GREEN:
            tuft(v, x, y)
    pr.hline(0, 159, FL30 - 1, 0)
    return p


# ============================================ 31: the kennels and the goats
SIT_DOG = [
    "..n....n..",
    ".nnn..nnn.",
    ".nnnnnnnn.",
    ".nknnnnkn.",
    ".nnnnnnnn.",
    "..nnkknn..",
    "..nnrrnn..",
    "...nnnn...",
    "..nwwwwn..",
    ".nnwwwwnn.",
    ".nnwwwwnn.",
    ".nnnwwnnn.",
    ".nn.nn.nn.",
]
SMALL_DOG = [
    ".w.....w.",
    ".ww...ww.",
    ".wwwwwww.",
    ".wkwwwkw.",
    ".wwwkwww.",
    "..wwrww..",
    ".wwwwwww.",
    "wwwwwwwww",
    "ww.www.ww",
]
RABBIT = ["..w.w...", "..w.w...", ".wwww...", ".wkwwwww", ".wwwwwwww", "..ww..ww"]
CAT = ["k...k...", "kk.kk...", "kkkkk...", "kykyk.kk", "kkkkkkkk", ".kkkkkk.", ".k.kk.k."]


def kennel(v, x1, x2, y1, y2, name):
    v.rect(x1, y1, x2, y2, BLACK)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, DGREY)
    v.rect(x1 + 2, y1 + 8, x2 - 2, y2 - 1, BLACK)          # the dark inside
    v.rect(x1 + 2, y2 - 4, x2 - 2, y2 - 1, BROWN)          # a blanket on its floor
    v.rect(x1 + 4, y1 + 2, x1 + 4 + len(name) * 4, y1 + 6, WHITE)
    text(v, x1 + 5, y1 + 2, name, BLACK)


def bars(p, x1, x2, y1, y2, pri):
    for x in range(x1 + 2, x2 - 1, 4):
        p.vis.vline(x, y1, y2, LGREY)
        p.pri.vline(x, y1, y2, pri)
    p.vis.hline(x1 + 2, x2 - 2, (y1 + y2) // 2, LGREY)
    p.pri.hline(x1 + 2, x2 - 2, (y1 + y2) // 2, pri)


def bale(l, x, y, w=20, h=9):
    l.rect(x, y - h, x + w, y, BLACK)
    l.rect(x + 1, y - h + 1, x + w - 1, y - 1, YELLOW)
    l.hline(x + 1, x + w - 1, y - 1, BROWN)
    for sx in (x + w // 3, x + 2 * w // 3):
        l.vline(sx, y - h + 1, y - 1, BROWN)
    l.hline(x + 3, x + 6, y - h + 3, WHITE)


def barn_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL31 - 3
    planks(v, 0, 0, 159, wall, BROWN, BLACK, 9)
    v.rect(0, 0, 159, 5, BLACK)                            # the dark under the roof
    v.rect(0, 12, 159, 16, BLACK)                          # a tie beam
    v.rect(0, 13, 159, 15, DGREY)
    for x in (30, 100):
        v.poly([(x, 12), (x + 10, 0), (x + 13, 0), (x + 3, 12)], BLACK)
    # the open door on the left: daylight
    v.rect(0, 30, 13, wall, BLACK)
    v.rect(0, 31, 12, wall, LCYAN)
    v.rect(0, 70, 12, wall, GREEN)
    v.rect(0, 62, 12, 69, LGREEN)
    v.rect(2, 40, 8, 42, WHITE)
    # the floor: concrete, one colour
    v.rect(0, wall + 1, 159, 167, LGREY)
    v.rect(0, wall + 1, 159, wall + 2, DGREY)
    v.hline(0, 159, wall + 1, BLACK)
    v.poly([(0, wall + 3), (13, wall + 3), (26, 136), (0, 136)], WHITE)   # light from the door
    # hutches on top of the kennels
    for x1, beast, bx in ((22, RABBIT, 27), (52, CAT, 58), (76, RABBIT, 80)):
        v.rect(x1, 40, x1 + 20, 55, BLACK)
        v.rect(x1 + 1, 41, x1 + 19, 54, DGREY)
        v.rect(x1 + 2, 42, x1 + 18, 53, BLACK)
        F.put(v, beast, bx, 47 if beast is RABBIT else 46,
              dict(F.CMAP, k=DGREY) if beast is CAT else None)
        v.hline(x1 + 2, x1 + 18, 53, YELLOW)
        for x in range(x1 + 3, x1 + 19, 3):
            v.vline(x, 42, 53, LGREY)
    # the kennels
    names = ("BO", "PIP", "?")
    for (x1, x2), nm in zip(KENNELS, names):
        kennel(v, x1, x2, 56, wall, nm)
    F.put(v, SIT_DOG, KENNELS[0][0] + 7, wall - 17)
    F.put(v, SMALL_DOG, KENNELS[1][0] + 8, wall - 13)
    for x1, x2 in KENNELS:
        bars(p, x1, x2, 64, wall - 1, 9)
    # the lantern on the beam, a pitchfork, a sack of feed
    v.vline(118, 16, 24, BLACK)
    v.rect(115, 24, 121, 34, BLACK)
    v.rect(116, 26, 120, 32, LCYAN)
    v.px(118, 30, DGREY)
    v.line(100, wall, 101, 52, BLACK)
    for dx in (-2, 0, 2):
        v.vline(101 + dx, 46, 52, BLACK)
    v.hline(99, 103, 52, BLACK)
    # the goat pen: straw, the back wall, the rail in front
    for x, y in ((112, 114), (126, 124), (140, 112), (150, 131), (120, 139), (146, 118), (108, 130), (138, 141)):
        v.hline(x, x + 4, y, YELLOW)
        v.hline(x + 2, x + 6, y + 1, BROWN)
    window(v, 126, 44, 146, 62, LCYAN, BROWN)
    v.rect(127, 56, 135, 61, GREEN)
    v.rect(137, 56, 145, 61, GREEN)

    def rail(l):
        for x in (PEN_X, 131, 157):
            l.rect(x, PEN_Y - 24, x + 2, PEN_Y, BLACK)
            l.vline(x + 1, PEN_Y - 23, PEN_Y - 1, BROWN)
        for y in (PEN_Y - 20, PEN_Y - 11):
            l.rect(PEN_X, y, 159, y + 2, BLACK)
            l.hline(PEN_X + 1, 159, y + 1, YELLOW if y == PEN_Y - 20 else BROWN)
        g1, g2 = GTROUGH                                     # the trough hangs on it
        l.rect(g1, PEN_Y - 9, g2, PEN_Y - 2, BLACK)
        l.rect(g1 + 1, PEN_Y - 8, g2 - 1, PEN_Y - 3, DGREY)
        l.hline(g1 + 1, g2 - 1, PEN_Y - 8, BLACK)
    piece(p, rail, band(PEN_Y), None)
    v.line(PEN_X + 1, PEN_Y - 19, PEN_X + 9, wall - 18, BLACK)         # the side rail, going back
    v.line(PEN_X + 1, PEN_Y - 10, PEN_X + 9, wall - 9, BLACK)
    v.rect(PEN_X + 9, wall - 22, PEN_X + 10, wall, BLACK)
    pr.vline(PEN_X, wall + 1, PEN_Y, 0)
    pr.vline(PEN_X + 1, wall + 1, PEN_Y, 0)
    # the dogs' trough
    t1, t2 = TROUGH

    def trough(l):
        l.poly([(t1, 112), (t2, 112), (t2 - 2, 119), (t1 + 2, 119)], BLACK)
        l.rect(t1 + 2, 113, t2 - 2, 117, DGREY)
        l.hline(t1 + 2, t2 - 2, 113, BLACK)
        l.hline(t1 + 3, t2 - 3, 118, LGREY)
    piece(p, trough, band(119), (t1, 115, t2, 119))
    # hay bales in the corner
    h1, h2 = HAY

    def hay(l):
        bale(l, h1, 166, 24, 11)
        bale(l, h1 + 7, 155, 20, 9)
        for x, y in ((h1 - 6, 165), (h1 - 10, 166)):
            l.hline(x, x + 3, y, YELLOW)
    piece(p, hay, band(166), (h1, 160, 159, 166))
    pr.hline(0, 159, FL31 - 1, 0)
    pr.hline(PEN_X, 159, PEN_Y, 0)
    return p


# ====================================================== 32: the kitchen
def stove(v, x1, x2, top, base):
    v.rect(x1 + 8, 0, x1 + 15, top, BLACK)                 # the pipe
    v.rect(x1 + 10, 0, x1 + 12, top, DGREY)
    v.rect(x1, top, x2, base, BLACK)
    v.rect(x1 + 1, top + 1, x2 - 1, top + 3, DGREY)
    v.frame(x1 + 4, top + 10, x2 - 4, top + 30, DGREY)     # the fire door
    for i, x in enumerate(range(x1 + 7, x2 - 6, 3)):
        v.vline(x, top + 14, top + 26, LRED if i % 2 else YELLOW)
    v.hline(x1 + 6, x2 - 6, top + 26, RED)
    v.px(x2 - 6, top + 20, LGREY)
    v.rect(x1 + 3, base - 3, x1 + 5, base, DGREY)
    v.rect(x2 - 5, base - 3, x2 - 3, base, DGREY)
    # the kettle
    v.rect(x2 - 14, top - 8, x2 - 5, top - 1, BLACK)
    v.rect(x2 - 13, top - 7, x2 - 6, top - 1, LGREY)
    v.hline(x2 - 12, x2 - 7, top - 10, BLACK)
    v.px(x2 - 13, top - 9, BLACK)
    v.px(x2 - 6, top - 9, BLACK)
    v.line(x2 - 5, top - 5, x2 - 2, top - 8, BLACK)


def chair32(l, x, y):
    """A wooden chair from the side, its back on the right: (x, y) = left, floor."""
    l.rect(x + 10, y - 32, x + 12, y, BLACK)               # the back post and leg
    l.vline(x + 11, y - 31, y - 1, YELLOW)
    l.rect(x, y - 16, x + 12, y - 13, BLACK)               # the seat
    l.hline(x + 1, x + 11, y - 15, YELLOW)
    l.rect(x, y - 13, x + 2, y, BLACK)                     # the front leg
    l.vline(x + 1, y - 13, y - 1, YELLOW)
    l.hline(x + 2, x + 10, y - 6, BLACK)
    for yy in (y - 29, y - 24):
        l.rect(x + 8, yy, x + 10, yy + 1, BLACK)


def kitchen_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL32 - 3
    # the wall: wood panelling, dark towards the ceiling
    planks(v, 0, 0, 159, wall, BROWN, BLACK, 13, seed=8)
    v.rect(0, 0, 159, 14, BLACK)
    for y in (15, 16, 17):
        for x in range(160):
            if (x + y) % 2 == 0:
                v.px(x, y, BLACK)
    # the floor: one colour
    v.rect(0, wall + 1, 159, 167, DGREY)
    v.rect(0, wall + 1, 159, wall + 2, BLACK)
    # the window: dusk
    window(v, 102, 26, 132, 58, BLUE, LGREY)
    for x1, x2 in ((103, 116), (118, 131)):
        v.rect(x1, 46, x2, 50, MAGENTA)
        v.rect(x1, 51, x2, 53, LRED)
        v.rect(x1, 54, x2, 57, BLACK)
    v.px(108, 31, WHITE)
    v.px(124, 36, WHITE)
    v.rect(100, 60, 134, 61, BLACK)
    v.hline(101, 133, 60, LGREY)
    v.rect(108, 55, 110, 59, BLACK)                        # a plant on the sill
    v.px(108, 53, GREEN)
    v.px(110, 52, GREEN)
    v.px(109, 54, GREEN)
    # the stove
    stove(v, 8, 38, 64, wall)
    v.rect(7, 63, 39, 63, DGREY)
    for k in range(5):                                     # its glow on the floor
        v.hline(12 + k, 34 - k, wall + 3 + k, LRED if k < 2 else RED)
    # shelves: jars and tins, not many
    for y in (36, 52):
        v.rect(48, y, 92, y + 1, BLACK)
    for x, c, h in ((50, LGREY, 7), (56, RED, 5), (62, LGREY, 8), (74, YELLOW, 6),
                    (86, LGREY, 7)):
        v.rect(x, 36 - h, x + 3, 35, BLACK)
        v.rect(x + 1, 36 - h + 1, x + 2, 35, c)
    for x, c, h in ((52, BROWN, 9), (60, WHITE, 6), (80, GREEN, 8)):
        v.rect(x, 52 - h, x + 4, 51, BLACK)
        v.rect(x + 1, 52 - h + 1, x + 3, 51, c)
    for x in (66, 70, 74):                                 # mugs on hooks
        v.rect(x, 54, x + 2, 57, WHITE)
        v.px(x + 3, 55, WHITE)
    # the dead fridge: a cupboard now
    v.rect(138, 46, 156, wall, BLACK)
    v.rect(139, 47, 155, wall, LGREY)
    v.hline(139, 155, 66, BLACK)
    v.vline(141, 52, 60, DGREY)
    v.vline(141, 72, 90, DGREY)
    v.rect(145, 72, 152, 80, WHITE)                        # a note under a magnet
    v.hline(146, 151, 74, BLACK)
    v.hline(146, 150, 76, BLACK)
    v.hline(146, 151, 78, BLACK)
    v.px(148, 71, RED)
    # the sink under the window, a bucket for a tap
    v.rect(98, 84, 136, wall, BLACK)
    v.rect(99, 85, 135, wall, YELLOW)
    v.rect(99, 85, 135, 87, LGREY)
    v.vline(117, 89, wall, BLACK)
    v.rect(104, 78, 112, 84, BLACK)
    v.rect(105, 79, 111, 84, DGREY)
    v.hline(105, 111, 79, LCYAN)
    # the table and two chairs, free-standing
    k1, k2 = KTABLE

    def table(l):
        l.poly([(k1 + 3, 114), (k2 - 3, 114), (k2, 121), (k1, 121)], BLACK)
        l.poly([(k1 + 4, 115), (k2 - 4, 115), (k2 - 2, 120), (k1 + 2, 120)], YELLOW)
        l.rect(k1, 121, k2, 123, BLACK)
        l.hline(k1 + 1, k2 - 1, 122, BROWN)
        for x in (k1 + 2, k2 - 3):
            l.rect(x, 124, x + 1, 141, BLACK)
        # a candle in a saucer
        cx0 = CANDLE[0]
        l.rect(cx0 - 2, 116, cx0 + 4, 117, WHITE)
        l.rect(cx0, 110, cx0 + 2, 116, WHITE)
        l.vline(cx0, 110, 116, LGREY)
        l.rect(k1 + 8, 116, k1 + 13, 118, WHITE)             # a plate
        l.rect(k1 + 16, 113, k1 + 18, 117, LCYAN)            # a glass
    piece(p, table, band(141), (k1 + 2, 138, k2 - 2, 141))
    piece(p, lambda l: chair32(l, k2 + 4, 141), band(141), (k2 + 4, 138, k2 + 16, 141))
    pr.hline(0, 159, FL32 - 1, 0)
    return p


# ======================================================= 33: the valley
def valley_pic():
    p = Picture()
    v = p.vis
    bands(v, [(0, LBLUE), (26, LCYAN), (64, None)])
    cloud(v, 40, 16, 18)
    cloud(v, 118, 28, 14)
    cloud(v, 84, 40, 9)
    ridge(v, 54, 5, BLUE, 12, 80, step=32)                 # the far side of the valley
    ridge(v, 62, 3, CYAN, 6, 80, step=20)
    # the valley floor: fields
    v.rect(0, 70, 159, 120, LGREEN)
    fields = [([(0, 70), (40, 70), (30, 84), (0, 86)], GREEN),
              ([(44, 70), (86, 70), (92, 82), (36, 84)], YELLOW),
              ([(120, 70), (159, 70), (159, 82), (128, 82)], BROWN),
              ([(0, 90), (34, 88), (40, 104), (0, 108)], YELLOW),
              ([(96, 86), (140, 84), (150, 100), (104, 102)], GREEN),
              ([(48, 96), (88, 94), (92, 110), (44, 112)], BROWN)]
    for pts, c in fields:
        v.poly(pts, c)
        for i in range(len(pts)):
            v.line(*pts[i], *pts[(i + 1) % len(pts)], BLACK)
    for k in range(4):                                     # furrows
        v.line(52 + k * 9, 97, 50 + k * 10, 110, BLACK)
    # the river, with alders along it
    river = [(159, 66), (140, 70), (112, 76), (100, 84), (98, 92), (120, 104), (159, 112)]
    for (xa, ya), (xb, yb) in zip(river, river[1:]):
        for t in range(41):
            x = xa + (xb - xa) * t / 40
            y = ya + (yb - ya) * t / 40
            w = 1 + (y - 66) / 12
            v.hline(round(x - w), round(x + w), round(y), LCYAN)
    for x, y in ((108, 74), (94, 86), (104, 99), (128, 104), (146, 106)):
        v.ellipse(x - 5, y, 3, 4, GREEN)
        v.ellipse(x - 5, y - 1, 2, 3, BROWN if x % 4 == 0 else GREEN)
    # the mill, small, where the river bends
    v.rect(102, 85, 110, 92, BLACK)
    v.rect(103, 87, 109, 92, WHITE)
    v.poly([(101, 87), (106, 82), (111, 87)], BLACK)
    v.poly([(103, 86), (106, 83), (109, 86)], RED)
    v.ellipse(101, 91, 2, 3, BLACK)
    v.px(101, 91, BROWN)
    # woods
    for x, y, s in ((14, 96, 1), (24, 100, 2), (150, 94, 3), (70, 90, 4), (10, 78, 5),
                    (134, 78, 6)):
        tree(v, x, y, 18, s, AUTUMN if s % 3 == 0 else (GREEN, LGREEN))
    # the hill we stand on, and the road going down
    v.poly([(0, 126), (40, 118), (96, 122), (159, 114), (159, 167), (0, 167)], GREEN)
    v.line(0, 126, 40, 118, BLACK)
    v.line(40, 118, 96, 122, BLACK)
    v.line(96, 122, 159, 114, BLACK)
    v.poly([(54, 167), (100, 167), (96, 148), (100, 134), (104, 122), (96, 122), (86, 134),
            (74, 148)], BROWN)
    # the road again, further down, thinner
    v.line(100, 121, 92, 112, BROWN)
    v.line(101, 121, 93, 112, BROWN)
    v.line(92, 112, 96, 100, BROWN)
    v.line(96, 100, 103, 93, BROWN)
    # the practice's fence and a signpost
    for x in range(0, 44, 6):
        yy = 150 - x // 4
        v.rect(x, yy - 13, x + 2, yy, BLACK)
        v.rect(x, yy - 12, x + 1, yy, WHITE)
    v.line(0, 141, 44, 130, WHITE)
    v.line(0, 146, 44, 135, LGREY)
    v.rect(130, 128, 132, 152, BLACK)
    v.vline(131, 129, 151, BROWN)
    v.poly([(110, 130), (152, 130), (156, 134), (152, 138), (110, 138)], BLACK)
    v.poly([(111, 131), (151, 131), (154, 134), (151, 137), (111, 137)], WHITE)
    text(v, 113, 132, "ALDER MILL", BLACK)
    rnd = random.Random(2)
    for _ in range(28):
        x, y = rnd.randrange(2, 156), rnd.randrange(130, 166)
        if v.a[y, x] == GREEN and v.a[y - 1, x + 1] == GREEN and v.a[y, x + 2] == GREEN:
            tuft(v, x, y)
    return p


# ================================================================= views
def cels_things():
    C = F.cel
    # 0 the open front door: the dark hall and the door leaf swung in
    w = DOOR28[1] - DOOR28[0] + 1
    door = ["k" * w for _ in range(37)]
    door = [r[:w - 3] + "nnk" for r in door]
    door[18] = door[18][:w - 3] + "nyk"
    # 1 (not used: Murphy on the table is the heroes' view 73 loop 3)
    lie = [C(["k"])]
    # 2 Murphy asleep on the jacket: the heroes' curled-up pose on our jacket
    from kit import murphy_pose
    INV = {v: k for k, v in F.CMAP.items() if k != "s"}
    jw = len(F.JACKET[0])
    sleeping = []
    for k, zed in ((0, 0), (1, 1), (0, 2), (1, 0)):
        m = murphy_pose(1, k)
        rows = [["."] * jw for _ in range(4 + m.h - 2 + len(F.JACKET))]
        for j, r in enumerate(F.JACKET):
            for i, ch in enumerate(r):
                rows[4 + m.h - 2 + j][i] = ch
        for j, r in enumerate(m.pix):
            for i, c in enumerate(r):
                if c is not None:
                    rows[4 + j][5 + i] = INV[c]
        if zed:
            x0, y0 = (2, 1) if zed == 1 else (0, 0)
            for j, r in enumerate(F.ZED):
                for i, ch in enumerate(r):
                    if ch != ".":
                        rows[y0 + j][x0 + i] = ch
        sleeping.append(C(["".join(r) for r in rows]))
    # 3 the bucket
    bucket = [".kkkkkkkk.", "kllllllllk", "kkkkkkkkkk", ".klllllwk.", ".klllllwk.",
              ".klllllwk.", "..kllllk..", "..kkkkkk.."]
    full = dict(enumerate(bucket))
    full = {1: "kCCCCCCCCk"}
    upside = ["..kkkkkk..", "..kllllk..", ".klllllwk.", ".klllllwk.", ".klllllwk.",
              "kllllllllk", "kkkkkkkkkk"]
    # 4 the pump handle: up, middle, down (the pivot is top right)
    blank11 = "..........."
    up = [".........kk", "......kkkrk", "...kkkrrrkk", "kkkrrrkkk..", "krrkkk.....",
          "kkk........"] + [blank11] * 7
    mid = [".........kk", "........krk", ".......krk.", "......krrk.", ".....krrk..",
           "....krrk...", "...krrk....", "..krrk.....", ".krrk......", "krrk.......",
           "kkk........", blank11, blank11]
    down = ["........kkk", "........krk", ".......krrk", ".......krk.", "......krrk.",
            "......krk..", ".....krrk..", "....krrk...", "....krk....", "...krrk....",
            "..krrk.....", ".krrk......", "kkkk......."]
    # 5 the water from the spout
    s1 = ["CC", "CC", "Cw", "CC", "wC", "CC", "CC", "Cw", "CC"]
    s2 = ["CC", "wC", "CC", "CC", "Cw", "CC", "wC", "CC", "CC"]
    # 6 water in the dogs' trough, 10 in the goats'
    tw = TROUGH[1] - TROUGH[0] - 3
    water = ["C" * tw, "C" * 3 + "w" * 5 + "C" * (tw - 8)]
    gw = GTROUGH[1] - GTROUGH[0] - 1
    gwater = ["C" * gw, "C" * 2 + "w" * 3 + "C" * (gw - 5)]
    # 7 the candle flame
    f1 = [".y.", ".y.", "yyy", "ywy", ".r."]
    f2 = ["y..", ".y.", "yyy", "ywy", ".r."]
    f3 = ["..y", ".y.", "yyy", "ywy", ".r."]
    # 8 the bread, 9 the key
    bread = ["..kkkkkkkk..", ".knnynynynk.", "knnnnnnnnnnk", "knnnnnnnnnnk", ".kkkkkkkkkk."]
    key = ["kkk......", "kyk.kkkkk", "kykkkykyk", "kkk......"]
    return [[C(door)], lie, sleeping, [C(bucket), C(bucket, full), C(upside)],
            [C(up), C(mid), C(down)], [C(s1), C(s2)], [C(water)], [C(f1), C(f2), C(f1), C(f3)],
            [C(bread)], [C(key)], [C(gwater)]]


def view_vale():
    stand = [vale_cel("stand"), vale_cel("talk"), vale_cel("stand"), vale_cel("blink")]
    work = [vale_cel("work"), vale_cel("work2")]
    wave = [vale_cel("wave1"), vale_cel("wave2")]
    return build_view([stand, work, wave], "Doctor Vale")


def outlined(c):
    """The cel with a black line round it (one pixel bigger each way)."""
    h, w = c.h, c.w
    pix = [[None] * (w + 2) for _ in range(h + 2)]
    for j in range(h):
        for i in range(w):
            if c.pix[j][i] is not None:
                for dj, di in ((0, 1), (1, 0), (2, 1), (1, 2)):
                    if pix[j + dj][i + di] is None:
                        pix[j + dj][i + di] = BLACK
    for j in range(h):
        for i in range(w):
            if c.pix[j][i] is not None:
                pix[j + 1][i + 1] = c.pix[j][i]
    o = Cel.__new__(Cel)
    o.pix, o.w, o.h = pix, w + 2, h + 2
    return o


def view_animals():
    C = F.cel
    a = [outlined(C(F.GOAT)), outlined(C(F.GOAT, F.GOAT_CHEW))]
    bcm = dict(F.CMAP)
    bcm.update(F.GOAT_B)
    b = [outlined(C(F.GOAT, cmap=bcm).mirrored()),
         outlined(C(F.GOAT, F.GOAT_CHEW, cmap=bcm).mirrored())]
    cower = [C(F.SHY_COWER), C(F.SHY_COWER, F.SHY_SHIVER)]
    sit = [C(F.SHY_SIT), C(F.SHY_SIT, F.SHY_WAG)]
    return build_view([a, b, cower, sit], "goats and the shy dog")


def snd_pump():
    """Squeak up, clank down, twice."""
    notes = []
    for _ in range(2):
        notes += [("E5", 1), ("G5", 1), ("B5", 1), ("C3", 1), ("G2", 2)]
    return build_sound([tone_voice(notes, 0, 5, vol=3)])


def snd_knock():
    notes = [("C3", 1), ("C2", 1), ("C3", 1), ("C2", 1), ("C3", 1), ("C2", 2)]
    return build_sound([tone_voice(notes, 0, 6, vol=2)])


def build(out_dir, preview_dir=None):
    pics = {28: practice_pic(), 128: title_pic(), 29: treatment_pic(), 30: yard_pic(),
            31: barn_pic(), 32: kitchen_pic(), 33: valley_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2, with_pri=True)
    views = {110: view_vale(), 111: build_view(cels_things(), "day 5: things"),
             112: view_animals()}
    for n, d in views.items():
        open(f"{out_dir}/view/{n}.agiview", "wb").write(d)
    open(f"{out_dir}/sound/40.agisound", "wb").write(snd_pump())
    open(f"{out_dir}/sound/41.agisound", "wb").write(snd_knock())
