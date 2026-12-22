"""The grey planet of the SCARLET THUNDER, redrawn (v0.34, behind
sands.NEW_ASH): fields 20-29 as fine as AGI allows. Same spots, same
control lines, same rock boxes; only the look changes.

- sky(): pale, a soft gradient (LGREY above, WHITE at the horizon), the
  Bruise nebula a faint purple veil high up (they fell out of it), a
  washed-out sun.
- far(): distant table mountains in LGREY with WHITE lit edges (depth).
- dunes(): the plain in perspective: soft dune crests (WHITE) with DGREY
  lee shadows that fade in a short dither, ripples that get wider apart
  towards the front. No loose speckles.
- rock(): bruise.jagged's replacement: lit faces LGREY with a WHITE rim,
  shadow faces DGREY going BLACK at the foot, facet lines, a black outline.
- swirl(): sinking sand as a real vortex; maw(): the Sandgulp's crater.
"""
import math
import random

from agi import *                                   # noqa: F401,F403

ON = True          # v0.34: the grey planet redrawn (author: "Grijze planeet goed")
HOR = 70


def dith(x, y, f):
    m = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))
    return m[y % 4][x % 4] < f * 16


def bands(v, y1, y2, stops, trans=3):
    """Solid horizontal bands [(y, colour)], a short dither where they meet."""
    for y in range(y1, y2 + 1):
        k = 0
        while k + 1 < len(stops) and y >= stops[k + 1][0]:
            k += 1
        c = stops[k][1]
        nxt = stops[k + 1] if k + 1 < len(stops) else None
        for x in range(160):
            if nxt and nxt[0] - y <= trans and dith(x, y, 1 - (nxt[0] - y) / float(trans + 1)):
                v.px(x, y, nxt[1])
            else:
                v.px(x, y, c)


def sky(v, rnd, hor=HOR, storm=False, bruise=True):
    if storm:
        bands(v, 0, hor, [(0, DGREY), (int(hor * 0.45), LGREY), (hor - 6, WHITE)], 4)
        return
    bands(v, 0, hor, [(0, LGREY), (int(hor * 0.38), WHITE)], 4)
    # the sun, washed out by dust: a white disc with a soft edge in the grey
    sx, sy = 128, 14
    for y in range(sy - 11, sy + 12):
        for x in range(sx - 7, sx + 8):
            d = ((x - sx) / 7.0) ** 2 + ((y - sy) / 11.0) ** 2
            if d <= 0.55 or (d <= 1.0 and dith(x, y, 1.1 - d)):
                v.px(x, y, WHITE)
    if bruise:
        # the Bruise, high up: a wavy rust-red band (v0.38), darker at its heart
        for x in range(0, 112):
            cy = 9 + 3 * math.sin(x * 0.06 + 0.5) + 1.5 * math.sin(x * 0.17)
            w = (7.0 + 3 * math.sin(x * 0.11 + 2) + 1.5 * math.sin(x * 0.37)) * (1 - x / 150.0)
            for y in range(max(0, int(cy - w - 2)), int(cy + w + 3)):
                d = abs(y - cy) / max(0.5, w)
                if d < 0.25:
                    c = RED
                elif d < 0.8:
                    c = LRED
                elif d < 1.5 and dith(x, y, (1.5 - d) * 0.8):
                    c = LRED
                else:
                    continue
                if x > 92 and not dith(x, y, (112 - x) / 20.0):
                    continue
                v.px(x, y, c)
        for _ in range(6):
            x, y = rnd.randrange(4, 100), rnd.randrange(2, 13)
            v.px(x, y, WHITE)


def far(v, rnd, hor=HOR, seed=0):
    """Distant table mountains: flat tops, steep sides, LGREY with a
    WHITE lit edge on the left and DGREY gullies."""
    r = random.Random(seed)
    x = r.randrange(-20, 0)
    while x < 160:
        w = r.randrange(16, 40)
        h = r.randrange(5, 14)
        top = hor - h
        slope = r.randrange(3, 7)
        for i in range(w):
            xx = x + i
            if not 0 <= xx < 160:
                continue
            if i < slope:
                y = hor - int(h * i / slope)
            elif i > w - slope:
                y = hor - int(h * (w - i) / slope)
            else:
                y = top + (1 if (xx * 7) % 11 == 0 else 0)
            v.vline(xx, y, hor + 1, LGREY)
            if i < slope + 1:
                v.px(xx, y, WHITE)
            elif (xx + seed) % 9 == 0 and i < w - slope:
                v.vline(xx, y + 2, hor, DGREY if (xx // 9) % 2 else LGREY)
        x += w + r.randrange(2, 16)


def dunes(v, rnd, hor=HOR, bottom=167):
    """The plain in perspective: a few long dune crests (a WHITE line with
    a DGREY lee shadow under it), further apart towards the front."""
    v.rect(0, hor + 1, 159, bottom, LGREY)
    v.hline(0, 159, hor + 1, WHITE)
    y, gap, k = hor + 7, 7, 0
    while y < bottom - 2:
        amp = 1 + gap // 6
        ph = rnd.random() * 6.3
        fr = 0.035 + rnd.random() * 0.03
        start = rnd.randrange(-40, 60)
        ln = rnd.randrange(70, 150)
        for x in range(max(0, start), min(160, start + ln)):
            cy = y + int(amp * math.sin(x * fr + ph))
            if cy + 1 > bottom:
                continue
            v.px(x, cy, WHITE)
            v.px(x, cy + 1, DGREY)
            if gap > 12 and cy + 2 <= bottom and dith(x, cy + 2, 0.5):
                v.px(x, cy + 2, DGREY)
        k += 1
        y += gap
        gap = min(22, gap + 3)


def rock(v, x1, x2, base, top, rnd, light=True):
    """A rugged rock with facets: lit faces LGREY with a WHITE rim and a
    dark foot, shadow faces DGREY going BLACK, black outline."""
    n = max(3, (x2 - x1) // 5)
    xs = [x1] + sorted(rnd.sample(range(x1 + 1, x2), min(n, x2 - x1 - 1))) + [x2]
    pts = [(x1, base)]
    for k, x in enumerate(xs[1:-1]):
        t = k / max(1, len(xs) - 3)
        hump = 1 - abs(t - 0.4) * 1.5
        pts.append((x, base - int((base - top) * max(0.12, hump) * rnd.uniform(0.6, 1.0))))
    pts.append((x2, base))
    h = max(1, base - top)
    for k in range(len(pts) - 1):
        (xa, ya), (xb, yb) = pts[k], pts[k + 1]
        for x in range(xa, xb + 1):
            if not 0 <= x < 160:
                continue
            y = ya + (yb - ya) * (x - xa) // max(1, xb - xa)
            if yb < ya:                                  # rising: facing the sun
                for yy in range(y, base + 1):
                    f = (yy - y) / float(max(1, base - y))
                    c = LGREY if light else DGREY
                    if f > 0.7:
                        c = DGREY
                    v.px(x, yy, c)
                if light:
                    v.px(x, y + 1, WHITE)
            else:                                        # falling: in shadow
                for yy in range(y, base + 1):
                    f = (yy - y) / float(max(1, base - y))
                    v.px(x, yy, BLACK if f > 0.6 else DGREY)
            v.px(x, y, BLACK)
    # facet lines from the peaks, down towards the foot
    for k in range(1, len(pts) - 1):
        x, y = pts[k]
        if base - y > 7:
            v.hline(x - 2, x + 1, y + (base - y) // 2, BLACK)  # a ledge
    v.hline(max(0, x1), min(159, x2), base, BLACK)


def swirl(v, cx, cy):
    """Sinking sand: a slow vortex, two spiral arms of pale sand round a
    dark throat."""
    for y in range(cy - 10, cy + 11):
        for x in range(cx - 28, cx + 29):
            d = ((x - cx) / 27.0) ** 2 + ((y - cy) / 9.5) ** 2
            if d > 1.0:
                continue
            c = LGREY
            if d < 0.75 and dith(x, y, 0.75 - d):
                c = DGREY
            if d < 0.12:
                c = BLACK if d < 0.05 or dith(x, y, 0.6) else DGREY
            v.px(x, y, c)
    for arm in (0, math.pi):
        for t in range(0, 540, 4):
            a = math.radians(t) + arm
            r = 1 - t / 540.0
            x = cx + int(26 * r * math.cos(a))
            y = cy + int(9 * r * math.sin(a))
            if r > 0.12:
                v.px(x, y, WHITE if r > 0.35 else LGREY)
    v.ellipse(cx, cy, 2, 1, BLACK)


def maw(v, cx, cy):
    """The Sandgulp's crater: a ring of sand heaped up, dark inner slope,
    pale teeth showing round a black pit."""
    for y in range(cy - 14, cy + 15):
        for x in range(cx - 34, cx + 35):
            d = ((x - cx) / 33.0) ** 2 + ((y - cy) / 13.0) ** 2
            if d > 1.0:
                continue
            if d > 0.72:                                 # the rim, lit at the back
                c = WHITE if y < cy and d < 0.86 else LGREY
                if y > cy and d > 0.86 and dith(x, y, 0.5):
                    c = DGREY
            elif d > 0.3:                                # the inner slope
                c = DGREY if (y > cy or dith(x, y, 0.7)) else LGREY
            else:
                c = BLACK
            v.px(x, y, c)
    for i in range(-5, 6):                               # teeth round the pit
        x = cx + int(16 * math.sin(i / 5.5 * math.pi / 2))
        y = cy - 4 + abs(i) // 2
        v.vline(x, y - 1, y, WHITE)
        v.px(x, y + 1, LGREY)


def field(v, rnd, hor=HOR, ridges=True, storm=False, seed=0, mid=None):
    """A whole plain: sky, far mesas, mid ridges, dunes."""
    sky(v, rnd, hor, storm=storm)
    if not storm:
        far(v, rnd, hor - 2, seed)
    if ridges and not storm:
        x = rnd.randrange(-10, 10)
        while x < 160:
            w = rnd.randrange(18, 46)
            rock(v, max(0, x), min(159, x + w), hor + 2, hor - rnd.randrange(8, 26), rnd)
            x += w + rnd.randrange(10, 30)
    dunes(v, rnd, hor + 2)
    if storm:
        for _ in range(90):
            x, y = rnd.randrange(150), rnd.randrange(0, 166)
            v.hline(x, min(159, x + rnd.randrange(8, 26)), y, WHITE if y > hor else LGREY)
