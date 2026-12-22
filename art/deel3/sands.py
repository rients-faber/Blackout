"""GGW 3, round 15 drafts (not in the game yet): the sand planet.

A  a sand field with the red helmet half buried (and Stanley for scale)
B  the red boot with half a leg, just under the sand; around it the ring
   of the thing that lives under the sand
C  sinking sand: a slow dark swirl
D  the cave mouth in a rock wall, half drifted shut
E  inside the cave: the dead red aliens' battle ship, after the author's
   reference picture (wide hull, raised command deck, engine pods at the
   sides, blasters), but red and gold

`python3 art/sands.py` writes drafts/v0.11_planet.png.

v0.11 (author: "Namen zijn goed, alle zes puzzels, ga maar bouwen"):
build() makes pics 21-30 and 131 and views 22-23 (see GAME below).
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402
from bruise import jagged                            # noqa: E402

HOR = 70


def sand_field(v, rnd, ridges=True, storm=False, seed=0):
    """The planet's plain: pale sky, low dunes, rugged ridges, warm sand."""
    import math
    import ash3
    if ash3.ON:
        return ash3.field(v, rnd, HOR, ridges, storm=storm, seed=seed)
    v.rect(0, 0, 159, 167, WHITE)                    # round 20: a grey planet, pale sky
    for x in range(160):
        yy = HOR - int(5 + 4 * math.sin(x / 17.0 + rnd.random()) + 2 * math.sin(x / 6.1))
        v.vline(x, yy, 167, LGREY)
    if ridges:
        x = 0
        while x < 160:
            w = rnd.randrange(18, 50)
            jagged(v, x, min(159, x + w), HOR + 2, HOR - rnd.randrange(8, 30), rnd)
            x += w + rnd.randrange(4, 20)
    v.rect(0, HOR + 3, 159, 167, LGREY)
    for y in range(HOR + 14, 168, 12):
        for x in range(rnd.randrange(10), 160, 40):
            v.hline(x, x + 8, y + rnd.randrange(3), DGREY)


def wind(v, rnd, n=18):
    import ash3
    for _ in range(n):
        if ash3.ON:                                  # v0.34: streaks only low over the sand
            x, y = rnd.randrange(150), rnd.randrange(HOR + 6, 160)
            v.hline(x, min(159, x + rnd.randrange(6, 14)), y, WHITE)
            continue
        x, y = rnd.randrange(150), rnd.randrange(20, 160)
        v.hline(x, min(159, x + rnd.randrange(8, 20)), y, LGREY if y < HOR - 10 else WHITE)


def stanley_at(v, x, by):
    import stanley
    v.sprite(x, by - len(stanley.FRONT) + 1, stanley.FRONT, stanley.UNIFORM)


def helmet(v, cx, cy):
    """The red helmet, half buried, its black visor to the sky. v0.34: at
    the scale of Stanley's head (he wears it later: view 25)."""
    v.ellipse(cx, cy, 6, 4, BLACK)
    v.ellipse(cx, cy, 5, 3, RED)
    v.hline(cx - 3, cx - 1, cy - 2, LRED)                   # shine
    v.rect(cx - 4, cy, cx + 2, cy + 1, BLACK)               # the visor
    v.px(cx - 3, cy, LCYAN)
    v.vline(cx + 1, cy - 5, cy - 4, YELLOW)                  # the gold fin
    v.poly([(cx - 9, cy + 5), (cx - 4, cy + 2), (cx + 4, cy + 3), (cx + 9, cy + 5)], LGREY)
    v.line(cx - 9, cy + 5, cx - 4, cy + 2, DGREY)
    v.line(cx + 4, cy + 3, cx + 9, cy + 5, DGREY)


def boot(v, x, by):
    """A red boot lying on its side, half under the sand, the toe to the
    right; out of its shaft a ragged bit of red trouser and a white bone.
    v0.34: at the scale of Stanley's own boots."""
    v.rect(x, by - 6, x + 6, by, BLACK)                      # the shaft
    v.rect(x + 1, by - 5, x + 5, by - 1, RED)
    v.hline(x + 1, x + 5, by - 5, LRED)
    v.hline(x + 1, x + 5, by - 2, YELLOW)                    # gold band
    v.poly([(x + 6, by - 4), (x + 11, by - 3), (x + 12, by - 1), (x + 12, by), (x + 6, by)], BLACK)
    v.poly([(x + 6, by - 3), (x + 10, by - 2), (x + 11, by - 1), (x + 6, by - 1)], RED)
    v.hline(x + 6, x + 12, by, DGREY)                        # the sole
    v.rect(x - 2, by - 5, x - 1, by - 2, RED)                # trouser, ragged
    v.px(x - 3, by - 4, RED)
    v.px(x - 3, by - 2, RED)
    v.hline(x - 6, x - 3, by - 3, WHITE)                     # the bone
    v.vline(x - 7, by - 4, by - 2, WHITE)
    v.poly([(x - 9, by + 2), (x - 4, by), (x + 3, by - 1), (x + 8, by), (x + 15, by + 2)], LGREY)
    v.line(x - 4, by, x + 3, by - 1, DGREY)


def maw_ring(v, cx, cy):
    """Where the thing under the sand waits: rings in the sand, darker in
    the middle, a few pale teeth just showing."""
    import ash3
    if ash3.ON:
        return ash3.maw(v, cx, cy)
    for k, c in ((3, DGREY), (2, BLACK), (1, DGREY)):
        v.ellipse(cx, cy, 10 * k, 4 * k, c)
        v.ellipse(cx, cy, 10 * k - 2, 4 * k - 1, LGREY)
    v.ellipse(cx, cy, 6, 2, BLACK)
    for x in range(cx - 7, cx + 8, 3):
        v.px(x, cy - 2, WHITE)


def quicksand(v, cx, cy):
    """Sinking sand: a slow dark swirl."""
    import math
    import ash3
    if ash3.ON:
        return ash3.swirl(v, cx, cy)
    v.ellipse(cx, cy, 26, 9, DGREY)
    v.ellipse(cx, cy, 24, 8, LGREY)
    for t in range(0, 360 * 3, 6):
        a = math.radians(t)
        r = t / (360 * 3)
        v.px(cx + int(24 * r * math.cos(a)), cy + int(8 * r * math.sin(a)), DGREY)
    v.ellipse(cx, cy, 3, 1, BLACK)


# --------------------------------------------------------------- the ship
def red_ship(v, cx, by):
    """The dead red aliens' battle ship, nose towards us, seen a little
    from above (after the author's reference): a wide armoured hull, a
    raised COMMAND DECK with a band of windows, a dark cockpit in the
    nose, big engine pods left and right with black grilles, wing tips,
    four blasters, landing legs and a ramp. Red, a gold stripe, gold
    lights: luxury that shoots back. cx, by = centre, feet on the floor."""
    top = by - 76
    # wings out to the pods
    for s in (-1, 1):
        v.poly([(cx + s * 30, by - 52), (cx + s * 72, by - 60), (cx + s * 74, by - 50),
                (cx + s * 34, by - 34)], BLACK)
        v.poly([(cx + s * 31, by - 51), (cx + s * 71, by - 59), (cx + s * 72, by - 51),
                (cx + s * 34, by - 36)], RED)
        v.line(cx + s * 33, by - 47, cx + s * 70, by - 56, YELLOW)
    # the hull: a wide armoured wedge
    hull = [(cx - 42, by - 46), (cx - 26, by - 64), (cx + 26, by - 64), (cx + 42, by - 46),
            (cx + 34, by - 20), (cx - 34, by - 20)]
    v.poly([(x + (1 if x > cx else -1), y) for x, y in hull], BLACK)
    v.poly(hull, RED)
    v.poly([(cx - 26, by - 64), (cx + 26, by - 64), (cx + 36, by - 48), (cx - 36, by - 48)], LRED)
    v.line(cx - 36, by - 48, cx + 36, by - 48, BLACK)
    v.poly([(cx - 34, by - 20), (cx + 34, by - 20), (cx + 26, by - 14), (cx - 26, by - 14)], BLACK)
    v.poly([(cx - 33, by - 21), (cx + 33, by - 21), (cx + 25, by - 15), (cx - 25, by - 15)], BROWN)
    # the gold stripe over the top
    v.poly([(cx - 4, by - 64), (cx + 6, by - 64), (cx + 12, by - 48), (cx + 2, by - 48)], YELLOW)
    v.poly([(cx + 2, by - 47), (cx + 12, by - 47), (cx + 14, by - 40), (cx + 4, by - 40)], YELLOW)
    # panel lines
    for x in (cx - 20, cx + 20):
        v.line(x, by - 63, x + (x - cx) // 5, by - 49, RED)
    # the COMMAND DECK: raised, with a band of windows
    v.rect(cx - 18, top, cx + 18, by - 63, BLACK)
    v.rect(cx - 17, top + 1, cx + 17, by - 64, RED)
    v.rect(cx - 15, top + 4, cx + 15, top + 8, BLACK)
    for x in range(cx - 14, cx + 15, 4):
        v.rect(x, top + 5, x + 2, top + 7, LCYAN)
    v.hline(cx - 17, cx + 17, top + 1, LRED)
    v.px(cx, top - 1, YELLOW)
    v.vline(cx, top - 6, top - 1, DGREY)                      # an aerial
    v.px(cx, top - 7, LRED)
    # the cockpit in the nose: dark glass with glints
    v.poly([(cx - 18, by - 44), (cx + 18, by - 44), (cx + 13, by - 28), (cx - 13, by - 28)], BLACK)
    v.poly([(cx - 15, by - 42), (cx + 15, by - 42), (cx + 11, by - 30), (cx - 11, by - 30)], BLUE)
    v.line(cx - 10, by - 41, cx - 6, by - 32, LCYAN)
    v.line(cx - 4, by - 41, cx - 2, by - 36, LCYAN)
    v.vline(cx, by - 42, by - 30, BLACK)
    # side intakes on the hull (the reference's black slats)
    for s in (-1, 1):
        x0 = cx + s * 24
        v.poly([(x0, by - 44), (x0 + s * 12, by - 44), (x0 + s * 8, by - 24), (x0 - s * 2, by - 24)], BLACK)
        for y in range(by - 41, by - 25, 3):
            v.hline(min(x0, x0 + s * 9), max(x0, x0 + s * 9), y, DGREY)
    # the engine pods
    for s in (-1, 1):
        px = cx + s * 64
        v.rect(px - 10, by - 66, px + 10, by - 38, BLACK)
        v.rect(px - 9, by - 65, px + 9, by - 39, RED)
        v.rect(px - 9, by - 65, px + 9, by - 61, LRED)
        v.rect(px - 7, by - 58, px + 7, by - 42, BLACK)        # the grille
        for y in range(by - 56, by - 42, 3):
            v.hline(px - 6, px + 6, y, DGREY)
        v.px(px + s * 8, by - 63, YELLOW)
        # blasters under the pods, pointing at us
        for bx in (px - 5, px + 3):
            v.rect(bx, by - 38, bx + 2, by - 31, DGREY)
            v.rect(bx, by - 31, bx + 2, by - 30, BLACK)
            v.px(bx + 1, by - 30, LRED)
    # lights along the hull
    for x in range(cx - 30, cx + 31, 10):
        v.px(x, by - 22, YELLOW)
    # landing legs
    for s in (-1, 1):
        x = cx + s * 30
        v.line(x, by - 15, x + s * 6, by - 1, DGREY)
        v.line(x + s, by - 15, x + s * 7, by - 1, BLACK)
        v.rect(x + s * 6 - 3, by - 1, x + s * 6 + 3, by, DGREY)
    # the ramp, down at the front
    v.poly([(cx - 10, by - 15), (cx + 10, by - 15), (cx + 16, by), (cx - 16, by)], BLACK)
    v.poly([(cx - 9, by - 14), (cx + 9, by - 14), (cx + 14, by - 1), (cx - 14, by - 1)], DGREY)
    for y in range(by - 12, by, 3):
        v.hline(cx - 9 - (y - by + 14) // 3, cx + 9 + (y - by + 14) // 3, y, LGREY)
    v.px(cx - 12, by - 3, YELLOW)
    v.px(cx + 12, by - 3, YELLOW)


# --------------------------------------------------------------- the panels
def field_helmet():
    rnd = random.Random(201)
    p = Picture()
    v = p.vis
    sand_field(v, rnd)
    jagged(v, 110, 150, 150, 104, rnd)
    helmet(v, 70, 128)
    stanley_at(v, 36, 150)
    wind(v, rnd)
    return p


def field_boot():
    rnd = random.Random(202)
    p = Picture()
    v = p.vis
    sand_field(v, rnd)
    jagged(v, 0, 34, 140, 100, rnd)
    maw_ring(v, 92, 132)
    boot(v, 82, 124)
    stanley_at(v, 30, 158)
    wind(v, rnd)
    return p


def field_quicksand():
    rnd = random.Random(203)
    p = Picture()
    v = p.vis
    sand_field(v, rnd)
    jagged(v, 120, 159, 160, 112, rnd)
    quicksand(v, 70, 128)
    stanley_at(v, 20, 156)
    wind(v, rnd)
    return p


def field_cave():
    rnd = random.Random(204)
    p = Picture()
    v = p.vis
    sand_field(v, rnd, ridges=False)
    # a big rock massif across the back, angular, the cave mouth in it
    rock = [(0, 120), (0, 50), (14, 34), (26, 40), (40, 18), (52, 30), (66, 14), (84, 26),
            (98, 10), (112, 28), (126, 22), (140, 40), (159, 30), (159, 120)]
    v.poly(rock, BLACK)
    v.poly([(x, y + 2) for x, y in rock[1:-1]] + [(159, 120), (0, 120)], DGREY)
    for (xa, ya), (xb, yb) in zip(rock[1:-2], rock[2:-1]):
        if yb < ya:
            v.line(xa, ya + 2, xb, yb + 2, LGREY)
    for x, y1, y2 in ((20, 60, 110), (46, 40, 90), (120, 50, 104), (140, 60, 116)):
        v.line(x, y1, x + 6, y2, BLACK)                                 # cracks
    # the cave mouth: a dark arch, sand drifted into it
    v.poly([(58, 120), (62, 78), (72, 62), (88, 58), (100, 66), (108, 82), (110, 120)], BLACK)
    v.poly([(60, 120), (70, 104), (90, 98), (108, 120)], LGREY)
    v.line(70, 104, 90, 98, DGREY)
    v.px(84, 84, LRED)                                                  # something red inside
    v.px(87, 84, LRED)
    v.rect(0, 118, 159, 122, LGREY)
    stanley_at(v, 30, 156)
    wind(v, rnd)
    return p


def cave_inside():
    rnd = random.Random(205)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    # the back wall of the cave, dark grey rock
    back = [(0, 110), (0, 30), (20, 20), (44, 8), (80, 4), (116, 8), (140, 18), (159, 28), (159, 110)]
    v.poly(back, DGREY)
    for x, y1, y2 in ((30, 30, 100), (60, 14, 70), (104, 16, 90), (134, 30, 100)):
        v.line(x, y1, x + 8, y2, BLACK)
    # the mouth at the top right: pale daylight, sand blowing in
    v.poly([(132, 0), (159, 0), (159, 40), (140, 30)], LGREY)
    v.poly([(140, 30), (159, 40), (159, 70), (150, 60)], WHITE)
    v.rect(0, 128, 159, 167, DGREY)                                     # sand floor
    v.poly([(110, 128), (159, 70), (159, 128)], DGREY)
    for y in range(134, 168, 8):
        v.hline(rnd.randrange(40), rnd.randrange(60, 159), y, LGREY)
    red_ship(v, 80, 140)
    # foreground rocks, black, left and right
    jagged(v, 0, 22, 167, 120, rnd, light=False)
    jagged(v, 140, 159, 167, 136, rnd, light=False)
    stanley_at(v, 118, 164)
    return p


# ======================================================================== game
# v0.11: the planet's fields 21-28 (20 is the wreck, art/bruise.py), the
# cave 29 with the SCARLET THUNDER, her command deck 30, space 131.
#   21 [swirl]   22 [CAVE MOUTH]  23 [swirls]
#   24 [BOOT]    25 [storm]       26 [rocks, swirl]
#   27 [rocks]   20 [WRECK]       28 [HELMET]

TOP = 100          # Stanley walks below this line (22: CAVE_TOP)
CAVE_TOP = 122
SWIRLS = {21: [(80, 132)], 23: [(50, 130), (112, 130)], 26: [(84, 132)]}
RING = (92, 132)                                   # the Sandgulp in 24
HELMET_AT = (70, 128)                              # 28
FIELD_ROCKS = {
    21: [(0, 30, 166, 124), (128, 159, 112, 86)],
    23: [(130, 159, 166, 118), (0, 20, 110, 92)],
    24: [(0, 34, 112, 92), (128, 159, 166, 126)],
    25: [(0, 24, 166, 142)],
    26: [(104, 150, 110, 90), (10, 44, 166, 126)],
    27: [(0, 40, 166, 120), (110, 140, 110, 96)],
    28: [(112, 152, 166, 120), (0, 26, 108, 94)],
}


def put_rock(p, rnd, x1, x2, base, top):
    before = p.vis.a.copy()
    jagged(p.vis, x1, x2, base, top, rnd)
    m = p.vis.a != before
    p.pri.a[m] = band(base)
    p.pri.rect(x1 + 1, base - 2, x2 - 1, base, 0)


def field_pic(n):
    rnd = random.Random(200 + n)
    p = Picture()
    v = p.vis
    import ash3
    sand_field(v, rnd, storm=(n == 25), seed=n)
    for cx, cy in SWIRLS.get(n, ()):
        quicksand(v, cx, cy)
    if n == 24:
        maw_ring(v, *RING)
    if n == 25 and not ash3.ON:                    # the storm: sand everywhere
        for _ in range(70):
            x, y = rnd.randrange(150), rnd.randrange(0, 166)
            v.hline(x, min(159, x + rnd.randrange(10, 30)), y, BROWN if y < HOR else LGREY)
    for r in FIELD_ROCKS.get(n, ()):
        put_rock(p, rnd, *r)
    wind(v, rnd, 10)
    p.pri.hline(0, 159, TOP, 0)
    return p


def cave_mouth_pic():
    p = field_cave_game()
    p.pri.hline(0, 159, CAVE_TOP, 0)
    return p


def field_cave_game(blasted=False):
    rnd = random.Random(204)
    p = Picture()
    v = p.vis
    sand_field(v, rnd, ridges=False)
    rock = [(0, 120), (0, 50), (14, 34), (26, 40), (40, 18), (52, 30), (66, 14), (84, 26),
            (98, 10), (112, 28), (126, 22), (140, 40), (159, 30), (159, 120)]
    v.poly(rock, BLACK)
    v.poly([(x, y + 2) for x, y in rock[1:-1]] + [(159, 120), (0, 120)], DGREY)
    for (xa, ya), (xb, yb) in zip(rock[1:-2], rock[2:-1]):
        if yb < ya:
            v.line(xa, ya + 2, xb, yb + 2, LGREY)
    import ash3
    if ash3.ON:
        # v0.34: the cliff in layers: a lit ledge and a dark seam every few
        # rows, the layers sagging a little; vertical cracks between them
        import math
        rs = random.Random(2204)
        y0, k = 46, 0
        while y0 < 116:
            seg = []
            x = rs.randrange(-20, 10)
            while x < 160:
                ln = rs.randrange(14, 46)
                seg.append((x, x + ln, rs.randrange(-2, 3)))
                x += ln + rs.randrange(4, 18)
            for xa, xb, dy in seg:
                for x in range(max(0, xa), min(160, xb)):
                    y = y0 + dy + int(1.5 * math.sin(x * 0.07 + k))
                    if 0 < y < 167 and v.a[y, x] == DGREY:
                        v.px(x, y, BLACK)
                        if v.a[y - 1, x] == DGREY and x - xa > 1 and xb - x > 2:
                            v.px(x, y - 1, LGREY)
            y0 += rs.randrange(7, 14)
            k += 1
        for x, y1, y2 in ((20, 62, 108), (46, 44, 88), (122, 52, 102), (140, 64, 114),
                          (34, 90, 116), (132, 84, 118)):
            for y in range(y1, y2):
                xx = x + (y - y1) // 8
                if v.a[y, xx] in (DGREY, LGREY):
                    v.px(xx, y, BLACK)
    else:
        for x, y1, y2 in ((20, 60, 110), (46, 40, 90), (120, 50, 104), (140, 60, 116)):
            v.line(x, y1, x + 6, y2, BLACK)
    v.poly([(58, 120), (62, 78), (72, 62), (88, 58), (100, 66), (108, 82), (110, 120)], BLACK)
    v.poly([(60, 120), (70, 104), (90, 98), (108, 120)], LGREY)
    v.line(70, 104, 90, 98, DGREY)
    v.px(84, 84, LRED)
    v.px(87, 84, LRED)
    v.rect(0, 118, 159, 122, LGREY)
    if ash3.ON:
        # the arch's inner rim catches a little light; a drift runs in
        v.line(63, 80, 72, 64, DGREY)
        v.line(72, 64, 87, 60, DGREY)
        v.poly([(60, 121), (68, 110), (84, 106), (100, 108), (110, 121)], LGREY)
        v.line(68, 110, 84, 106, WHITE)
        for x in range(60, 111):                                  # its edge, soft
            if x % 2:
                v.px(x, 117, DGREY)
        rr = random.Random(222)
        for x1, x2, top in ((0, 22, 96), (18, 40, 106), (122, 144, 102), (140, 159, 92)):
            ash3.rock(v, x1, x2, 120, top, rr)
        v.hline(0, 159, 121, WHITE)
    if blasted:                     # pic 122: the mouth blown wide open, rubble
        v.poly([(34, 120), (38, 70), (52, 44), (80, 34), (110, 42), (126, 66), (132, 120)], BLACK)
        v.poly([(38, 120), (60, 110), (100, 106), (128, 120)], LGREY)
        for _ in range(26):
            x = rnd.randrange(4, 152)
            y = rnd.randrange(116, 164)
            w = rnd.randrange(3, 9)
            v.poly([(x, y), (x + 2, y - w // 2 - 1), (x + w, y - w // 3), (x + w + 1, y)], DGREY)
            v.line(x, y, x + w + 1, y, BLACK)
            v.line(x + 2, y - w // 2 - 1, x + w, y - w // 3, LGREY)
        for cx, cy, r in ((40, 60, 6), (124, 56, 7), (84, 28, 5)):
            v.ellipse(cx, cy, r, r - 2, LGREY)                           # dust
    wind(v, rnd, 10)
    return p


SCAN = (104, 140)            # the CREW ONLY foot scanner beside the ramp (base)
SHIP_BY = 140


def cave_game_pic():
    """Pic 29: the cave, the SCARLET THUNDER with her ramp up (the ramp is
    view 22 loop 2), the foot scanner on a post beside it."""
    rnd = random.Random(205)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    back = [(0, 110), (0, 30), (20, 20), (44, 8), (80, 4), (116, 8), (140, 18), (159, 28), (159, 110)]
    v.poly(back, DGREY)
    for x, y1, y2 in ((30, 30, 100), (60, 14, 70), (104, 16, 90), (134, 30, 100)):
        v.line(x, y1, x + 8, y2, BLACK)
    v.poly([(132, 0), (159, 0), (159, 40), (140, 30)], LGREY)
    v.poly([(140, 30), (159, 40), (159, 70), (150, 60)], WHITE)
    v.rect(0, 128, 159, 167, DGREY)
    v.poly([(110, 128), (159, 70), (159, 128)], DGREY)
    for y in range(134, 168, 8):
        v.hline(rnd.randrange(40), rnd.randrange(60, 159), y, LGREY)
    before = v.a.copy()
    red_ship(v, 80, SHIP_BY)
    cx, by = 80, SHIP_BY
    # the ramp is up: a closed hatch in the belly
    v.poly([(cx - 16, by - 15), (cx + 16, by - 15), (cx + 16, by - 1), (cx - 16, by - 1)], BROWN)
    v.rect(cx - 10, by - 15, cx + 10, by - 9, BLACK)
    v.rect(cx - 9, by - 14, cx + 9, by - 10, DGREY)
    v.hline(cx - 9, cx + 9, by - 12, YELLOW)
    v.rect(cx - 16, by - 8, cx + 16, by - 1, BROWN)
    v.poly([(cx - 33, by - 21), (cx + 33, by - 21), (cx + 25, by - 15), (cx - 25, by - 15)], BROWN)
    for y in range(by - 8, by):
        for x in range(cx - 16, cx + 17):
            if before[y, x] != v.a[y, x] and v.a[y, x] == BROWN:
                v.px(x, y, before[y, x])
    ship = v.a != before
    # the foot scanner on its post: CREW ONLY
    sx, sb = SCAN
    v.rect(sx, sb - 18, sx + 3, sb, BLACK)
    v.rect(sx + 1, sb - 17, sx + 2, sb, DGREY)
    v.rect(sx - 3, sb - 24, sx + 6, sb - 17, BLACK)
    v.rect(sx - 2, sb - 23, sx + 5, sb - 18, RED)
    v.rect(sx - 1, sb - 22, sx + 4, sb - 19, LCYAN)                 # the foot plate
    v.px(sx + 1, sb - 21, BLACK)
    v.px(sx + 2, sb - 20, BLACK)
    post = (v.a != before) & ~ship
    p.pri.a[ship] = band(SHIP_BY)
    p.pri.a[post] = band(SHIP_BY)
    jagged(v, 0, 22, 167, 120, rnd, light=False)
    jagged(v, 140, 159, 167, 136, rnd, light=False)
    p.pri.a[:, :23][v.a[:, :23] == BLACK] = 15
    for y in range(120, 168):
        for x in range(140, 160):
            if v.a[y, x] == BLACK:
                p.pri.px(x, y, 15)
    p.pri.hline(0, 159, SHIP_BY + 1, 0)
    p.pri.vline(18, SHIP_BY + 1, 167, 0)
    p.pri.vline(146, SHIP_BY + 1, 167, 0)
    return p


def glyphs(v, x, y, n, c, seed=1):
    """A line of Scarlax script: little hooks and bars."""
    r = random.Random(seed)
    for k in range(n):
        gx = x + k * 4
        shape = r.randrange(5)
        if shape == 0:
            v.vline(gx, y, y + 3, c); v.hline(gx, gx + 2, y, c)
        elif shape == 1:
            v.hline(gx, gx + 2, y + 3, c); v.vline(gx + 2, y + 1, y + 3, c)
        elif shape == 2:
            v.px(gx, y, c); v.px(gx + 1, y + 1, c); v.px(gx + 2, y + 2, c); v.px(gx, y + 3, c)
        elif shape == 3:
            v.frame(gx, y + 1, gx + 2, y + 3, c)
        else:
            v.vline(gx + 1, y, y + 3, c); v.px(gx, y + 2, c); v.px(gx + 2, y + 1, c)


DECK = {"helm": (44, 130), "nav": (18, 160), "guns": (134, 160)}   # seat centre, base
SCREEN = (60, 83)            # view 23 loop 2, bottom-left
CHAIR = (80, 167)            # the commander's chair, centre / base
HEAD_AT = (80, 132)          # Stanley's helmet above the chair back (view 23 loop 3)


def seat(v, cx, by, s):
    """A grey bridge seat seen from behind (author's reference): a tall
    back leaning back a little, a headrest, armrests, a pedestal.
    s = scale (1 far, 1.4 near)."""
    w, h = int(4.5 * s), int(18 * s)
    bot = by - int(9 * s)
    top = bot - h
    lean = int(2 * s)
    v.rect(cx - 2, bot, cx + 2, by, BLACK)                              # pedestal
    v.rect(cx - 1, bot, cx + 1, by - 1, DGREY)
    v.hline(cx - int(7 * s), cx + int(7 * s), by, BLACK)
    v.hline(cx - int(6 * s), cx + int(6 * s), by - 1, DGREY)
    back = [(cx - w, bot), (cx + w, bot), (cx + w + lean, top + 2), (cx + w + lean - 2, top),
            (cx - w + lean + 2, top), (cx - w + lean, top + 2)]
    v.poly([(x + dx, y + dy) for (x, y), (dx, dy) in zip(back, ((-1, 1), (1, 1), (1, 0), (1, -1), (-1, -1), (-1, 0)))], BLACK)
    v.poly(back, LGREY)
    v.poly([(cx - w, bot), (cx + w, bot), (cx + w + lean // 2, bot - h // 2), (cx - w + lean // 2, bot - h // 2)], DGREY)
    v.line(cx - w + lean + 2, top + 1, cx + w + lean - 2, top + 1, WHITE)
    v.line(cx + lean // 2, top + 3, cx, bot - 1, BLACK)                # the seam
    hw = int(2.5 * s)                                                   # headrest
    hx = cx + lean + 1
    v.rect(hx - hw - 1, top - int(7 * s) - 1, hx + hw + 1, top - 1, BLACK)
    v.rect(hx - hw, top - int(7 * s), hx + hw, top - 2, LGREY)
    v.hline(hx - hw, hx + hw, top - int(7 * s), WHITE)
    v.vline(hx, top - 1, top, BLACK)
    for ax in (cx - w - 3, cx + w + 1):                                 # armrests
        v.rect(ax, bot - int(6 * s), ax + 2, bot + 1, BLACK)
        v.hline(ax, ax + 2, bot - int(6 * s), LGREY)
    v.hline(cx - w + 1, cx + w - 1, bot - h // 2 - 1, LRED)             # Scarlax trim


def deck_pic():
    """Pic 30 (v0.12, after the author's references): the command deck of
    the SCARLET THUNDER from behind the commander's chair, Stanley sits in
    it (view 23 loop 3). A big octagonal window onto the cave, three
    monitors on the dashboard (the middle one is the screen, view 23 loop
    2), grey bridge seats on the left (HELM far, NAV near), the GUNS
    console with its seat on the right, red Scarlax trim."""
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    # ceiling with a light strip
    v.poly([(0, 0), (159, 0), (134, 12), (26, 12)], DGREY)
    v.poly([(48, 2), (112, 2), (106, 8), (54, 8)], WHITE)
    v.poly([(48, 2), (112, 2), (110, 3), (50, 3)], YELLOW)
    # side walls, panelled, red trim
    for side in (0, 1):
        def X(x):
            return x if side == 0 else 159 - x
        v.poly([(X(0), 0), (X(26), 12), (X(26), 100), (X(0), 124)], DGREY)
        for x0, y0, y1 in ((4, 8, 112), (12, 10, 106), (20, 12, 102)):
            v.vline(X(x0), y0 + 4, y1, BLACK)
        v.poly([(X(2), 30), (X(10), 34), (X(10), 70), (X(2), 70)], LGREY)  # a glowing panel
        v.poly([(X(3), 32), (X(9), 35), (X(9), 68), (X(3), 68)], LRED)
        v.line(X(0), 124, X(26), 100, LRED)
    # the big window
    win = [(34, 14), (126, 14), (136, 24), (136, 82), (24, 82), (24, 24)]
    v.poly([(32, 12), (128, 12), (138, 22), (138, 84), (22, 84), (22, 22)], LRED)
    v.poly([(33, 13), (127, 13), (137, 23), (137, 83), (23, 83), (23, 23)], BLACK)
    v.poly(win, BLACK)
    # through it: the cave, daylight top right, sand on the floor
    v.poly([(24, 24), (34, 14), (126, 14), (136, 24), (136, 40), (100, 30), (60, 34), (24, 44)], DGREY)
    v.poly([(104, 14), (126, 14), (136, 24), (136, 34), (112, 30)], LGREY)
    v.line(112, 30, 136, 34, WHITE)
    v.poly([(24, 66), (60, 58), (100, 58), (136, 64), (136, 82), (24, 82)], LGREY)
    for y, x1, x2 in ((64, 40, 70), (70, 90, 124), (76, 30, 60)):
        v.hline(x1, x2, y, BROWN)
    v.poly([(24, 44), (40, 40), (44, 62), (24, 68)], DGREY)            # cave wall left
    v.poly([(136, 40), (118, 38), (114, 60), (136, 66)], DGREY)        # and right
    v.line(100, 20, 124, 26, WHITE)                                    # glare on the glass
    v.line(104, 20, 128, 27, LGREY)
    # the dashboard below the window
    v.poly([(20, 84), (140, 84), (154, 100), (6, 100)], DGREY)
    v.hline(20, 140, 84, LGREY)
    v.rect(6, 100, 154, 108, BLACK)
    v.hline(6, 154, 101, RED)
    glyphs(v, 14, 103, 9, YELLOW, 40)
    glyphs(v, 108, 103, 10, YELLOW, 41)
    for x in range(30, 136, 7):
        v.px(x, 90 + (x // 7) % 3, (LRED, YELLOW, LGREEN, LCYAN)[(x // 7) % 4])
    # three monitors standing on it
    for x1, x2, y1, glow in ((28, 54, 66, LCYAN), (58, 101, 58, None), (106, 132, 66, LGREEN)):
        v.rect(x1, y1, x2, 85, LGREY)
        v.rect(x1 + 1, y1 + 1, x2 - 1, 84, BLACK)
        v.rect((x1 + x2) // 2 - 2, 86, (x1 + x2) // 2 + 2, 90, BLACK)
        if glow:
            for row in range(3):
                glyphs(v, x1 + 3, y1 + 3 + row * 5, (x2 - x1 - 6) // 4, glow, 50 + x1 + row)
    # the HELM wheel in front of the left monitor
    v.ellipse(41, 92, 7, 3, BLACK)
    v.ellipse(41, 92, 6, 2, LGREY)
    v.ellipse(41, 92, 4, 1, BLACK)
    # the floor, lines running to the window
    v.rect(0, 109, 159, 167, DGREY)
    for x in range(-80, 260, 24):
        v.line(80 + (x - 80) // 4, 109, max(-40, min(200, x)), 167, BLACK)
    for y in (118, 132, 150):
        v.hline(0, 159, y, BLACK)
    # the GUNS console on the right (after the reference's console)
    gx = 116
    v.poly([(gx, 92), (152, 84), (159, 84), (159, 150), (gx + 4, 150)], BLACK)
    v.poly([(gx + 1, 93), (151, 86), (158, 86), (158, 148), (gx + 5, 148)], LGREY)
    v.rect(gx + 8, 96, 150, 112, BLACK)                                 # gun sight screen
    v.ellipse(gx + 21, 104, 6, 5, RED)
    v.hline(gx + 12, gx + 30, 104, LRED)
    v.vline(gx + 21, 98, 110, LRED)
    v.poly([(gx + 6, 118), (156, 114), (158, 126), (gx + 8, 130)], RED)  # trigger panel
    for x in (gx + 14, gx + 28):
        v.rect(x, 112, x + 2, 120, BLACK)
        v.rect(x - 1, 111, x + 3, 112, YELLOW)
    glyphs(v, gx + 10, 134, 7, BLACK, 42)
    # seats: HELM far left, NAV near left, GUNS right
    lay = Layer(255)
    seat(lay, *DECK["helm"], 1.0)
    seat(lay, *DECK["nav"], 1.4)
    seat(lay, *DECK["guns"], 1.2)
    m = lay.a != 255
    v.a[m] = lay.a[m]
    # the commander's chair: big, red leather, gold trim, buttons on the arms
    cx, by = CHAIR
    cl = Layer(255)
    cl.poly([(cx - 20, by), (cx - 22, 134), (cx - 16, 126), (cx + 16, 126), (cx + 22, 134), (cx + 20, by)], BLACK)
    cl.poly([(cx - 19, by), (cx - 21, 135), (cx - 15, 127), (cx + 15, 127), (cx + 21, 135), (cx + 19, by)], RED)
    cl.poly([(cx - 14, 130), (cx + 14, 130), (cx + 17, 136), (cx - 17, 136)], LRED)
    for x in (cx - 8, cx, cx + 8):
        cl.vline(x, 140, by, BLACK)
    cl.line(cx - 21, 135, cx - 19, by, YELLOW)
    cl.line(cx + 21, 135, cx + 19, by, YELLOW)
    glyphs(cl, cx - 10, 152, 5, YELLOW, 20)
    for sx in (cx - 34, cx + 22):                                      # armrests
        cl.rect(sx, 142, sx + 12, by, BLACK)
        cl.rect(sx + 1, 143, sx + 11, by, RED)
        cl.hline(sx + 1, sx + 11, 143, YELLOW)
    cl.ellipse(cx + 28, 146, 3, 2, BLACK)
    cl.ellipse(cx + 28, 146, 2, 1, LBLUE)                               # SHIELDS
    cl.ellipse(cx - 28, 146, 3, 2, BLACK)
    cl.ellipse(cx - 28, 146, 2, 1, LRED)                                # FIRE
    cm = cl.a != 255
    v.a[cm] = cl.a[cm]
    # priorities: everything flat, the seats hide whoever sits in them
    p.pri.rect(0, 0, 159, 167, 4)
    p.pri.a[m] = 13
    p.pri.a[cm] = 14
    return p


# ------------------------------------------- round 18: the deck in cut-away

CUT_HULL = [(0, 38), (86, 38), (108, 42), (128, 54), (146, 74), (156, 96), (158, 112),
            (152, 124), (136, 140), (118, 150), (0, 150)]
CUT_IN = [(0, 45), (84, 45), (104, 49), (122, 60), (138, 78), (147, 97), (148, 110),
          (143, 120), (130, 133), (116, 142), (0, 142)]
CUT_FLOOR = 130            # back edge of the floor (feet stand 133..140)
TURRET = (36, 38)          # the gun bubble on the roof: centre x, base y
CUT_SCREEN = (54, 80)      # view 23 loop 2, bottom-left
CUT_CHAIR = (72, 138)      # the commander's chair: back x, base y
CUT_SEATED = (68, 135)     # view 23 loop 4 (Stanley from the side), bottom-left


def deck_cut():
    """Pic 30 (round 18 draft): the SCARLET THUNDER's nose in cut-away,
    seen from the side, nose to the right, in the dark cave. A compact
    cockpit: PIDGE at the nav globe at the back, the red commander's chair
    on its dais in the middle (the big screen above it), Binny at the helm
    under the canopy, Plum up in the gun bubble on the roof (a ladder)."""
    rnd = random.Random(30)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    # the cave: a rock roof with stalactites, a sandy floor, light far right
    for x in range(0, 160, 2):
        h = 4 + rnd.randrange(6) + (6 if x % 22 == 0 else 0)
        v.rect(x, 0, x + 1, h, DGREY)
    v.poly([(118, 0), (159, 0), (159, 40), (140, 22)], LGREY)          # daylight from the mouth
    v.poly([(136, 0), (159, 0), (159, 20)], WHITE)
    v.rect(0, 158, 159, 167, DGREY)
    v.poly([(0, 162), (40, 158), (90, 160), (159, 156), (159, 167), (0, 167)], LGREY)
    for y, x1, x2 in ((162, 10, 30), (164, 70, 96), (161, 120, 150)):
        v.hline(x1, x2, y, DGREY)
    # landing legs
    for x in (24, 104):
        v.line(x, 148, x - 6, 159, BLACK)
        v.line(x + 1, 148, x - 5, 159, DGREY)
        v.rect(x - 9, 159, x - 2, 160, DGREY)
    # the gun bubble on the roof (drawn first, the hull covers its foot)
    tx, ty = TURRET
    v.ellipse(tx, ty - 8, 17, 22, BLACK)
    v.ellipse(tx, ty - 8, 16, 21, LCYAN)
    v.ellipse(tx, ty - 8, 15, 20, BLACK)
    v.line(tx - 8, ty - 24, tx - 12, ty - 14, LCYAN)                  # glints
    v.line(tx - 5, ty - 27, tx - 7, ty - 22, WHITE)
    v.rect(tx + 15, ty - 14, tx + 30, ty - 12, DGREY)                  # twin barrels
    v.rect(tx + 15, ty - 9, tx + 30, ty - 7, DGREY)
    v.hline(tx + 15, tx + 30, ty - 14, LGREY)
    v.hline(tx + 15, tx + 30, ty - 9, LGREY)
    v.rect(tx + 31, ty - 15, tx + 32, ty - 6, BLACK)
    v.rect(tx + 4, ty - 12, tx + 14, ty - 3, DGREY)                    # the gun mount + sight
    v.rect(tx + 10, ty - 18, tx + 13, ty - 13, RED)
    v.px(tx + 11, ty - 16, YELLOW)
    v.rect(tx - 12, ty - 2, tx + 12, ty, DGREY)                        # its floor
    # the hull, cut open: red skin, the cut edge pale, a gold stripe
    v.poly([(x, y + (1 if y > 100 else -1)) for x, y in CUT_HULL], BLACK)
    v.poly(CUT_HULL, RED)
    v.poly([(x, y + 1) for x, y in CUT_IN], LRED)
    v.poly(CUT_IN, BLACK)
    for x in range(4, 110, 12):                                        # lights under the belly
        v.px(x, 146, YELLOW)
    v.line(0, 41, 84, 41, YELLOW)
    v.line(84, 41, 106, 45, YELLOW)
    # the intakes at the back of the belly (Plum cleans them)
    v.rect(2, 143, 34, 149, BLACK)
    for x in range(4, 34, 3):
        v.vline(x, 144, 148, DGREY)
    # inside: the back wall
    inner = [(x, y) for x, y in CUT_IN]
    v.poly([(1, 46), (84, 46), (104, 50), (121, 61), (137, 79), (146, 98), (147, CUT_FLOOR),
            (1, CUT_FLOOR)], DGREY)
    # the ceiling seen from below, a light strip
    v.poly([(1, 46), (84, 46), (104, 50), (102, 53), (84, 50), (1, 50)], LGREY)
    v.hline(10, 80, 48, WHITE)
    # wall panels with red light strips
    for x in (8, 30, 100):
        v.frame(x, 56, x + 18, 120, BLACK)
    for x in (12, 34):
        v.rect(x, 60, x + 1, 112, LRED)
    # the canopy: the far half of the nose glass, a big window
    win = [(104, 54), (118, 62), (133, 80), (141, 100), (141, 104), (100, 104), (98, 70)]
    v.poly([(x + (1 if x > 110 else -1), y) for x, y in win], LRED)
    v.poly(win, BLACK)
    v.poly([(104, 56), (118, 63), (132, 80), (124, 84), (112, 72), (100, 74), (99, 62)], DGREY)  # cave roof
    v.poly([(112, 78), (126, 74), (136, 86), (139, 100), (110, 100)], LGREY)  # the mouth, daylight
    v.poly([(118, 82), (128, 80), (135, 92), (136, 100), (118, 100)], WHITE)
    v.poly([(100, 96), (120, 94), (141, 97), (141, 104), (100, 104)], LGREY)  # sand
    v.hline(106, 124, 100, DGREY)
    v.poly([(99, 76), (108, 80), (106, 104), (99, 104)], DGREY)       # a rock pillar
    v.line(104, 60, 112, 72, LCYAN)                                    # glints
    v.line(108, 60, 114, 68, WHITE)
    v.rect(98, 104, 142, 106, LRED)
    # the helm: a console under the canopy with a yoke
    v.poly([(124, 106), (144, 106), (146, 128), (128, 128)], BLACK)
    v.poly([(125, 107), (143, 107), (145, 127), (129, 127)], LGREY)
    v.rect(128, 109, 140, 113, BLACK)
    glyphs(v, 129, 110, 3, LGREEN, 61)
    v.rect(125, 115, 127, 121, DGREY)                                  # the yoke
    v.rect(122, 113, 127, 115, BLACK)
    v.hline(122, 127, 113, LGREY)
    for x in (131, 135, 139):
        v.px(x, 118, (LRED, YELLOW, LGREEN)[(x // 4) % 3])
    # the nav globe at the back (PIDGE's station)
    v.rect(44, 108, 52, CUT_FLOOR + 6, BLACK)
    v.rect(45, 109, 51, CUT_FLOOR + 6, LGREY)
    v.ellipse(48, 98, 7, 9, BLACK)
    v.ellipse(48, 98, 6, 8, BLUE)
    v.ellipse(48, 98, 6, 2, LCYAN)
    v.vline(48, 90, 106, LCYAN)
    v.px(46, 95, YELLOW)
    v.px(51, 101, LRED)
    # the ladder up to the gun bubble
    for x in (28, 34):
        v.vline(x, 40, CUT_FLOOR + 6, BLACK)
    for y in range(52, CUT_FLOOR + 4, 6):
        v.hline(28, 34, y, LGREY)
    v.rect(26, 38, 46, 45, BLACK)                                     # the hatch in the roof
    # the floor: grating seen from a little above
    v.poly([(1, CUT_FLOOR), (147, CUT_FLOOR), (140, 141), (1, 141)], LGREY)
    for y in (133, 137):
        v.hline(1, 144, y, DGREY)
    for x in range(6, 146, 10):
        v.line(x, CUT_FLOOR, x - 2, 141, DGREY)
    # the dais and the commander's chair (side view, facing the nose)
    bx, by = CUT_CHAIR
    v.rect(bx - 10, by - 4, bx + 24, by + 3, BLACK)
    v.rect(bx - 9, by - 3, bx + 23, by + 2, RED)
    v.hline(bx - 9, bx + 23, by - 3, YELLOW)
    p.pri.rect(0, 0, 159, 167, 4)
    cl = Layer(255)
    cl.poly([(bx - 6, by - 6), (bx - 8, by - 40), (bx - 4, by - 46), (bx + 1, by - 44), (bx + 1, by - 6)], BLACK)
    cl.poly([(bx - 5, by - 7), (bx - 7, by - 40), (bx - 4, by - 45), (bx, by - 43), (bx, by - 7)], RED)
    cl.line(bx - 6, by - 38, bx - 4, by - 10, LRED)
    cl.rect(bx - 2, by - 14, bx + 18, by - 10, BLACK)                  # the seat
    cl.rect(bx - 1, by - 13, bx + 17, by - 11, RED)
    cl.hline(bx - 1, bx + 17, by - 13, LRED)
    cl.rect(bx + 6, by - 9, bx + 9, by - 5, BLACK)                     # pedestal
    cl.rect(bx + 12, by - 24, bx + 26, by - 21, BLACK)                 # the armrest console
    cl.rect(bx + 13, by - 23, bx + 25, by - 22, RED)
    cl.vline(bx + 24, by - 21, by - 5, BLACK)
    cl.px(bx + 16, by - 24, LBLUE)                                     # SHIELDS
    cl.px(bx + 21, by - 24, LRED)                                      # FIRE
    cm = cl.a != 255
    v.a[cm] = cl.a[cm]
    p.pri.a[cm] = 13
    return p


def seated_side(l, x, by):
    """Stanley in the commander's chair from the side, facing right, the
    red Scarlax helmet on (built from his own side frame: the top half
    as it is, the legs bent at the knee; the hair under the helmet)."""
    import stanley
    rows = stanley.side_frame(0)[:22]
    g = [list(r) + ["."] * 6 for r in rows] + [["."] * 21 for _ in range(12)]

    def put(i, j, c):
        if 0 <= j < len(g) and 0 <= i < 21:
            g[j][i] = c
    for j in range(22):                                   # clear the swinging arm
        for i in range(21):
            if g[j][i] in "sPd" and j > 12 and i < 5:
                g[j][i] = "."
    for i in range(5, 16):                                # thighs, along the seat
        put(i, 22, "g"); put(i, 23, "g")
    for i in range(5, 15):
        put(i, 24, "d")
    for j in range(24, 31):                               # shins down
        put(14, j, "g"); put(15, j, "g"); put(13, j, "d")
    for j in range(31, 34):                               # boots
        for i in range(13, 19):
            put(i, j, "k")
    for j in range(15, 20):                               # the near arm forward to the armrest
        put(7 + (j - 15), j, "P")
        put(6 + (j - 15), j, "d")
    put(12, 19, "s"); put(13, 19, "s")
    cm = dict(stanley.UNIFORM)
    # the helmet: the hair turns red, a black rim, a gold fin over the top
    for j in range(0, 12):
        for i in range(21):
            if g[j][i] == "h":
                g[j][i] = "H"
    cm["H"] = RED
    h = len(g)
    for j, row in enumerate(g):
        for i, ch in enumerate(row):
            if ch != ".":
                l.px(x + i, by - h + 1 + j, cm[ch])
    top = by - h + 1
    for j in range(top, by - h + 13):                       # a black edge round the dome
        for i in range(x, x + 21):
            if l.a[j, i] == RED:
                for di, dj in ((0, -1), (-1, 0)):
                    if l.a[j + dj, i + di] == 255:
                        l.px(i + di, j + dj, BLACK)
    l.hline(x + 4, x + 10, top - 1, YELLOW)                 # the gold fin
    l.hline(x + 3, x + 9, top, YELLOW)
    l.px(x + 10, top + 3, LRED)                             # shine
    l.vline(x + 11, top + 3, top + 8, BLACK)                # the visor rim


def space_pic():
    """Pic 131: space above the grey planet (the SCARLET THUNDER leaves)."""
    import space3
    if space3.ON:                     # round 38: the new space pictures
        return space3.grey_space_pic()
    import math
    rnd = random.Random(131)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(80):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, DGREY)))
    for x in range(160):
        y0 = 128 + int((x - 80) ** 2 / 160)
        v.vline(x, y0, 167, LGREY)
        v.vline(x, y0, y0 + 1, WHITE)                                   # thin pale air
    for _ in range(14):
        x, y = rnd.randrange(150), rnd.randrange(140, 166)
        if v.a[y, x] == LGREY:
            v.hline(x, min(159, x + rnd.randrange(4, 12)), y, DGREY)
    return p


BOOM = (84, 86)               # the blast's centre (the cave mouth, pic 22)


def view_planet_things():
    """View 22: 0 the red helmet, 1 the red boot, 2 the ramp lowered,
    3 the helmet's HUD (arrow, 2 cels), 4 the Sandgulp's jaws (3 cels),
    5 the blast at the cave mouth (4 cels)."""
    import bruise
    POS = bruise.POS
    h, POS["helmet"] = bruise.cel_of([lambda l: helmet(l, *HELMET_AT)])
    b, POS["boot"] = bruise.cel_of([lambda l: boot(l, RING[0] - 24, RING[1] - 1)])
    cx, by = 80, SHIP_BY

    def ramp(l):
        l.poly([(cx - 10, by - 15), (cx + 10, by - 15), (cx + 16, by), (cx - 16, by)], BLACK)
        l.poly([(cx - 9, by - 14), (cx + 9, by - 14), (cx + 14, by - 1), (cx - 14, by - 1)], DGREY)
        for y in range(by - 12, by, 3):
            l.hline(cx - 9 - (y - by + 14) // 3, cx + 9 + (y - by + 14) // 3, y, LGREY)
        l.px(cx - 12, by - 3, YELLOW)
        l.px(cx + 12, by - 3, YELLOW)
        l.rect(cx - 10, by - 18, cx + 10, by - 15, YELLOW)              # light from inside
    r, POS["ramp"] = bruise.cel_of([ramp])

    def hud(on):
        def d(l):
            l.rect(0, 0, 21, 12, BLACK)
            l.frame(0, 0, 21, 12, RED)
            if on:
                l.poly([(5, 6), (10, 1), (15, 6)], LRED)
                l.rect(8, 6, 12, 10, LRED)
            glyphs(l, 1, 2, 1, YELLOW, 5)
            glyphs(l, 17, 7, 1, YELLOW, 6)
        return d
    hu, _ = bruise.cel_of([hud(True), hud(False)])

    def jaws(k):
        def d(l):
            cx2, cy2 = 30, 30
            hgt = (6, 16, 10)[k]
            for s in (-1, 1):
                l.poly([(cx2 - 18, cy2), (cx2 + 18, cy2), (cx2 + 12 * s, cy2 - hgt), (cx2, cy2 - hgt - 4)], BLACK)
            l.ellipse(cx2, cy2 - hgt // 2, 16, hgt // 2 + 2, RED)
            l.ellipse(cx2, cy2 - hgt // 2, 12, max(1, hgt // 2 - 1), BLACK)
            for x in range(cx2 - 12, cx2 + 13, 4):
                l.poly([(x, cy2 - hgt), (x + 2, cy2 - hgt), (x + 1, cy2 - hgt + 4)], WHITE)
                l.poly([(x, cy2), (x + 2, cy2), (x + 1, cy2 - 4)], WHITE)
            l.hline(cx2 - 20, cx2 + 20, cy2, YELLOW)
        return d
    jw, _ = bruise.cel_of([jaws(0), jaws(1), jaws(2)])

    def boom(k):
        """The blast at the cave mouth: a fireball growing over 4 cels,
        rocks flying out (centre BOOM); the last cel is smoke."""
        def d(l):
            import math
            cx, cy = BOOM
            rr = random.Random(7 + k)
            size = (14, 26, 38, 44)[k]
            rings = ((RED, 1.0), (LRED, 0.78), (YELLOW, 0.56), (WHITE, 0.3))
            if k == 3:
                rings = ((DGREY, 1.0), (LGREY, 0.8), (RED, 0.5), (YELLOW, 0.25))
            for c, f in rings:
                pts = []
                for t in range(0, 360, 20):
                    a = math.radians(t)
                    r = size * f * (0.75 + 0.35 * rr.random())
                    pts.append((cx + int(r * math.cos(a)), cy + int(0.7 * r * math.sin(a))))
                l.poly(pts, c)
            for _ in range(8 + 4 * k):
                a = rr.random() * math.pi * 2
                r = size + rr.randrange(2, 10 + 4 * k)
                x, y = cx + int(r * math.cos(a)), cy + int(0.7 * r * math.sin(a)) - 4
                if 0 <= x < 158 and 0 <= y < 166:
                    l.rect(x, y, x + 1 + k // 2, y + 1 + k // 2, rr.choice((BLACK, DGREY, LGREY)))
        return d
    rk, POS["boom"] = bruise.cel_of([boom(0), boom(1), boom(2), boom(3)])
    return build_view([h, b, r, hu, jw, rk], "Planet things")


def view_thunder():
    """View 23: 0 the SCARLET THUNDER small, flying (2 cels: engine glow),
    1 a blaster bolt, 2 the deck screen (Scarlax text, 2 cels blinking),
    3 Stanley in the commander's chair from behind (helmet on),
    4 the same from the side (round 18, the cut-away deck)."""
    import numpy as np
    import bruise
    big = Layer(255)
    red_ship(big, 80, 120)
    a = big.a
    k = 3

    def small(glow):
        def d(l):
            for j in range(30, 125, k):
                for i in range(0, 160, k):
                    blk = a[j:j + k, i:i + k]
                    if (blk != 255).mean() > 0.4:
                        vals = blk[blk != 255]
                        l.px(10 + i // k, 10 + (j - 30) // k, int(np.bincount(vals).argmax()))
            c = YELLOW if glow else LRED
            for x in (10 + 16 // k * 1, 10 + (144) // k):
                l.rect(x - 1, 10 + (62 - 30) // k, x + 1, 10 + (66 - 30) // k, c)
        return d
    sh, _ = bruise.cel_of([small(True), small(False)])
    bolt, _ = bruise.cel_of([lambda l: (l.hline(0, 6, 0, LRED), l.hline(1, 5, 1, YELLOW))])

    def screen(on):
        def d(l):
            l.rect(0, 0, 39, 22, BLACK)
            for row in range(4):
                glyphs(l, 2, 2 + row * 5, 9 - row, LRED if on else RED, 30 + row)
        return d
    sc, _ = bruise.cel_of([screen(True), screen(False)])

    def seated(l):
        """Stanley in the commander's chair, from behind: green shoulders,
        the red Scarlax helmet with its gold fin."""
        cx, by = HEAD_AT
        l.poly([(cx - 15, by), (cx - 12, by - 6), (cx + 12, by - 6), (cx + 15, by)], BLACK)
        l.poly([(cx - 14, by), (cx - 11, by - 5), (cx + 11, by - 5), (cx + 14, by)], GREEN)
        l.hline(cx - 11, cx + 11, by - 5, LGREEN)
        l.rect(cx - 3, by - 8, cx + 3, by - 5, LRED)                     # neck
        l.ellipse(cx, by - 15, 8, 8, BLACK)
        l.ellipse(cx, by - 15, 7, 7, RED)
        l.ellipse(cx - 2, by - 18, 3, 3, LRED)                           # shine
        l.rect(cx - 1, by - 24, cx + 1, by - 9, YELLOW)                  # the gold fin
        l.rect(cx - 8, by - 12, cx + 8, by - 11, DGREY)                  # rim
    st, bruise.POS["seated"] = bruise.cel_of([seated])
    sd, bruise.POS["seated_side"] = bruise.cel_of([lambda l: seated_side(l, *CUT_SEATED)])
    return build_view([sh, bolt, sc, st, sd], "Scarlet Thunder")


# ----------------------------------------- round 20: Stanley with the helmet on
def helm_rows(rows, kind):
    """Stanley's own frame with the red Scarlax helmet on: one row added on
    top; his hair turns into the red dome with a black rim round it, a
    gold fin over the top, a black visor with a cyan glint over the eyes
    (front and side). The rest of him is as it is."""
    w = max(len(r) for r in rows)
    g = [["."] * w] + [list(r.ljust(w, ".")) for r in rows]
    hair = [(x, y) for y, r in enumerate(g) for x, c in enumerate(r) if c == "h" and y < 13]
    for x, y in hair:
        g[y][x] = "H"
    for x, y in hair:                                   # the black rim round the dome
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (-1, -1), (1, -1)):
            xx, yy = x + dx, y + dy
            if 0 <= yy and 0 <= xx < w and g[yy][xx] == ".":
                g[yy][xx] = "K"
    top = min(y for _, y in hair)
    xs = sorted(x for x, y in hair if y == top)
    mid = (xs[0] + xs[-1]) // 2
    if kind == "front":
        g[top - 1][mid] = "Y"
        g[top][mid] = "Y"
    elif kind == "side":
        for x in xs[:-1]:
            g[top - 1][x] = "Y"
    else:
        for y in range(top - 1, top + 5):
            if g[y][mid] in "HK":
                g[y][mid] = "Y"
    if kind != "back":                                  # the visor over the eyes
        for y, r in enumerate(g[:13]):
            if "k" in r:
                ks = [x for x, c in enumerate(r) if c == "k"]
                x1 = min(ks) - (1 if kind == "front" else 0)
                x2 = max(ks) + 1
                for x in range(x1, x2 + 1):
                    if g[y][x] in "sk":
                        g[y][x] = "K"
                g[y][x1 + 1 if kind == "front" else x2] = "C"
                break
    for x, y in hair:                                   # a shine on the dome
        if y == top + 1 and g[y][x] == "H" and x < mid:
            g[y][x] = "L"
            break
    return ["".join(r) for r in g]


def view_helmet():
    """View 25: Stanley in his jumpsuit with the red helmet on (round 20:
    "wear helmet" shows it). Loops as view 1: right, left, front, back."""
    import stanley
    cm = dict(stanley.UNIFORM, H=RED, K=BLACK, Y=YELLOW, L=LRED, C=LCYAN)
    side = [Cel(helm_rows(r, "side"), cm) for r in stanley.SIDE_FRAMES]
    return build_view([side, [c.mirrored() for c in side],
                       [Cel(helm_rows(r, "front"), cm) for r in stanley.FRONT_FRAMES],
                       [Cel(helm_rows(r, "back"), cm) for r in stanley.BACK_FRAMES]],
                      "Stanley with the helmet")


def build(out_dir, preview_dir=None):
    pics = {n: field_pic(n) for n in FIELD_ROCKS}
    import cave3
    pics.update({22: cave_mouth_pic(), 122: field_cave_game(blasted=True),
                 29: cave3.cave_pic() if cave3.ON else cave_game_pic(),
                 30: cave3.deck_pic() if cave3.ON else deck_cut(), 131: space_pic()})
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    views = {22: view_planet_things(), 23: view_thunder(), 25: view_helmet()}
    for n, data in views.items():
        with open(f"{out_dir}/view/{n}.agiview", "wb") as f:
            f.write(data)
    if os.environ.get("BRUISE_POS"):
        import bruise
        print(bruise.POS)


def draft(out=os.path.join(HERE, "..", "drafts")):
    from PIL import Image, ImageDraw
    os.makedirs(out, exist_ok=True)
    pics = [("A de rode helm", field_helmet()), ("B de laars + het ding onder het zand", field_boot()),
            ("C drijfzand", field_quicksand()), ("D de grot", field_cave()),
            ("E het rode schip in de grot", cave_inside())]
    imgs = [render(pic.vis.a, 3) for _, pic in pics]
    w, h = imgs[0].width, imgs[0].height
    sheet = Image.new("RGB", (w * 3 + 16, (h + 22) * 2), (40, 40, 40))
    d = ImageDraw.Draw(sheet)
    for i, ((name, _), im) in enumerate(zip(pics, imgs)):
        x, y = (i % 3) * (w + 8), (i // 3) * (h + 22)
        sheet.paste(im, (x, y + 14))
        d.text((x + 4, y + 1), name, fill=(255, 255, 255))
    sheet.save(f"{out}/v0.11_planet.png")
    big = cave_inside()
    render(big.vis.a, 5).save(f"{out}/v0.11_ship.png")


if __name__ == "__main__":
    draft()
