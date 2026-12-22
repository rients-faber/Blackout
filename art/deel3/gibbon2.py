"""GGW 3, v0.30: GIBBONIA redrawn (author: "the forest and the huts look far
too much like the frog planet, and monkeys in trees is too obvious: it must
really be different", with two reference pictures: a lush alien landscape
with a stilt house, palms and a big planet in a teal sky; a pink
retro-futuristic dome house on a mushroom stem with round teal windows, a
teal door with steps, pink fuzzy bushes, green lollipop trees on stalks,
red rock spires and mushroom towers, reflective water).

Gibbonians live in pink DOME HOUSES on mushroom stems, not in trees.
gibbon.build() draws these pictures when NEW_LOOK is on; the views stay
in gibbon.py. The spots below replace gibbon.py's (gen_gibbon reads them).

 144 Gibbonia from space: teal seas, green land with pink fuzz-forests.
 145 the beach: pink-white sand, a teal lagoon mirroring red rock spires,
     the SCARLET THUNDER at the back on the left, a NOPEFRUIT plant in front
     (a droopy purple lantern plant hung with knobbly grey fruit that stink).
 245 the same without the ship.
 146 Grandma Banya's dome house on its stem, the village of domes on the
     hills behind, a stilt house, lollipop trees, a path.
 147 the lollipop grove: trees like green and yellow balls on stalks,
     mushroom towers, pink fuzz; Gloat's trap is an object on the path.
 148 / 248 the lake: the island with Gloat's yacht; at low water a sandbank.
 149 the island: Gloat's camp under a red rock spire.
 150 dusk: domes, lollipops and spires black against the sunset.
"""

import math
import random

import numpy as np

from agi import *                                    # noqa: F401,F403
import gibbon as G

# spots (bottom-left corners for position())
SHIP145 = G.SHIP145
BUSH = (116, 160)           # the nopefruit plant (its left foot)
HOUSE = {"door": (72, 120), "granny": (71, 121), "kin1": (40, 140), "kin2": (110, 140),
         "eye": (76, 108), "knock": (56, 98)}        # knock: tx from .. to (Stanley at the steps)
TRAP = (92, 140)
TRAP_ZONE = (82, 120, 130, 146)       # tx1, tx2, ty1, ty2: walking in = snapped
TRAP_WARN = (70, 130, 124, 152)       # a step before it: Binny warns once
MOONS = G.MOONS
BANK = G.BANK
ISLE = G.ISLE
ISLE_DANGER = G.ISLE_DANGER


# ----------------------------------------------------------------- pieces
def moon(v, cx, cy, r, kind):
    """gibbon.moon drawn round on screen (AGI pixels are twice as wide)."""
    lay = Layer(255)
    G.moon(lay, 80, 84, r, kind)
    a = lay.a
    for y in range(84 - r, 85 + r):
        for x in range(160):
            c = a[y, 80 + int(round((x - cx) / 0.55))] if 0 <= 80 + int(round((x - cx) / 0.55)) < 160 else 255
            if c != 255:
                v.px(x, cy + y - 84, c)


def teal_sky(v, y2, haze=True):
    """A teal sky: CYAN high up, LCYAN lower, a white haze at the horizon."""
    v.rect(0, 0, 159, y2, LCYAN)
    top = int(y2 * 0.45)
    for y in range(0, top):
        for x in range(160):
            if y < top * 0.5 or (x + y) % 2 == 0 or (y < top * 0.8 and (x + 2 * y) % 3 == 0):
                v.px(x, y, CYAN)
    if haze:
        for y in range(y2 - 6, y2 + 1):
            for x in range(160):
                if (x + y) % (2 if y > y2 - 3 else 4) == 0:
                    v.px(x, y, WHITE)


def cloud(v, cx, cy, w):
    v.ellipse(cx, cy, w, 2, WHITE)
    v.ellipse(cx - w // 3, cy - 2, w // 2, 2, WHITE)
    v.ellipse(cx + w // 4, cy - 1, w // 3, 2, WHITE)
    v.hline(cx - w + 2, cx + w - 2, cy + 2, LCYAN)


def outline_fill(v, mask, fill_fn, ol=BLACK):
    """Draw a shape from a boolean mask: a black outline, then fill_fn(x, y)
    for every inside pixel (returns a colour or None)."""
    ys, xs = np.nonzero(mask)
    for y, x in zip(ys, xs):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            xx, yy = x + dx, y + dy
            if 0 <= xx < 160 and 0 <= yy < 168 and not mask[yy, xx]:
                v.px(xx, yy, ol)
    for y, x in zip(ys, xs):
        c = fill_fn(x, y)
        if c is not None:
            v.px(x, y, c)


def ell_mask(cx, cy, rx, ry, wobble=0.0, rnd=None, k=7):
    yy, xx = np.mgrid[0:168, 0:160]
    ang = np.arctan2(yy - cy, xx - cx)
    r = 1.0
    if wobble:
        ph = rnd.uniform(0, 6.28) if rnd else 0
        r = 1.0 + wobble * np.sin(ang * k + ph) + wobble * 0.6 * np.sin(ang * (k + 4) + ph * 2)
    return ((xx - cx) / max(rx, 0.5)) ** 2 + ((yy - cy) / max(ry, 0.5)) ** 2 <= r * r


def lolly(v, x, base, h, r, c=LGREEN, dark=GREEN, light=WHITE, stalk=BROWN):
    """A lollipop tree: a thin stalk with a ball of leaves on top, lit from
    the upper left."""
    top = base - h
    v.rect(x - 1, top, x + 1, base, BLACK)
    v.vline(x, top, base - 1, stalk)
    if h > 20:
        v.rect(x - 2, base - 2, x + 2, base, BLACK)             # a little root flare
        v.hline(x - 1, x + 1, base - 1, stalk)
    rx = max(2, int(r * 0.62 + 0.5))
    cy = top - r + 2
    m = ell_mask(x, cy, rx, r)

    def f(px, py):
        dx, dy = (px - x) / rx, (py - cy) / r
        lit = -0.6 * dx - 0.8 * dy
        if lit < -0.35:
            return dark
        if lit < -0.05 and (px + py) % 2 == 0:
            return dark
        return c
    outline_fill(v, m, f)
    if r > 3:
        v.px(x - rx // 2, cy - r // 2, light)
        v.px(x - rx // 2, cy - r // 2 + 1, light)
        v.px(x - rx // 2 + 1, cy - r // 2 - 1, light)
    return m


def fuzz(v, cx, base, rx, ry, rnd, c=LMAGENTA, dark=MAGENTA):
    """A pink fuzzy bush: a soft lumpy ball with white specks."""
    ry = int(ry * 1.5 + 0.5)
    cy = base - ry
    m = ell_mask(cx, cy, rx, ry, 0.12, rnd, k=9)
    m &= np.mgrid[0:168, 0:160][0] <= base

    def f(px, py):
        dx, dy = (px - cx) / rx, (py - cy) / ry
        lit = -0.5 * dx - 0.85 * dy
        if lit < -0.3 or (lit < 0.1 and (px + py) % 2 == 0):
            return dark
        return c
    outline_fill(v, m, f)
    for _ in range(max(2, rx * ry // 10)):
        a = rnd.uniform(0, 6.28)
        d = rnd.uniform(0, 0.8)
        x, y = int(cx + d * rx * math.cos(a)), int(cy + d * ry * math.sin(a))
        if m[min(167, max(0, y)), min(159, max(0, x))]:
            v.px(x, y, WHITE)
    return m


def spire(v, x, base, h, w, rnd):
    """A red rock spire: a crooked tapering column with bulges, lit left."""
    m = np.zeros((168, 160), bool)
    off = 0.0
    for i in range(h):
        y = base - i
        t = i / h
        ww = 0.6 * w * (1 - 0.7 * t) + 0.8 * math.sin(i * 0.5 + x) * (1 - t)
        off += rnd.uniform(-0.3, 0.3)
        cx = x + off
        for xx in range(int(cx - ww), int(cx + ww) + 1):
            if 0 <= xx < 160 and 0 <= y < 168:
                m[y, xx] = True
    xs_c = {}
    for y in range(168):
        cols = np.nonzero(m[y])[0]
        if len(cols):
            xs_c[y] = (cols.min(), cols.max())

    def f(px, py):
        a, b = xs_c[py]
        t = (px - a) / max(1, b - a)
        if t < 0.25:
            return LRED
        if t > 0.7:
            return BROWN if (px + py) % 2 == 0 or t > 0.85 else RED
        return RED
    outline_fill(v, m, f)
    for _ in range(h // 4):                                     # ledges
        y = base - rnd.randrange(2, h - 2)
        if y in xs_c:
            a, b = xs_c[y]
            v.hline(a + 1, b - 1, y, BROWN)
    return m


def shroom_tower(v, x, base, h, cw, cap=LMAGENTA, cap_d=MAGENTA, stem=WHITE):
    """A mushroom tower: a tall pale stem and a flat round cap with spots."""
    top = base - h
    v.rect(x - 2, top, x + 2, base, BLACK)
    v.vline(x - 1, top, base - 1, stem)
    v.vline(x, top, base - 1, stem)
    v.vline(x + 1, top, base - 1, LGREY)
    m = ell_mask(x, top - 2, cw, max(2, cw // 3))
    m &= np.mgrid[0:168, 0:160][0] <= top

    def f(px, py):
        return cap if (py < top - 2 or (px + py) % 2) else cap_d
    outline_fill(v, m, f)
    v.hline(x - cw + 1, x + cw - 1, top, BLACK)
    for dx in (-cw // 2, 1, cw // 2):
        v.px(x + dx, top - 3, WHITE)
    return m


def dome_house(v, cx, base, r, stem, rnd, door=True, steps=True, wins=3, small=False):
    """A Gibbonian dome house: a pink dome with round teal windows and a
    teal door, on a fat mushroom stem; steps run down to the ground.
    Returns (mask, door_xy)."""
    dtop = base - stem                       # the dome's rim
    ry = int(r * (2.1 if not small else 1.6))
    # the stem: flared at the foot, waisted, flared again under the dome
    sm = np.zeros((168, 160), bool)
    for y in range(dtop, base + 1):
        t = (y - dtop) / max(1, stem)
        w = r * (0.24 + 0.16 * (2 * t - 1) ** 2) + (2 if t > 0.85 else 0)
        sm[y, max(0, int(cx - w)):min(160, int(cx + w) + 1)] = True

    def fs(px, py):
        rows = np.nonzero(sm[py])[0]
        a, b = rows.min(), rows.max()
        t = (px - a) / max(1, b - a)
        if t > 0.72:
            return LGREY if (px + py) % 2 or t > 0.86 else WHITE
        if t < 0.2:
            return WHITE
        return WHITE if (px * 3 + py) % 7 else LMAGENTA
    outline_fill(v, sm, fs)
    # the dome
    dm = ell_mask(cx, dtop, r, ry)
    dm &= np.mgrid[0:168, 0:160][0] <= dtop + 2

    def fd(px, py):
        dx, dy = (px - cx) / r, (py - dtop) / ry
        lit = -0.55 * dx - 0.85 * dy
        if py >= dtop:
            return MAGENTA
        if lit < 0.15:
            return MAGENTA if (px + py) % 2 == 0 or lit < -0.05 else LMAGENTA
        return LMAGENTA
    outline_fill(v, dm, fd)
    v.hline(cx - r + 1, cx + r - 1, dtop - 1, BLACK)          # the rim band
    v.hline(cx - r + 2, cx + r - 2, dtop, LCYAN)
    v.hline(cx - r + 2, cx + r - 2, dtop + 1, CYAN)
    v.hline(cx - r + 1, cx + r - 1, dtop + 2, BLACK)
    # a shine on the dome
    for i in range(r // 2):
        a = math.pi * (0.62 + 0.18 * i / max(1, r // 2))
        x = int(cx + 0.72 * r * math.cos(a))
        y = int(dtop - 0.72 * ry * math.sin(a))
        v.px(x, y, WHITE)
    # a little ball on the top, an antenna
    v.vline(cx, dtop - ry - 3, dtop - ry, BLACK)
    v.ellipse(cx, dtop - ry - 4, 1, 1, BLACK)
    v.px(cx, dtop - ry - 4, YELLOW)
    # round windows
    wr = 1 if small else (2 if r < 16 else 3)
    spots = []
    if wins:
        for i in range(wins):
            a = math.pi * (0.25 + 0.5 * (i + 0.5) / wins)
            if door and abs(a - math.pi / 2) < 0.2 and wins % 2 == 1:
                a = math.pi * 0.5
            wx = int(cx + 0.62 * r * math.cos(math.pi - a))
            wy = int(dtop - 0.42 * ry * math.sin(a)) - 1
            if door and wins % 2 == 1 and i == wins // 2:
                continue                                       # the door's place
            spots.append((wx, wy))
    for wx, wy in spots:
        v.ellipse(wx, wy, wr + 1, wr + 1, BLACK)
        v.ellipse(wx, wy, wr, wr, LCYAN)
        if wr > 1:
            v.hline(wx - wr + 1, wx + wr - 1, wy + 1, CYAN)
            v.px(wx - 1, wy - 1, WHITE)
        v.px(wx, wy, YELLOW if rnd.random() < 0.4 else LCYAN)
    door_xy = None
    if door:
        dw = 2 if small else max(3, r // 5)
        dh = 3 if small else max(6, int(ry * 0.55))
        x1, x2 = cx - dw, cx + dw
        y2 = dtop - 1
        y1 = y2 - dh
        v.rect(x1 - 1, y1 + 1, x2 + 1, y2, BLACK)
        v.ellipse(cx, y1 + 1, dw + 1, dw, BLACK)
        v.rect(x1, y1 + 2, x2, y2, CYAN)
        v.ellipse(cx, y1 + 2, dw, dw - 1, CYAN)
        v.vline(x1, y1 + 2, y2, LCYAN)
        if not small:
            v.ellipse(cx, y1 + dw, 1, 1, BLACK)               # the peephole
            v.px(cx, y1 + dw, LCYAN)
            v.px(x2 - 1, (y1 + y2) // 2 + 2, YELLOW)           # the knob
        door_xy = (cx, y2)
        if steps and not small:
            # steps down the front of the stem
            n = max(3, stem // 4)
            for k in range(n):
                sy = dtop + 3 + k * (stem - 3) // n
                sw = dw + k // 2
                v.rect(cx - sw - 1, sy - 1, cx + sw + 1, sy + 2, BLACK)
                v.rect(cx - sw, sy, cx + sw, sy + 1, LGREY)
                v.hline(cx - sw, cx + sw, sy, WHITE)
    return (sm | dm), door_xy


def stilt_house(v, cx, base, rnd):
    """From the author's first reference: a round pod house on thin legs."""
    for lx in (cx - 6, cx - 1, cx + 5):
        v.line(lx, base, lx + (cx - lx) // 3, base - 12, BLACK)
    v.ellipse(cx, base - 16, 9, 5, BLACK)
    v.ellipse(cx, base - 16, 8, 4, LMAGENTA)
    v.hline(cx - 8, cx + 8, base - 14, MAGENTA)
    v.hline(cx - 8, cx + 8, base - 13, BLACK)
    v.ellipse(cx, base - 20, 6, 3, BLACK)
    v.ellipse(cx, base - 20, 5, 2, CYAN)
    v.px(cx - 2, base - 21, WHITE)
    for wx in (cx - 4, cx + 3):
        v.px(wx, base - 16, YELLOW)


def hills(v, y, amp, c, cl, seed, x1=0, x2=159, freq=(13.0, 5.3)):
    for x in range(x1, x2 + 1):
        h = int(amp + amp * 0.6 * math.sin(x / freq[0] + seed) + amp * 0.3 * math.sin(x / freq[1] + seed * 2))
        v.vline(x, y - h, y, c)
        v.px(x, y - h, cl)
    return


def mirror(v, ytop, y1, y2, water=CYAN, light=LCYAN):
    """Reflect what stands above the waterline (y1) into the water rows
    y1..y2, broken up by ripples."""
    src = v.a.copy()
    for y in range(y1, y2 + 1):
        d = y - y1
        sy = y1 - 1 - int(d * 0.9)
        if sy < ytop:
            continue
        for x in range(160):
            c = src[sy, x]
            if c in (LCYAN, CYAN, WHITE, BLUE, LBLUE, LGREY):
                continue
            if (x + y) % 2 == 1 or (y // 2) % 5 == 0:
                continue
            xx = x + (1 if (y // 3) % 2 else 0)
            if 0 <= xx < 160:
                v.px(xx, y, c if c != BLACK else BLUE)


def water(v, y1, y2, rnd, c=CYAN, l=LCYAN):
    v.rect(0, y1, 159, y2, c)
    for _ in range((y2 - y1) * 5):
        y = rnd.randrange(y1 + 1, y2 + 1)
        x = rnd.randrange(160)
        v.hline(x, x + 1 + (y - y1) // 8, y, l)


def pink_sand(v, y1, y2, rnd, wet=True):
    """Pale pink-white sand: flat, a few ripples, shells."""
    v.rect(0, y1, 159, y2, WHITE)
    if wet:
        for y in range(y1, y1 + 4):
            for x in range(160):
                if (x + y) % 2 == 0:
                    v.px(x, y, LGREY)
    for _ in range((y2 - y1) // 2):                          # ripples
        x, y = rnd.randrange(160), rnd.randrange(y1 + 6, y2 + 1)
        v.hline(x, x + rnd.randrange(3, 7), y, LMAGENTA if rnd.random() < 0.4 else LGREY)
    for _ in range(7):                                       # shells
        x, y = rnd.randrange(8, 150), rnd.randrange(y1 + 8, y2)
        c = rnd.choice((LMAGENTA, LRED, LCYAN))
        v.px(x, y, c)
        v.px(x + 1, y, c)
        v.px(x, y - 1, c)


def foam(v, y):
    for x in range(160):
        yy = y + int(round(1.2 * math.sin(x / 7.0)))
        v.px(x, yy, WHITE)
        v.px(x, yy + 1, WHITE if x % 3 else LCYAN)


def meadow(v, y1, y2, rnd):
    """Flat green grass, a darker band at the back, a few tufts and flowers."""
    v.rect(0, y1, 159, y2, LGREEN)
    for y in range(y1, y1 + 4):
        for x in range(160):
            if (x + y) % 2 == 0 or y == y1:
                v.px(x, y, GREEN)
    for _ in range((y2 - y1) // 2):                          # little tufts
        x, y = rnd.randrange(2, 158), rnd.randrange(y1 + 6, y2 + 1)
        v.px(x, y, GREEN)
        v.px(x - 1, y - 1, GREEN)
        v.px(x + 1, y - 1, GREEN)
    for _ in range((y2 - y1) // 3):                          # tiny flowers
        x, y = rnd.randrange(160), rnd.randrange(y1 + 6, y2 + 1)
        v.px(x, y, rnd.choice((LCYAN, LMAGENTA, WHITE, YELLOW)))


def path(v, pts, w0, w1, c=WHITE, edge=LGREY):
    """A pale winding path through points, widening from w0 to w1."""
    n = len(pts) - 1
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        steps = max(abs(x2 - x1), abs(y2 - y1)) * 2 + 1
        for s in range(steps + 1):
            t = s / steps
            x = x1 + (x2 - x1) * t
            y = y1 + (y2 - y1) * t
            w = w0 + (w1 - w0) * ((i + t) / n)
            v.hline(int(x - w - 1), int(x + w + 1), int(y), edge)
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        steps = max(abs(x2 - x1), abs(y2 - y1)) * 2 + 1
        for s in range(steps + 1):
            t = s / steps
            x = x1 + (x2 - x1) * t
            y = y1 + (y2 - y1) * t
            w = w0 + (w1 - w0) * ((i + t) / n)
            for xx in range(int(x - w), int(x + w) + 1):
                v.px(xx, int(y), c if (xx * 37 + int(y) * 91) % 29 else LMAGENTA)


def solid(p, draw, pri):
    """Draw something on its own layer and give only its pixels a priority."""
    lay = Layer(255)
    draw(lay)
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    p.pri.a[m] = pri
    return m


# --------------------------------------------------------- the nopefruit
def nopeplant(v, x, base, stink=True):
    """The NOPEFRUIT plant: a crooked grey-green stalk, a big droopy purple
    leaf like an umbrella with stripes, and knobbly grey fruit hanging under
    it on threads, like lanterns; green stink curls rise from them."""
    sx = x + 12
    # the crooked stalk
    pts = [(sx, base), (sx - 2, base - 8), (sx + 1, base - 16), (sx - 1, base - 24), (sx + 1, base - 34)]
    for (a, b), (c_, d) in zip(pts, pts[1:]):
        v.line(a - 1, b, c_ - 1, d, BLACK)
        v.line(a + 1, b, c_ + 1, d, BLACK)
        v.line(a, b, c_, d, GREEN)
    v.hline(sx - 4, sx + 4, base, BLACK)                     # roots
    v.px(sx - 5, base - 1, BLACK)
    v.px(sx + 5, base - 1, BLACK)
    # the droopy umbrella leaf
    top = base - 36
    m = np.zeros((168, 160), bool)
    for i in range(-15, 16):
        t = abs(i) / 15
        y0 = top - 6 + int(14 * t * t)
        y1 = y0 + 4 + int(5 * (1 - t))
        for y in range(y0, y1 + 1):
            if 0 <= sx + i < 160 and 0 <= y < 168:
                m[y, sx + i] = True

    def f(px, py):
        if (px - sx) % 4 == 0:
            return MAGENTA
        return LMAGENTA if py < top - 2 + int(14 * ((px - sx) / 15) ** 2) else MAGENTA
    outline_fill(v, m, f)
    v.px(sx - 15, top + 10, BLACK)                           # drips from the tips
    v.px(sx + 15, top + 10, BLACK)
    # the fruit, hanging on threads
    for fx, ln in ((-11, 9), (-5, 16), (3, 13), (10, 8)):
        x0 = sx + fx
        y0 = top + 4 + int(14 * (abs(fx) / 15) ** 2)
        v.vline(x0, y0, y0 + ln - 4, DGREY)
        fy = y0 + ln
        v.ellipse(x0, fy, 2, 4, BLACK)
        v.ellipse(x0, fy, 1, 3, LGREY)
        v.px(x0 - 1, fy + 2, DGREY)
        v.px(x0 + 1, fy + 1, DGREY)
        v.px(x0 - 1, fy - 1, DGREY)
        v.px(x0, fy + 3, BLACK)
        if stink:
            for k in range(3):                               # a stink curl
                v.px(x0 + (1 if k % 2 else -1) + (fx > 0), fy - 5 - k * 2, LGREEN)


def nope_mask(x, base):
    lay = Layer(255)
    nopeplant(lay, x, base, stink=False)
    return lay.a != 255


# ---------------------------------------------------------------- pictures
def space_pic():
    """Pic 144: Gibbonia from space: teal seas, green land, pink fuzz."""
    import space3
    if space3.ON:                     # round 38: the new space pictures
        return space3.gibbonia_pic()
    rnd = random.Random(144)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    G.stars(v, rnd, 110)
    cx, cy, r = 104, 132, 74
    isl = random.Random(1440)
    blobs = [(isl.uniform(-1, 1), isl.uniform(-1, 1), isl.uniform(0.09, 0.22)) for _ in range(18)]
    pinks = [(isl.uniform(-0.9, 0.9), isl.uniform(-0.9, 0.9), isl.uniform(0.02, 0.05)) for _ in range(30)]
    for y in range(cy - r - 2, 168):
        for x in range(160):
            dx, dy = (x - cx) / r, (y - cy) / r
            d2 = dx * dx + dy * dy
            if d2 > 1.03:
                continue
            if d2 > 1.0:
                if (x + y) % 2 == 0 and dx < 0.3:
                    v.px(x, y, LCYAN)
                continue
            land = any((dx - bx) ** 2 + ((dy - by) * 1.3) ** 2 < br * br for bx, by, br in blobs)
            shore = any(br * br <= (dx - bx) ** 2 + ((dy - by) * 1.3) ** 2 < (br + 0.025) ** 2
                        for bx, by, br in blobs)
            pink = land and any((dx - bx) ** 2 + (dy - by) ** 2 < br * br for bx, by, br in pinks)
            light = -0.7 * dx - 0.7 * dy
            if pink:
                c = LMAGENTA if light > 0.1 else MAGENTA
            elif land:
                c = LGREEN if light > 0.25 else GREEN
            elif shore:
                c = WHITE
            else:
                c = LCYAN if light > 0.62 else CYAN
                if 0.4 < light <= 0.62 and (x + y) % 2 == 0:
                    c = LCYAN
            if light < -0.35:
                c = BLACK if (x + y) % 2 == 0 or light < -0.55 else c
            v.px(x, y, c)
    for (ax, ay, ln) in ((70, 80, 26), (60, 100, 18), (96, 70, 30), (84, 118, 22), (120, 96, 16)):
        for i in range(ln):
            x = ax + i
            y = ay + int(2 * math.sin(i / 4.0))
            if (x - cx) ** 2 + (y - cy) ** 2 < (r - 2) ** 2 and -0.7 * (x - cx) - 0.7 * (y - cy) > -0.35 * r:
                v.px(x, y, WHITE)
                if i % 3:
                    v.px(x, y + 1, WHITE)
    moon(v, 30, 34, 14, "salmon")
    moon(v, 62, 18, 7, "red")
    return p


def beach_pic(ship=True):
    """Pic 145 (245 without the ship): the beach."""
    rnd = random.Random(1450)
    p = Picture()
    v = p.vis
    teal_sky(v, 58)
    moon(v, 30, 22, 13, "salmon")
    moon(v, 54, 11, 5, "red")
    cloud(v, 100, 16, 14)
    cloud(v, 140, 30, 9)
    # far islands on the horizon: red spires and mushroom towers
    hills(v, 58, 3, GREEN, LGREEN, 1.0, 92, 159, (9.0, 3.1))
    srnd = random.Random(7)
    for sx_, h, w in ((104, 26, 4), (118, 38, 5), (128, 20, 3), (150, 30, 4)):
        spire(v, sx_, 58, h, w, srnd)
    shroom_tower(v, 138, 58, 22, 6)
    shroom_tower(v, 96, 58, 12, 4, YELLOW, BROWN)
    lolly(v, 112, 58, 8, 3)
    lolly(v, 144, 58, 7, 3, YELLOW, BROWN)
    # the lagoon, mirroring the spires
    water(v, 59, 96, rnd)
    for x in range(0, 160, 2):
        v.px(x, 59, CYAN)
    mirror(v, 20, 60, 84)
    foam(v, 96)
    pink_sand(v, 98, 167, rnd)
    # footprints from the ship to the right
    for i, x in enumerate(range(54, 150, 7)):
        y = 118 + (i % 2) * 3 + i // 3
        v.px(x, y, LGREY)
        v.px(x + 1, y, LGREY)
    # the shore at the back right: lollipop trees and pink fuzz
    lolly(v, 104, 104, 22, 7)
    lolly(v, 120, 102, 30, 9, YELLOW, BROWN)
    lolly(v, 140, 104, 18, 6)
    fuzz(v, 96, 106, 8, 5, rnd)
    fuzz(v, 132, 106, 10, 6, rnd)
    fuzz(v, 152, 105, 7, 5, rnd)
    if ship:
        c = G.ship_cel(3)
        x0, base = SHIP145
        G.stamp(v, c, x0, base)
        p.pri.a[base - 2:base + 1, x0 + 2:x0 + c.w - 2] = 0
        G.stamp_pri(p.pri, c, x0, base - 3, band(base))
    # the nopefruit plant, front right
    bx, bb = BUSH
    nopeplant(v, bx, bb)
    p.pri.a[nope_mask(bx, bb)] = band(bb)
    p.pri.hline(bx + 7, bx + 17, bb, 0)
    # in front: a big lollipop on the left, pink fuzz on the right (over Stanley)
    solid(p, lambda l: lolly(l, 6, 167, 60, 16), 15)
    solid(p, lambda l: fuzz(l, 154, 167, 12, 9, random.Random(3)), 15)
    sw = G.ship_cel(3).w
    p.pri.hline(SHIP145[0] + sw, 159, 104, 0)                 # the water's edge
    if ship:
        p.pri.hline(0, SHIP145[0] + sw, 104, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


def house_pic():
    """Pic 146: Grandma Banya's dome house, the village on the hills."""
    rnd = random.Random(1460)
    p = Picture()
    v = p.vis
    teal_sky(v, 64)
    moon(v, 132, 16, 9, "salmon")
    moon(v, 148, 8, 3, "red")
    cloud(v, 30, 12, 12)
    cloud(v, 84, 22, 8)
    # red spires far away, then rolling hills with little dome houses
    srnd = random.Random(14)
    for sx_, h, w in ((10, 30, 4), (22, 20, 3), (146, 34, 5), (156, 22, 3)):
        spire(v, sx_, 66, h, w, srnd)
    shroom_tower(v, 118, 66, 28, 7)
    hills(v, 72, 6, CYAN, LCYAN, 0.5)
    hills(v, 84, 7, GREEN, LGREEN, 2.0)
    for hx, hb, hr, hs in ((22, 70, 6, 6), (44, 68, 5, 5), (104, 69, 6, 7), (136, 70, 5, 5)):
        dome_house(v, hx, hb, hr, hs, rnd, steps=False, wins=3, small=True)
    stilt_house(v, 120, 82, rnd)
    for lx, lb, h, r, c, d in ((8, 92, 12, 4, LGREEN, GREEN), (60, 90, 10, 4, YELLOW, BROWN),
                               (96, 92, 14, 5, LGREEN, GREEN), (150, 90, 10, 4, LGREEN, GREEN)):
        lolly(v, lx, lb, h, r, c, d)
    meadow(v, 92, 167, rnd)
    # the path: from the left and right edges up to Grandma's steps
    path(v, [(0, 150), (40, 146), (66, 134), (76, 122)], 6, 4)
    path(v, [(159, 152), (120, 148), (90, 136), (78, 124)], 6, 4)
    # Grandma's house
    m, door = dome_house(v, 76, 122, 18, 24, rnd, wins=5)
    p.pri.a[m] = band(122)
    # her garden: pink fuzz, a lollipop, a fruit basket, a GPS post box
    fuzz(v, 30, 124, 11, 7, rnd)
    fuzz(v, 124, 124, 12, 7, rnd)
    fuzz(v, 46, 118, 6, 4, rnd)
    lolly(v, 18, 120, 26, 8)
    lolly(v, 140, 118, 22, 7, YELLOW, BROWN)
    bx = 110
    v.rect(bx, 104, bx + 9, 114, BLACK)                       # a GPS post box on a pole
    v.rect(bx + 1, 105, bx + 8, 113, RED)
    v.rect(bx + 1, 109, bx + 8, 112, YELLOW)
    v.hline(bx + 2, bx + 7, 107, BLACK)
    v.vline(bx + 4, 115, 124, BLACK)
    v.vline(bx + 5, 115, 124, DGREY)
    # in front: big pink fuzz bottom left and right (over Stanley)
    solid(p, lambda l: fuzz(l, 6, 167, 14, 10, random.Random(5)), 15)
    solid(p, lambda l: fuzz(l, 156, 167, 12, 12, random.Random(6)), 15)
    solid(p, lambda l: lolly(l, 150, 167, 56, 13), 15)
    p.pri.hline(0, 159, 126, 0)                                # the foot of the house and garden
    p.pri.hline(0, 159, 166, 0)
    return p


def grove_pic():
    """Pic 147: the lollipop grove."""
    rnd = random.Random(1470)
    p = Picture()
    v = p.vis
    teal_sky(v, 70, haze=False)
    cloud(v, 120, 12, 12)
    # far: rows of little lollipops, pink fuzz and mushroom towers in haze
    hills(v, 84, 6, CYAN, LCYAN, 1.3)
    frnd = random.Random(147)
    for x in range(-2, 162, 7):
        lolly(v, x + frnd.randrange(3), 86, frnd.randrange(8, 14), frnd.randrange(3, 5),
              frnd.choice((LGREEN, LGREEN, YELLOW, LCYAN)),
              GREEN if frnd.random() < 0.7 else CYAN)
    shroom_tower(v, 30, 80, 34, 8)
    shroom_tower(v, 126, 82, 40, 9, YELLOW, BROWN)
    shroom_tower(v, 92, 84, 22, 5)
    meadow(v, 88, 167, rnd)
    # the middle row: taller lollipops with thick stalks
    for lx, lb, h, r, c, d in ((12, 112, 34, 9, LGREEN, GREEN), (40, 108, 24, 7, YELLOW, BROWN),
                               (64, 112, 40, 10, LGREEN, GREEN), (116, 110, 30, 8, LCYAN, CYAN),
                               (142, 114, 44, 11, LGREEN, GREEN), (90, 106, 18, 5, YELLOW, BROWN)):
        lolly(v, lx, lb, h, r, c, d)
    for fx, fb, rx, ry in ((26, 116, 9, 5), (78, 116, 8, 5), (104, 114, 7, 4), (130, 118, 9, 6)):
        fuzz(v, fx, fb, rx, ry, rnd)
    # the path from left to right, past the trap's spot
    path(v, [(0, 144), (30, 140), (60, 142), (96, 140), (130, 142), (159, 140)], 7, 8)
    # glowing seed pods in the grass
    for x, y in ((20, 128), (50, 156), (124, 128), (140, 158), (70, 124)):
        v.px(x, y, YELLOW)
        v.px(x + 1, y, WHITE)
    # in front: two big lollipops and fuzz (over Stanley)
    solid(p, lambda l: lolly(l, 4, 167, 74, 18), 15)
    solid(p, lambda l: lolly(l, 156, 167, 66, 15, YELLOW, BROWN), 15)
    solid(p, lambda l: fuzz(l, 40, 167, 9, 6, random.Random(8)), 15)
    solid(p, lambda l: fuzz(l, 120, 167, 10, 7, random.Random(9)), 15)
    p.pri.hline(0, 159, 121, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


def lake_pic(low=False):
    """Pic 148 (high water) and 248 (low water: the sandbank)."""
    rnd = random.Random(1480)
    p = Picture()
    v = p.vis
    teal_sky(v, 52)
    cloud(v, 40, 8, 10)
    cloud(v, 130, 14, 12)
    srnd = random.Random(48)
    for sx_, h, w in ((8, 22, 3), (148, 28, 4), (158, 16, 3)):
        spire(v, sx_, 52, h, w, srnd)
    hills(v, 52, 4, GREEN, LGREEN, 0.7)
    for hx, hb in ((20, 49), (138, 48)):
        dome_house(v, hx, hb, 4, 4, rnd, steps=False, wins=1, small=True)
    lolly(v, 30, 50, 6, 2)
    lolly(v, 128, 49, 7, 3, YELLOW, BROWN)
    water_top = 53
    water(v, water_top, 120, rnd)
    for x in range(0, 160, 2):
        v.px(x, water_top, CYAN)
    # the island at the back: a red spire, lollipops, Gloat's yacht, a cage
    v.ellipse(80, 74, 34, 6, BLACK)
    v.ellipse(80, 74, 33, 5, WHITE)
    v.ellipse(80, 72, 30, 4, LGREEN)
    spire(v, 62, 72, 30, 5, random.Random(2))
    lolly(v, 74, 70, 12, 4)
    lolly(v, 86, 70, 9, 3, YELLOW, BROWN)
    fuzz(v, 52, 72, 5, 3, rnd)
    v.ellipse(102, 68, 10, 3, BLACK)                          # Gloat's yacht
    v.ellipse(102, 68, 9, 2, MAGENTA)
    v.hline(94, 110, 68, YELLOW)
    v.ellipse(104, 65, 3, 2, LCYAN)
    v.rect(86, 68, 90, 72, BLACK)                             # a little cage
    for x in (86, 88, 90):
        v.vline(x, 68, 72, LGREY)
    mirror(v, 30, 78, 104)
    if low:
        for y in range(80, 121):
            t = (y - 80) / 40
            half = int(5 + 12 * t)
            cx = 81 + int(2 * math.sin(y / 6.0))
            for x in range(cx - half - 2, cx + half + 3):
                if 0 <= x < 160:
                    edge = abs(x - cx) > half
                    v.px(x, y, LGREY if edge else (LMAGENTA if (x * 37 + y * 91) % 23 == 0 else WHITE))
        for y in range(108, 121):
            for x in range(160):
                if v.a[y, x] in (CYAN, LCYAN) and (x + y) % 2 == 0:
                    v.px(x, y, LGREY)
        for fx, fy in ((70, 100), (92, 94), (78, 88)):
            v.hline(fx, fx + 3, fy, LRED)
            v.px(fx + 4, fy - 1, LRED)
            v.px(fx + 4, fy + 1, LRED)
            v.px(fx, fy, BLACK)
    foam(v, 119)
    pink_sand(v, 121, 167, rnd)
    for rx, ry in ((30, 150), (110, 134)):
        spire(v, rx, ry, 8, 4, random.Random(rx))
    fuzz(v, 14, 130, 10, 6, rnd)
    fuzz(v, 128, 128, 8, 5, rnd)
    solid(p, lambda l: lolly(l, 150, 167, 62, 14), 15)
    solid(p, lambda l: fuzz(l, 6, 167, 12, 9, random.Random(11)), 15)
    p.pri.hline(0, 159, 122, 0)
    if low:
        p.pri.hline(BANK[0], BANK[1], 122, 4)
        p.pri.vline(BANK[0] - 1, 108, 122, 0)
        p.pri.vline(BANK[1] + 1, 108, 122, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


def isle_pic():
    """Pic 149: the island, Gloat's camp under a red spire."""
    rnd = random.Random(1490)
    p = Picture()
    v = p.vis
    teal_sky(v, 40)
    cloud(v, 60, 10, 12)
    hills(v, 40, 3, GREEN, LGREEN, 2.2)
    for hx in (30, 70, 140):
        dome_house(v, hx, 38, 3, 3, rnd, steps=False, wins=1, small=True)
    water(v, 42, 80, rnd)
    mirror(v, 20, 42, 60)
    foam(v, 80)
    pink_sand(v, 82, 167, rnd)
    spire(v, 16, 104, 64, 9, random.Random(149))
    spire(v, 34, 100, 36, 5, random.Random(150))
    # Gloat's yacht, landed at the back on the right
    v.ellipse(124, 78, 34, 13, BLACK)
    v.ellipse(124, 78, 33, 12, MAGENTA)
    v.ellipse(122, 73, 28, 6, LMAGENTA)
    v.hline(92, 156, 80, YELLOW)
    v.hline(94, 154, 81, YELLOW)
    v.ellipse(132, 67, 9, 6, BLACK)
    v.ellipse(132, 67, 8, 5, LCYAN)
    v.px(129, 65, WHITE)
    v.px(130, 64, WHITE)
    for lx in (102, 146):
        v.line(lx, 88, lx - 3, 98, BLACK)
        v.rect(lx - 6, 98, lx, 99, BLACK)
    v.poly([(110, 90), (120, 90), (124, 100), (106, 100)], BLACK)
    v.poly([(111, 91), (119, 91), (122, 99), (108, 99)], LGREY)
    G.text(v, 132, 77, "GLOAT", YELLOW)
    for cx, cy in ((82, 100), (90, 98), (86, 93)):
        v.rect(cx - 4, cy - 5, cx + 4, cy, BLACK)
        v.rect(cx - 3, cy - 4, cx + 3, cy - 1, BROWN)
        v.line(cx - 3, cy - 4, cx + 3, cy - 1, YELLOW)
    lolly(v, 52, 102, 24, 7)
    lolly(v, 66, 100, 14, 5, YELLOW, BROWN)
    fuzz(v, 44, 104, 7, 4, rnd)
    solid(p, lambda l: lolly(l, 154, 167, 60, 14), 15)
    p.pri.hline(0, 159, 104, 0)
    return p


def dusk_pic():
    """Pic 150: dusk over the lake; domes on stems, lollipops and spires
    black against the sunset (priority 15: the ship rises from behind)."""
    rnd = random.Random(1500)
    p = Picture()
    v = p.vis
    bands = [(0, BLUE), (16, MAGENTA), (34, LMAGENTA), (50, LRED), (70, YELLOW)]
    for i, (y0, c) in enumerate(bands):
        y1 = bands[i + 1][0] if i + 1 < len(bands) else 96
        v.rect(0, y0, 159, y1, c)
        if i + 1 < len(bands):
            c2 = bands[i + 1][1]
            for y in range(y1 - 4, y1):
                for x in range(160):
                    if (x + y) % (2 if y > y1 - 3 else 4) == 0:
                        v.px(x, y, c2)
    for _ in range(26):
        v.px(rnd.randrange(160), rnd.randrange(0, 16), WHITE)
    v.ellipse(80, 96, 16, 10, WHITE)
    v.ellipse(80, 96, 14, 9, YELLOW)
    moon(v, 110, 26, 10, "salmon")
    moon(v, 126, 18, 5, "red")
    for cx, cy, w in ((40, 46, 20), (120, 58, 16), (20, 64, 10)):
        v.hline(cx - w, cx + w, cy, MAGENTA)
        v.hline(cx - w + 4, cx + w - 6, cy + 1, MAGENTA)
    v.rect(0, 97, 159, 140, MAGENTA)
    for y in range(97, 141):
        for _ in range(6):
            x = rnd.randrange(160)
            ln = 2 + (y - 97) // 6
            c = YELLOW if abs(x - 80) < 18 - (y - 97) // 4 else rnd.choice((LMAGENTA, LRED, BLUE))
            v.hline(x, x + ln, y, c)
    for y in range(98, 140, 2):
        w = max(1, 14 - (y - 97) // 3)
        v.hline(80 - w, 80 + w, y, YELLOW)
    # silhouettes: the far shore with domes, lollipops, spires, towers
    m = Layer(255)
    for x in range(160):
        h = int(5 + 3 * math.sin(x / 7.0) + 2 * math.sin(x / 3.1))
        if 54 < x < 106:
            h = 3 + int(1.5 * math.sin(x / 3.0))
        m.vline(x, 100 - h, 104, 1)
    srnd = random.Random(15)
    for sx_, h, w in ((8, 34, 4), (146, 40, 5), (40, 18, 3)):
        spire(m, sx_, 100, h, w, srnd)
    for hx, hb, hr, hs in ((24, 98, 8, 8), (124, 98, 9, 10)):
        dome_house(m, hx, hb, hr, hs, rnd, steps=False, wins=0, door=False)
    for lx, h, r in ((50, 16, 5), (110, 14, 4), (136, 20, 6)):
        lolly(m, lx, 100, h, r)
    shroom_tower(m, 100, 100, 22, 6)
    # the near shore and two big lollipops
    for x in range(160):
        h = int(6 + 3 * math.sin(x / 9.0))
        m.vline(x, 167 - 18 - h, 167, 1)
    lolly(m, 6, 167, 80, 18)
    lolly(m, 152, 167, 70, 15)
    shape = m.a != 255
    v.a[shape] = BLACK
    p.pri.a[shape] = 15
    for gx in (40, 52, 60, 100, 112, 124):                    # Gibbonians waving
        v.rect(gx, 140, gx + 3, 146, BLACK)
        v.rect(gx - 1, 136, gx + 4, 140, BLACK)
        v.px(gx - 2, 134 - (gx % 3), BLACK)
        v.px(gx + 5, 134 - (gx % 2), BLACK)
        v.line(gx - 1, 139, gx - 2, 134, BLACK)
        v.line(gx + 4, 139, gx + 5, 134, BLACK)
    return p


PICS = {144: space_pic, 145: beach_pic, 146: house_pic, 147: grove_pic,
        148: lake_pic, 149: isle_pic, 150: dusk_pic}


def all_pics():
    return {144: space_pic(), 145: beach_pic(True), 245: beach_pic(False), 146: house_pic(),
            147: grove_pic(), 148: lake_pic(False), 248: lake_pic(True), 149: isle_pic(),
            150: dusk_pic()}


if __name__ == "__main__":
    import os
    import sys
    from PIL import Image
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..",
                                                             "drafts", "v0.30_gibbonia.png")
    pics = all_pics()
    keys = [144, 145, 146, 147, 148, 248, 149, 150]
    ims = [render(pics[k].vis.a, 2) for k in keys]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * 2 + 8, (h + 8) * 4), (40, 40, 40))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % 2) * (w + 8), (i // 2) * (h + 8)))
    sheet.save(out)
