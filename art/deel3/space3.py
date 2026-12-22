"""Round 38 polish of the space pictures that were still in the old style:
pic 131 (space above the grey planet: the SCARLET THUNDER leaves, film 31),
pic 132 (warp seen from the side: films 2 and 32) and pic 144 (Gibbonia
from space with her two moons: films 44 and 50).

Behind ON (off until the author approves); sands.space_pic,
flight3.warp_pic and gibbon2.space_pic call in here. The films keep their
paths: 31 flies the ship (view 24 loop 3, 37x20) from (0,140) to the top
right; 2 and 32 hold the ship side-on at y 74..96 (the glow's middle is
y 85) while streaks (view 24 loop 7) rush left at y 62..112; 44 flies the
painted ship from (0,60) to (40,80) and (70,100), 50 a streak from (0,90)
to the top right. Priority stays 4 everywhere (nobody walks here).

The same style as pod4 (its stars, the rust-red Bruise as a cloud): balls
drawn round on screen and lit from the upper left, their surfaces from
smooth fields on the sphere (numpy, per pixel), dither only on the seam
between two colours.
"""
import math
import random

import numpy as np

from agi import *                                   # noqa: F401,F403

ON = True

LIGHT = (-0.62, -0.52, 0.59)          # from the upper left, a bit in front
YY, XX = np.mgrid[0:168, 0:160]
BAYER = np.array(((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5)))
THR = (BAYER[YY % 4, XX % 4] + 0.5) / 16.0


def _norm(v):
    ln = math.sqrt(sum(c * c for c in v))
    return tuple(c / ln for c in v)


def hi(val, t0, t1):
    """True where val is above the seam t0..t1 (ordered dither inside)."""
    return THR < np.clip((val - t0) / float(t1 - t0), 0.0, 1.0)


class Ball:
    """A ball that looks round on screen (ry = 1.67 rx: AGI pixels are
    twice as wide as tall): per-pixel normal, light and the inside mask."""

    def __init__(self, cx, cy, rx, light=LIGHT):
        self.cx, self.cy, self.rx, self.ry = cx, cy, rx, rx * 1.67
        nx = (XX + 0.5 - cx) / rx
        ny = (YY + 0.5 - cy) / self.ry
        self.d2 = nx * nx + ny * ny
        self.inside = self.d2 <= 1.0
        nz = np.sqrt(np.clip(1.0 - self.d2, 0.0, 1.0))
        self.n = (nx, ny, nz)
        L = _norm(light)
        self.L = L
        self.shade = nx * L[0] + ny * L[1] + nz * L[2]
        d = np.sqrt(self.d2)
        self.rim_dir = (nx * L[0] + ny * L[1]) / np.maximum(d, 1e-6)

    def halo(self, v, col, width=1.3, side=0.0):
        """A thin glow of air just outside the ball, on its lit side."""
        d = np.sqrt(self.d2)
        m = (d > 1.0) & (d < 1.0 + width / self.rx) & (self.rim_dir > side)
        v.a[m] = col

    def paint(self, v, col):
        v.a[self.inside] = col[self.inside]


def field3(n_, seed, waves=7, f0=1.6):
    """A smooth field on the unit sphere (about -1..1) at the normals n_:
    waves running in random directions, so land and clouds wrap round the
    ball and crowd together towards the limb as on a real globe."""
    rr = random.Random(seed)
    s = 0.0
    tot = 0.0
    for k in range(waves):
        d = _norm((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, 1)))
        fr = f0 * 3.0 * (1.0 + 0.8 * k)
        a = 1.0 / (1.0 + 0.7 * k)
        s = s + a * np.sin(fr * (d[0] * n_[0] + d[1] * n_[1] + d[2] * n_[2]) + rr.uniform(0, 6.28))
        tot += a
    return s / (tot * 0.62)


def near(mask, r=1):
    """Pixels within r (city-block steps) of mask."""
    m = mask.copy()
    for _ in range(r):
        g = m.copy()
        g[1:, :] |= m[:-1, :]
        g[:-1, :] |= m[1:, :]
        g[:, 1:] |= m[:, :-1]
        g[:, :-1] |= m[:, 1:]
        m = g
    return m


def wisps(b, specs, tilt=0.3):
    """Thin streaks of cloud along circles of latitude, seen on the ball b
    (the axis tilted by tilt): one pixel thick, two in their middle."""
    m = np.zeros((168, 160), bool)
    ct, st = math.cos(tilt), math.sin(tilt)
    for lat, l0, l1 in specs:
        steps = int(abs(l1 - l0) * b.rx * 2) + 2
        for k in range(steps + 1):
            lon = l0 + (l1 - l0) * k / float(steps)
            X = math.cos(lat) * math.sin(lon)
            Y = math.sin(lat)
            Z = math.cos(lat) * math.cos(lon)
            if Z < 0.05:
                continue
            x = int(b.cx + (X * ct - Y * st) * b.rx)
            y = int(b.cy + (X * st + Y * ct) * b.ry)
            for yy in ((y, y + 1) if 0.3 < k / float(steps) < 0.7 else (y,)):
                if 0 <= x < 160 and 0 <= yy < 168:
                    m[yy, x] = True
    return m & b.inside


# ------------------------------------------------------------ pic 131
GREY131 = (24, 160, 44)               # the grey planet: centre, rx


def grey_space_pic():
    """Pic 131: the grey planet as a ball low on the left (they are
    leaving it), the rust-red Bruise high up, stars; the SCARLET THUNDER
    (a view) rises across the planet to the top right."""
    import pod4
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    rnd = random.Random(131)
    pod4.stars(v, rnd, 60, big=3)
    pod4.cloud(v, 30, 34, 36, 40, seed=13, cols=(BROWN, BROWN, RED, LRED))   # far off: no white heart
    b = Ball(*GREY131)
    plains = field3(b.n, 1311, 6, 2.0) > 0.38
    c = np.full((168, 160), LGREY, np.uint8)
    c[plains] = DGREY
    c[(~plains) & (b.d2 > 0.9) & (b.shade > 0.42)] = WHITE       # the bright rim of air
    c[(~plains) & ~hi(b.shade, 0.19, 0.23)] = DGREY
    c[~hi(b.shade, 0.05, 0.085)] = BLACK
    b.paint(v, c)
    b.halo(v, LGREY, 1.2, side=0.3)
    return p


# ------------------------------------------------------------ pic 132
WARP_MID = 85                         # the middle of the ship in films 2 and 32


def warp_pic():
    """Pic 132: warp seen from the side. A blue glow round the ship's path
    (solid, a short dithered seam) and streaks rushing to the left: a
    white head, a bright body, a darker tail; long and bright near the
    path, short and dim far from it, never two side by side."""
    p = Picture()
    v = p.vis
    M = WARP_MID
    dy = np.abs(YY - M)
    v.a[:, :] = np.where(hi(-dy, -16.5, -12.5), BLUE, BLACK)
    rnd = random.Random(1320)
    used = {}
    n = tries = 0
    while n < 92 and tries < 5000:
        tries += 1
        y = int(round(rnd.gauss(M, 40)))
        if not 1 <= y <= 166:
            continue
        d = abs(y - M)
        ln = int(rnd.uniform(14, 56) * max(0.3, 1.2 - d / 75.0))
        x = rnd.randrange(-12, 158)
        x2 = x + ln
        if any(x - 10 < b_ and a_ < x2 + 10 for yy in (y - 1, y, y + 1) for a_, b_ in used.get(yy, [])):
            continue
        used.setdefault(y, []).append((x, x2))
        n += 1
        if d < 14:
            head, body, tail = WHITE, LCYAN, LBLUE
        elif d < 30:
            head, body, tail = WHITE, LBLUE, BLUE
        elif d < 56:
            head, body, tail = (LCYAN, LBLUE, BLUE) if rnd.random() < 0.6 else (LGREY, DGREY, None)
        else:
            head, body, tail = LGREY, DGREY, None
        bend = x + max(2, int(ln * 0.5))
        for xx in range(max(0, x), min(160, x2 + 1)):
            col = head if xx <= x + 1 else body if xx <= bend else tail
            if col is not None:
                v.a[y, xx] = col
    return p


# ------------------------------------------------------------ pic 144
GIB144 = (118, 158, 56)               # Gibbonia: centre, rx (the ship in
                                      # film 44 ends with her nose on the limb)
GLIGHT = (-0.42, -0.4, 0.81)          # more from the front: no night side here
MOONS144 = ((26, 25, 10, "salmon"), (49, 12, 5, "red"))
LAND_SEED, CLOUD_SEED, CLOUD_T, CLOUD_F, CLOUD_K = 1531, 1443, 0.72, 1.8, 4.0
FUZZ_T = 0.4
CLOUD_BREAK = -0.15
# wisps of cloud along the latitudes: (latitude, from, to longitude), radians
WISPS144 = ((-1.08, -0.9, -0.35), (-0.84, -0.25, 0.45), (-0.62, -1.25, -0.75),
            (-0.44, 0.05, 0.62), (-0.27, -0.7, -0.2), (-0.12, 0.15, 0.7),
            (-0.7, 0.35, 0.8), (-0.05, -1.3, -0.95))


def moon(v, cx, cy, rx, kind, seed):
    """A moon lit from the upper left: salmon (LRED, a white shine, red
    craters) or red (RED, a salmon shine, brown craters); a thin shadow
    on the lower right."""
    base, shine, low, pit = ((LRED, WHITE, RED, RED) if kind == "salmon"
                             else (RED, LRED, BROWN, BROWN))
    b = Ball(cx, cy, rx)
    c = np.full((168, 160), base, np.uint8)
    rr = random.Random(seed)
    for _ in range(5 if rx > 6 else 2):
        q = _norm((rr.uniform(-0.6, 0.5), rr.uniform(-0.6, 0.6), 1.0))
        r = rr.uniform(0.16, 0.3)
        m = ((b.n[0] - q[0]) ** 2 + (b.n[1] - q[1]) ** 2 + (b.n[2] - q[2]) ** 2) < r * r
        c[m] = pit
    c[hi(b.shade, 0.965, 0.98)] = shine
    c[~hi(b.shade, 0.22, 0.27)] = low
    c[~hi(b.shade, 0.02, 0.06)] = BLACK
    b.paint(v, c)


def gibbonia_pic():
    """Pic 144: Gibbonia from space: teal seas, pale lagoons round the
    coasts, green land with pink fuzz forests and lakes, pink beaches,
    wisps of white cloud, a teal rim of air. Her two moons high up on the
    left."""
    import pod4
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    rnd = random.Random(144)
    pod4.stars(v, rnd, 70, big=4)
    for k, (mx, my, mr, kind) in enumerate(MOONS144):
        moon(v, mx, my, mr, kind, 1446 + k)
    b = Ball(*GIB144, light=GLIGHT)
    land = (field3(b.n, LAND_SEED, 6, 0.95) > 0.18) & b.inside
    coast = land & near(~land & b.inside, 1)
    lakes = land & ~near(~land, 2) & (field3(b.n, 1447, 4, 3.2) > 0.75)
    fuzz = land & ~coast & (field3(b.n, 1442, 5, 2.2) > FUZZ_T)
    nx, ny, nz = b.n
    cf = field3((nx * 0.6, ny * CLOUD_K, nz * 0.6), CLOUD_SEED, 5, CLOUD_F)
    clouds = b.inside & hi(cf, CLOUD_T, CLOUD_T + 0.08)      # soft, dithered edges
    if CLOUD_BREAK is not None:                              # broken into patches
        clouds &= field3(b.n, 1448, 4, 3.0) > CLOUD_BREAK
    shallow = ~land & near(land, 2)
    day = hi(b.shade, 0.2, 0.24)
    c = np.full((168, 160), CYAN, np.uint8)
    c[shallow] = LCYAN
    c[land] = np.where(hi(b.shade, 0.55, 0.59), LGREEN, GREEN)[land]
    c[fuzz] = np.where(hi(b.shade, 0.66, 0.7), LMAGENTA, MAGENTA)[fuzz]
    c[lakes] = CYAN
    c[coast] = LMAGENTA                              # pink sand
    dusk = ~day
    c[dusk & ~land] = BLUE
    c[dusk & land] = GREEN
    c[dusk & fuzz] = MAGENTA
    c[(b.d2 > 0.94) & (b.shade > 0.3)] = LCYAN       # the teal air at the limb
    c[clouds] = np.where(day, WHITE, LGREY)[clouds]
    b.paint(v, c)
    b.halo(v, LCYAN, 1.3, side=0.05)
    return p


# ------------------------------------------------------------- pic 34
BLV = True                            # Blistervale from space
BLV34 = (92, 138, 52)                 # centre, rx (film 32's little ship ends at (96,118))
BLIGHT = (-0.56, -0.42, 0.71)
BMOON = (136, 22, 8)
WISPS34 = ((-0.95, -1.0, -0.2), (-0.7, -0.5, 0.5), (-0.5, -1.3, -0.6), (-0.3, -0.3, 0.4),
           (-0.12, -1.2, -0.5), (0.08, -0.8, 0.0), (0.28, -1.3, -0.7), (-0.82, 0.1, 0.7))


def crescent_moon(v, cx, cy, rx):
    """The big pale moon as a thin crescent, lit from behind on the left."""
    b = Ball(cx, cy, rx, light=(-0.93, -0.3, -0.2))
    c = np.full((168, 160), BLACK, np.uint8)
    c[hi(b.shade, 0.05, 0.12)] = LGREY
    c[hi(b.shade, 0.3, 0.36)] = WHITE
    m = b.inside & (c != BLACK)
    v.a[m] = c[m]


def blistervale_pic():
    """Pic 34: Blistervale from space: dark rock, teal lakes with pale
    shallows, green marsh along the shores, bands of poison-yellow cloud,
    a glowing green rim of air; on the night side the purple lights of
    the towns along the coasts. Her crescent moon high on the right."""
    import pod4
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    rnd = random.Random(34)
    pod4.stars(v, rnd, 70, big=4)
    crescent_moon(v, *BMOON)
    b = Ball(*BLV34, light=BLIGHT)
    land = (field3(b.n, 3411, 6, 2.3) < 0.3) & b.inside
    sea = ~land & b.inside
    coast = land & near(sea, 1)
    marsh = land & near(sea, 2) & ~coast
    high = land & ~near(sea, 3) & (field3(b.n, 3415, 5, 4.2) > 0.4)
    shallow = sea & near(land, 1)
    clouds = wisps(b, WISPS34, tilt=0.25)
    day = hi(b.shade, 0.24, 0.3)
    c = np.full((168, 160), CYAN, np.uint8)
    c[shallow] = LCYAN
    c[land] = DGREY
    c[marsh] = GREEN
    c[coast] = GREEN
    c[high] = np.where(hi(b.shade, 0.6, 0.65), LGREY, DGREY)[high]
    c[clouds] = np.where(hi(b.shade, 0.5, 0.55), YELLOW, LGREEN)[clouds]
    c[(b.d2 > 0.95) & (b.shade > 0.3)] = LGREEN      # the green air at the limb
    # dusk: the water goes dark blue, the rock stays; then the night:
    # black land and water, the towns' purple lights along the shores
    dusk = ~day
    c[dusk & sea] = BLUE
    c[dusk & shallow] = CYAN
    c[dusk & clouds] = GREEN
    night = ~hi(b.shade, 0.06, 0.12)
    c[night] = BLACK
    c[night & sea & hi(b.shade, -0.1, 0.06)] = BLUE
    hub = land & (field3(b.n, 3416, 4, 6.0) > 0.7)
    towns = night & b.inside & ((coast & (((XX * 3 + YY * 5) % 4) == 0))
                                | (hub & (((XX * 5 + YY * 3) % 7) < 2)))
    c[towns] = LMAGENTA
    c[towns & (((XX + YY) % 3) == 0)] = MAGENTA
    c[night & (b.d2 > 0.96)] = GREEN                 # the air still glows on the dark limb
    b.paint(v, c)
    b.halo(v, LGREEN, 1.5, side=0.1)
    return p
