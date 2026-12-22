"""GGW 3, round 18: the SCARLET THUNDER's first flight (a film, room 32).

Pics: 132 warp (side-on: horizontal streaks), 32 the fleet of green-blue
war ships that pulls them out of warp, 33 an ice moon and a planet's rim
(Binny's wild flying), 34 the inhabited planet seen from above, city
lights on its night side.
View 24: 0 a green laser bolt, 1 the shield round the ship (2 cels),
2 the ship tiny (2 cels: engine glow).
"""

import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402


def stars(v, rnd, n=90):
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, LGREY, DGREY)))


def warp_pic():
    """Pic 132: warp seen from the side (round 31: the ship is seen side-on
    there, flying right): long horizontal streaks rushing to the left, a
    pale blue glow along the middle where the ship flies. View 24 loop 7
    adds streaks that move."""
    import space3
    if space3.ON:                     # round 38: the new space pictures
        return space3.warp_pic()
    rnd = random.Random(132)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    for y in range(60, 112):                       # the glow round the ship's path
        if abs(y - 86) < 14 or (abs(y - 86) < 26 and y % 2 == 0):
            for x in range(0, 160, 1):
                if (x + y) % (2 if abs(y - 86) < 14 else 4) == 0:
                    v.px(x, y, BLUE)
    for _ in range(110):
        y = rnd.randrange(2, 166)
        near = abs(y - 86) < 40
        ln = rnd.randrange(10, 46 if near else 24)
        x = rnd.randrange(-20, 160)
        c = rnd.choice((WHITE, LCYAN, LCYAN, LBLUE) if near else (LBLUE, LGREY, DGREY, LCYAN))
        v.hline(max(0, x), min(159, x + ln), y, c)
        v.px(max(0, x), y, WHITE if c != DGREY else LGREY)     # the bright head, left
    return p


def streak_cels():
    """View 24 loop 7: four moving streaks (pick one with set.cel)."""
    import bruise
    out = []
    for ln, c in ((34, LCYAN), (22, WHITE), (16, LBLUE), (28, LCYAN)):
        cc, _ = bruise.cel_of([lambda l, ln=ln, c=c: (l.hline(1, ln, 0, c), l.px(0, 0, WHITE))])
        out += cc
    return out


def warship(v, x, y, s, rnd):
    """A green-blue war ship pointing left: a long arrowhead hull with a
    stepped bridge tower, a hammer prow, rows of lights. x, y = the prow
    tip, s = scale."""
    L = int(60 * s)
    H = max(3, int(9 * s))
    hull = [(x, y), (x + int(10 * s), y - H), (x + L, y - H + int(2 * s)), (x + L + int(4 * s), y),
            (x + L, y + H - int(1 * s)), (x + int(10 * s), y + H)]
    v.poly([(px + (-1 if px == x else 1 if px > x + L - 1 else 0), py + (-1 if py < y else 1 if py > y else 0))
            for px, py in hull], BLACK)
    v.poly(hull, CYAN)
    v.poly([(x + 1, y), (x + int(10 * s), y - H + 1), (x + L, y - H + int(2 * s) + 1), (x + L, y)], LCYAN)
    v.poly([(x + int(10 * s), y + H), (x + L, y + H - int(1 * s)), (x + L, y + int(H * 0.4)),
            (x + int(12 * s), y + int(H * 0.5))], BLUE)
    v.hline(x + 2, x + L, y, GREEN)
    if s > 0.5:
        # the bridge tower, stepped
        tx = x + int(L * 0.55)
        v.rect(tx, y - H - int(6 * s), tx + int(16 * s), y - H + 1, BLACK)
        v.rect(tx + 1, y - H - int(6 * s) + 1, tx + int(16 * s) - 1, y - H + 1, GREEN)
        v.rect(tx + int(4 * s), y - H - int(10 * s), tx + int(13 * s), y - H - int(6 * s), BLACK)
        v.rect(tx + int(4 * s) + 1, y - H - int(10 * s) + 1, tx + int(13 * s) - 1, y - H - int(6 * s), LGREEN)
        v.hline(tx + 2, tx + int(16 * s) - 2, y - H - int(4 * s), WHITE)
        # the engines, glowing at the back
        for dy in (-H // 2, H // 2):
            v.rect(x + L + int(2 * s), y + dy - 1, x + L + int(6 * s), y + dy + 1, BLACK)
            v.px(x + L + int(6 * s), y + dy, LBLUE)
        # gun turrets along the back
        for k in range(3):
            gx = x + int((14 + 10 * k) * s)
            v.rect(gx, y - H - 2, gx + 2, y - H, DGREY)
            v.hline(gx - 4, gx, y - H - 1, LGREEN)
        # rows of lights
        for lx in range(x + int(12 * s), x + L - 2, 4):
            v.px(lx, y + H // 2 + 1, LGREEN if rnd.random() < 0.7 else YELLOW)


def fleet_pic():
    """Pic 32: a huge fleet of green-blue war ships, all pointing at the
    left of the screen, where the SCARLET THUNDER drops out of warp."""
    rnd = random.Random(32)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd)
    v.ellipse(150, 20, 26, 40, BLUE)                              # a blue gas giant far off
    v.ellipse(150, 20, 22, 36, LBLUE)
    for y in range(0, 60, 7):
        v.hline(124, 159, y, BLUE)
    # far ships: little arrows by the dozen
    for _ in range(40):
        x, y = rnd.randrange(60, 156), rnd.randrange(6, 160)
        v.hline(x, x + 3, y, rnd.choice((CYAN, GREEN, DGREY)))
        v.px(x + 4, y, LGREEN)
    for x, y, s in ((96, 22, 0.35), (120, 58, 0.3), (70, 46, 0.4), (110, 140, 0.35), (76, 156, 0.3)):
        warship(v, x, y, s, rnd)
    for x, y, s in ((128, 98, 0.5), (140, 150, 0.45), (52, 130, 0.45), (58, 20, 0.45)):
        warship(v, x, y, s, rnd)
    for x, y, s in ((74, 36, 0.75), (98, 132, 0.8), (54, 104, 0.85)):
        warship(v, x, y, s, rnd)
    warship(v, 84, 72, 1.6, rnd)                                     # the flag ship
    return p


def icemoon_pic():
    """Pic 33: an ice moon top left, a planet's rim along the bottom right:
    Binny flies between them."""
    rnd = random.Random(33)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd, 70)
    v.ellipse(28, 30, 40, 62, LCYAN)                                 # the ice moon
    v.ellipse(24, 24, 34, 54, WHITE)
    for _ in range(14):
        x, y = rnd.randrange(0, 60), rnd.randrange(0, 80)
        if v.a[y, x] in (WHITE, LCYAN):
            v.line(x, y, x + rnd.randrange(-6, 7), y + rnd.randrange(3, 12), LCYAN)
    for x, y, r in ((18, 40, 4), (36, 18, 3), (10, 70, 3)):
        v.ellipse(x, y, r, r * 2, LCYAN)
        v.ellipse(x, y - 1, r - 1, r * 2 - 2, LBLUE)
    for x in range(160):                                             # the planet's rim
        y0 = 120 + int((x - 160) ** 2 / 300)
        if y0 < 168:
            v.vline(x, y0, 167, BROWN)
            v.vline(x, y0, min(167, y0 + 2), LRED)
    for _ in range(18):
        x, y = rnd.randrange(160), rnd.randrange(130, 166)
        if v.a[y, x] == BROWN:
            v.hline(x, min(159, x + rnd.randrange(4, 14)), y, RED)
    return p


def planet_pic():
    """Pic 34: BLISTERVALE from above (round 19): a murky swamp planet,
    green and brown marsh, dull teal water, wisps of mist, the lights of
    the frog towns on the night side, a thin moon."""
    if NEW_BLV:
        return planet_pic3()
    rnd = random.Random(34)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd, 60)
    cx, cy, R = 84, 124, 96
    for y in range(168):
        for x in range(160):
            dx, dy = (x - cx) * 2, y - cy
            d = math.hypot(dx, dy)
            if d < R:
                n = math.sin(x * 0.17 + math.sin(y * 0.09) * 2) + math.cos(y * 0.11 + x * 0.05)
                mist = abs(y - 60 - int(8 * math.sin(x * 0.1))) < 2 or abs(y - 96 - int(6 * math.sin(x * 0.13))) < 1
                night = dx + 0.3 * dy > 30
                if night:
                    c = BLACK if n < 0 else DGREY
                    if n > 0.3 and rnd.random() < 0.12:
                        c = YELLOW
                elif mist:
                    c = LGREY
                elif n > 1.0:
                    c = BROWN
                elif n > -0.2:
                    c = GREEN
                else:
                    c = CYAN
                if d > R - 2:
                    c = LGREEN if not night else GREEN
                v.px(x, y, c)
    v.ellipse(24, 20, 5, 9, LGREY)                                  # a little moon
    v.ellipse(26, 19, 4, 8, BLACK)
    return p


NEW_BLV = True                # v0.33: Blistervale made alien (art/blister3.py)

def planet_pic3():
    """Pic 34 the alien way (v0.33): dark rock with teal lakes under a
    poisonous green haze, a glowing green rim of atmosphere, the purple
    lights of the towns on the night side, the big crescent moon."""
    import space3
    if space3.BLV:
        return space3.blistervale_pic()
    import blister3 as b3
    rnd = random.Random(34)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd, 70)
    cx, cy, R = 84, 124, 96
    for y in range(168):
        for x in range(160):
            dx, dy = (x - cx) * 2, y - cy
            d = math.hypot(dx, dy)
            if d > R + 3:
                continue
            if d >= R:                                              # the haze round her
                if b3.dith(x, y, 0.6 if d < R + 1.5 else 0.25):
                    v.px(x, y, LGREEN if dx + 0.3 * dy < 30 else GREEN)
                continue
            n = (math.sin(x * 0.19 + math.sin(y * 0.11) * 2.2) + math.cos(y * 0.13 + x * 0.07)
                 + 0.5 * math.sin(x * 0.5 + y * 0.31))
            cloud = abs(y - 70 - int(9 * math.sin(x * 0.09))) < 2 or \
                abs(y - 104 - int(7 * math.sin(x * 0.12 + 1))) < 1
            light = dx + 0.3 * dy
            if light > 34:                                          # night
                c = DGREY if n > 1.1 else BLACK
                if -0.3 < n < 0.6 and rnd.random() < 0.06:
                    c = LMAGENTA
            elif cloud:
                c = LGREEN
            elif n > 1.1:
                c = LGREY if n > 1.7 else DGREY                     # high rock
            elif n > -0.1:
                c = DGREY
            elif n > -0.6:
                c = CYAN
            else:
                c = LCYAN if n < -1.4 else CYAN
            if 24 < light <= 34 and b3.dith(x, y, (light - 24) / 10.0):
                c = BLACK                                           # the terminator
            if d > R - 3 and light <= 24:
                c = LGREEN if b3.dith(x, y, 0.5) or d > R - 1.5 else c
            v.px(x, y, c)
    b3.crescent(v, 26, 26, 9, 15)
    return p


PAD = (80, 126)               # the landing pad's centre on pic 35 (the ship lands on it)


def frog(v, cx, base, look=1, skin=GREEN, mouth=False, lids=False):
    """A Blistervaler (round 23, the author: a smaller head, a body, two
    arms with three long fingers, two legs with two toes each and a
    swimming web between them). About 21 wide, 26 high; base = the feet.
    Limbs in the skin colour (black outlines would swallow them).
    With NEW_BLV: blister3.alien, the slim big-headed alien (32 high)."""
    if NEW_BLV:
        import blister3
        return blister3.alien(v, cx, base, look, mouth=mouth and mouth != "sad",
                              lids=lids, sad=(mouth == "sad"))
    k = BLACK
    for sd in (-1, 1):
        # a bent leg, then a webbed foot: two long toes, the web between
        hx, kx, fx = cx + 2 * sd, cx + 5 * sd, cx + 4 * sd
        v.line(hx, base - 7, kx, base - 4, skin)
        v.line(kx, base - 4, fx, base - 1, skin)
        v.line(fx, base - 1, fx - sd, base, skin)
        v.line(fx, base - 1, fx + 3 * sd, base, skin)
        v.px(fx + sd, base, LGREEN)
        v.px(fx + 2 * sd, base, LGREEN)
        v.px(fx + sd, base - 1, LGREEN)
    # the body: a pear with a pale belly
    v.ellipse(cx, base - 10, 4, 5, k)
    v.ellipse(cx, base - 10, 3, 4, skin)
    v.ellipse(cx, base - 9, 1, 2, LGREEN)
    for sd in (-1, 1):
        # an arm, a hand with three long fingers
        sx, hx, hy = cx + 3 * sd, cx + 7 * sd, base - 9
        v.line(sx, base - 13, hx, hy, skin)
        v.line(hx, hy, hx + 2 * sd, hy + 1, skin)
        v.line(hx, hy, hx + 2 * sd, hy + 3, skin)
        v.line(hx, hy, hx + sd, hy + 3, skin)
    # the head: small, a wide mouth, the eyes on top
    v.ellipse(cx, base - 18, 5, 4, k)
    v.ellipse(cx, base - 18, 4, 3, skin)
    if mouth:
        v.hline(cx - 2, cx + 2, base - 17, RED)
        v.hline(cx - 3, cx + 3, base - 16, k)
    else:
        v.hline(cx - 3, cx + 3, base - 17, k)
    for ex in (cx - 3, cx + 3):
        v.ellipse(ex, base - 22, 2, 2, k)
        v.ellipse(ex, base - 22, 1, 1, WHITE)
        if lids:
            v.hline(ex - 1, ex + 1, base - 23, skin)
            v.px(ex, base - 22, k)
        else:
            v.px(ex + look, base - 22, k)


def swamp_pic(frogs=True):
    """Pic 35: landing on BLISTERVALE: a misty swamp, reeds, giant lily
    pads, stilt huts with round windows, a round landing pad on stilts in
    the middle, frog-like Blistervalers come to look."""
    if NEW_BLV:
        return swamp_pic3(frogs)
    rnd = random.Random(35)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, LGREY)                                   # a damp, hazy sky
    v.rect(0, 0, 159, 14, CYAN)
    for y in range(14, 30, 3):
        v.hline(0, 159, y, CYAN)
    v.ellipse(122, 20, 8, 14, WHITE)                                # a pale sun in the haze
    v.ellipse(122, 20, 7, 12, YELLOW)
    for y in (36, 47):                                               # mist bands
        v.hline(0, 159, y, WHITE)
    # far bank: low dark trees with hanging moss
    for x in range(0, 160, 2):
        h = 52 + int(6 * math.sin(x * 0.2)) + rnd.randrange(3)
        v.vline(x, h, 74, DGREY if (x // 10) % 3 == 0 else GREEN)
        v.vline(x + 1, h + 1, 74, GREEN)
        if rnd.random() < 0.3:
            v.vline(x, 64, 64 + rnd.randrange(6, 12), DGREY)
    v.hline(0, 159, 66, LGREY)                                       # mist over the bank
    # the water: murky green with teal ripples
    v.rect(0, 74, 159, 167, CYAN)
    for _ in range(16):                                              # duckweed
        x, y = rnd.randrange(150), rnd.randrange(80, 164)
        v.ellipse(x, y, rnd.randrange(3, 8), 1, GREEN)
    for _ in range(30):
        x, y = rnd.randrange(150), rnd.randrange(78, 166)
        v.hline(x, x + rnd.randrange(3, 10), y, rnd.choice((LCYAN, BROWN)))
    # stilt huts on the far side, round windows lit
    for hx, hy in ((18, 70), (138, 68)):
        for sx in (hx - 8, hx + 8):
            v.vline(sx, hy, hy + 10, BLACK)
        v.ellipse(hx, hy - 6, 12, 10, BLACK)
        v.ellipse(hx, hy - 6, 11, 9, BROWN)
        v.poly([(hx - 14, hy - 12), (hx, hy - 26), (hx + 14, hy - 12)], BLACK)
        v.poly([(hx - 12, hy - 13), (hx, hy - 24), (hx + 12, hy - 13)], LRED)
        v.ellipse(hx - 4, hy - 6, 2, 3, YELLOW)
        v.ellipse(hx + 5, hy - 6, 2, 3, YELLOW)
    # giant lily pads
    for lx, ly, r in ((20, 140, 14), (138, 136, 13), (36, 104, 9), (124, 100, 9), (112, 160, 10)):
        v.ellipse(lx, ly, r, r // 2 + 1, BLACK)
        v.ellipse(lx, ly, r - 1, r // 2, LGREEN)
        v.line(lx, ly, lx + r - 2, ly - 1, GREEN)                   # the notch
        v.ellipse(lx - 3, ly - 1, r // 3, 1, WHITE)
    # the landing pad on stilts
    cx, cy = PAD
    for sx in (cx - 18, cx - 6, cx + 6, cx + 18):
        v.vline(sx, cy, cy + 14, BLACK)
        v.vline(sx + 1, cy, cy + 14, DGREY)
    v.ellipse(cx, cy, 30, 8, BLACK)
    v.ellipse(cx, cy - 1, 29, 7, BROWN)
    v.ellipse(cx, cy - 1, 20, 4, DGREY)
    v.ellipse(cx, cy - 1, 18, 3, BROWN)
    for x in (cx - 26, cx + 26):
        v.px(x, cy - 1, LRED)
    # a jetty of planks from the pad to the front (round 23: the heroes
    # come down onto it)
    v.rect(57, 130, 103, 167, BLACK)
    v.rect(58, 131, 102, 167, BROWN)
    for y in range(134, 168, 4):
        v.hline(58, 102, y, BLACK)
    for x in (66, 80, 94):
        for y in range(131, 168, 8):
            v.px(x, y + 2, DGREY)
    v.vline(57, 130, 167, BLACK)
    v.vline(103, 130, 167, BLACK)
    # reeds and bulrushes in front
    for x in list(range(0, 30, 3)) + list(range(132, 160, 3)):
        top = 120 + rnd.randrange(16)
        v.line(x, 167, x + rnd.randrange(-2, 3), top, BLACK)
        v.line(x + 1, 167, x + 1, top + 2, LGREEN)
        if rnd.random() < 0.4:
            v.rect(x - 1, top - 4, x, top, BROWN)
    # the Blistervalers come to look (on the pads and the pad's rim)
    # (the lily pad in front, (112,160), is kept free for Granny Ribbet, round 23)
    for fx, fb, lk in ((20, 138, 1), (136, 134, -1), (36, 103, 1), (124, 99, -1)):
        if frogs:
            frog(v, fx, fb, max(-1, min(1, lk)))
    p.pri.rect(0, 0, 159, 167, 4)
    return p


HUTS35 = ((18, 70, 11), (138, 68, 11))     # the stone pods on pic 35 (x, stilt top, r)


def swamp_pic3(frogs=True):
    """Pic 35 the alien way (v0.33): a toxic green sky with a big crescent
    moon, jagged spires behind a teal lake, stone pods on stilts, giant
    lily pads, a stone landing disc on stilts with a slate jetty to the
    front, black stalks with purple bulbs; the Blistervalers crouch on the
    pads. Every spot (PAD, the pads, the jetty) is where it was."""
    import blister3 as b3
    import croak
    rnd = random.Random(35)
    p = Picture()
    v = p.vis
    b3.sky(v, rnd, 74, moon=(122, 22))
    b3.spires(v, rnd, 74, [(-4, 20, 24, 0), (34, 14, 16, 1), (58, 30, 34, 0),
                           (96, 16, 20, -1), (140, 24, 22, 0)], far=True)
    b3.spires(v, rnd, 74, [(2, 14, 44, 1), (44, 10, 28, 0), (104, 12, 38, -1),
                           (148, 12, 30, 0)])
    b3.lake(v, rnd, 75)
    b3.reflect(v, 20, 75, 22)
    # rocks standing in the water
    for x, y, rx, ry in ((50, 92, 5, 3), (108, 88, 4, 2), (150, 120, 6, 4), (6, 120, 5, 3)):
        b3.rock(v, x, y, rx, ry, rnd)
        v.hline(x - rx - 1, x + rx + 1, y + 1, LCYAN)
    for hx, hy, r in HUTS35:
        b3.hut(v, hx, hy, r)
    for lx, ly, r in ((20, 140, 14), (138, 136, 13), (36, 104, 9), (124, 100, 9), (112, 160, 10)):
        b3.pad(v, lx, ly, r)
    # the landing disc on stilts: dark stone, a ring of purple lights
    cx, cy = PAD
    for sx in (cx - 18, cx - 6, cx + 6, cx + 18):
        v.vline(sx, cy, cy + 14, BLACK)
        v.vline(sx + 1, cy + 2, cy + 14, DGREY)
        v.hline(sx - 1, sx + 2, cy + 14, LCYAN)
    v.ellipse(cx, cy, 30, 8, BLACK)
    v.ellipse(cx, cy - 1, 29, 7, DGREY)
    v.ellipse(cx - 3, cy - 2, 24, 5, LGREY)
    v.ellipse(cx, cy - 1, 22, 5, DGREY)
    v.ellipse(cx, cy - 1, 16, 3, BLACK)
    v.ellipse(cx, cy - 1, 15, 2, DGREY)
    for i in range(12):
        a = i * math.pi / 6
        v.px(cx + int(26 * math.cos(a)), cy - 1 + int(6 * math.sin(a)),
             LMAGENTA if i % 2 else MAGENTA)
    # a jetty of slate slabs from the disc to the front (round 23)
    v.rect(57, 130, 103, 167, BLACK)
    croak.planks(v, 131, 167, 58, 102)
    v.vline(57, 130, 167, BLACK)
    v.vline(103, 130, 167, BLACK)
    # the alien stalks in front
    b3.stalks(v, rnd, 0, 30, 118, 136)
    b3.stalks(v, rnd, 132, 160, 118, 136)
    if frogs:
        for fx, fb, lk in ((20, 138, 1), (136, 134, -1), (36, 103, 1), (124, 99, -1)):
            frog(v, fx, fb, lk)
    p.pri.rect(0, 0, 159, 167, 4)
    return p


def side_ship(v, glow=True):
    """The SCARLET THUNDER from the side, nose to the right (round 22, after
    the author's reference: an arrowhead hull, a raised cockpit with dark
    glass, two engine pods at the back with a blue glow, a fin, long guns
    on the wing tips), in her own red and gold. Drawn at double size on a
    112x40 box (x 0..111, y 0..39); side_cels() shrinks it."""
    hull = [(14, 14), (56, 12), (70, 8), (88, 10), (111, 26), (104, 30), (84, 32),
            (14, 32)]
    v.poly([(x + (1 if x > 60 else -1), y + (1 if y > 20 else -1)) for x, y in hull], BLACK)
    v.poly(hull, RED)
    v.poly([(14, 14), (56, 12), (70, 8), (88, 10), (100, 19), (14, 19)], LRED)   # the lit top
    v.poly([(14, 27), (84, 27), (104, 30), (84, 32), (14, 32)], BROWN)          # the belly
    v.line(14, 22, 104, 26, YELLOW)                                             # the gold stripe
    v.line(14, 23, 100, 27, YELLOW)
    # the cockpit: dark glass on the raised hump
    v.poly([(62, 12), (70, 9), (86, 11), (96, 18), (66, 18)], BLACK)
    v.poly([(65, 12), (71, 10), (85, 12), (92, 17), (67, 17)], BLUE)
    v.line(72, 11, 80, 16, LCYAN)
    # panel lines
    for x in (34, 48, 98):
        v.line(x, 20, x - 2, 31, BLACK)
    # the engine pod at the back, its glow, the fin on top
    v.rect(4, 8, 40, 22, BLACK)
    v.rect(5, 9, 39, 21, RED)
    v.rect(5, 9, 39, 11, LRED)
    for x in range(22, 36, 4):                                                  # grille
        v.rect(x, 13, x + 2, 18, BLACK)
    v.poly([(14, 8), (26, 8), (16, 0), (12, 0)], BLACK)
    v.poly([(15, 7), (24, 7), (16, 1), (13, 1)], RED)
    v.rect(0, 10, 4, 20, LBLUE if glow else BLUE)
    v.rect(0, 12, 2, 18, LCYAN if glow else LBLUE)
    if glow:
        v.px(0, 15, WHITE)
    # the wing below, a long gun on its tip pointing forward
    v.poly([(20, 30), (60, 30), (44, 38), (16, 38)], BLACK)
    v.poly([(21, 31), (58, 31), (43, 37), (18, 37)], RED)
    v.rect(30, 35, 80, 36, DGREY)
    v.hline(30, 80, 35, LGREY)
    v.rect(80, 34, 84, 37, BLACK)
    v.px(84, 35, LRED)


def side_cels(k):
    """Cels (glow, no glow) of the side view shrunk k times (k=2: 56x20)."""
    import bruise
    import numpy as np
    cels = []
    for glow in (True, False):
        big = Layer(255)
        side_ship(big, glow)
        a = big.a[:, [int(x / 0.66) for x in range(int(112 * 0.66))]]   # shorter: 2:1 pixels

        def d(l, a=a):
            for j in range(0, 40, k):
                for i in range(0, a.shape[1], k):
                    blk = a[j:j + k, i:i + k]
                    if (blk != 255).mean() >= 0.5:
                        vals = blk[blk != 255]
                        l.px(10 + i // k, 10 + j // k, int(np.bincount(vals).argmax()))
        cels.append(d)
    out, _ = bruise.cel_of(cels)
    return out


def view_flight():
    """View 24: 0 a green laser bolt, 1 the shield round the ship (view
    23 loop 0, 50x26: the shield is 58x34, drawn 4 left and 4 lower),
    2 the ship tiny (2 cels), round 22: 3 the ship from the side flying
    right (56x20, 2 cels: engine glow), 4 the same flying left, 5/6 the
    side view small (28x10) right/left."""
    import bruise
    import sands
    import numpy as np
    bolt, _ = bruise.cel_of([lambda l: (l.hline(2, 15, 0, LGREEN), l.hline(0, 17, 1, WHITE),
                                        l.hline(2, 15, 2, LGREEN))])

    def shield(c1, c2):
        def d(l):
            for t in range(0, 360, 3):
                a = math.radians(t)
                x, y = 30 + int(28 * math.cos(a)), 20 + int(16 * math.sin(a))
                l.px(x, y, c1 if (t // 9) % 2 else c2)
        return d
    sh, _ = bruise.cel_of([shield(LCYAN, LBLUE), shield(WHITE, LCYAN)])
    big = Layer(255)
    sands.red_ship(big, 80, 120)
    a = big.a
    k = 6

    def tiny(glow):
        def d(l):
            for j in range(30, 125, k):
                for i in range(0, 160, k):
                    blk = a[j:j + k, i:i + k]
                    if (blk != 255).mean() > 0.4:
                        vals = blk[blk != 255]
                        l.px(10 + i // k, 10 + (j - 30) // k, int(np.bincount(vals).argmax()))
            c = YELLOW if glow else LRED
            l.px(10 + 16 // k, 10 + 34 // k, c)
            l.px(10 + 144 // k, 10 + 34 // k, c)
        return d
    ti, _ = bruise.cel_of([tiny(True), tiny(False)])
    side = side_cels(2)
    small = side_cels(4)
    return build_view([bolt, sh, ti, side, [c.mirrored() for c in side], small,
                       [c.mirrored() for c in small], streak_cels()], "First flight")


def build(out_dir, preview_dir=None):
    import flight4
    pics = {132: warp_pic(), 32: flight4.fleet_pic() if flight4.ON else fleet_pic(),
            33: flight4.icemoon_pic() if flight4.ON else icemoon_pic(), 34: planet_pic(), 35: swamp_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    with open(f"{out_dir}/view/24.agiview", "wb") as f:
        f.write(view_flight())


if __name__ == "__main__":
    from PIL import Image
    out = os.path.join(HERE, "..", "drafts")
    ims = [render(f().vis.a, 2) for f in (warp_pic, fleet_pic, icemoon_pic, planet_pic, swamp_pic, swamp_pic)]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * 2 + 8, h * 3 + 16), (40, 40, 40))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % 2) * (w + 8), (i // 2) * (h + 8)))
    sheet.save(os.path.join(out, "v0.14_blistervale.png"))
