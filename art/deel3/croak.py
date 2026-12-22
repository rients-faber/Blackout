"""GGW 3, rounds 21/23: CROAKHOLLOW on Blistervale, the stolen frogspawn.

Pics (room 34-37 draw pic 134-137):
 134 the village: stilt huts in the water, the PLOPP hut with an empty
     cradle, pots of swamp paint, a boardwalk to walk on.
 135 the hatchery pond: a ring of reeds round the pond, an empty nest of
     lily leaves, a sign, the mud bank in front with big boot prints, a
     trail of broken reeds off to the right.
 136 the reed swamp: walls of reeds, a dead tree (Plum climbs it), a patch
     of sucking bog, open water on the right.
 137 Skeevo's camp: a mud island, his rickety houseboat with a gangplank,
     a campfire, a post for the Snapper's chain, the lily raft at the left.
View 28 (people): 0/1 Mama/Papa Plopp crying (2 cels), 2/3 the same
 happy, 4 Skeevo Brinks at his fire (2 cels), 5/6 Skeevo walking left /
 right (2 cels), 7 Skeevo with Plum on his head (2 cels), 8 Skeevo up to
 his waist in the swamp (2 cels), 9 a painter frog with a brush (2 cels).
View 29 (things): 0 the Snapper snapping (2), 1 chewing (2), 2 asleep
 (2), 3 the jar of frogspawn, 4 Binny carrying the jar, 5 Skeevo's bag
 (cel 0 with the sandwich, 1 without), 6 a giant lily pad on the water,
 7 a long pole on the mud, 8 smoke (2), 9 the spawn back in the nest,
 10 the SCARLET THUNDER from the front being painted (0 red, 1 half, 2
 cyan and grey), 11/12 the painted ship from the side right/left (2),
 13 the painted ship tiny, 14 PIDGE carrying the jar.
View 38: Plum walking (four loops), for logic 81.
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402

# where things stand (bottom-left corners for position())
VIL = {"mama": (34, 128), "papa": (54, 128), "binny": (130, 160), "plum": (146, 160),
       "pidge": (120, 140)}
POND = {"binny": (8, 162), "plum": (24, 162), "pidge": (12, 140), "nest": (68, 101),
        "mama": (98, 128), "papa": (116, 128), "granny": (130, 130)}
REED = {"binny": (8, 162), "plum": (24, 162), "pidge": (12, 140), "lily": (126, 150),
        "pole": (40, 134), "tree_top": (24, 66), "smoke": (124, 60)}
BOG = (70, 98, 142, 156)                   # the bog in 136: tx1, tx2, ty1, ty2
CAMP = {"binny": (8, 162), "plum": (24, 162), "pidge": (12, 140), "skeevo": (60, 130),
        "bag": (76, 131), "snapper": (98, 138), "jar": (122, 101), "fire": (46, 126)}
GANG = [(112, 132), (118, 122), (124, 112), (128, 104)]   # Binny up the gangplank
SNAP_X = 90                                # closer than this to the Snapper: snapped


# ----------------------------------------------------------------- backdrop
def backdrop(v, rnd, water_top=70):
    """The swamp's sky, far bank and water (as on pic 35)."""
    import flight3
    if flight3.NEW_BLV:
        import blister3
        return blister3.backdrop(v, rnd, water_top)
    import math
    v.rect(0, 0, 159, 167, LGREY)
    v.rect(0, 0, 159, 10, CYAN)
    for y in range(10, 24, 3):
        v.hline(0, 159, y, CYAN)
    v.hline(0, 159, 32, WHITE)
    for x in range(0, 160, 2):
        h = water_top - 20 + int(5 * math.sin(x * 0.21)) + rnd.randrange(3)
        v.vline(x, h, water_top, DGREY if (x // 10) % 3 == 0 else GREEN)
        v.vline(x + 1, h + 1, water_top, GREEN)
    v.hline(0, 159, water_top - 8, LGREY)
    v.rect(0, water_top, 159, 167, CYAN)
    for _ in range(18):
        x, y = rnd.randrange(150), rnd.randrange(water_top + 3, 166)
        v.hline(x, x + rnd.randrange(3, 9), y, rnd.choice((LCYAN, BROWN)))


def lily(v, lx, ly, r):
    import flight3
    if flight3.NEW_BLV:
        import blister3
        return blister3.pad(v, lx, ly, r)
    v.ellipse(lx, ly, r, r // 2 + 1, BLACK)
    v.ellipse(lx, ly, r - 1, r // 2, LGREEN)
    v.line(lx, ly, lx + r - 2, ly - 1, GREEN)
    v.ellipse(lx - 3, ly - 1, max(1, r // 3), 1, WHITE)


def reeds(v, rnd, x1, x2, top1, top2, base=167, step=3):
    import flight3
    if flight3.NEW_BLV:
        import blister3
        return blister3.stalks(v, rnd, x1, x2, top1, top2, base, step)
    for x in range(x1, x2, step):
        top = rnd.randrange(top1, top2)
        v.line(x, base, x + rnd.randrange(-2, 3), top, BLACK)
        v.line(x + 1, base, x + 1, top + 2, LGREEN if (x // 3) % 2 else GREEN)
        if rnd.random() < 0.4:
            v.rect(x - 1, top - 4, x, top, BROWN)


def hut(v, hx, hy, r=14, sign=None, lit=True):
    """A stilt hut standing in the water: round body, red cone roof."""
    import flight3
    if flight3.NEW_BLV:
        import blister3
        return blister3.hut(v, hx, hy, r, sign, lit, text)
    for sx in (hx - r + 4, hx + r - 4):
        v.vline(sx, hy, hy + 14, BLACK)
        v.vline(sx + 1, hy, hy + 14, DGREY)
    v.ellipse(hx, hy - r + 4, r, r - 2, BLACK)
    v.ellipse(hx, hy - r + 4, r - 1, r - 3, BROWN)
    v.poly([(hx - r - 3, hy - r - 2), (hx, hy - 2 * r - 8), (hx + r + 3, hy - r - 2)], BLACK)
    v.poly([(hx - r - 1, hy - r - 3), (hx, hy - 2 * r - 6), (hx + r + 1, hy - r - 3)], LRED)
    v.ellipse(hx - r // 2, hy - r + 2, 2, 3, BLACK)
    v.ellipse(hx - r // 2, hy - r + 2, 1, 2, YELLOW if lit else DGREY)
    v.rect(hx + 2, hy - r, hx + 7, hy - 1, BLACK)                    # the door
    v.rect(hx + 3, hy - r + 1, hx + 6, hy - 1, DGREY)
    if sign:
        w = len(sign) * 4 + 2
        v.rect(hx - w // 2, hy - 2 * r + 2, hx + w // 2, hy - 2 * r + 8, BLACK)
        v.rect(hx - w // 2 + 1, hy - 2 * r + 3, hx + w // 2 - 1, hy - 2 * r + 7, WHITE)
        text(v, hx - w // 2 + 2, hy - 2 * r + 3, sign, BLACK)


FONT = {
    "A": ["010", "101", "111", "101", "101"], "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"], "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"], "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"], "I": ["111", "010", "010", "010", "111"],
    "K": ["101", "101", "110", "101", "101"], "L": ["100", "100", "100", "100", "111"],
    "N": ["101", "111", "111", "101", "101"], "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"], "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"], "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "111"], "V": ["101", "101", "101", "101", "010"],
    "Y": ["101", "101", "010", "010", "010"], "W": ["101", "101", "111", "111", "101"],
    "'": ["010", "010", "000", "000", "000"], " ": ["000"] * 5, "!": ["010", "010", "010", "000", "010"],
    "&": ["010", "101", "010", "101", "011"], "-": ["000", "000", "111", "000", "000"],
}


def text(v, x, y, s, c):
    for ch in s:
        for j, row in enumerate(FONT[ch]):
            for i, b in enumerate(row):
                if b == "1":
                    v.px(x + i, y + j, c)
        x += 4


def planks(v, y1, y2, x1=0, x2=159):
    import flight3
    import croak3
    if croak3.ON:
        return croak3.slate(v, y1, y2, x1, x2)
    if flight3.NEW_BLV:                       # slabs of dark slate on stilts
        v.rect(x1, y1, x2, y2, DGREY)
        rnd = random.Random(y1 * 7 + x1)
        for y in range(y1, y2 + 1, 7):
            v.hline(x1, x2, y, BLACK)
            v.hline(x1, x2, y + 1, LGREY if y + 1 <= y2 else DGREY)
        for y in range(y1, y2, 7):
            for x in range(x1 + rnd.randrange(6, 30), x2, rnd.randrange(22, 40)):
                v.vline(x, y + 1, min(y + 6, y2), BLACK)
                v.px(x + 1, y + 2, LGREY)
            for _ in range(4):
                v.px(rnd.randrange(x1, x2 + 1), min(y2, y + rnd.randrange(2, 7)), BLACK)
        v.hline(x1, x2, y1, BLACK)
        return
    v.rect(x1, y1, x2, y2, BROWN)
    for y in range(y1, y2 + 1, 8):
        v.hline(x1, x2, y, BLACK)
    rnd = random.Random(y1 * 7 + x1)
    for y in range(y1, y2, 8):
        for x in range(x1 + rnd.randrange(10, 40), x2, rnd.randrange(40, 60)):
            v.vline(x, y + 1, min(y + 7, y2), BLACK)
    v.hline(x1, x2, y1, BLACK)


def mud(v, y1, y2, x1=0, x2=159):
    import flight3
    import croak3
    if croak3.ON:
        return croak3.mud(v, y1, y2, x1, x2)
    if flight3.NEW_BLV:                       # black ooze and grit on the rocky shore
        v.rect(x1, y1, x2, y2, DGREY)
        v.hline(x1, x2, y1, BLACK)
        v.hline(x1, x2, y1 + 1, GREEN)
        rnd = random.Random(y1 * 3 + x2)
        for _ in range((x2 - x1) * (y2 - y1) // 160):              # pebbles
            x, y = rnd.randrange(x1 + 2, x2 - 2), rnd.randrange(y1 + 3, y2)
            v.hline(x, x + 1, y, BLACK)
            v.px(x, y - 1, LGREY)
        for _ in range(9):
            x, y = rnd.randrange(x1 + 6, x2 - 6), rnd.randrange(y1 + 6, y2 - 2)
            v.ellipse(x, y, rnd.randrange(4, 9), 1, BLACK)
            v.px(x - 2, y - 1, GREEN)
        return
    v.rect(x1, y1, x2, y2, BROWN)
    v.hline(x1, x2, y1, BLACK)
    rnd = random.Random(y1 * 3 + x2)
    for _ in range(10):
        x, y = rnd.randrange(x1 + 6, x2 - 6), rnd.randrange(y1 + 6, y2 - 2)
        v.ellipse(x, y, rnd.randrange(4, 9), 1, DGREY)


# -------------------------------------------------------------------- pics
def village_pic():
    """Pic 134: CROAKHOLLOW."""
    rnd = random.Random(134)
    p = Picture()
    v = p.vis
    backdrop(v, rnd, 66)
    for lx, ly, r in ((14, 80, 7), (112, 84, 6), (150, 98, 7)):
        lily(v, lx, ly, r)
    hut(v, 26, 104, 13)
    hut(v, 82, 106, 17, sign="PLOPP")
    hut(v, 136, 102, 12, lit=False)
    # the Plopps' cradle: a woven basket on the boardwalk, empty
    planks(v, 110, 167)
    for x in range(0, 160, 16):                                      # posts along the edge
        v.rect(x, 104, x + 2, 110, BLACK)
        v.rect(x + 1, 105, x + 1, 110, DGREY)
    v.ellipse(82, 115, 9, 3, BLACK)
    v.ellipse(82, 115, 8, 2, BROWN)
    v.hline(75, 89, 114, YELLOW)
    v.ellipse(82, 114, 5, 1, BLACK)                                   # empty inside
    # pots of swamp paint
    for i, (c, d) in enumerate(((CYAN, LCYAN), (LGREY, WHITE), (YELLOW, WHITE), (LRED, RED),
                                (GREEN, LGREEN))):
        x = 106 + i * 9
        v.rect(x, 107, x + 7, 116, BLACK)
        v.rect(x + 1, 108, x + 6, 115, DGREY)
        v.rect(x + 1, 108, x + 6, 110, c)
        v.vline(x + 2, 110, 112 + i % 3, c)
        v.px(x + 5, 109, d)
    v.line(150, 107, 156, 100, BROWN)                                # a brush in the last pot
    v.rect(155, 98, 157, 100, BLACK)
    p.pri.hline(0, 159, 117, 0)                                       # the back of the walk
    p.pri.hline(0, 159, 166, 0)
    p.pri.vline(1, 117, 166, 0)                                       # no way back to the pad
    return p


def pond_pic():
    """Pic 135: the hatchery pond."""
    rnd = random.Random(135)
    p = Picture()
    v = p.vis
    backdrop(v, rnd, 62)
    # the pond: a ring of reeds round still, dark water
    v.ellipse(80, 96, 62, 18, GREEN)
    v.ellipse(80, 97, 56, 14, BLACK)
    v.ellipse(80, 97, 55, 13, BLUE)
    v.ellipse(80, 96, 40, 8, CYAN)
    reeds(v, rnd, 18, 40, 72, 84, base=96, step=4)
    reeds(v, rnd, 122, 144, 72, 84, base=96, step=4)
    # the nest of lily leaves, empty
    for dx, dy in ((-7, 1), (7, 1), (0, -2), (0, 3)):
        lily(v, 80 + dx, 98 + dy, 7)
    v.ellipse(80, 98, 5, 2, GREEN)
    # the sign
    v.rect(26, 92, 27, 112, BLACK)
    v.rect(8, 84, 46, 94, BLACK)
    v.rect(9, 85, 45, 93, WHITE)
    text(v, 11, 87, "HATCHERY", BLUE)
    # the mud bank
    mud(v, 112, 167)
    # big boot prints from the pond to the right edge
    for i, (x, y) in enumerate(((60, 120), (74, 128), (88, 124), (102, 134), (116, 130),
                                (130, 140), (144, 136))):
        v.ellipse(x, y, 4, 2, BLACK)
        v.ellipse(x, y, 3, 1, DGREY)
        v.rect(x + (4 if i % 2 else -6), y - 1, x + (6 if i % 2 else -4), y + 1, BLACK)
    # the trail of broken reeds off to the right
    for x in range(146, 160, 3):
        v.line(x, 167, x - 2, 120, BLACK)
        v.line(x + 1, 167, x - 1, 122, GREEN)
        v.line(x - 2, 120, x - 8, 124, LGREEN)                       # snapped tops
    reeds(v, rnd, 0, 8, 116, 132)
    p.pri.hline(0, 159, 115, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


def reed_pic():
    """Pic 136: the reed swamp."""
    rnd = random.Random(136)
    p = Picture()
    v = p.vis
    backdrop(v, rnd, 70)
    # far reeds walls
    reeds(v, rnd, 0, 160, 54, 70, base=116, step=2)
    # the dead tree on the left
    v.rect(16, 40, 25, 124, BLACK)
    v.rect(17, 40, 24, 124, DGREY)
    v.vline(20, 46, 120, BROWN)
    for x1, y1, x2, y2 in ((20, 70, 4, 56), (22, 60, 40, 44), (20, 50, 8, 36), (22, 82, 42, 70),
                           (20, 44, 26, 30)):
        v.line(x1, y1, x2, y2, BLACK)
        v.line(x1, y1 + 1, x2, y2 + 1, DGREY)
    # open water on the right
    mud(v, 116, 167, 0, 118)
    import croak3
    if croak3.ON:
        croak3.water(v, [(118, 116), (159, 116), (159, 167), (104, 167)], random.Random(1361))
        v.line(118, 116, 104, 167, BLACK)
    else:
        v.poly([(118, 116), (159, 116), (159, 167), (104, 167)], CYAN)
        v.line(118, 116, 104, 167, BLACK)
        for y in range(122, 166, 7):
            v.hline(122 + (y - 116) // 5 * -1, 150, y, LCYAN)
    lily(v, 148, 124, 7)
    lily(v, 140, 160, 6)
    # the bog: bubbling, sucking mud
    x1, x2, y1, y2 = BOG
    v.ellipse((x1 + x2) // 2, (y1 + y2) // 2, (x2 - x1) // 2 + 2, (y2 - y1) // 2 + 1, BLACK)
    import flight3
    ooze, bub = (BLACK, LGREEN) if flight3.NEW_BLV else (DGREY, LGREY)
    v.ellipse((x1 + x2) // 2, (y1 + y2) // 2, (x2 - x1) // 2 + 1, (y2 - y1) // 2, ooze)
    for bx, by in ((76, 146), (88, 150), (82, 153), (92, 145)):
        v.ellipse(bx, by, 2, 1, BLACK)
        v.px(bx, by - 1, bub)
    reeds(v, rnd, 0, 10, 118, 134)
    p.pri.hline(0, 118, 117, 0)
    p.pri.line(118, 117, 105, 166, 0)                                # the water's edge
    p.pri.hline(0, 159, 166, 0)
    return p


def camp_pic():
    """Pic 137: Skeevo's camp on a mud island."""
    rnd = random.Random(137)
    p = Picture()
    v = p.vis
    backdrop(v, rnd, 66)
    # the houseboat on the right
    v.poly([(96, 96), (158, 96), (152, 112), (102, 112)], BLACK)
    v.poly([(98, 97), (156, 97), (151, 111), (103, 111)], BROWN)
    for y in (101, 105, 109):
        v.hline(100, 154, y, BLACK)
    v.rect(132, 70, 156, 96, BLACK)
    v.rect(133, 71, 155, 96, DGREY)
    v.poly([(129, 72), (144, 60), (159, 72)], BLACK)
    v.poly([(131, 71), (144, 62), (157, 71)], BROWN)
    v.rect(140, 66, 146, 70, LGREY)                                  # a patch on the roof
    v.rect(136, 76, 142, 84, BLACK)                                  # a window
    v.rect(137, 77, 141, 83, YELLOW)
    v.rect(147, 82, 153, 96, BLACK)                                  # the cabin door
    v.rect(100, 90, 130, 96, BLACK)                                  # the sign on the rail
    v.rect(101, 91, 129, 95, WHITE)
    text(v, 103, 91, "SKEEVO", RED)
    v.vline(110, 78, 96, BLACK)                                      # a net on a pole
    v.ellipse(114, 82, 5, 4, BLACK)
    v.ellipse(114, 82, 4, 3, LGREY)
    for i in range(-3, 4, 2):
        v.line(114 + i, 79, 114 + i, 85, BLACK)
    # the island
    import flight3
    isl, isl2 = (DGREY, BLACK) if flight3.NEW_BLV else (BROWN, DGREY)
    import croak3
    if croak3.ON:
        croak3.island(v, 78, 140, 75, 23)
    else:
        v.ellipse(78, 140, 76, 24, BLACK)
        v.ellipse(78, 140, 75, 23, isl)
        if flight3.NEW_BLV:
            v.ellipse(78, 139, 74, 22, GREEN)                              # moss on the rim
            v.ellipse(78, 141, 73, 22, isl)
        for x, y, r in ((30, 150, 8), (70, 156, 10), (96, 146, 6), (124, 152, 7), (56, 136, 5)):
            v.ellipse(x, y, r, 1, isl2)
    # the gangplank from the deck down to the island
    v.line(112, 134, 130, 104, BLACK)
    v.line(113, 134, 131, 104, BROWN)
    v.line(116, 134, 134, 104, BROWN)
    v.line(117, 134, 135, 104, BLACK)
    # the post for the Snapper's chain
    v.rect(104, 122, 106, 136, BLACK)
    v.rect(105, 122, 105, 135, DGREY)
    # the campfire (stones and logs; the flames are drawn here, the smoke too)
    fx, fy = CAMP["fire"]
    for dx in range(-6, 7, 3):
        v.ellipse(fx + dx, fy, 1, 1, DGREY)
    v.line(fx - 5, fy - 1, fx + 5, fy - 3, BROWN)
    v.line(fx - 5, fy - 3, fx + 5, fy - 1, BROWN)
    v.poly([(fx - 3, fy - 2), (fx, fy - 9), (fx + 3, fy - 2)], LRED)
    v.poly([(fx - 1, fy - 2), (fx, fy - 6), (fx + 1, fy - 2)], YELLOW)
    # the raft: a giant lily pad with a pole, moored at the left
    lily(v, 14, 156, 11)
    v.line(8, 160, 18, 136, BROWN)
    reeds(v, rnd, 146, 160, 112, 128, base=160)
    p.pri.hline(0, 159, 119, 0)
    p.pri.hline(0, 159, 164, 0)
    p.pri.vline(3, 119, 164, 0)
    p.pri.vline(GANG[0][0] - 2, 119, 164, 0)                        # the gangplank: Binny's job
    # the gangplank and the boat hide Binny's legs when he climbs: no
    return p


# ------------------------------------------------------------------- views
def lay_cel(draw, w, h, x0=0, y0=0):
    lay = Layer(255)
    draw(lay)
    a = lay.a[y0:y0 + h, x0:x0 + w]
    c = Cel.__new__(Cel)
    c.pix = [[None if v_ == 255 else int(v_) for v_ in row] for row in a]
    c.w, c.h = w, h
    return c


def plopp(v, cx, base, papa, sad, k):
    import flight3
    if flight3.NEW_BLV:
        flight3.frog(v, cx, base, 0, GREEN, mouth="sad" if sad else True)
        hy = base - 22
        if sad:
            for ex in (cx - 3, cx + 3):                              # tears
                v.px(ex, hy + 5 + k, LCYAN)
                v.px(ex + (1 if ex > cx else -1), hy + 6 + 2 * k, LCYAN)
        if papa:
            v.rect(cx - 4, base - 32, cx + 4, base - 31, WHITE)      # a painter's cap
            v.rect(cx + 4, base - 31, cx + 7, base - 31, WHITE)
            v.px(cx - 1, base - 9, CYAN)                             # paint on his belly
            v.px(cx + 1, base - 6, LGREY)
        else:
            v.hline(cx - 5, cx + 5, base - 28, LMAGENTA)             # a flowery headband
            v.px(cx, base - 29, YELLOW)
            v.px(cx - 4, base - 29, YELLOW)
            v.px(cx + 4, base - 29, YELLOW)
        return
    flight3.frog(v, cx, base, 0, GREEN, mouth=not sad)
    if sad:
        v.px(cx - 3, base - 16, BLACK)                               # the mouth droops
        v.px(cx + 3, base - 16, BLACK)
        for ex in (cx - 3, cx + 3):                                  # tears
            v.px(ex, base - 19 + k, LCYAN)
            v.px(ex + (1 if ex > cx else -1), base - 18 + 2 * k, LCYAN)
    if papa:
        v.rect(cx - 4, base - 26, cx + 4, base - 25, WHITE)          # a painter's cap
        v.rect(cx + 4, base - 25, cx + 6, base - 25, WHITE)
        v.px(cx - 1, base - 11, CYAN)                                # paint on his belly
        v.px(cx + 1, base - 8, LGREY)
    else:
        v.hline(cx - 4, cx + 4, base - 25, LMAGENTA)                 # a flowery headband
        v.px(cx, base - 26, YELLOW)
        v.px(cx - 3, base - 26, LMAGENTA)
        v.px(cx + 3, base - 26, LMAGENTA)


def skeevo(v, cx, base, pose, k=0):
    """SKEEVO BRINKS: tall, thin, a long chin, waders to his hips, a long
    coat, a floppy hat. pose: sit, walk, plum, wet."""
    import figs3
    if figs3.ON:
        return figs3.skeevo(v, cx, base, pose, k)
    sk, coat, wad = LGREY, DGREY, BROWN
    if pose == "sit":
        # on a log, legs forward, eating
        v.rect(cx - 8, base - 3, cx + 8, base, BLACK)
        v.rect(cx - 7, base - 2, cx + 7, base - 1, BROWN)
        v.rect(cx - 4, base - 15, cx + 3, base - 3, BLACK)
        v.rect(cx - 3, base - 14, cx + 2, base - 4, coat)
        v.rect(cx + 2, base - 7, cx + 10, base - 4, BLACK)
        v.rect(cx + 3, base - 6, cx + 9, base - 5, wad)
        v.rect(cx + 8, base - 6, cx + 10, base, BLACK)
        hy = base - 16
        arm_y = hy + 3 - 2 * k
        v.line(cx + 1, base - 12, cx + 4, arm_y, BLACK)
        v.rect(cx + 4, arm_y - 1, cx + 6, arm_y, YELLOW)              # a bite of sandwich
    else:
        h = 0 if pose != "wet" else 0
        step = (k * 2 - 1) if pose == "walk" else 0
        if pose != "wet":
            v.line(cx - 1, base - 14, cx - 2 - step, base, BLACK)       # waders
            v.line(cx + 1, base - 14, cx + 2 + step, base, BLACK)
            v.line(cx, base - 14, cx - 1 - step, base - 1, wad)
            v.line(cx + 2, base - 14, cx + 1 + step, base - 1, wad)
            v.rect(cx - 4 - step, base, cx - 1 - step, base, BLACK)
            v.rect(cx + 1 + step, base, cx + 4 + step, base, BLACK)
        v.rect(cx - 4, base - 28, cx + 4, base - 13, BLACK)           # the coat
        v.rect(cx - 3, base - 27, cx + 3, base - 14, coat)
        v.vline(cx, base - 26, base - 15, BLACK)
        if pose == "plum":
            for s in (-1, 1):                                         # arms flailing
                v.line(cx + 3 * s, base - 26, cx + 9 * s, base - 34 + 4 * k * s, BLACK)
        else:
            v.line(cx - 4, base - 26, cx - 6, base - 16, BLACK)
            v.line(cx + 4, base - 26, cx + 6, base - 16, BLACK)
        hy = base - 29
    # the head: long and thin, a long chin, beady eyes
    v.rect(cx - 2, hy - 8, cx + 2, hy, BLACK)
    v.rect(cx - 1, hy - 7, cx + 1, hy - 1, sk)
    v.px(cx, hy + 1, BLACK)                                          # the chin
    v.px(cx - 1, hy - 5, BLACK)
    v.px(cx + 1, hy - 5, BLACK)
    v.hline(cx - 1, cx + 1, hy - 2, DGREY)
    if pose == "plum":
        v.rect(cx - 5, hy - 8, cx + 5, hy - 5, BROWN)                # the hat over his eyes
        v.rect(cx - 5, hy - 5, cx + 5, hy - 5, BLACK)
    else:
        v.rect(cx - 5, hy - 9, cx + 5, hy - 9, BLACK)                # a floppy hat
        v.rect(cx - 3, hy - 13, cx + 3, hy - 9, BROWN)
        v.hline(cx - 3, cx + 3, hy - 13, BLACK)
        v.hline(cx - 3, cx + 3, hy - 10, DGREY)


def snapper(v, x, base, mode, k):
    """THE SNAPPER: a swamp beast that is mostly mouth. Faces left."""
    v.ellipse(x + 18, base - 6, 9, 6, BLACK)                         # the body
    v.ellipse(x + 18, base - 6, 8, 5, GREEN)
    for wx in (x + 15, x + 20, x + 23):
        v.px(wx, base - 9, DGREY)
    for lx in (x + 12, x + 23):                                      # stubby legs
        v.rect(lx, base - 2, lx + 2, base, BLACK)
    v.rect(x + 22, base - 10, x + 26, base - 8, LRED)                # the collar
    open_ = mode == "snap" and k == 1
    # the head: a huge jaw
    top = base - (16 if open_ else 12)
    v.poly([(x, top), (x + 12, base - 12), (x + 12, base - 8), (x + 1, base - 8)], BLACK)
    v.poly([(x + 1, top + 1), (x + 11, base - 11), (x + 11, base - 9), (x + 2, base - 9)], GREEN)
    v.poly([(x, base - 7), (x + 12, base - 7), (x + 12, base - 2), (x + 2, base - 2)], BLACK)
    v.poly([(x + 1, base - 6), (x + 11, base - 6), (x + 11, base - 3), (x + 3, base - 3)], GREEN)
    if open_:
        v.poly([(x + 2, top + 2), (x + 11, base - 9), (x + 11, base - 7), (x + 2, base - 7)], RED)
        for tx in range(x + 2, x + 11, 2):
            v.px(tx, base - 7, WHITE)
            v.px(tx, top + 2 + (tx - x) // 3, WHITE)
    else:
        for tx in range(x + 2, x + 11, 2):
            v.px(tx, base - 8, WHITE)
    # the eye
    if mode == "sleep":
        v.hline(x + 8, x + 10, top + 2, BLACK)
        v.px(x + 14 + k, top - 3 - k, WHITE)                         # z
        v.hline(x + 16, x + 18, top - 6 - k, WHITE)
    else:
        v.ellipse(x + 9, top + 2, 2, 2, BLACK)
        v.ellipse(x + 9, top + 2, 1, 1, YELLOW)
        v.px(x + 8, top + 2, BLACK)
    if mode == "chew":
        v.rect(x + 4 + k, base - 9, x + 7 + k, base - 7, YELLOW)     # the sandwich


def jar(v, x, base):
    v.rect(x + 1, base - 15, x + 11, base, BLACK)
    v.rect(x + 2, base - 14, x + 10, base - 1, LCYAN)
    v.rect(x + 3, base - 10, x + 9, base - 2, LGREY)
    for px_, py in ((4, 8), (6, 5), (8, 7), (5, 3), (7, 2), (4, 5), (8, 4)):
        v.px(x + px_, base - py, BLACK)
    v.vline(x + 3, base - 13, base - 3, WHITE)
    v.rect(x + 2, base - 18, x + 10, base - 15, BLACK)
    v.rect(x + 3, base - 17, x + 9, base - 16, BROWN)


def thunder_painted(v, cx, by, stage):
    """The SCARLET THUNDER from the front; stage 0 red, 1 half painted,
    2 all cyan and grey (the author's colours)."""
    import sands
    lay = Layer(255)
    sands.red_ship(lay, cx, by)
    MAP = {RED: LGREY, LRED: LCYAN, YELLOW: CYAN, BROWN: DGREY}
    a = lay.a.copy()
    for c1, c2 in MAP.items():
        m = lay.a == c1
        if stage == 1:
            import numpy as np
            cols = np.arange(a.shape[1])[None, :] < cx
            m = m & cols
        if stage:
            a[m] = c2
    keep = a != 255
    v.a[keep] = a[keep]


def view_people():
    import flight3
    H = 34 if flight3.NEW_BLV else 30

    def two(f):
        return [lay_cel(lambda l, k=k: f(l, k), 24, H) for k in (0, 1)]
    loops = [
        two(lambda l, k: plopp(l, 12, H - 1, False, True, k)),
        two(lambda l, k: plopp(l, 12, H - 1, True, True, k)),
        [lay_cel(lambda l: plopp(l, 12, H - 1, False, False, 0), 24, H)],
        [lay_cel(lambda l: plopp(l, 12, H - 1, True, False, 0), 24, H)],
        two(lambda l, k: skeevo(l, 10, H - 1, "sit", k)),
    ]
    walk = [lay_cel(lambda l, k=k: skeevo(l, 10, 45, "walk", k), 20, 46) for k in (0, 1)]
    loops.append([c.mirrored() for c in walk])
    loops.append(walk)
    plum_cels = []
    import plum as plum_mod
    pc = Cel(plum_mod.front_frame("stand", True, True), plum_mod.CMAP)
    for k in (0, 1):
        c = lay_cel(lambda l, k=k: skeevo(l, 12, 63, "plum", k), 24, 64)
        for j, row in enumerate(pc.pix):                              # Plum on his head
            for i, px_ in enumerate(row):
                if px_ is not None:
                    c.pix[j + k][i + 7] = px_
        plum_cels.append(c)
    loops.append(plum_cels)
    loops.append([lay_cel(lambda l, k=k: (skeevo(l, 12, 46, "wet", k),
                                          l.rect(0, 30, 23, 33, CYAN), l.hline(0, 23, 30, WHITE),
                                          l.px(3 + 14 * k, 29, WHITE), l.px(20 - 14 * k, 28, WHITE)),
                          24, 34) for k in (0, 1)])

    def painter(l, k):
        import flight3
        flight3.frog(l, 12, H - 1, 1, GREEN, mouth=True)
        d = H - 30
        l.rect(19, 3 + 3 * k + d, 20, 10 + 3 * k + d, BROWN)         # the brush
        l.rect(19, 1 + 3 * k + d, 20, 3 + 3 * k + d, CYAN)
    loops.append(two(painter))
    return build_view(loops, "Croakhollow")


def view_things():
    import droid
    import flight3
    import numpy as np
    loops = [
        [lay_cel(lambda l, k=k: snapper(l, 0, 20, "snap", k), 28, 21) for k in (0, 1)],
        [lay_cel(lambda l, k=k: snapper(l, 0, 20, "chew", k), 28, 21) for k in (0, 1)],
        [lay_cel(lambda l, k=k: snapper(l, 0, 20, "sleep", k), 28, 21) for k in (0, 1)],
        [lay_cel(lambda l: jar(l, 0, 18), 13, 19)],
    ]
    bc = Cel(droid.front(arms=2, raised=True), droid.CMAP)
    c = lay_cel(lambda l: jar(l, 2, 18), 17, 19 + bc.h)
    for j, row in enumerate(bc.pix):
        for i, px_ in enumerate(row):
            if px_ is not None:
                c.pix[19 + j][i] = px_
    loops.append([c])

    def bag(l, full):
        l.ellipse(6, 8, 6, 5, BLACK)
        l.ellipse(6, 8, 5, 4, BROWN)
        l.hline(2, 10, 4, BLACK)
        if full:
            l.rect(7, 0, 12, 3, BLACK)
            l.rect(8, 1, 11, 2, YELLOW)
            l.hline(8, 11, 2, LGREEN)
    loops.append([lay_cel(lambda l: bag(l, True), 13, 14), lay_cel(lambda l: bag(l, False), 13, 14)])
    loops.append([lay_cel(lambda l: lily(l, 11, 4, 11), 23, 9)])
    loops.append([lay_cel(lambda l: (l.line(0, 3, 34, 0, BLACK), l.line(0, 4, 34, 1, YELLOW),
                                     l.line(0, 5, 34, 2, BLACK)), 35, 6)])

    def smoke(l, k):
        for i, (dx, rx, ry) in enumerate(((0, 2, 2), (2 - 2 * k, 3, 3), (-2 + 2 * k, 4, 3),
                                          (1, 5, 4))):
            cy = 25 - i * 7
            l.ellipse(8 + dx, cy, rx, ry, LGREY)
            l.ellipse(7 + dx, cy - 1, max(1, rx - 2), max(1, ry - 2), WHITE)
    loops.append([lay_cel(lambda l, k=k: smoke(l, k), 17, 29) for k in (0, 1)])

    def nest(l):
        jar_ = Layer(255)
        l.ellipse(9, 4, 8, 3, BLACK)
        l.ellipse(9, 4, 7, 2, LGREY)
        for x, y in ((4, 4), (7, 3), (10, 5), (12, 3), (14, 4), (6, 5), (9, 3)):
            l.px(x, y, BLACK)
    loops.append([lay_cel(nest, 18, 8)])
    loops.append([lay_cel(lambda l, s=s: thunder_painted(l, 80, 120, s), 160, 127) for s in (0, 1, 2)])
    # crop the painted ship to its box (like swamp3.medium_ship, half size)
    big = loops[-1]
    small = []
    for cel in big:
        a = np.array([[255 if p is None else p for p in row] for row in cel.pix])
        k = 2
        out = Layer(255)
        for j in range(0, 125, k):
            for i in range(0, 160, k):
                blk = a[j:j + k, i:i + k]
                if (blk != 255).mean() >= 0.5:
                    vals = blk[blk != 255]
                    out.px(i // k, j // k, int(np.bincount(vals).argmax()))
        small.append(out)
    ys, xs = np.nonzero(np.any([s.a != 255 for s in small], axis=0))
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    loops[-1] = []
    for s in small:
        c = Cel.__new__(Cel)
        sub = s.a[y0:y1 + 1, x0:x1 + 1]
        c.pix = [[None if p == 255 else int(p) for p in row] for row in sub]
        c.w, c.h = x1 - x0 + 1, y1 - y0 + 1
        loops[-1].append(c)
    # the painted ship from the side: flight3's side view recoloured
    MAP = {RED: LGREY, LRED: LCYAN, YELLOW: CYAN, BROWN: DGREY}

    def recol(cel):
        c = Cel.__new__(Cel)
        c.pix = [[MAP.get(p, p) if p is not None else None for p in row] for row in cel.pix]
        c.w, c.h = cel.w, cel.h
        return c
    side = [recol(c) for c in flight3.side_cels(2)]
    loops.append(side)
    loops.append([c.mirrored() for c in side])
    loops.append([recol(c) for c in flight3.side_cels(4)])
    import gps                                                     # 14 PIDGE with the jar
    loops.append([lay_cel(lambda l, k=k: (gps.flybot(l, 6, 32, k, False), jar(l, 7, 45)), 26, 46)
                  for k in (0, 1)])
    return build_view(loops, "Swamp things")


def build(out_dir, preview_dir=None):
    pics = {134: village_pic(), 135: pond_pic(), 136: reed_pic(), 137: camp_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    with open(f"{out_dir}/view/28.agiview", "wb") as f:
        f.write(view_people())
    with open(f"{out_dir}/view/29.agiview", "wb") as f:
        f.write(view_things())
    import plum as plum_mod                  # view 38: Plum's four walk loops (logic 81)
    with open(f"{out_dir}/view/38.agiview", "wb") as f:
        f.write(build_view(plum_mod.plum_loops()[:4], "Plum walking"))


if __name__ == "__main__":
    from PIL import Image
    out = os.path.join(HERE, "..", "drafts")
    ims = [render(f().vis.a, 2) for f in (village_pic, pond_pic, reed_pic, camp_pic)]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * 2 + 8, h * 2 + 8), (40, 40, 40))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % 2) * (w + 8), (i // 2) * (h + 8)))
    sheet.save(os.path.join(out, "v0.18_rooms.png"))
