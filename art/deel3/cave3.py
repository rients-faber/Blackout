"""GGW 3, round 38 (v0.35 draft): the cave with the SCARLET THUNDER (pic 29)
and her command deck in cut-away (pic 30), polished in the style of the
new grey planet (ash3): rock in broken layers, light falling in from the
cave mouth, the planet's grey sand blown in. Behind ON (sands.build asks);
spots, priorities and control lines are those of sands.cave_game_pic and
sands.deck_cut."""

import math
import random

from agi import *                                    # noqa: F401,F403
import ash3

ON = True           # v0.35: approved ("Grot en brug goed")


def dith(x, y, f):
    return ash3.dith(x, y, f)


def soft(f, mid=0.5, w=0.12):
    """A hard edge at `mid` with only a narrow dithered seam."""
    return min(1.0, max(0.0, (f - mid + w) / (2 * w)))


def strata(v, x1, x2, y1, y2, seed, on=(DGREY,), seam=BLACK, lit=LGREY, step=(6, 12)):
    """Broken rock layers on the pixels of colour `on`: a dark seam every
    few rows, sagging a little, with a lit ledge on top of each piece."""
    rs = random.Random(seed)
    y0, k = y1, 0
    while y0 < y2:
        x = x1 - rs.randrange(0, 20)
        while x < x2:
            ln = rs.randrange(12, 40)
            dy = rs.randrange(-2, 3)
            for xx in range(max(x1, x), min(x2, x + ln)):
                y = y0 + dy + int(1.5 * math.sin(xx * 0.07 + k))
                if 1 <= y < 167 and v.a[y, xx] in on:
                    v.px(xx, y, seam)
                    if lit is not None and v.a[y - 1, xx] in on and xx - x > 1 and x + ln - xx > 2:
                        v.px(xx, y - 1, lit)
            x += ln + rs.randrange(4, 16)
        y0 += rs.randrange(*step)
        k += 1


def cracks(v, lines, on=(DGREY, LGREY)):
    for x, y1, y2 in lines:
        for y in range(y1, y2):
            xx = x + (y - y1) // 8
            if 0 <= xx < 160 and v.a[y, xx] in on:
                v.px(xx, y, BLACK)


def stalactite(v, x, top, length, w, lit=True):
    """A hanging point: dark body, a lit left edge."""
    for dy in range(length):
        half = max(0, int(w * (1 - dy / float(length)) ** 1.3))
        y = top + dy
        v.hline(max(0, x - half), min(159, x + half), y, BLACK)
        if lit and half > 0 and dy < length - 1:
            v.px(max(0, x - half + 1), y, DGREY)


def light_beam(v, x0, x1, y_top, x2, x3, y_bot, strength=1.0):
    """Light from the cave mouth: a band between two slanted lines; inside
    it BLACK -> DGREY and DGREY -> LGREY, softened with a dither at both
    edges."""
    lift = {BLACK: DGREY, DGREY: LGREY, BROWN: BROWN}
    for y in range(y_top, y_bot + 1):
        t = (y - y_top) / float(max(1, y_bot - y_top))
        la = x0 + (x2 - x0) * t
        lb = x1 + (x3 - x1) * t
        for x in range(max(0, int(la) - 3), min(160, int(lb) + 4)):
            if x < la:
                f = 1 - (la - x) / 3.0
            elif x > lb:
                f = 1 - (x - lb) / 3.0
            else:
                f = 1.0
            f *= strength * (1 - 0.35 * t)
            if v.a[y, x] in lift and dith(x, y, f):
                v.px(x, y, lift[v.a[y, x]])


def footprints(v, pts, c=BLACK):
    """Little pairs of prints: Stanley's (Plum followed them)."""
    for k, (x, y) in enumerate(pts):
        dx = -2 if k % 2 else 1
        v.hline(x + dx, x + dx + 1, y, c)


def crate(v, x, by, w, h, seed):
    import sands
    v.rect(x, by - h, x + w, by, BLACK)
    v.rect(x + 1, by - h + 1, x + w - 1, by - 1, RED)
    v.hline(x + 1, x + w - 1, by - h + 1, LRED)
    v.rect(x + 2, by - h + 3, x + w - 2, by - 3, BLACK)
    sands.glyphs(v, x + 3, by - h + 4, max(1, (w - 4) // 4), YELLOW, seed)


# --------------------------------------------------------------- pic 29

def cave_pic():
    import sands
    rnd = random.Random(205)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    # the vault: the back wall, an arch of rock, darker towards its edges
    rv = random.Random(2903)
    jag = 0
    for x in range(160):
        if x % 4 == 0:
            jag = rv.randrange(0, 4)
        u = (x - 84) / 84.0
        top = int(5 + 30 * u * u) + jag
        v.vline(x, top, 128, DGREY)
        v.px(x, top, BLACK)
    strata(v, 0, 160, 20, 126, 2901, step=(9, 15))
    cracks(v, ((24, 40, 96), (52, 20, 70), (106, 22, 84), (136, 40, 104), (40, 88, 124),
               (120, 86, 126)))
    # the mouth, behind us and to the right: daylight
    v.poly([(126, 0), (159, 0), (159, 46), (146, 30), (134, 14)], LGREY)
    v.poly([(140, 0), (159, 0), (159, 26), (150, 12)], WHITE)
    v.line(126, 0, 134, 14, BLACK)
    v.line(134, 14, 146, 30, BLACK)
    v.line(146, 30, 159, 46, BLACK)
    # the floor: dark rock, grey sand blown in from the mouth (right)
    v.rect(0, 128, 159, 167, DGREY)
    v.hline(0, 159, 128, BLACK)                     # where wall meets floor
    for k, (y, xa) in enumerate(((132, 96), (138, 70), (145, 40), (153, 18), (161, 4))):
        w = 1 + k // 2
        for x in range(xa, 160):
            yy = y + int(1.5 * math.sin(x * 0.09 + k))
            v.rect(x, yy, x, min(167, yy + w), LGREY)
            if (x - xa) < 8 and x % 2:
                v.px(x, yy, DGREY)                          # its thin end
            elif v.a[yy - 1, x] == DGREY:
                v.px(x, yy - 1, WHITE if x > 130 else DGREY)
    # Scarlax stores along the back wall: crates, a fuel drum, a hose
    crate(v, 6, 127, 16, 12, 71)
    crate(v, 22, 127, 12, 9, 72)
    crate(v, 10, 115, 10, 8, 73)
    v.rect(136, 112, 146, 127, BLACK)                   # the drum
    v.rect(137, 113, 145, 126, RED)
    v.vline(138, 114, 125, LRED)
    v.hline(137, 145, 118, YELLOW)
    v.hline(137, 145, 122, YELLOW)
    for x in range(118, 137):                            # its hose to the ship
        v.px(x, 126 + int(2 * math.sin((x - 118) / 6.0)), BLACK)
    # her shadow on the floor
    for y in range(134, 145):
        for x in range(22, 140):
            dx = (x - 80) / 58.0
            dy = (y - 140) / 6.0
            d = dx * dx + dy * dy
            if d < 1 and v.a[y, x] in (DGREY, LGREY) and dith(x, y, soft(1 - d, 0.2, 0.1)):
                v.px(x, y, BLACK if v.a[y, x] == DGREY else DGREY)
    before = v.a.copy()
    sands.red_ship(v, 80, sands.SHIP_BY)
    cx, by = 80, sands.SHIP_BY
    # the ramp is up: a closed hatch in the belly (as sands.cave_game_pic)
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
    # the daylight catches her right flank: a pale rim on the outline
    for y in range(by - 80, by):
        for x in range(159, cx, -1):
            if ship[y, x]:
                if v.a[y, x] == BLACK and x + 1 < 160:
                    v.px(x, y, LGREY if (x + y) % 2 else BLACK)
                break
    # the foot scanner on its post: CREW ONLY
    sx, sb = sands.SCAN
    v.rect(sx, sb - 18, sx + 3, sb, BLACK)
    v.rect(sx + 1, sb - 17, sx + 2, sb, DGREY)
    v.rect(sx - 3, sb - 24, sx + 6, sb - 17, BLACK)
    v.rect(sx - 2, sb - 23, sx + 5, sb - 18, RED)
    v.rect(sx - 1, sb - 22, sx + 4, sb - 19, LCYAN)
    v.px(sx + 1, sb - 21, BLACK)
    v.px(sx + 2, sb - 20, BLACK)
    v.px(sx + 4, sb - 25, LRED)                          # a little lamp
    post = (v.a != before) & ~ship
    # Stanley's footprints, in from the front, and the others' after them
    footprints(v, [(76 + (k % 2) * 0, 166 - 4 * k) for k in range(5)])
    p.pri.a[ship] = band(sands.SHIP_BY)
    p.pri.a[post] = band(sands.SHIP_BY)
    # the foreground: dark rock on both sides and stalactites from the roof
    fg0 = v.a.copy()
    rr = random.Random(2902)
    ash3.rock(v, 0, 22, 167, 118, rr, light=False)
    ash3.rock(v, 140, 159, 167, 134, rr, light=False)
    for x, ln, w in ((4, 22, 4), (16, 12, 2), (30, 8, 2), (62, 6, 1), (98, 7, 1), (112, 10, 2)):
        stalactite(v, x, 0, ln, w)
    fg = v.a != fg0
    p.pri.a[:, :23][fg[:, :23]] = 15
    p.pri.a[:, 140:][fg[:, 140:]] = 15
    p.pri.hline(0, 159, sands.SHIP_BY + 1, 0)
    p.pri.vline(18, sands.SHIP_BY + 1, 167, 0)
    p.pri.vline(146, sands.SHIP_BY + 1, 167, 0)
    return p


# --------------------------------------------------------------- pic 30

NAV = (17, 103)          # the nav globe, beside PIDGE (she floats at (10,124))


def deck_pic():
    """Pic 30: the SCARLET THUNDER's nose in cut-away, seen from the side,
    nose to the right, in the dark cave (as sands.deck_cut, the same
    stations), with plated, shaded hull, the cave in rock layers and the
    daylight coming in through the canopy."""
    import sands
    from sands import CUT_HULL, CUT_IN, CUT_FLOOR, TURRET, CUT_CHAIR
    rnd = random.Random(30)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    # the cave: a rock wall in layers behind her, darker to the left
    v.rect(0, 0, 159, 157, DGREY)
    for y in range(0, 158):
        for x in range(160):
            f = soft(min(1.0, x / 70.0 + 0.15, (157 - y) / 30.0 + 0.2), 0.5, 0.06)
            if not dith(x, y, f):
                v.px(x, y, BLACK)
    strata(v, 0, 160, 4, 156, 3001, step=(8, 14))
    cracks(v, ((70, 2, 40), (96, 0, 30), (62, 120, 156), (126, 130, 156)))
    # the mouth far right: daylight
    v.poly([(120, 0), (159, 0), (159, 44), (142, 24)], LGREY)
    v.poly([(138, 0), (159, 0), (159, 22)], WHITE)
    v.line(120, 0, 142, 24, BLACK)
    v.line(142, 24, 159, 44, BLACK)
    for x, ln, w in ((6, 9, 2), (40, 12, 3), (58, 7, 1), (84, 14, 3), (104, 8, 2), (116, 11, 2)):
        stalactite(v, x, 0, ln, w)
    # the floor: rock and blown-in grey sand
    v.rect(0, 156, 159, 167, DGREY)
    v.poly([(0, 162), (40, 158), (90, 160), (159, 156), (159, 167), (0, 167)], LGREY)
    for y, x1, x2 in ((162, 10, 30), (164, 70, 96), (161, 120, 150)):
        v.hline(x1, x2, y, DGREY)
    v.hline(40, 159, 157, WHITE)
    for x in range(0, 160):                               # her shadow
        for y in (151, 152, 153, 154, 155):
            if v.a[y, x] in (DGREY, LGREY) and x < 140 and y < 154:
                v.px(x, y, BLACK)
    # landing legs
    for x in (24, 104):
        v.line(x, 148, x - 6, 159, BLACK)
        v.line(x + 1, 148, x - 5, 159, DGREY)
        v.line(x + 2, 148, x - 4, 159, LGREY)
        v.rect(x - 9, 159, x - 2, 160, BLACK)
        v.hline(x - 9, x - 2, 159, LGREY)
    # the gun bubble on the roof
    tx, ty = TURRET
    v.ellipse(tx, ty - 8, 17, 22, BLACK)
    v.ellipse(tx, ty - 8, 16, 21, LCYAN)
    v.ellipse(tx, ty - 8, 15, 20, BLACK)
    v.line(tx - 8, ty - 24, tx - 12, ty - 14, LCYAN)
    v.line(tx - 5, ty - 27, tx - 7, ty - 22, WHITE)
    v.rect(tx + 15, ty - 14, tx + 30, ty - 12, DGREY)
    v.rect(tx + 15, ty - 9, tx + 30, ty - 7, DGREY)
    v.hline(tx + 15, tx + 30, ty - 14, LGREY)
    v.hline(tx + 15, tx + 30, ty - 9, LGREY)
    v.rect(tx + 31, ty - 15, tx + 32, ty - 6, BLACK)
    v.rect(tx + 4, ty - 12, tx + 14, ty - 3, DGREY)
    v.hline(tx + 4, tx + 14, ty - 12, LGREY)
    v.rect(tx + 10, ty - 18, tx + 13, ty - 13, RED)
    v.px(tx + 11, ty - 16, YELLOW)
    v.rect(tx - 12, ty - 2, tx + 12, ty, DGREY)
    # the hull, cut open: red skin, shaded, plated, a gold stripe
    v.poly([(x, y + (1 if y > 100 else -1)) for x, y in CUT_HULL], BLACK)
    v.poly(CUT_HULL, RED)
    hull = v.a == RED
    for x in range(160):                                  # the top catches light
        for y in range(30, 60):
            if hull[y, x]:
                v.px(x, y, LRED)
                break
    v.poly([(x, y + 1) for x, y in CUT_IN], LRED)
    v.poly(CUT_IN, BLACK)
    for x in range(4, 110, 12):                           # lights under the belly
        v.px(x, 146, YELLOW)
    for x in range(10, 120, 16):                          # plate seams
        if v.a[39, x] == RED or v.a[39, x] == LRED:
            v.vline(x, 39, 40, BLACK)
        if v.a[147, x + 6] == RED:
            v.vline(x + 6, 144, 149, BLACK)
    v.hline(0, 100, 149, BLACK)                           # the belly's dark edge
    v.line(0, 41, 84, 41, YELLOW)
    v.line(84, 41, 106, 45, YELLOW)
    for x in (112, 124, 136, 146):                        # rivets along the nose
        for y in range(40, 150):
            if v.a[y, x] == RED and v.a[y - 1, x] == BLACK:
                v.px(x, y + 2, LRED)
                break
    # the intakes at the back of the belly (Plum cleans them)
    v.rect(2, 143, 34, 149, BLACK)
    for x in range(4, 34, 3):
        v.vline(x, 144, 148, DGREY)
    v.hline(3, 33, 143, LGREY)
    # inside: the back wall
    v.poly([(1, 46), (84, 46), (104, 50), (121, 61), (137, 79), (146, 98), (147, CUT_FLOOR),
            (1, CUT_FLOOR)], DGREY)
    # the ceiling seen from below: a light strip and a duct
    v.poly([(1, 46), (84, 46), (104, 50), (102, 53), (84, 50), (1, 50)], LGREY)
    v.hline(10, 80, 48, WHITE)
    v.rect(1, 51, 98, 54, BLACK)
    v.hline(1, 96, 52, LGREY)
    for x in range(6, 96, 14):
        v.vline(x, 51, 54, DGREY)
    # wall: a lower band of panels, red light strips, glyph screens
    v.rect(1, 112, 100, CUT_FLOOR - 1, BLACK)
    v.rect(1, 113, 100, CUT_FLOOR - 1, DGREY)
    for x in range(4, 100, 12):
        v.frame(x, 114, x + 9, CUT_FLOOR - 2, BLACK)
        v.hline(x + 1, x + 8, 115, LGREY)
    for x in (36, 98):
        v.frame(x, 58, x + 14, 108, BLACK)
        v.vline(x + 2, 60, 106, LRED)
        v.rect(x + 5, 62, x + 12, 70, BLACK)
        sands.glyphs(v, x + 5, 64, 2, LGREEN, x)
        v.rect(x + 5, 74, x + 12, 82, BLACK)
        sands.glyphs(v, x + 5, 76, 2, LCYAN, x + 1)
    # the Scarlax crest on the wall behind the chair: a gold fang in red
    ex, ey = 90, 97
    v.ellipse(ex, ey, 6, 9, BLACK)
    v.ellipse(ex, ey, 5, 8, RED)
    v.poly([(ex - 2, ey - 5), (ex + 2, ey - 5), (ex, ey + 5)], YELLOW)
    v.px(ex, ey - 6, YELLOW)
    # the canopy: the far half of the nose glass, a big window
    win = [(104, 54), (118, 62), (133, 80), (141, 100), (141, 104), (100, 104), (98, 70)]
    v.poly([(x + (1 if x > 110 else -1), y) for x, y in win], LRED)
    v.poly(win, BLACK)
    v.poly([(104, 56), (118, 63), (132, 80), (124, 84), (112, 72), (100, 74), (99, 62)], DGREY)
    strata(v, 99, 133, 58, 84, 3002, step=(4, 7), lit=None)
    v.poly([(112, 78), (126, 74), (136, 86), (139, 100), (110, 100)], LGREY)
    v.poly([(118, 82), (128, 80), (135, 92), (136, 100), (118, 100)], WHITE)
    v.poly([(100, 96), (120, 94), (141, 97), (141, 104), (100, 104)], LGREY)
    v.hline(106, 124, 100, DGREY)
    v.poly([(99, 76), (108, 80), (106, 104), (99, 104)], DGREY)
    v.line(99, 76, 108, 80, BLACK)
    v.line(104, 60, 112, 72, LCYAN)
    v.line(108, 60, 114, 68, WHITE)
    v.rect(98, 104, 142, 106, LRED)
    v.hline(98, 142, 106, RED)
    # the helm: a console under the canopy with a yoke
    v.poly([(124, 106), (144, 106), (146, 128), (128, 128)], BLACK)
    v.poly([(125, 107), (143, 107), (145, 127), (129, 127)], LGREY)
    v.hline(125, 143, 107, WHITE)
    v.rect(128, 109, 140, 113, BLACK)
    sands.glyphs(v, 129, 110, 3, LGREEN, 61)
    v.rect(125, 115, 127, 121, DGREY)
    v.rect(122, 113, 127, 115, BLACK)
    v.hline(122, 127, 113, LGREY)
    for x in (131, 135, 139):
        v.px(x, 118, (LRED, YELLOW, LGREEN)[(x // 4) % 3])
    v.rect(130, 122, 142, 124, DGREY)
    # the nav globe beside PIDGE, at the back
    gx, gy = NAV
    v.rect(gx - 3, gy + 9, gx + 3, CUT_FLOOR + 4, BLACK)
    v.rect(gx - 2, gy + 10, gx + 2, CUT_FLOOR + 4, LGREY)
    v.rect(gx - 5, CUT_FLOOR + 2, gx + 5, CUT_FLOOR + 5, BLACK)
    v.ellipse(gx, gy, 7, 9, BLACK)
    v.ellipse(gx, gy, 6, 8, BLUE)
    v.ellipse(gx, gy, 6, 2, LCYAN)
    v.vline(gx, gy - 8, gy + 8, LCYAN)
    v.ellipse(gx - 2, gy - 3, 1, 2, LBLUE)
    v.px(gx - 2, gy - 3, YELLOW)
    v.px(gx + 3, gy + 3, LRED)
    # the ladder up to the gun bubble
    for x in (28, 34):
        v.vline(x, 40, CUT_FLOOR + 6, BLACK)
    for y in range(52, CUT_FLOOR + 4, 6):
        v.hline(29, 33, y, LGREY)
    v.rect(26, 38, 46, 45, BLACK)
    # the floor: grating seen from a little above
    v.poly([(1, CUT_FLOOR), (147, CUT_FLOOR), (140, 141), (1, 141)], LGREY)
    for y in (133, 137):
        v.hline(1, 144, y, DGREY)
    for x in range(6, 146, 10):
        v.line(x, CUT_FLOOR, x - 2, 141, DGREY)
    v.hline(1, 146, CUT_FLOOR, WHITE)
    # the dais and the commander's chair (side view, facing the nose)
    bx, by = CUT_CHAIR
    v.rect(bx - 10, by - 4, bx + 24, by + 3, BLACK)
    v.rect(bx - 9, by - 3, bx + 23, by + 2, RED)
    v.hline(bx - 9, bx + 23, by - 3, YELLOW)
    v.hline(bx - 9, bx + 23, by + 2, BROWN)
    p.pri.rect(0, 0, 159, 167, 4)
    cl = Layer(255)
    cl.poly([(bx - 6, by - 6), (bx - 8, by - 40), (bx - 4, by - 46), (bx + 1, by - 44), (bx + 1, by - 6)], BLACK)
    cl.poly([(bx - 5, by - 7), (bx - 7, by - 40), (bx - 4, by - 45), (bx, by - 43), (bx, by - 7)], RED)
    cl.line(bx - 6, by - 38, bx - 4, by - 10, LRED)
    for y in range(by - 36, by - 10, 6):                 # quilted
        cl.px(bx - 3, y, BLACK)
    cl.px(bx - 4, by - 44, YELLOW)
    cl.rect(bx - 2, by - 14, bx + 18, by - 10, BLACK)
    cl.rect(bx - 1, by - 13, bx + 17, by - 11, RED)
    cl.hline(bx - 1, bx + 17, by - 13, LRED)
    cl.rect(bx + 6, by - 9, bx + 9, by - 5, BLACK)
    cl.rect(bx + 12, by - 24, bx + 26, by - 21, BLACK)
    cl.rect(bx + 13, by - 23, bx + 25, by - 22, RED)
    cl.vline(bx + 24, by - 21, by - 5, BLACK)
    cl.px(bx + 16, by - 24, LBLUE)
    cl.px(bx + 21, by - 24, LRED)
    cm = cl.a != 255
    v.a[cm] = cl.a[cm]
    p.pri.a[cm] = 13
    return p
