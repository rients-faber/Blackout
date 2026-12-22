"""GGW 3, v0.31: a toolkit for GIBBONIA's third look (the author: "too
dull and too neat: round trees and perfectly straight rows; it's the
finale, it must be more beautiful than beautiful: get the utmost out of
AGI").

Organic shapes instead of balls and rows: lumpy canopies made of many
overlapping lumps (each lit on its own, dark seams where one lies behind
another), trunks that curve and taper along a bezier, drooping palm
fronds, jellyfish trees with hanging tendrils, spiral fern-trees, floating
rock islands with waterfalls, layered far coasts in hazy blues, sky
gradients in ordered (Bayer) dither: clean patterns, no random speckle.

AGI pixels are twice as wide as tall: a round lump on screen has
ry = about 1.8 x rx.
"""

import math
import random

import numpy as np

from agi import *                                    # noqa: F401,F403

W, H = 160, 168
YY, XX = np.mgrid[0:H, 0:W]

BAYER4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0 + 1 / 32.0


def bayer(x, y):
    return BAYER4[y % 4, x % 4]


def dith(level, x, y):
    """True where a pixel of a level 0..1 is 'on' in a 4x4 ordered dither."""
    return level > BAYER4[y % 4, x % 4]


# ------------------------------------------------------------------ basics
def put(v, m, c):
    """Fill a mask with one colour."""
    v.a[m] = c


def outline(v, m, c=BLACK, inner=False):
    """A 1-px outline round a mask (outside it, or on its edge if inner)."""
    pad = np.pad(m, 1)
    nb = pad[:-2, 1:-1] | pad[2:, 1:-1] | pad[1:-1, :-2] | pad[1:-1, 2:]
    allnb = pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:]
    if inner:
        e = m & ~allnb
    else:
        e = nb & ~m
    v.a[e] = c
    return e


def ell(cx, cy, rx, ry):
    return ((XX - cx) / max(rx, 0.5)) ** 2 + ((YY - cy) / max(ry, 0.5)) ** 2 <= 1.0


SOFT = 0.35


def ramp(v, m, level, cols, soft=None):
    """Paint mask m from a per-pixel level array (0 dark .. 1 light) with a
    list of colours dark -> light; dithered only in a narrow band (soft)
    where one colour turns into the next: clean areas, no noise."""
    if soft is None:
        soft = SOFT
    n = len(cols) - 1
    lv = np.clip(level, 0, 0.9999) * n
    i = np.floor(lv).astype(int)
    f = lv - i
    f = np.clip((f - 0.5) / max(soft, 0.01) + 0.5, 0, 1)
    b = BAYER4[YY % 4, XX % 4]
    idx = np.where(f > b, i + 1, i)
    idx = np.clip(idx, 0, n)
    pal = np.array(cols)
    v.a[m] = pal[idx[m]]


def sky(v, y1, y2, cols, ys=None, soft=0.6):
    """A vertical gradient from cols[0] at y1 to cols[-1] at y2."""
    m = (YY >= y1) & (YY <= y2)
    lev = (YY - y1) / max(1, y2 - y1)
    if ys is not None:                       # uneven band positions
        lev = np.interp(YY, ys, np.linspace(0, 1, len(ys)))
    ramp(v, m, lev, cols, soft)


# ----------------------------------------------------------------- lumps
def lumps(v, blobs, cols, ol=BLACK, light=(-0.55, -0.8), seam=True, rim=None, clip=None):
    """A lumpy mass from many ellipses blobs = [(cx, cy, rx, ry), ...].
    Each pixel belongs to the lump nearest the viewer (the highest dome);
    every lump is lit on its own; a dark seam where a lump lies over
    another. cols dark -> light. Returns the mask."""
    best = np.full((H, W), -9.0)
    own = np.full((H, W), -1)
    lev = np.zeros((H, W))
    lx, ly = light
    for k, (cx, cy, rx, ry) in enumerate(blobs):
        nx = (XX - cx) / max(rx, 0.5)
        ny = (YY - cy) / max(ry, 0.5)
        d2 = nx * nx + ny * ny
        inside = d2 <= 1.0
        z = np.sqrt(np.clip(1 - d2, 0, 1)) * ry + (cy + ry) * 0.35   # lower lumps are nearer
        take = inside & (z > best)
        best[take] = z[take]
        own[take] = k
        nz = np.sqrt(np.clip(1 - d2, 0, 1))
        l = 0.45 + 0.8 * (lx * nx + ly * ny) + 0.3 * nz - 0.15
        lev[take] = l[take]
    m = own >= 0
    if clip is not None:
        m &= clip
    ramp(v, m, lev, cols)
    if seam:
        pad = np.pad(own, 1, constant_values=-1)
        padb = np.pad(best, 1, constant_values=-9)
        e = np.zeros((H, W), bool)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            o2 = pad[1 + dy:H + 1 + dy, 1 + dx:W + 1 + dx]
            b2 = padb[1 + dy:H + 1 + dy, 1 + dx:W + 1 + dx]
            e |= (o2 >= 0) & (o2 != own) & (b2 > best + 0.5)
        v.a[e & m] = cols[0]
    if rim is not None:                       # a light rim along the top
        pad = np.pad(m, 1)
        top = m & ~pad[0:H, 1:W + 1]
        v.a[top] = rim
    if ol is not None:
        outline(v, m, ol)
    return m


def canopy(rnd, cx, cy, rx, ry, n=9, lump=0.45, flat=0.0):
    """Blobs for a lumpy tree crown roughly filling an ellipse; flat > 0
    flattens the bottom."""
    out = [(cx, cy, rx * 0.62, ry * 0.62)]
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(0.35, 0.8)
        bx = cx + math.cos(a) * rx * d
        by = cy + math.sin(a) * ry * d * (1 - flat * (math.sin(a) > 0))
        s = rnd.uniform(lump * 0.7, lump * 1.2)
        out.append((bx, by, rx * s, ry * s))
    return out


# ----------------------------------------------------------------- trunks
def bez(pts, n=60):
    """Points along a bezier through control points pts."""
    out = []
    k = len(pts) - 1
    for i in range(n + 1):
        t = i / n
        x = y = 0.0
        for j, (px, py) in enumerate(pts):
            c = math.comb(k, j) * (t ** j) * ((1 - t) ** (k - j))
            x += c * px
            y += c * py
        out.append((x, y))
    return out


def trunk(v, pts, w0, w1, cols, ol=BLACK, rings=0, ring_c=None, n=80):
    """A curving, tapering trunk along a bezier (w0 at the foot, w1 at the
    top, half-widths in pixels); lit from the left; optional rings.
    Returns the mask."""
    path = bez(pts, n)
    m = np.zeros((H, W), bool)
    off = np.full((H, W), 9.0)
    tpar = np.zeros((H, W))
    for i, (x, y) in enumerate(path):
        t = i / n
        w = w0 + (w1 - w0) * t
        d = (XX - x) / max(w, 0.5)
        dy = np.abs(YY - y)
        hit = (np.abs(d) <= 1.0) & (dy <= 1.0)
        closer = hit & (np.abs(d) < np.abs(off))
        off[closer] = d[closer]
        tpar[closer] = t
        m |= hit
    lev = 0.62 - 0.55 * off
    lev = np.where(off < -0.45, lev + 0.25, lev)
    ramp(v, m, lev, cols)
    if rings and ring_c is not None:
        rm = m & (np.floor(tpar * rings * 2) % 2 == 0) & (np.abs(off) < 0.95)
        rr = m & (np.abs(np.diff(np.floor(tpar * rings), axis=0, prepend=0)) > 0)
        v.a[rr] = ring_c
    if ol is not None:
        outline(v, m, ol)
    return m, path


def curve(v, pts, c, n=None, w=0):
    """A thin curve (w = extra half-width in x)."""
    if n is None:
        n = int(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])) * 2) + 4
    path = bez(pts, n)
    for x, y in path:
        for dx in range(-w, w + 1):
            v.px(int(round(x)) + dx, int(round(y)), c)
    return path


# --------------------------------------------------------- the vegetation
def frond(v, x, y, ang, ln, droop, cols=(GREEN, LGREEN), ol=BLACK, leaf=4):
    """A drooping palm frond from (x, y) at angle ang (0 = right, screen
    aspect corrected), with leaflets hanging from it."""
    pts = []
    for i in range(ln + 1):
        t = i / ln
        px = x + math.cos(ang) * i * 1.0
        py = y + math.sin(ang) * i * 0.55 + droop * t * t * ln * 0.5
        pts.append((px, py))
    for i, (px, py) in enumerate(pts):
        t = i / ln
        ll = int(leaf * (1 - abs(t - 0.45) * 1.3)) + 1
        if i % 2 == 0 and i > 1:
            for k in range(ll):
                v.px(int(px + (k * 0.4 if math.cos(ang) > 0 else -k * 0.4)), int(py) + 1 + k, ol)
                v.px(int(px + (k * 0.4 if math.cos(ang) > 0 else -k * 0.4)) + (1 if math.cos(ang) > 0 else -1),
                     int(py) + 1 + k, cols[0] if k > ll // 2 else cols[1])
    for px, py in pts:
        v.px(int(px), int(py) - 1, ol)
        v.px(int(px), int(py), cols[1])
        v.px(int(px), int(py) + 1, ol)


def leaf(v, x, y, ang, ln, droop, w=3.0, cols=(GREEN, LGREEN), ol=BLACK, notch=3, light=None):
    """A broad drooping palm leaf: a tapered blade along a curve, light on
    top, dark underneath, notched along its lower edge, a midrib."""
    lay = Layer(255)
    c = math.cos(ang)
    pts = []
    for i in range(ln + 1):
        t = i / ln
        px = x + c * i
        py = y + math.sin(ang) * i * 0.55 + droop * t * t * ln * 0.45
        pts.append((px, py, t))
    for px, py, t in pts:
        ww = w * math.sin(min(1.0, t * 1.15) * math.pi) ** 0.7 + 0.5
        up = int(round(ww * 0.6))
        dn = int(round(ww))
        xi = int(round(px))
        notch_here = notch and (xi % notch == 0) and 0.15 < t < 0.95
        for yy in range(int(round(py)) - up, int(round(py)) + dn + 1 - (1 if notch_here else 0)):
            lay.px(xi, yy, 2 if yy <= int(round(py)) else 1)
    m = lay.a != 255
    v.a[m & (lay.a == 2)] = cols[1]
    v.a[m & (lay.a == 1)] = cols[0]
    for px, py, t in pts[1:-2]:
        v.px(int(round(px)), int(round(py)), cols[0] if light is None else light)
    if ol is not None:
        outline(v, m, ol)
    return m


def palm(v, rnd, x, base, h, lean, crown_c=(GREEN, LGREEN), trunk_c=(BROWN, RED, LRED), n=7,
         size=1.0, fruit=None):
    """A bulb palm: a ringed trunk curving over, a crown of drooping fronds,
    glowing fruit in the crown."""
    top = (x + lean, base - h)
    m, path = trunk(v, [(x, base), (x + lean * 0.1, base - h * 0.5), top], 3 * size, 1.5 * size,
                    list(trunk_c), rings=int(h / 5), ring_c=BLACK)
    tx, ty = top
    order = sorted(range(n), key=lambda i: abs(i - (n - 1) / 2), reverse=False)
    for i in order:
        a = math.pi * (0.92 + 1.16 * i / (n - 1)) + rnd.uniform(-0.08, 0.08)
        leaf(v, tx, ty, a, int(rnd.uniform(14, 20) * size), rnd.uniform(1.0, 1.6), 3.0 * size, crown_c)
    v.ellipse(int(tx), int(ty), int(2 * size) + 1, int(2 * size), BLACK)
    v.ellipse(int(tx), int(ty), int(2 * size), int(2 * size) - 1, crown_c[0])
    if fruit:
        for dx in (-2, 1, 3):
            v.px(int(tx + dx * size), int(ty + 2 * size), BLACK)
            v.px(int(tx + dx * size), int(ty + 3 * size), fruit)
    return m


def jelly(v, rnd, cx, base, h, r, cols=(MAGENTA, LMAGENTA, WHITE), tend=LMAGENTA, glow=YELLOW,
          stem_c=(BLUE, MAGENTA, LMAGENTA), bend=0):
    """A jellyfish tree: a slender curving stem, a domed cap with a frilly
    rim and long hanging tendrils with glowing tips."""
    top = (cx + bend, base - h)
    trunk(v, [(cx, base), (cx - bend * 0.6, base - h * 0.5), top], 1.6, 1.0, list(stem_c))
    tx, ty = top
    ry = r * 1.0
    rx = r * 0.95
    # tendrils first (behind the cap)
    for i in range(-int(rx) + 1, int(rx), 2):
        ln = int(h * rnd.uniform(0.35, 0.7))
        x0 = tx + i
        sway = rnd.uniform(-2, 2)
        pts = [(x0, ty + 1), (x0 + sway, ty + ln * 0.5), (x0 - sway * 0.5, ty + ln)]
        path = curve(v, pts, tend)
        ex, ey = path[-1]
        v.px(int(ex), int(ey) + 1, glow)
    m = ell(tx, ty + 1, rx, ry * 1.3) & (YY <= ty + 1)
    lev = 0.5 + 0.5 * (-(XX - tx) / rx * 0.55 - (YY - ty) / (ry * 1.3) * 0.9)
    ramp(v, m, lev, list(cols))
    outline(v, m, BLACK)
    for i in range(int(-rx), int(rx) + 1):       # the frilly rim
        y = int(ty + 1 + (1 if (i // 2) % 2 else 0))
        v.px(int(tx + i), y, BLACK)
        v.px(int(tx + i), y - 1, cols[0])
    for k in range(3):                           # spots
        a = rnd.uniform(0.2, 0.8) * math.pi
        sx = int(tx + math.cos(a) * rx * 0.6)
        sy = int(ty - math.sin(a) * ry * 1.6 * 0.55)
        v.px(sx, sy, WHITE)
    return m


def tube(v, path, w0, w1, cols, ol=BLACK):
    """A tapering tube along an explicit list of points (lit from the
    upper left). Returns the mask."""
    n = len(path) - 1
    m = np.zeros((H, W), bool)
    lev = np.zeros((H, W))
    best = np.full((H, W), 9.0)
    for i, (x, y) in enumerate(path):
        t = i / max(1, n)
        w = w0 + (w1 - w0) * t
        if i < n:
            tx, ty = path[i + 1][0] - x, path[i + 1][1] - y
        else:
            tx, ty = x - path[i - 1][0], y - path[i - 1][1]
        ln = math.hypot(tx, ty * 1.8) or 1
        nx, ny = -ty * 1.8 / ln, tx / ln                 # the normal (aspect corrected)
        dx = (XX - x) / max(w, 0.5)
        dy = (YY - y) / max(w * 1.8, 0.9)
        d2 = dx * dx + dy * dy
        hit = d2 <= 1.0
        closer = hit & (d2 < best)
        best[closer] = d2[closer]
        side = dx * nx + dy * ny
        lv = 0.55 + 0.45 * (-dx * 0.7 - dy * 0.5)
        lev[closer] = lv[closer]
        m |= hit
    ramp(v, m, lev, list(cols))
    if ol is not None:
        outline(v, m, ol)
    return m


def spiral(v, cx, base, h, r, c=LGREEN, d=GREEN, stem=GREEN, flip=False, w=2.2):
    """A fiddlehead tree: a curving stem that rolls up into a spiral,
    tapering to a point, with little leaves along it."""
    s = -1 if flip else 1
    stem_p = bez([(cx, base), (cx + s * 3, base - h * 0.45), (cx - s * 3, base - h * 0.85),
                  (cx, base - h)], 40)
    ox = cx + s * r * 0.6
    oy = base - h
    curl = []
    n = 60
    for i in range(1, n + 1):
        t = i / n
        a = math.pi + s * t * 2.4 * math.pi
        rr = r * (1 - t * 0.8)
        curl.append((ox + math.cos(a) * rr * 0.6 * s, oy + math.sin(a) * rr * -1))
    path = stem_p + curl
    tube(v, path, w, 0.6, [d, stem, c])
    for k in range(6):                                  # leaflets along the stem
        x, y = stem_p[8 + k * 5]
        sd = 1 if k % 2 else -1
        v.px(int(x) + sd * 2, int(y), BLACK)
        v.px(int(x) + sd * 3, int(y) - 1, BLACK)
        v.px(int(x) + sd * 2, int(y) - 1, c)
    return path


def bell(v, x, y, c=LCYAN, d=CYAN, glow=WHITE):
    """A glowing bell flower hanging down (7 wide, 6 tall)."""
    m = ell(x, y + 3, 2.6, 3.4) & (YY <= y + 4)
    m |= (YY == y + 5) & (np.abs(XX - x) <= 3)
    put(v, m, c)
    put(v, m & (XX > x), d)
    put(v, m & (YY == y + 5), d)
    outline(v, m, BLACK)
    v.px(x, y + 6, glow)
    v.px(x, y + 7, YELLOW)
    v.px(x - 1, y + 2, WHITE)


def bush(v, rnd, cx, base, rx, ry, cols=(MAGENTA, MAGENTA, LMAGENTA, LMAGENTA, WHITE), n=14,
         dots=(WHITE, YELLOW), clipb=True):
    """A lumpy bush of many small lumps, flat at the bottom, with a few
    flowers on it."""
    bl = []
    for i in range(n):
        a = rnd.uniform(math.pi, 2 * math.pi) if i % 3 else rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(0.2, 0.75)
        bx = cx + math.cos(a) * rx * d
        by = base - ry * 0.55 + math.sin(a) * ry * d
        s = rnd.uniform(0.3, 0.45)
        bl.append((bx, by, rx * s, ry * s * 1.1))
    m = lumps(v, bl, list(cols), clip=(YY <= base) if clipb else None)
    for _ in range(max(2, int(rx * ry / 12))):
        ys, xs = np.nonzero(m)
        k = rnd.randrange(len(ys))
        if dots:
            v.px(xs[k], ys[k], rnd.choice(dots))
    return m


def flowerbed(v, rnd, x1, x2, y1, y2, cols, n):
    for _ in range(n):
        x = rnd.randrange(x1, x2)
        y = rnd.randrange(y1, y2)
        c = rnd.choice(cols)
        v.px(x, y - 1, BLACK if rnd.random() < 0.3 else c)
        v.px(x, y, c)
        v.px(x - 1, y + 1, GREEN)
        v.px(x + 1, y + 1, GREEN)


def grass_tufts(v, rnd, x1, x2, y1, y2, n, c=GREEN, l=LGREEN):
    for _ in range(n):
        x = rnd.randrange(x1, x2)
        y = rnd.randrange(y1, y2)
        hh = 2 + (y - y1) * 3 // max(1, y2 - y1)
        v.line(x, y, x - 1, y - hh, c)
        v.line(x + 1, y, x + 2, y - hh + 1, c)
        v.px(x, y - hh + 1, l)


def fern(v, x, base, h, c=GREEN, l=LGREEN, flip=False):
    """A fan of arching fern leaves from one point."""
    for i, a in enumerate((-2.6, -2.2, -1.75, -1.35, -0.9, -0.5)):
        aa = a if not flip else -math.pi - a
        ln = h * (0.7 + 0.3 * math.sin(i * 1.3 + 1))
        ex = x + math.cos(aa) * ln * 1.1
        ey = base + math.sin(aa) * ln * 0.6
        mx = x + math.cos(aa) * ln * 0.6
        my = base + math.sin(aa) * ln * 0.8 - 2
        p = bez([(x, base), (mx, my), (ex, ey + ln * 0.25)], int(ln * 2) + 4)
        for j, (px, py) in enumerate(p):
            v.px(int(px), int(py), BLACK)
            if j % 3 == 0 and 2 < j < len(p) - 2:
                v.px(int(px) - 1, int(py) + 1, l)
                v.px(int(px) + 1, int(py) + 1, l)
        for j, (px, py) in enumerate(p[1:-1]):
            v.px(int(px), int(py) - 1, c if j % 2 else l)


# ------------------------------------------------------------- rock, water
def rock_mass(v, poly_pts, cols=(BROWN, RED, LRED), strata=RED, ol=BLACK, rnd=None):
    """A rock from a polygon, lit from the left with ledges (strata)."""
    lay = Layer(255)
    lay.poly([(int(x), int(y)) for x, y in poly_pts], 1)
    m = lay.a == 1
    xs = np.where(m, XX, np.nan)
    left = np.nanmin(np.where(m, XX, 999), axis=1, keepdims=True)
    right = np.nanmax(np.where(m, XX, -1), axis=1, keepdims=True)
    t = (XX - left) / np.maximum(1, right - left)
    lev = 0.95 - t * 0.95
    ramp(v, m, lev, list(cols))
    if rnd is not None:
        ys = np.nonzero(m.any(axis=1))[0]
        if len(ys):
            for _ in range(max(2, len(ys) // 5)):
                y = rnd.randrange(ys.min() + 2, ys.max() + 1)
                cols_ = np.nonzero(m[y])[0]
                if len(cols_) > 4:
                    runs = np.split(cols_, np.nonzero(np.diff(cols_) > 1)[0] + 1)
                    run = runs[rnd.randrange(len(runs))]
                    if len(run) < 5:
                        continue
                    a, b = run.min(), run.max()
                    s = rnd.randrange(a, max(a + 1, (a + b) // 2))
                    e = rnd.randrange(s + 2, b + 1)
                    for xx in range(s, e + 1):
                        if m[y, xx]:
                            v.px(xx, y, strata)
                        if m[y - 1, xx] and xx > s:
                            v.px(xx, y - 1, cols[2] if s < (a + b) // 2 else cols[1])
    if ol is not None:
        outline(v, m, ol)
    return m


def float_isle(v, rnd, cx, top, w, depth, grass=(GREEN, LGREEN), fall=True, trees=None):
    """A floating rock island: a grassy top, a rock cone underneath with
    strata, roots and vines hanging, a waterfall pouring off one side."""
    pts = [(cx - w, top)]
    n = 9
    for i in range(1, n):
        t = i / n
        x = cx + w - 2 * w * t
        pts.append((x, top))
    pts = [(cx - w, top), (cx + w, top)]
    for i in range(1, 8):
        t = i / 8
        x = cx + w - 2 * w * t
        y = top + depth * math.sin(t * math.pi) ** 0.7 * (1 if abs(t - 0.5) > 0.12 else 1.15) \
            + rnd.uniform(-1.5, 1.5)
        pts.insert(-0 if False else len(pts), (x, y))
    rm = rock_mass(v, pts, rnd=rnd)
    # grass cap
    g = ell(cx, top, w + 1, 3) & (YY <= top + 1)
    put(v, g, grass[1])
    put(v, g & (YY == top + 1), grass[0])
    outline(v, g, BLACK)
    # hanging vines / roots
    for _ in range(int(w / 2)):
        x0 = rnd.uniform(cx - w + 2, cx + w - 2)
        ln = rnd.uniform(3, depth * 0.9)
        curve(v, [(x0, top + 2), (x0 + rnd.uniform(-2, 2), top + 2 + ln * 0.6), (x0 + rnd.uniform(-1, 1), top + 2 + ln)],
              GREEN if rnd.random() < 0.6 else BROWN)
    if fall:
        fx = int(cx + w * 0.55)
        return rm, (fx, top)
    return rm, None


def waterfall(v, x, y1, y2, w=2, c=WHITE, l=LCYAN, mist=True, rnd=None):
    for y in range(y1, y2 + 1):
        for dx in range(-w, w + 1):
            k = (y * 2 + dx * 3) % 5
            v.px(x + dx, y, c if k < 3 else l)
        v.px(x - w - 1, y, LCYAN if (y % 3) else WHITE)
    if mist:
        for i in range(4):
            v.ellipse(x - 3 + i * 2, y2 + 1, 3, 1, WHITE)


def far_coast(v, y, amp, c, seed, x1=0, x2=W - 1, f=(17.0, 6.1, 2.3), top=None):
    """A far coastline silhouette (flat colour, a lighter top line)."""
    for x in range(x1, x2 + 1):
        h = amp * (0.6 + 0.4 * math.sin(x / f[0] + seed) + 0.25 * math.sin(x / f[1] + seed * 2.1)
                   + 0.1 * math.sin(x / f[2] + seed * 3))
        h = max(0, int(h))
        v.vline(x, y - h, y, c)
        if top is not None:
            v.px(x, y - h, top)


def water_body(v, y1, y2, cols=(BLUE, CYAN, LCYAN), rnd=None, glints=True):
    """Water: darker in front, lighter at the horizon (dithered), with
    horizontal ripple dashes."""
    m = (YY >= y1) & (YY <= y2)
    lev = 1.0 - (YY - y1) / max(1, y2 - y1) * 0.85
    ramp(v, m, lev, list(cols))
    if rnd is not None:
        for _ in range((y2 - y1) * 3):
            y = rnd.randrange(y1 + 1, y2 + 1)
            x = rnd.randrange(W)
            ln = 1 + (y - y1) // 6
            v.hline(x, x + ln, y, cols[-1] if rnd.random() < 0.6 else WHITE if glints else cols[-1])


DARKER = {LGREEN: GREEN, GREEN: GREEN, LRED: RED, RED: BROWN, BROWN: BROWN, WHITE: LCYAN,
          YELLOW: LRED, LMAGENTA: MAGENTA, MAGENTA: MAGENTA, LBLUE: BLUE, BLACK: BLUE,
          LGREY: LBLUE, DGREY: BLUE, LCYAN: LCYAN, CYAN: CYAN, BLUE: BLUE}


def reflect(v, src_top, line, y2, skip=(LCYAN, CYAN, WHITE, LBLUE), dark=None, wob=1, x1=0, x2=W - 1,
            gap=4):
    """Mirror everything above the waterline into the water below it,
    darkened, broken into ripple rows with a slight wobble."""
    src = v.a.copy()
    dk = dict(DARKER)
    if dark:
        dk.update(dark)
    for y in range(line, y2 + 1):
        d = y - line
        sy = line - 1 - d
        if sy < src_top:
            break
        if gap and (y + d // 3) % gap == gap - 1:
            continue
        sh = int(round(wob * math.sin(y * 1.1)))
        for x in range(x1, x2 + 1):
            c = src[sy, x]
            if c in skip:
                continue
            xx = x + sh
            if 0 <= xx < W:
                v.px(xx, y, dk.get(c, c))


def ripple_band(v, y, c=WHITE, l=LCYAN):
    for x in range(W):
        yy = y + int(round(1.0 * math.sin(x / 5.0) + 0.6 * math.sin(x / 2.3)))
        v.px(x, yy, c)
        if x % 4:
            v.px(x, yy + 1, l)


def stars(v, rnd, n, y2=60, cols=(WHITE, LCYAN, YELLOW)):
    for _ in range(n):
        v.px(rnd.randrange(W), rnd.randrange(0, y2), rnd.choice(cols))


def solid(p, draw, pri):
    lay = Layer(255)
    draw(lay)
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    p.pri.a[m] = pri
    return m


def preview(pics, path, keys, cols=2, scale=2):
    from PIL import Image
    ims = [render(pics[k].vis.a, scale) for k in keys]
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (w * cols + 8 * (cols - 1), (h + 8) * rows), (40, 40, 40))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * (w + 8), (i // cols) * (h + 8)))
    sheet.save(path)


def show(p, path, scale=4):
    """Preview as on a 4:3 screen (rows 1.2 x taller than the doubled
    pixels are wide)."""
    from PIL import Image
    im = render(p.vis.a, scale)
    im.resize((im.width, int(im.height * 1.2)), Image.NEAREST).save(path)


def bands(v, y1, y2, stops, trans=3, x1=0, x2=W - 1):
    """Horizontal colour bands [(y_start, colour), ...] between y1 and y2,
    with a short ordered-dither transition (trans rows) at each change."""
    for y in range(y1, y2 + 1):
        c = stops[0][1]
        nxt = None
        for k, (ys, cc) in enumerate(stops):
            if y >= ys:
                c = cc
                nxt = stops[k + 1] if k + 1 < len(stops) else None
        for x in range(x1, x2 + 1):
            cc = c
            if nxt is not None and y > nxt[0] - trans - 1:
                lvl = (y - (nxt[0] - trans - 1)) / (trans + 1)
                if dith(lvl, x, y):
                    cc = nxt[1]
            v.a[y, x] = cc


def shadow(v, cx, cy, rx, ry, on=(LGREEN,), c=GREEN, lvl=0.6):
    """A soft cast shadow (dithered ellipse) on the ground colours 'on'."""
    m = ell(cx, cy, rx, ry)
    for y, x in zip(*np.nonzero(m)):
        d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
        if v.a[y, x] in on and dith(lvl * (1.3 - d), x, y):
            v.a[y, x] = c


def meadow3(v, y1, y2, rnd, back=GREEN, mid=LGREEN, front=GREEN):
    """Grass: dark at the far edge, sunlit in the middle, darker again at
    the front; sunny patches and tufts."""
    bands(v, y1, y2, [(y1, back), (y1 + 6, mid), (y2 - 18, front)], trans=6)
    for _ in range(6):
        cx, cy = rnd.randrange(W), rnd.randrange(y1 + 10, y2 - 10)
        m = ell(cx, cy, rnd.randrange(8, 20), rnd.randrange(2, 5))
        for y, x in zip(*np.nonzero(m)):
            if v.a[y, x] == front and dith(0.7, x, y):
                v.a[y, x] = mid


def dune_grass(v, x, base, n=5, c=LMAGENTA, d=MAGENTA, h=6):
    """A tuft of pink dune grass: thin arching blades."""
    for i in range(n):
        dx = (i - n // 2) * 1.2
        hh = h * (1 - abs(i - n // 2) / (n + 1))
        bend = dx * 0.7
        curve(v, [(x + dx * 0.4, base), (x + dx * 0.6, base - hh * 0.6), (x + dx * 0.4 + bend, base - hh)],
              d if i % 2 else c)
    v.hline(int(x - n // 2), int(x + n // 2), base, d)
