"""Blackout chapter 0: the Earth at night (the prologue film's first and last
pictures). earth() renders the globe by inverse orthographic projection:
coarse coastlines (lon/lat polygons), city lights as clusters. Every light
belongs to a REGION (0 = round our city, rising with the distance): the film
switches them off region by region with add.to.pic cels (ch0.diffs).
"""
import math
import random
import numpy as np
from agi import *          # noqa: F401,F403

ASPECT = 5 / 3             # an AGI pixel is this much wider than high

LAND = [
    # North and Central America
    [(-168, 66), (-162, 70), (-156, 71), (-141, 70), (-128, 70), (-115, 68), (-108, 68),
     (-95, 69), (-95, 72), (-85, 69), (-87, 64), (-94, 60), (-92, 57), (-85, 55), (-82, 52),
     (-79, 51), (-79, 55), (-77, 57), (-78, 62), (-72, 62), (-65, 60), (-64, 57), (-60, 54),
     (-56, 52), (-60, 50), (-66, 50), (-70, 47), (-65, 48), (-64, 46), (-61, 46), (-66, 44),
     (-70, 43.5), (-70, 42), (-74, 40.5), (-75, 38), (-76, 35), (-78, 34), (-81, 31.5),
     (-80, 27), (-80.5, 25), (-82, 26), (-82.5, 29), (-84, 30), (-88, 30.3), (-90, 29),
     (-94, 29.5), (-97, 28), (-97.5, 25), (-97.5, 22), (-96, 19), (-94, 18.3), (-91, 18.8),
     (-90.5, 21), (-87, 21.5), (-87.5, 18), (-88.5, 16), (-84, 15.8), (-83.3, 11), (-82, 9),
     (-79.5, 9.5), (-77.5, 8.5), (-78, 7), (-80, 8), (-83, 8.5), (-85.5, 10), (-87.5, 13),
     (-92, 14.5), (-95, 16), (-100, 17), (-105, 20), (-106, 23), (-109, 26), (-112, 29),
     (-114.5, 31.5), (-112.5, 27), (-109.5, 23), (-112, 25), (-114, 28), (-116, 31),
     (-117, 32.5), (-118.5, 34), (-120.5, 34.5), (-122, 37), (-124, 40), (-124, 46),
     (-124.5, 48.5), (-123, 49), (-127, 51), (-130, 54), (-133, 57), (-136, 58.5),
     (-140, 60), (-146, 61), (-151, 59), (-154, 57), (-158, 56.5), (-162, 55), (-158, 58.5),
     (-162, 60), (-166, 62), (-161, 64), (-166, 65.5)],
    # Greenland, Baffin, Victoria, the high Arctic, Newfoundland, Iceland
    [(-73, 78), (-60, 76), (-55, 70), (-51, 65), (-45, 60), (-42, 62), (-35, 66), (-22, 70),
     (-20, 76), (-30, 82), (-55, 82.5)],
    [(-80, 73), (-72, 71), (-62, 66.5), (-65, 62.5), (-72, 64), (-78, 66), (-85, 70)],
    [(-115, 72), (-103, 72), (-105, 69.5), (-115, 69.5)],
    [(-120, 76), (-100, 75), (-85, 77), (-70, 82), (-90, 81.5), (-110, 78.5)],
    [(-59, 47.5), (-56, 51), (-53, 47), (-55, 46.8)],
    [(-24, 65.5), (-18, 66.5), (-13.5, 65), (-18, 63.4), (-22, 64)],
    # Cuba, Hispaniola
    [(-85, 22), (-80, 23), (-75, 20.5), (-74, 20), (-78, 19.8), (-84, 21.8)],
    [(-74, 19.8), (-70, 19.8), (-68.5, 18.5), (-71, 17.8), (-74, 18.3)],
    # South America
    [(-77.5, 8.5), (-75, 11), (-72, 12), (-70, 12), (-64, 10.5), (-60, 8.5), (-52, 5),
     (-50, 0), (-44, -2.5), (-35, -5.5), (-35, -9), (-39, -15), (-41, -22), (-48, -26),
     (-53, -33), (-57, -38), (-65, -41), (-68, -50), (-72, -52), (-75, -47), (-73, -37),
     (-71, -30), (-70, -18), (-76, -13), (-81, -5), (-80, 0), (-78, 2), (-77.5, 7)],
    # the edge of Africa and Europe
    [(-6, 35.8), (10, 37), (15, 32), (15, -10), (12, -5), (9, 4), (5, 5), (-8, 4.5),
     (-13, 9), (-17, 14.7), (-17, 21), (-10, 30)],
    [(-9, 43), (-9, 37), (-6, 36), (0, 38.5), (3, 42), (8, 44), (15, 40), (15, 55),
     (8, 54), (4, 52), (-4.5, 48.5), (-1.5, 46), (-1.5, 43.5)],
    [(-5, 50), (1, 51), (0, 53), (-2, 56), (-3, 58.5), (-6, 57), (-3, 54), (-5, 52)],
]

# (lon, lat, weight): where people live
CITIES = [
    (-71, 42.3, 3), (-74, 40.7, 6), (-75.2, 40, 3), (-77, 38.9, 3), (-84.4, 33.7, 3),
    (-80.2, 25.8, 3), (-81.5, 28.3, 2), (-82.5, 28, 2), (-80.8, 35.2, 2), (-87.7, 41.9, 5),
    (-83, 42.3, 3), (-79.4, 43.7, 3), (-73.6, 45.5, 2), (-81.7, 41.5, 2), (-80, 40.4, 2),
    (-84.5, 39.1, 2), (-86.2, 39.8, 2), (-90.2, 38.6, 2), (-94.6, 39.1, 2), (-93.3, 45, 2),
    (-96.8, 32.8, 4), (-95.4, 29.8, 4), (-98.5, 29.4, 2), (-90, 30, 2), (-86.8, 36.2, 2),
    (-90, 35.1, 1), (-105, 39.7, 3), (-111.9, 40.8, 1), (-112, 33.4, 3), (-115.1, 36.2, 2),
    (-118.2, 34, 6), (-117.2, 32.7, 2), (-122.3, 37.7, 4), (-122.7, 45.5, 2),
    (-122.3, 47.6, 3), (-123.1, 49.3, 2), (-114, 51, 1), (-113.5, 53.5, 1), (-97, 49.9, 1),
    (-99.1, 19.4, 6), (-103.3, 20.7, 3), (-100.3, 25.7, 3), (-82.4, 23.1, 1),
    (-66, 18.4, 1), (-74, 4.7, 3), (-67, 10.5, 2), (-77, -12, 3), (-46.6, -23.5, 6),
    (-43.2, -22.9, 4), (-58.4, -34.6, 5), (-70.7, -33.5, 3), (-38.5, -12.9, 2),
    (-34.9, -8, 2), (-79.9, -2.2, 1), (-0.1, 51.5, 5), (2.3, 48.9, 5), (-3.7, 40.4, 4),
    (-9.1, 38.7, 2), (4.9, 52.4, 4), (9, 45.5, 4), (-7.6, 33.6, 2), (3.4, 6.5, 3),
    (-17.4, 14.7, 1), (-4, 5.3, 2), (-6.2, 53.3, 2), (7, 51, 4), (12.5, 41.9, 3),
    (-157.8, 21.3, 1), (-149.9, 61.2, 1), (-63.6, 44.6, 1), (-52.7, 47.6, 1),
]
HOME = (-83.5, 40.2)       # about where "the city" is: never named, never marked
NREG = 16                  # light regions, 0 nearest to HOME


def _inside(lon, lat):
    """Boolean array: is (lon, lat) on land?"""
    m = np.zeros(lon.shape, dtype=bool)
    for poly in LAND:
        n = len(poly)
        c = np.zeros(lon.shape, dtype=bool)
        for i in range(n):
            (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
            if y1 == y2:
                continue
            hit = ((y1 > lat) != (y2 > lat)) & (lon < x1 + (lat - y1) * (x2 - x1) / (y2 - y1))
            c ^= hit
        m |= c
    return m


def _lights(seed=7):
    """[(lon, lat, colour, region)]: clusters round the cities and a thin
    scatter where the land is settled."""
    rnd = random.Random(seed)
    pts = []
    for lon, lat, w in CITIES:
        for _ in range(w * 16):
            r = abs(rnd.gauss(0, 0.55 + 0.22 * w))
            a = rnd.uniform(0, 2 * math.pi)
            c = WHITE if r < 0.25 else YELLOW if r < 1.1 + 0.1 * w else BROWN
            pts.append((lon + r * math.cos(a) * 1.3, lat + r * math.sin(a), c))
    # the settled east of North America, the coasts, Europe: scattered small towns
    for _ in range(2600):
        lon, lat = rnd.uniform(-125, -66), rnd.uniform(25, 50)
        dens = 0.55 if lon > -100 else 0.10
        if lat > 47:
            dens *= 0.3
        if rnd.random() < dens:
            pts.append((lon, lat, rnd.choice((BROWN, BROWN, YELLOW))))
    for _ in range(900):
        lon, lat = rnd.uniform(-10, 15), rnd.uniform(36, 55)
        if rnd.random() < 0.6:
            pts.append((lon, lat, rnd.choice((BROWN, YELLOW, YELLOW))))
    for _ in range(900):
        lon, lat = rnd.uniform(-105, -35), rnd.uniform(-35, 22)
        if rnd.random() < 0.12:
            pts.append((lon, lat, BROWN))
    lon = np.array([p[0] for p in pts])
    lat = np.array([p[1] for p in pts])
    ok = _inside(lon, lat)
    out = []
    for (lo, la, c), k in zip(pts, ok):
        if k:
            out.append((lo, la, c, region(lo, la)))
    return out


def _dist(lon1, lat1, lon2, lat2):
    a, b, c, d = map(math.radians, (lon1, lat1, lon2, lat2))
    return math.degrees(math.acos(max(-1, min(1, math.sin(b) * math.sin(d)
                                              + math.cos(b) * math.cos(d) * math.cos(a - c)))))


# rings round HOME, each cut in sectors, so the dark spreads unevenly
_RINGS = [(4, 1), (9, 2), (15, 3), (24, 3), (38, 3), (60, 2), (180, 2)]


def region(lon, lat):
    d = _dist(lon, lat, *HOME)
    n = 0
    for r, k in _RINGS:
        if d < r:
            ang = math.atan2(lat - HOME[1], lon - HOME[0])
            return n + int((ang + math.pi) / (2 * math.pi) * k) % k
        n += k
    return NREG - 1


assert sum(k for _, k in _RINGS) == NREG
_CACHE = {}


def project(lon, lat, lon0, lat0):
    """Orthographic: -> (x, y, z) on the unit sphere, z > 0 faces us."""
    lo, la = math.radians(lon - lon0), math.radians(lat)
    p0 = math.radians(lat0)
    x = math.cos(la) * math.sin(lo)
    y = math.cos(p0) * math.sin(la) - math.sin(p0) * math.cos(la) * math.cos(lo)
    z = math.sin(p0) * math.sin(la) + math.cos(p0) * math.cos(la) * math.cos(lo)
    return x, y, z


def earth(v, cx, cy, rx, lon0=-88, lat0=30, off=(), dawn=True, big=1, part=1.0):
    """The night side of the Earth on layer v: a globe of half-width rx
    round (cx, cy). off = the light regions that are out. big: dots of
    light are drawn bigger when the globe is close."""
    ry = rx * ASPECT
    ys, xs = np.mgrid[0:H, 0:W]
    X = (xs - cx) / rx
    Y = -(ys - cy) / ry
    rr = X * X + Y * Y
    disc = rr <= 1.0
    Z = np.sqrt(np.clip(1 - rr, 0, 1))
    p0 = math.radians(lat0)
    lat = np.degrees(np.arcsin(np.clip(Y * math.cos(p0) + Z * math.sin(p0), -1, 1)))
    lon = lon0 + np.degrees(np.arctan2(X, Z * math.cos(p0) - Y * math.sin(p0)))
    land = _inside(lon, lat) & disc
    ice = disc & ((lat > 74) | ((lat > 60) & (lon > -58) & (lon < -18) & land))
    a = v.a
    a[disc] = BLUE
    a[land] = BLACK
    a[ice & land] = DGREY
    # the air: a thin blue line all round, and day coming up over the east limb
    rim = disc & (rr > (1 - (1.6 if rx > 30 else 1.0) / rx) ** 2)
    a[rim] = LBLUE
    if dawn:
        sun = X * 0.985 + Z * -0.17            # the sun stands just behind the east limb
        d1 = disc & (sun > 0.80)
        a[d1 & ~land] = LBLUE
        a[d1 & land] = DGREY
        d2 = disc & (sun > 0.82)
        a[d2 & ~land] = CYAN
        a[d2 & land] = GREEN
        a[disc & (sun > 0.835) & (rr > (1 - 3.2 / rx) ** 2)] = LCYAN
        a[disc & (sun > 0.845) & (rr > (1 - 1.6 / rx) ** 2)] = WHITE
    if "L" not in _CACHE:
        _CACHE["L"] = _lights()
    night = disc & (a == BLACK)
    for n, (lo, la, c, reg) in enumerate(_CACHE["L"]):
        if reg in off or (n * 37) % 100 >= part * 100:
            continue
        x, y, z = project(lo, la, lon0, lat0)
        if z < 0.12:
            continue
        px, py = round(cx + x * rx), round(cy - y * ry)
        if 0 <= px < W and 0 <= py < H and night[py, px]:
            if c == BROWN and a[py, px] != BLACK:
                continue                      # a dim one never hides a bright one
            a[py, px] = c
            if big > 1 and c != BROWN and px + 1 < W and night[py, px + 1] \
                    and a[py, px + 1] == BLACK:
                a[py, px + 1] = BROWN if c == YELLOW else YELLOW
