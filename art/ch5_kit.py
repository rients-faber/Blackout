"""Blackout, chapter 5: landscape helpers for the country (art/ch5.py).

Early autumn in a quiet valley: a pale high sky, layered hills, fields in
patches, trees that begin to turn. Everything in clean flat shapes with
black outlines; dither only on colour seams (gib3kit's ordered dither).
No build(): a helper module.

  sky_day(v, hy)            the daytime sky down to row hy
  cloud(v, cx, cy, rx, ry)  a flat-bottomed fair-weather cloud
  ridge(v, y, amp, c, ...)  a line of hills (flat colour, optional top line)
  tree(v, rnd, x, base, h, r, cols)   a broad-leaved tree (lumpy crown)
  bushline(v, rnd, x1, x2, base, h, cols)   a hedge
  fence(v, x1, x2, y, ...)  a post-and-rail fence
  tufts(v, rnd, ...)        grass tufts; leaves(v, rnd, ...) fallen leaves
  piece(p, draw, pri, foot) a free-standing thing on its own layer
  btext(v, x, y, s, c, kx, ky)   scaled capitals
"""
import math
import random

import numpy as np

from agi import *          # noqa: F401,F403
import gib3kit as G
from kit import F3, text   # noqa: F401

W, H = 160, 168
YY, XX = np.mgrid[0:H, 0:W]

SUMMER = [GREEN, GREEN, LGREEN]
TURNING = [GREEN, LGREEN, LGREEN, YELLOW]
GOLD = [BROWN, YELLOW, YELLOW]
RUST = [BROWN, LRED, YELLOW]
REDLEAF = [RED, LRED, LRED]
DARK = [BLACK, GREEN, GREEN]


def btext(v, x, y, s, c, kx=1, ky=1, gap=1):
    """Capitals of kit.F3 scaled kx by ky. Returns the right edge."""
    for ch in s:
        g = F3[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    v.rect(x + i * kx, y + j * ky, x + i * kx + kx - 1, y + j * ky + ky - 1, c)
        x += 3 * kx + gap * kx
    return x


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
    return m


def sky_day(v, hy, cols=(LCYAN, LCYAN, WHITE), ys=None):
    """A pale early-autumn sky: a little deep blue at the top, light cyan,
    white haze at the horizon."""
    if ys is None:
        ys = [0, hy - 14, hy + 2]
    G.sky(v, 0, hy, list(cols), ys=ys, soft=0.9)


def cloud(v, cx, cy, rx, ry, c=WHITE, under=LGREY, on=(LCYAN, LBLUE, WHITE)):
    """A fair-weather cloud: a few lumps on a flat bottom, a grey underside."""
    rnd = random.Random(cx * 7 + cy)
    m = np.zeros((H, W), bool)
    for i in range(5):
        bx = cx + (i - 2) * rx * 0.42 + rnd.uniform(-1, 1)
        s = 1.0 - abs(i - 2) * 0.22 + rnd.uniform(-0.08, 0.08)
        m |= G.ell(bx, cy, rx * 0.42 * s + 1, ry * s * (1.5 if i % 2 else 1.0))
    m &= YY <= cy + 1
    base = m & (YY >= cy)
    v.a[m] = c
    v.a[base] = under
    # a thin grey seam above the flat bottom, dithered
    seam = m & (YY == cy - 1) & ((XX + YY) % 2 == 0)
    v.a[seam] = under
    return m


def ridge(v, y, amp, c, seed, top=None, f=(23.0, 9.1, 3.7), x1=0, x2=W - 1, y2=None):
    """A line of hills: a flat colour from the crest down to y2 (default
    y), a lighter top line if wanted. Returns the crest rows."""
    crest = []
    for x in range(x1, x2 + 1):
        h = amp * (0.55 + 0.45 * math.sin(x / f[0] + seed) + 0.22 * math.sin(x / f[1] + seed * 2.1)
                   + 0.08 * math.sin(x / f[2] + seed * 3))
        h = max(0, int(round(h)))
        v.vline(x, y - h, y if y2 is None else y2, c)
        if top is not None:
            v.px(x, y - h, top)
        crest.append(y - h)
    return crest


def tree(v, rnd, x, base, h, r, cols=None, trunk_c=(BROWN, BROWN), lean=0.0, n=10,
         bare=0.0, ol=BLACK):
    """A broad-leaved tree: a trunk that leans and tapers, a lumpy crown lit
    from the upper left. h = height of the whole tree, r = crown half-width.
    Returns the crown's mask."""
    cols = cols or SUMMER
    top = base - h
    ry = max(3, h * 0.34)
    cy = top + ry
    tw = max(0.8, r * 0.13)
    if r < 7:
        v.vline(x, int(cy), base, trunk_c[0])
    else:
        m, _ = G.trunk(v, [(x, base), (x + lean * 2, base - h * 0.3), (x + lean * 4, cy + ry * 0.4)],
                       tw, max(0.6, tw * 0.6), list(trunk_c), ol=ol)
        sh = m & np.roll(~m, -1, axis=1)          # a shadow down the right side
        if tw > 1.4:
            v.a[sh] = BLACK
    if r > 9:           # two boughs into the crown
        G.curve(v, [(x + lean * 3, cy + ry * 0.8), (x - r * 0.3, cy + ry * 0.5),
                    (x - r * 0.5, cy + ry * 0.1)], trunk_c[1])
        G.curve(v, [(x + lean * 3, cy + ry * 0.8), (x + r * 0.35, cy + ry * 0.5),
                    (x + r * 0.5, cy)], trunk_c[1])
    blobs = G.canopy(rnd, x + lean * 4, cy, r, ry, n=n, lump=0.5, flat=0.4)
    return G.lumps(v, blobs, list(cols), ol=ol)


def bushline(v, rnd, x1, x2, base, h, cols=None, step=None, ol=BLACK, clip=None):
    """A hedge: lumps side by side, flat at the bottom."""
    cols = cols or SUMMER
    step = step or max(3, h * 0.6)
    blobs = []
    x = x1
    while x <= x2:
        hh = h * rnd.uniform(0.8, 1.1)
        blobs.append((x + rnd.uniform(-1, 1), base - hh * 0.45, step * rnd.uniform(0.9, 1.3),
                      hh * 0.55))
        x += step
    m = (YY <= base)
    if clip is not None:
        m &= clip
    return G.lumps(v, blobs, list(cols), ol=ol, clip=m)


def fence(v, x1, x2, y, h=9, gap=12, post=BROWN, rail=BROWN, ol=BLACK, rails=2, slope=0.0):
    """A post-and-rail fence along a (slightly sloping) line."""
    def yy(x):
        return int(round(y + (x - x1) * slope))
    for k in range(rails):
        dy = 2 + k * (h - 4) // max(1, rails - 1) if rails > 1 else 3
        for x in range(x1, x2 + 1):
            v.px(x, yy(x) - h + dy, rail)
            v.px(x, yy(x) - h + dy + 1, ol)
    x = x1
    while x <= x2:
        b = yy(x)
        v.rect(x - 1, b - h - 1, x + 1, b, ol)
        v.vline(x, b - h, b - 1, post)
        x += gap


def tufts(v, rnd, x1, x2, y1, y2, n, c=GREEN, l=None, on=None):
    """Grass tufts: three short blades."""
    for _ in range(n):
        x = rnd.randrange(x1, x2)
        y = rnd.randrange(y1, y2)
        if on is not None and v.a[y, x] not in on:
            continue
        v.px(x, y, c)
        v.px(x, y - 1, c)
        v.px(x - 1, y, c)
        v.px(x + 1, y - 1, l if l is not None else c)


def leaves(v, rnd, x1, x2, y1, y2, n, cols=(YELLOW, LRED, BROWN), on=None):
    """Fallen leaves: single pixels and pairs, only on the ground colours."""
    for _ in range(n):
        x = rnd.randrange(x1, x2)
        y = rnd.randrange(y1, y2)
        if on is not None and v.a[y, x] not in on:
            continue
        c = rnd.choice(cols)
        v.px(x, y, c)
        if rnd.random() < 0.4 and (on is None or v.a[y, min(W - 1, x + 1)] in on):
            v.px(x + 1, y, c)


def stones(v, rnd, x1, x2, y1, y2, n, c=LGREY, d=DGREY, on=None):
    for _ in range(n):
        x = rnd.randrange(x1, x2)
        y = rnd.randrange(y1, y2)
        if on is not None and v.a[y, x] not in on:
            continue
        v.hline(x, x + 1, y, c)
        v.hline(x, x + 1, y + 1, d)


def field(v, pts, c, rows=None, rc=None, vanish=None):
    """A field in the valley: a filled polygon, with furrow lines towards a
    vanishing point if wanted."""
    lay = Layer(255)
    lay.poly(pts, c)
    m = lay.a != 255
    v.a[m] = c
    if rows and vanish:
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        yb = max(ys)
        for k in range(rows + 1):
            xb = min(xs) + (max(xs) - min(xs)) * k / rows
            n = 60
            for i in range(n + 1):
                t = i / n
                x = int(round(xb + (vanish[0] - xb) * t))
                y = int(round(yb + (vanish[1] - yb) * t))
                if 0 <= x < W and 0 <= y < H and m[y, x]:
                    v.a[y, x] = rc
    return m
