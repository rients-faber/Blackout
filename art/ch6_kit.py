"""Blackout, chapter 6: drawing helpers shared by art/ch6.py and
art/ch6_figs.py (no build() here).

  big(v, x, y, "TEXT", colour, sx, sy)   kit's 3x5 capitals, scaled
  outline(lay, colour)                   a black rim round everything drawn
  lay2cel(lay) / cels(draws)             Layer(s) -> cropped Cel(s) + spot
  stamp(p, lay, pri, foot)               a free-standing thing into a picture
  tree(v, cx, base, h, w, kind)          a broadleaf tree, lit from the left
  bush(v, cx, base, w, h)                a bush
  stone_wall(v, x1, y1, x2, y2)          coursed stone, a few joints
  planks(v, x1, y1, x2, y2, vertical)    a boarded wall
  wheel(lay, cx, cy, rx, ry, a)          ALDER MILL's water wheel, turned a
"""
import math
import random

import numpy as np
from agi import *          # noqa: F401,F403
from kit import F3


def big(v, x, y, s, c, sx=1, sy=1, gap=1):
    """kit.text scaled: every font pixel is sx wide and sy high."""
    for ch in s:
        g = F3[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    v.rect(x + i * sx, y + j * sy, x + i * sx + sx - 1, y + j * sy + sy - 1, c)
        x += 3 * sx + gap


def big_w(s, sx=1, gap=1):
    return len(s) * (3 * sx + gap) - gap


def centred(v, y, s, c, sx=1, sy=1, gap=1, cx=80):
    big(v, cx - big_w(s, sx, gap) // 2, y, s, c, sx, sy, gap)


def outline(lay, c=BLACK, empty=255):
    """Every empty pixel that touches a drawn one becomes c."""
    m = lay.a != empty
    g = np.zeros_like(m)
    g[1:, :] |= m[:-1, :]
    g[:-1, :] |= m[1:, :]
    g[:, 1:] |= m[:, :-1]
    g[:, :-1] |= m[:, 1:]
    lay.a[g & ~m] = c
    return lay


def lay2cel(lay, box=None):
    a = lay.a
    if box is None:
        ys, xs = np.nonzero(a != 255)
        box = (xs.min(), ys.min(), xs.max(), ys.max())
    x0, y0, x1, y1 = box
    c = Cel.__new__(Cel)
    c.pix = [[None if p == 255 else int(p) for p in row] for row in a[y0:y1 + 1, x0:x1 + 1]]
    c.w, c.h = int(x1 - x0 + 1), int(y1 - y0 + 1)
    return c


def cels(draws):
    """Cels from draw(layer) functions, all cropped to one box; returns
    (cels, (x, y)): x, y = the bottom-left corner to position() them at."""
    lays = []
    for d in draws:
        lay = Layer(255)
        d(lay)
        lays.append(lay)
    m = np.zeros((H, W), bool)
    for lay in lays:
        m |= lay.a != 255
    ys, xs = np.nonzero(m)
    box = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
    return [lay2cel(l, box) for l in lays], (box[0], box[3])


def stamp(p, lay, pri=None, foot=None):
    """A free-standing thing: the layer's own pixels into the picture, with
    its priority, and a priority-0 footprint (x1, y1, x2, y2)."""
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    if pri is not None:
        p.pri.a[m] = pri
    if foot:
        p.pri.rect(*foot, 0)


def put(v, rows, x0, y0, cmap):
    """Paint character rows; characters not in cmap are skipped."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in cmap:
                v.px(x0 + i, y0 + j, cmap[ch])


# ------------------------------------------------------------- greenery
def blob(lay, cx, cy, rx, ry, c):
    lay.ellipse(cx, cy, rx, max(1, ry), c)


def canopy(v, cx, cy, rx, ry, seed, base=GREEN, light=LGREEN, edge=BLACK, lumps=7):
    """A lumpy crown: a union of ellipses in one colour, black rim, and a few
    lit lumps on the upper left (the light comes from the left, low)."""
    rnd = random.Random(seed)
    lay = Layer(255)
    parts = [(cx, cy, rx * 0.72, ry * 0.72)]
    for i in range(lumps):
        a = 2 * math.pi * i / lumps + rnd.uniform(-0.3, 0.3)
        d = rnd.uniform(0.45, 0.62)
        parts.append((cx + math.cos(a) * rx * d, cy + math.sin(a) * ry * d,
                      rx * rnd.uniform(0.36, 0.5), ry * rnd.uniform(0.36, 0.5)))
    for x, y, a_, b_ in parts:
        blob(lay, int(x), int(y), int(a_), int(b_), base)
    m = lay.a != 255
    if light is not None:
        hi = Layer(255)
        for x, y, a_, b_ in parts:
            if x <= cx + rx * 0.2 and y <= cy + ry * 0.15:
                blob(hi, int(x - a_ * 0.28), int(y - b_ * 0.3), int(a_ * 0.55), int(b_ * 0.5), light)
        hm = (hi.a != 255) & m
        lay.a[hm] = light
        # a dark underside to each lit lump: a short black arc
        for x, y, a_, b_ in parts[1:]:
            if x > cx - rx * 0.1 and y > cy:
                for t in range(-6, 7):
                    px_ = int(x + a_ * 0.8 * math.sin(t / 7))
                    py_ = int(y - b_ * 0.15 + b_ * 0.5 * (1 - abs(t) / 9))
                    if 0 <= px_ < W and 0 <= py_ < H and m[py_, px_] and t % 2 == 0:
                        lay.a[py_, px_] = edge
    if edge is not None:
        outline(lay, edge)
    mm = lay.a != 255
    v.a[mm] = lay.a[mm]
    return mm


def tree(v, cx, base, h, w, seed=1, leaf=GREEN, light=LGREEN, trunk=BROWN):
    """A broadleaf tree: trunk from base up, a crown w wide over the top
    two thirds of h. Returns the crown's mask."""
    tw = max(1, w // 9)
    top = base - h
    lay = Layer(255)
    lay.poly([(cx - tw - 1, base), (cx - tw, base - h // 2), (cx + tw, base - h // 2),
              (cx + tw + 1, base)], trunk)
    lay.line(cx, base - h // 2, cx - w // 5, base - h * 2 // 3, trunk)
    lay.line(cx, base - h // 2, cx + w // 5, base - h * 2 // 3, trunk)
    outline(lay)
    lay.vline(cx + tw, base - h // 2, base - 1, BLACK)
    m = lay.a != 255
    v.a[m] = lay.a[m]
    ry = int(h * 0.36)
    return canopy(v, cx, top + ry, w // 2, ry, seed, leaf, light)


def bush(v, cx, base, w, h, seed=3, leaf=GREEN, light=LGREEN):
    lay = Layer(255)
    mm = canopy(lay, cx, base - h // 2, w // 2, h // 2, seed, leaf, light, lumps=5)
    lay.a[base + 1:, :] = 255
    m = lay.a != 255
    v.a[m] = lay.a[m]
    return m


def grass_tufts(v, seed, n, x1, y1, x2, y2, c=LGREEN, avoid=None):
    """A few calm tufts: three blades each."""
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.randrange(x1, x2), rnd.randrange(y1, y2)
        if avoid is not None and avoid(x, y):
            continue
        v.px(x, y, c)
        v.px(x - 1, y - 1, c)
        v.px(x + 1, y - 1, c)
        v.px(x, y - 2, c)


# ------------------------------------------------------------- building
def stone_wall(v, x1, y1, x2, y2, seed=5, face=LGREY, joint=DGREY, n=None):
    """Stone in one colour with a few course joints and a lit top edge."""
    v.rect(x1, y1, x2, y2, face)
    rnd = random.Random(seed)
    rows = list(range(y1 + 7, y2 - 2, 8))
    for i, y in enumerate(rows):
        x = x1 + rnd.randrange(2, 10)
        while x < x2 - 6:
            ln = rnd.randrange(7, 16)
            if rnd.random() < 0.6:
                v.hline(x, min(x2 - 2, x + ln), y, joint)
                if rnd.random() < 0.5:
                    v.vline(x + rnd.randrange(1, ln), y - 7 if rnd.random() < 0.5 else y,
                            y - 4 if rnd.random() < 0.5 else y + 3, joint)
            x += ln + rnd.randrange(4, 12)


def planks(v, x1, y1, x2, y2, step=6, face=BROWN, joint=BLACK, vertical=True, seed=2):
    v.rect(x1, y1, x2, y2, face)
    rnd = random.Random(seed)
    if vertical:
        for x in range(x1 + step, x2, step):
            v.vline(x, y1, y2, joint)
    else:
        for y in range(y1 + step, y2, step):
            v.hline(x1, x2, y, joint)
            for _ in range(max(1, (x2 - x1) // 40)):
                xx = rnd.randrange(x1 + 2, x2 - 2)
                v.vline(xx, y - step + 1, y - 1, joint)


def window(v, x1, y1, x2, y2, glass=BLACK, frame=WHITE, bars=True):
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    v.rect(x1, y1, x2, y2, frame)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, glass)
    if bars:
        v.vline((x1 + x2) // 2, y1, y2, frame)
        v.hline(x1, x2, (y1 + y2) // 2, frame)


# ---------------------------------------------------------------- wheel
def wheel(lay, cx, cy, rx, ry, a, wood=BROWN, dark=BLACK, iron=DGREY, wet=False):
    """The overshot water wheel seen face on, turned by angle a (radians,
    counter-clockwise). Eight spokes, sixteen buckets: it repeats every 45
    degrees, so a loop of cels over 45 degrees turns for ever."""
    n_sp, n_b = 8, 16
    for y in range(cy - ry - 1, cy + ry + 2):
        for x in range(cx - rx - 1, cx + rx + 2):
            u, w_ = (x - cx) / rx, (y - cy) / ry
            r = math.hypot(u, w_)
            if r > 1.02:
                continue
            th = math.atan2(-w_, u) - a
            c = None
            if r > 0.955:
                c = dark
            elif r > 0.80:
                # the buckets: slanted boards between the two rims
                k = (th + (r - 0.8) * 1.6) % (2 * math.pi / n_b)
                c = dark if k < 0.085 else wood
                if r < 0.835:
                    c = dark
                elif r < 0.865:
                    c = wood
            else:
                # spokes
                sp = (th + math.pi / n_sp) % (2 * math.pi / n_sp) - math.pi / n_sp
                d = abs(r * math.sin(sp))
                if d < 0.052 and r > 0.12:
                    c = wood
                elif d < 0.092 and r > 0.12:
                    c = dark
                if r < 0.20:
                    c = iron
                if 0.16 < r < 0.21:
                    c = dark
                if r < 0.07:
                    c = dark
            if c is not None:
                lay.px(x, y, c)
    if wet:
        for x in range(cx - rx + 2, cx + rx - 1, 3):
            lay.px(x, cy + ry - 1, LCYAN)


def wheel_cels(rx, ry, n=6):
    """n cels over 45 degrees and the offset of the cel's bottom-left corner
    from the wheel's centre: position(obj, cx - rx - 1, cy + ry + 1)."""
    out = []
    box = (80 - rx - 1, 84 - ry - 1, 80 + rx + 1, 84 + ry + 1)
    for i in range(n):
        lay = Layer(255)
        wheel(lay, 80, 84, rx, ry, i * (math.pi / 4) / n)
        out.append(lay2cel(lay, box))
    return out
