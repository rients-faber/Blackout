"""Round 38 polish of the escape pod and the space around it: pics 17,
117, 217 (the cabin through the open hatch), 18 (the pod ejected), 118
(the asteroids) and 19 (the fall to the grey planet).

Behind ON (off until the author approves). pod3 and bruise call in here;
every spot stays where it was: the cabin keeps pod3's geometry (CAB,
HATCH, BACK, BACKC, ring()), so the crew in 117/217 and view 19 (the junk
at (48,132), the seat at (69,121)) stand where they stood, and all these
pictures keep priority 4 everywhere (nobody walks here).

The cabin: depth and angle are worked out per pixel (the tube is a stack
of rings from the hatch to the back wall), so the padding, the ribs, the
light strip and the floor plates are clean lines instead of over-drawn
rings. The closet wall around the hatch is clean grey plate with rivets
and a few rust runs (no specks). Space: the rust-red Bruise as one cloud
(cloud(): a few soft blobs in BRUISE_COLS, dither only on the seams), the
grey planet in calm grey patches under a clean bright rim (no bands, no
haze dots), faceted rocks lit from the upper left, kept clear of the pod's
path in 118.
"""
import math
import random

from agi import *                                   # noqa: F401,F403

ON = True


def dith(x, y, f):
    m = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))
    return m[y % 4][x % 4] < f * 16


# ------------------------------------------------------------- the cabin
def _depth(x, y):
    """(t, ang) of the tube wall seen at pixel (x, y): t from 0 (the hatch)
    to 1 (the back wall), ang in degrees (0 right, 90 down); None outside
    the hatch opening, 'back' on the back wall."""
    import pod3
    px, py = x + 0.5, y + 0.5

    def f(t):
        cx, cy, rx, ry = pod3.ring(t)
        return ((px - cx) / rx) ** 2 + ((py - cy) / ry) ** 2

    if f(0.0) > 1.0:
        return None
    if f(1.0) <= 1.0:
        return "back"
    lo, hi = 0.0, 1.0                    # f(lo) <= 1 < f(hi)
    for _ in range(22):
        mid = (lo + hi) / 2
        if f(mid) <= 1.0:
            lo = mid
        else:
            hi = mid
    t = lo
    cx, cy, rx, ry = pod3.ring(t)
    ang = math.degrees(math.atan2((py - cy) / ry, (px - cx) / rx))
    return t, ang


RIBS = (0.22, 0.47, 0.74)


def _tube_colour(x, y, t, ang):
    rib = min(abs(t - r) for r in RIBS) < 0.018
    a = abs(ang)
    if -126 < ang < -54:                              # the ceiling
        if abs(ang + 90) < 5.5:
            return WHITE                              # the light strip
        if abs(ang + 90) < 8.5:
            return LCYAN
        return BLACK if rib else DGREY
    if 54 < ang < 126:                                # the floor plates
        if rib or abs(ang - 90) < 0.9 or abs(ang - 72) < 0.9 or abs(ang - 108) < 0.9:
            return BLACK
        return DGREY
    if abs(a - 54) < 3.5 or abs(a - 126) < 3.5:
        return BROWN                                  # the orange piping
    low = (30 < a < 54) or (126 < a < 150)            # the padding by the floor
    seam = ((a + 6) % 24.0) < 1.8
    if rib:
        return DGREY
    if low:
        return DGREY if seam else LGREY
    return LGREY if seam else WHITE


def _back_wall(v):
    import pod3
    cx, cy, rx, ry = pod3.ring(1.0)
    cx, cy = int(round(cx)), int(round(cy))
    rx, ry = int(rx), int(ry)
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            d = ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2
            if d > 1.0:
                continue
            c = LGREY
            if d > 0.72:                                     # the rim: lit top-left
                lit = (x - cx) / rx * -0.6 + (y - cy) / ry * -0.8
                c = WHITE if lit > 0.25 else (DGREY if lit < -0.3 else LGREY)
            v.px(x, y, c)
    pod3._ellipse_frame(v, cx, cy, rx, ry, BLACK)
    # the porthole (round on screen: AGI pixels are twice as wide as tall)
    ox, oy = cx, cy - 13
    v.ellipse(ox, oy, 7, 11, BLACK)
    v.ellipse(ox, oy, 6, 10, DGREY)
    for y in range(oy - 10, oy + 11):
        for x in range(ox - 6, ox + 7):
            if ((x - ox) / 6.0) ** 2 + ((y - oy) / 10.0) ** 2 <= 1.0 and x - ox + (y - oy) * 0.4 < -1:
                if v.a[y, x] == DGREY:
                    v.px(x, y, LGREY)                       # the lit half of the rim
    v.ellipse(ox, oy, 4, 8, BLACK)
    # the rust-red Bruise in the glass, and stars
    for y in range(oy - 8, oy + 9):
        for x in range(ox - 4, ox + 5):
            if ((x - ox) / 4.0) ** 2 + ((y - oy) / 8.0) ** 2 > 1.0:
                continue
            d = (x - ox + 5) ** 2 * 0.5 + (y - oy - 9) ** 2 * 0.2
            if d < 4:
                v.px(x, y, LRED)
            elif d < 9:
                v.px(x, y, RED)
            elif d < 15:
                v.px(x, y, BROWN)
    for sx, sy in ((2, -5), (-1, -2), (3, 1), (1, 5)):
        v.px(ox + sx, oy + sy, WHITE)
    v.px(ox - 2, oy - 6, LCYAN)                             # a glint
    v.px(ox - 3, oy - 5, LCYAN)
    for bx, by in ((0, -10), (5, -3), (5, 4), (0, 10), (-5, 4), (-5, -3)):
        v.px(ox + bx, oy + by, BLACK)                       # bolts
    # the console: a sloping top, a dark front, two screens, LAUNCH
    x1, x2, top = cx - 17, cx + 17, cy + 1
    v.poly([(x1, top + 5), (x1 + 3, top), (x2 - 3, top), (x2, top + 5)], BLACK)
    v.poly([(x1 + 1, top + 5), (x1 + 3, top + 1), (x2 - 3, top + 1), (x2 - 1, top + 5)], LGREY)
    v.rect(x1, top + 5, x2, top + 17, BLACK)
    v.rect(x1 + 1, top + 6, x2 - 1, top + 16, DGREY)
    v.hline(x1 + 1, x2 - 1, top + 6, LGREY)
    v.rect(x1 + 3, top + 8, x1 + 11, top + 14, BLACK)       # the radar
    v.rect(x1 + 4, top + 9, x1 + 10, top + 13, GREEN)
    v.hline(x1 + 4, x1 + 10, top + 11, LGREEN)
    v.vline(x1 + 7, top + 9, top + 13, LGREEN)
    v.px(x1 + 9, top + 10, WHITE)
    v.rect(x1 + 13, top + 8, x1 + 21, top + 14, BLACK)      # the readout
    v.rect(x1 + 14, top + 9, x1 + 20, top + 13, BLUE)
    for k in (10, 12):
        v.hline(x1 + 15, x1 + 19 - (k == 12) * 2, top + k, LCYAN)
    bx, by = x2 - 6, top + 11                               # LAUNCH: red, in hazard
    for y in range(by - 5, by + 6):
        for x in range(bx - 3, bx + 4):
            if ((x - bx) / 3.5) ** 2 + ((y - by) / 5.5) ** 2 <= 1.0:
                v.px(x, y, YELLOW if ((x + y) // 2) % 2 else BLACK)
    v.ellipse(bx, by, 2, 3, BLACK)
    v.ellipse(bx, by, 1, 2, LRED)
    v.px(bx - 1, by - 2, WHITE)
    for x, c in ((x1 + 4, YELLOW), (x1 + 7, LRED), (x1 + 10, LGREEN)):
        v.px(x, top + 3, c)                                 # lamps on the slope


def _wall(v):
    """The broom closet's back wall around the hatch: grey plate, seams
    with rivets, a few rust runs from the rivets."""
    rnd = random.Random(1717)
    v.rect(0, 0, 159, 167, LGREY)
    xs, ys = (19, 59, 139), (24, 150)
    for x in xs:
        v.vline(x, 0, 167, DGREY)
        v.vline(x + 1, 0, 167, WHITE)
    for y in ys:
        v.hline(0, 159, y, DGREY)
        v.hline(0, 159, y + 1, WHITE)
    for x in xs:                                           # rivet rows beside the seams
        for y in range(5, 167, 9):
            v.px(x - 2, y, DGREY)
            v.px(x + 3, y, DGREY)
    for y in ys:
        for x in range(4, 160, 9):
            v.px(x, y - 2, DGREY)
            v.px(x, y + 3, DGREY)
    for x, y in ((17, 32), (62, 158), (137, 41), (142, 104), (3, 153)):
        n = rnd.randint(5, 11)                              # rust runs
        v.vline(x, y, y + n, BROWN)
        v.px(x, y, RED)


def _hatch(v, door=True):
    """The hatch ring (thick, lit from the upper left, bolts) and the door
    swung open to the left, nearly edge-on, with its locking wheel."""
    import pod3
    hx, hy = pod3.CAB
    rx0, ry0 = pod3.HATCH
    rx1, ry1 = rx0 + 6, ry0 + 6
    for y in range(hy - ry1, hy + ry1 + 1):
        for x in range(hx - rx1, hx + rx1 + 1):
            o = ((x - hx) / rx1) ** 2 + ((y - hy) / ry1) ** 2
            i = ((x - hx) / rx0) ** 2 + ((y - hy) / ry0) ** 2
            if o > 1.0 or i <= 1.0:
                continue
            lit = (x - hx) / rx1 * -0.6 + (y - hy) / ry1 * -0.8
            mid = ((x - hx) / (rx0 + 3)) ** 2 + ((y - hy) / (ry0 + 3)) ** 2
            if lit > 0.2:
                c = WHITE if mid > 1.0 else LGREY
            elif lit < -0.25:
                c = DGREY if mid > 1.0 else BLACK
            else:
                c = LGREY if mid > 1.0 else DGREY
            v.px(x, y, c)
    pod3._ellipse_frame(v, hx, hy, rx1, ry1, BLACK)
    pod3._ellipse_frame(v, hx, hy, rx0, ry0, BLACK)
    for k in range(16):                                    # bolts
        a = math.radians(k * 22.5 + 11)
        bx = int(round(hx + (rx0 + 4.5) * math.cos(a)))
        by = int(round(hy + (ry0 + 4.5) * math.sin(a)))
        v.px(bx, by, BLACK if math.cos(a) * -0.6 + math.sin(a) * -0.8 > -0.2 else LGREY)
    # the plate over it: the old label
    import bruise
    lx, ly = hx - 15, hy - ry1 - 13
    v.rect(lx - 2, ly - 2, lx + 30, ly + 6, BLACK)
    v.rect(lx - 1, ly - 1, lx + 29, ly + 5, YELLOW)
    bruise.text(v, lx + 1, ly, "SEATS 1", BLACK)
    if not door:
        return
    dx = hx - rx0 - 15
    v.poly([(dx, hy - 52), (dx + 10, hy - 63), (dx + 10, hy + 63), (dx, hy + 52)], BLACK)
    v.poly([(dx + 1, hy - 51), (dx + 9, hy - 60), (dx + 9, hy + 60), (dx + 1, hy + 51)], LGREY)
    v.poly([(dx + 6, hy - 57), (dx + 9, hy - 60), (dx + 9, hy + 60), (dx + 6, hy + 57)], DGREY)
    v.vline(dx + 2, hy - 49, hy + 49, WHITE)               # its lit edge
    v.ellipse(dx + 4, hy, 2, 6, BLACK)                     # the locking wheel
    v.ellipse(dx + 4, hy, 1, 4, LRED)
    v.vline(dx + 4, hy - 4, hy + 4, BLACK)
    for y in (hy - 40, hy + 40):                           # hinges
        v.rect(dx + 10, y - 2, hx - rx0 - 5, y + 2, BLACK)
        v.rect(dx + 10, y - 1, hx - rx0 - 5, y + 1, DGREY)
        v.hline(dx + 10, hx - rx0 - 5, y - 1, LGREY)


def cabin(v, hatch_open=True):
    """Replaces pod3.cabin() when ON."""
    _wall(v)
    for y in range(168):
        for x in range(160):
            d = _depth(x, y)
            if d is None or d == "back":
                continue
            v.px(x, y, _tube_colour(x, y, *d))
    _back_wall(v)
    _hatch(v, door=hatch_open)


# ------------------------------------------------------------------ space
def stars(v, rnd, n=70, y2=167, big=4):
    """Fewer, cleaner stars: mostly single white and grey pixels, a few
    bright ones with a cross."""
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(y2 + 1), rnd.choice((WHITE, LGREY, LGREY, DGREY)))
    for _ in range(big):
        x, y = rnd.randrange(4, 156), rnd.randrange(3, max(4, y2 - 3))
        v.px(x, y, WHITE)
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            v.px(x + dx, y + dy, LGREY)


def grey_planet(v, cx, cy, r, seed=21):
    """The grey planet below: LGREY sand with broad DGREY plains (a smooth
    field over the surface, squeezed towards the limb as a ball would be),
    a WHITE lit limb with a thin haze, the night side to the right."""
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.3) for _ in range(6)]
    for y in range(168):
        for x in range(160):
            d = math.hypot(x + 0.5 - cx, (y + 0.5 - cy))
            if d > r + 1.0:
                continue
            if d > r - 1.0:
                v.px(x, y, WHITE)                            # the lit limb
                continue
            depth = (r - d) / r
            s_ = math.sqrt(depth) * 9.0                       # across the surface
            a = math.atan2(y - cy, x - cx) * r / 24.0         # along it
            n = (math.sin(a * 0.9 + s_ * 1.3 + ph[0])
                 + 0.7 * math.sin(a * 1.7 - s_ * 2.1 + ph[1])
                 + 0.45 * math.sin(a * 3.3 + s_ * 3.7 + ph[2])
                 + 0.3 * math.sin(a * 5.9 - s_ * 6.1 + ph[3]))
            c = LGREY
            if n > 0.5:
                c = DGREY
            if depth * r < 2.5 and c == LGREY:
                c = WHITE                                    # the bright rim of air
            v.px(x, y, c)


def cloud(v, cx, cy, w, h, seed, cols=None):
    """A small Bruise: lumps of cloud (their structure scales with the
    size, unlike bruise.nebula2), rust-red bands round a pale heart, a
    curved dark lane, a dither only on the seams."""
    import bruise
    cols = cols or bruise.BRUISE_COLS
    rr = random.Random(seed)
    blobs = [(rr.uniform(-0.55, 0.55), rr.uniform(-0.45, 0.45),
              rr.uniform(0.35, 0.6), rr.uniform(0.3, 0.5), rr.uniform(0.6, 1.0))
             for _ in range(6)]
    levels = tuple(zip((0.22, 0.45, 0.68, 0.9), cols))
    box = [(x, y) for y in range(max(0, int(cy - h * 1.3)), min(168, int(cy + h * 1.3) + 1))
           for x in range(max(0, int(cx - w * 1.3)), min(160, int(cx + w * 1.3) + 1))]

    def field(x, y):
        dx, dy = (x - cx) / float(w), (y - cy) / float(h)
        f = 0.0
        for bx, by, bw, bh, wt in blobs:
            f += wt * math.exp(-(((dx - bx) / bw) ** 2 + ((dy - by) / bh) ** 2))
        f *= (1 + 0.15 * math.sin(dx * 7 + dy * 3 + seed)
              + 0.1 * math.sin(dx * 3 - dy * 9 + 2 * seed))
        lane = math.sin(dx * 3.2 - dy * 4.0 + dx * dx * 2 + seed * 0.7)
        if lane > 0.88:
            f *= 0.6
        return f

    vals = {(x, y): field(x, y) for x, y in box}
    top = max(vals.values()) or 1.0
    for (x, y), f in vals.items():
            f = f / top
            c = None
            for t, col in levels:
                if f >= t + 0.015:
                    c = col
                elif f >= t - 0.015 and dith(x, y, (f - t + 0.015) / 0.03):
                    c = col
            if c is not None:
                v.px(x, y, c)


def rock(v, cx, cy, r, seed, light=(-0.6, -0.8)):
    """An asteroid with flat facets: an angular outline, an upper face and
    a ring of side faces, each lit by how much it faces the upper left
    (WHITE, LGREY, DGREY), a BLACK outline; round on screen (2:1 pixels)."""
    rr = random.Random(seed)
    k = rr.randint(7, 9)
    angs = [2 * math.pi * (i + rr.uniform(-0.25, 0.25)) / k for i in range(k)]
    rad = [r * rr.uniform(0.75, 1.0) for _ in range(k)]
    ry_k = 1.67
    verts = [(cx + rad[i] * math.cos(angs[i]), cy + rad[i] * math.sin(angs[i]) * ry_k)
             for i in range(k)]
    tx, ty = cx - r * 0.18, cy - r * 0.25 * ry_k          # the top face's centre
    inner = [(tx + (x - cx) * 0.5, ty + (y - cy) * 0.5) for x, y in verts]
    lay = Layer(255)
    lay.poly([(round(x), round(y)) for x, y in verts], BLACK)
    for i in range(k):                                    # the side faces
        j = (i + 1) % k
        mid = (angs[i] + (angs[j] if j else angs[j] + 2 * math.pi)) / 2
        lit = math.cos(mid) * light[0] + math.sin(mid) * light[1]
        c = WHITE if lit > 0.55 else (LGREY if lit > -0.1 else DGREY)
        quad = [verts[i], verts[j], inner[j], inner[i]]
        lay.poly([(round(x), round(y)) for x, y in quad], c)
    lay.poly([(round(x), round(y)) for x, y in inner], LGREY)   # the top face
    m = lay.a != 255
    out = m.copy()                                         # keep a black outline
    out[1:-1, 1:-1] = m[1:-1, 1:-1] & ~(m[:-2, 1:-1] & m[2:, 1:-1] & m[1:-1, :-2] & m[1:-1, 2:])
    lay.a[out] = BLACK
    if r >= 6:                                             # a crater on the top face
        ox, oy = int(tx + r * 0.1), int(ty + r * 0.2)
        v_ = max(1, int(r * 0.2))
        lay.ellipse(ox, oy, v_, max(1, int(v_ * 1.5)), DGREY)
        lay.hline(ox - v_ + 1, ox + v_ - 1, oy + max(1, int(v_ * 1.5)), WHITE)
    m = lay.a != 255
    v.a[m] = lay.a[m]


def eject_pic():
    """Pic 18: the Bruise behind them (rust red), stars, the grey planet
    far below (the Rust in Peace breaking up and the pod are views)."""
    import bruise
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    rnd = random.Random(18)
    stars(v, rnd, 60, big=3)
    cloud(v, 112, 40, 46, 34, seed=5)
    grey_planet(v, 40, 520, 380)
    p.pri.rect(0, 0, 159, 167, 4)
    return p


def fall_pic():
    """Pic 19: the grey planet big below, its bright rim, stars (the
    Bruise is left out here: a small red smudge read as a spark)."""
    import bruise
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    rnd = random.Random(19)
    stars(v, rnd, 55, y2=110, big=3)
    grey_planet(v, 80, 330, 210, seed=19)
    p.pri.rect(0, 0, 159, 167, 4)
    return p


# where the pod flies in film 118 (logic 18): from (118,110) to (70,110),
# then to (20,70); the near rocks (view 20 loop 1) cross on y 60/120/160.
ROCKS118 = [(28, 22, 9), (64, 10, 3), (98, 32, 6), (142, 60, 10), (11, 96, 5),
            (50, 144, 8), (100, 154, 5), (136, 144, 6), (122, 10, 2), (8, 56, 2),
            (112, 68, 2), (78, 52, 2), (60, 40, 3), (154, 108, 2)]


def asteroid_pic():
    """Pic 118: the asteroid field: rocks of different sizes lit from the
    upper left, kept off the pod's path (y 95..125 on the right, then up
    to the left), the Bruise far behind at the top right."""
    import bruise
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    rnd = random.Random(118)
    stars(v, rnd, 60, big=2)
    cloud(v, 150, 14, 26, 16, seed=11)
    for k, (x, y, r) in enumerate(ROCKS118):
        rock(v, x, y, r, 400 + k)
    p.pri.rect(0, 0, 159, 167, 4)
    return p
