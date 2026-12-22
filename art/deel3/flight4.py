"""GGW 3, round 38 (v0.37 draft): the flight film's space pictures redrawn
- pic 32 the green-blue fleet before a banded gas giant, the warships
  plated and glowing (same spots: logic 32's lasers start at them);
- pic 33 the ice moon, lit from the right, craters and cracks, and the rim
  of a red planet with a thin atmosphere.
flight3.build asks ON."""

import math
import random

from agi import *                                    # noqa: F401,F403
from ash3 import dith

ON = True           # v0.37: approved ("Beelden goed")


def stars(v, rnd, n=90):
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, LGREY, DGREY)))


def sphere(v, cx, cy, rx, ry, ramp, light=(-0.6, -0.5), bands=None, seam=0.04, clip=None):
    """A lit ball: ramp = colours from the dark side to the lit side; bands
    (period, strength) darken stripes across it; a narrow dither only at
    the colour seams."""
    lx, ly = light
    ln = math.hypot(lx, ly) or 1
    lx, ly = lx / ln, ly / ln
    n = len(ramp)
    for y in range(max(0, cy - ry), min(168, cy + ry + 1)):
        for x in range(max(0, cx - rx), min(160, cx + rx + 1)):
            dx, dy = (x - cx) / float(rx), (y - cy) / float(ry)
            d = dx * dx + dy * dy
            if d > 1 or (clip and not clip(x, y)):
                continue
            dz = math.sqrt(1 - d)
            f = 0.5 + 0.5 * (-(dx * lx + dy * ly) * 0.8 + dz * 0.45)
            if bands:
                per, st = bands
                f -= st * (0.5 + 0.5 * math.sin(dy * per + 0.6 * math.sin(dx * 3)))
            f = max(0.0, min(0.999, f))
            k = f * n
            i = int(k)
            if k - i > 1 - seam * n and i + 1 < n and dith(x, y, (k - i - (1 - seam * n)) / (seam * n)):
                i += 1
            v.px(x, y, ramp[i])


def banded(v, cx, cy, rx, ry, base, band, limb, rim, lit=None, per=8, wob=2.0, dark_side=-1):
    """A planet in flat bands: base colour, wavy horizontal bands, a dark
    limb on one side (dark_side -1 left, 1 right), a bright rim line, an
    optional lit patch on the other side."""
    for y in range(max(0, cy - ry), min(168, cy + ry + 1)):
        for x in range(max(0, cx - rx), min(160, cx + rx + 1)):
            dx, dy = (x - cx) / float(rx), (y - cy) / float(ry)
            d = dx * dx + dy * dy
            if d > 1:
                continue
            yy = y + wob * math.sin(x * 0.12 + y * 0.03)
            c = band if int(yy // per) % 3 == 1 else base
            if dx * dark_side > 0 and d > 0.55 + 0.3 * (1 - abs(dx)):
                c = limb
            elif lit is not None and dx * dark_side < -0.2 and d < 0.6 and c == base:
                c = lit
            if d > 0.97:
                c = rim if dx * dark_side <= 0.3 else limb
            v.px(x, y, c)


# --------------------------------------------------------------- pic 32

def warship(v, x, y, s, rnd):
    """A green-blue war ship pointing left (as flight3.warship), with a lit
    top, a shadowed belly, plate seams and engine glow."""
    import flight3
    flight3.warship(v, x, y, s, rnd)
    L = int(60 * s)
    H = max(3, int(9 * s))
    if s >= 0.45:
        for k in range(1, 5):                                    # plate seams
            sx = x + int(L * k / 5.0)
            if sx > 159:
                continue
            for yy in range(y - H, y + H + 1):
                if v.a[yy, sx] in (CYAN, LCYAN, BLUE):
                    v.px(sx, yy, BLUE if v.a[yy, sx] != BLUE else BLACK)
    # the engine glow: short blue trails behind her
    tl = max(2, int(10 * s))
    for dy in ((-H // 2, H // 2) if s > 0.5 else (0,)):
        ex = x + L + int(6 * s) + 1
        for i in range(tl):
            if ex + i < 160 and (i < tl // 2 or (i + y) % 2 == 0):
                v.px(ex + i, y + dy, LBLUE if i < tl // 2 else BLUE)


def fleet_pic():
    rnd = random.Random(32)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd)
    # a banded blue gas giant, far off, top right, a moon by it
    banded(v, 150, 24, 34, 56, LBLUE, BLUE, BLUE, LCYAN, lit=LCYAN, per=7, dark_side=-1)
    sphere(v, 104, 10, 4, 7, (DGREY, LGREY, WHITE), light=(0.8, 0.3))
    # far ships: little arrows by the dozen, with a speck of engine light
    for _ in range(40):
        x, y = rnd.randrange(60, 156), rnd.randrange(6, 160)
        if v.a[y, x] == BLACK:
            v.hline(x, x + 3, y, rnd.choice((CYAN, GREEN, DGREY)))
            v.px(x + 4, y, LBLUE)
            v.px(x, y, LGREEN)
    for x, y, s in ((96, 22, 0.35), (120, 58, 0.3), (70, 46, 0.4), (110, 140, 0.35), (76, 156, 0.3)):
        warship(v, x, y, s, rnd)
    for x, y, s in ((128, 98, 0.5), (140, 150, 0.45), (52, 130, 0.45), (58, 20, 0.45)):
        warship(v, x, y, s, rnd)
    for x, y, s in ((74, 36, 0.75), (98, 132, 0.8), (54, 104, 0.85)):
        warship(v, x, y, s, rnd)
    warship(v, 84, 72, 1.6, rnd)                                 # the flag ship
    return p


# --------------------------------------------------------------- pic 33

def icemoon_pic():
    rnd = random.Random(33)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd, 70)
    cx, cy, rx, ry = 28, 30, 40, 62
    sphere(v, cx, cy, rx, ry, (BLUE, LBLUE, LCYAN, WHITE), light=(0.75, 0.45))
    inside = lambda x, y: ((x - cx) / float(rx)) ** 2 + ((y - cy) / float(ry)) ** 2 < 0.92
    # craters: a dark rim on the side away from the light, a lit rim on the other
    for x, y, rr in ((18, 40, 5), (40, 18, 4), (10, 72, 3), (50, 58, 3), (30, 82, 2), (56, 34, 2)):
        if not inside(x, y):
            continue
        v.ellipse(x, y, rr, rr * 2, LBLUE)
        v.ellipse(x + 1, y + 1, rr - 1, rr * 2 - 2, LCYAN)
        for a in range(0, 360, 8):
            px = x + int(rr * math.cos(math.radians(a)))
            py = y + int(rr * 2 * math.sin(math.radians(a)))
            if math.cos(math.radians(a)) > 0.3:
                v.px(px, py, WHITE)
    # the planet's rim along the bottom right: red, banded, a thin bright air
    pcx, pcy, prx, pry = 190, 330, 200, 212
    banded(v, pcx, pcy, prx, pry, BROWN, RED, RED, LRED, per=6, wob=3.0, dark_side=1)
    for x in range(160):
        for y in range(168):
            dx, dy = (x - pcx) / float(prx), (y - pcy) / float(pry)
            d = dx * dx + dy * dy
            if 1.0 < d < 1.012:
                v.px(x, y, LCYAN)
            elif 1.012 <= d < 1.03 and dith(x, y, 0.4):
                v.px(x, y, BLUE)
    return p
