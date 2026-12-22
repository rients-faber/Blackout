"""GGW 2, drafts: the flight to Earth (after the fuel stop).

Shot 1 (space): the patched Finders Keepers flies from the left towards a
big Earth on the right (blue seas, green and brown land, white clouds, an
ice cap, the night side), the Moon up on the left; she shrinks into the
distance (view 14: the ship at four sizes, engines firing).

Shot 2 (descent): night over the little Dutch town: church tower,
windmill, roofs, the block of flats with lit windows; a dark band of
trees and bushes in front. The ship comes down from the sky, landing
lights on, and sinks behind the bushes, where the meadow is (the author's
own picture).
"""

import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402


def stars(v, rnd, n, y2=167):
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(y2 + 1), rnd.choice((WHITE, LGREY, DGREY, DGREY)))


def _noise(rnd, n=5):
    """A smooth 2-D value: a sum of waves with random directions."""
    waves = [(rnd.uniform(0.04, 0.16), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3),
              rnd.uniform(0.5, 1.0)) for _ in range(n)]

    def f(x, y):
        t = 0.0
        for k, a, ph, amp in waves:
            t += amp * math.sin(k * (x * math.cos(a) * 2 + y * math.sin(a)) + ph)
        return t
    return f


# rough coastlines (longitude, latitude) for a recognisable Europe & Africa
COASTS = [
    # Africa
    [(-17, 21), (-17, 14), (-12, 7), (-8, 4), (5, 5), (9, 4), (10, -2), (13, -12),
     (12, -18), (15, -27), (18, -34), (25, -34), (32, -28), (35, -22), (40, -15),
     (40, -5), (43, 0), (51, 11), (43, 12), (38, 18), (33, 28), (32, 31), (20, 32),
     (10, 37), (0, 36), (-6, 36), (-10, 30), (-13, 27)],
    # Arabia
    [(35, 30), (36, 22), (43, 13), (52, 16), (57, 22), (56, 26), (50, 28), (48, 30),
     (38, 32)],
    # Europe (with Iberia, Italy, the Balkans, Scandinavia, Russia)
    [(-9, 43), (-9, 37), (-6, 36), (0, 38), (3, 42), (6, 43), (9, 44), (12, 44),
     (16, 38), (18, 40), (13, 45), (19, 42), (23, 37), (26, 40), (29, 41), (36, 41),
     (40, 41), (42, 45), (48, 45), (55, 50), (62, 56), (62, 70), (40, 68), (30, 70),
     (25, 71), (16, 69), (5, 62), (10, 58), (12, 56), (9, 57), (8, 54), (5, 53),
     (3, 51), (-2, 48), (-5, 48), (-1, 46), (-2, 43)],
    # Great Britain and Ireland
    [(-5, 50), (1, 51), (2, 53), (-1, 55), (-2, 58), (-5, 58), (-6, 55), (-4, 53)],
    [(-10, 52), (-6, 52), (-6, 55), (-8, 55)],
    # Asia, beyond the Caspian
    [(48, 45), (55, 50), (62, 56), (90, 60), (100, 40), (75, 25), (62, 25), (57, 26),
     (50, 30), (45, 38), (42, 45)],
    # the tip of Greenland
    [(-45, 60), (-20, 70), (-25, 82), (-60, 80)],
]


def _inside(lon, lat, poly):
    n, hit = len(poly), False
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            if lon < x1 + (lat - y1) * (x2 - x1) / (y2 - y1):
                hit = not hit
    return hit


def earth(v, cx, cy, ry, lon0=18.0, lat0=32.0):
    """Earth seen from space, round on screen, Europe and Africa facing us,
    lit from the upper left: green land, the Sahara and Arabia sandy, ice
    in the far north, white cloud streaks, a soft night side and a bright
    rim of air."""
    rx = ry * 11 // 20
    cloud = _noise(random.Random(35), 5)
    la0, lo0 = math.radians(lat0), math.radians(lon0)
    for y in range(max(0, cy - ry), min(168, cy + ry + 1)):
        for x in range(max(0, cx - rx - 1), min(160, cx + rx + 2)):
            dx = (x - cx) / rx
            dy = (y - cy) / ry
            r = dx * dx + dy * dy
            if r > 1:
                continue
            # back from the disc to longitude and latitude
            X, Y = dx, -dy
            rho = math.sqrt(r)
            if rho < 1e-6:
                lat, lon = lat0, lon0
            else:
                c = math.asin(min(1.0, rho))
                lat = math.degrees(math.asin(math.cos(c) * math.sin(la0) +
                                             Y * math.sin(c) * math.cos(la0) / rho))
                lon = math.degrees(lo0 + math.atan2(X * math.sin(c),
                                   rho * math.cos(c) * math.cos(la0) -
                                   Y * math.sin(c) * math.sin(la0)))
            col = BLUE
            if any(_inside(lon, lat, poly) for poly in COASTS):
                col = GREEN
                if 14 < lat < 33 and lon < 62:
                    col = BROWN                            # the Sahara, Arabia
            if lat > 74:
                col = WHITE                                # ice
            if cloud(x * 0.6, y * 2.2) > 2.15:
                col = WHITE                                # cloud streaks
            light = -0.7 * dx - 0.5 * dy                   # the sun, upper left
            if light < -0.5:
                col = BLACK
            elif light < -0.38 and (x + y) % 2:
                col = BLACK
            elif r > 0.93 and light > 0.15:
                col = LCYAN                                # the bright rim of air
            v.px(x, y, col)


def draw_space(v):
    rnd = random.Random(30)
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd, 90)
    earth(v, 124, 104, 62)
    v.ellipse(30, 30, 6, 11, LGREY)                       # the Moon
    for x, y in ((28, 26), (32, 33), (27, 35)):
        v.px(x, y, DGREY)
    for y in range(19, 42):
        for x in range(30, 37):
            if v.a[y, x] == LGREY and (x - 30) / 6 > 0.5:
                v.px(x, y, DGREY)


def draw_descent(v):
    import flat
    from earth2 import big_bush
    rnd = random.Random(32)
    ground = 120
    v.rect(0, 0, 159, ground, BLUE)
    stars(v, rnd, 40, 70)
    v.ellipse(134, 22, 5, 9, YELLOW)                      # the moon, as in the flat picture
    v.ellipse(135, 22, 4, 8, WHITE)
    flat.town(v, ground)
    # the block of flats in the distance, lights on
    v.rect(96, 66, 120, ground, CYAN)
    v.rect(94, 64, 122, 66, WHITE)
    for fy in (72, 84, 96, 108):
        v.hline(94, 122, fy - 2, WHITE)
        for wx in (99, 106, 113):
            v.rect(wx, fy, wx + 3, fy + 5, YELLOW if (wx + fy) % 3 else BLUE)
    # dark trees and the bushes round the meadow in front
    v.rect(0, ground, 159, 167, DGREY)                    # the meadow by moonlight
    for _ in range(40):
        x, y = rnd.randint(0, 159), rnd.randint(ground + 2, 150)
        v.px(x, y, GREEN)
        v.px(x + 1, y - 1, GREEN)
    big_bush(v, 0, 159, 167, 34,
             humps=[(6, 16, 0.8), (30, 12, 0.55), (54, 20, 1.0), (84, 10, 0.45),
                    (104, 16, 0.7), (136, 22, 0.95), (158, 10, 0.6)],
             tongues=[(8, 6, 6), (54, 8, 9), (104, 6, 5), (136, 8, 8)],
             caps=[(6, 10, 0.35), (30, 8, 0.3), (52, 12, 0.35), (84, 6, 0.25),
                   (104, 10, 0.3), (134, 12, 0.35)],
             berries=[])


def ship_cels():
    """The patched Finders Keepers at four sizes (flames on), for view 14."""
    from room23_parking import SHIP_MAP, ship_rows
    from part3_ship import patch_rows
    loops = []
    for sc in (1.0, 0.6, 0.35, 0.2):
        loops.append([Cel(patch_rows(ship_rows(sc, f, legs=False), sc), SHIP_MAP)
                      for f in (1, 2)])
    return loops


DESCENT_BUSH_TOP = 134      # the bushes in front hide the ship from here down


def build(out_dir, preview_dir=None):
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    pic = Picture()
    draw_space(pic.vis)
    pic.save(f"{out_dir}/pic/9.agipic")
    pic = Picture()
    draw_descent(pic.vis)
    a = pic.vis.a
    for y in range(120, 168):                 # the bushes stand in front
        for x in range(160):
            if a[y, x] in (BLACK, GREEN, LGREEN) and y >= DESCENT_BUSH_TOP - 8:
                pic.pri.px(x, y, 15)
    pic.save(f"{out_dir}/pic/10.agipic")
    if not preview_dir:
        return
    from room23_parking import SHIP_MAP, ship_rows, stamp
    from part3_ship import patch_rows
    img = Layer(0)
    draw_space(img)
    for sc, x, y in ((1.0, 4, 70), (0.6, 46, 80), (0.35, 74, 86), (0.2, 90, 90)):
        rows = patch_rows(ship_rows(sc, 1, legs=False), sc)
        stamp(img, x, y, rows, SHIP_MAP)
    render(img.a, 4).save(f"{preview_dir}/flight_space.png")
    img = Layer(0)
    draw_descent(img)
    rows = patch_rows(ship_rows(0.6, 0, legs=True), 0.6)
    stamp(img, 52, 104, rows, SHIP_MAP)
    for lx in (60, 84):                                   # landing lights
        for i in range(1, 16):
            for dx in range(-i // 3, i // 3 + 1):
                if (lx + dx + i) % 2 == 0 and img.a[104 + i, lx + dx] in (BLUE, BLACK):
                    img.px(lx + dx, 104 + i, YELLOW)
    render(img.a, 4).save(f"{preview_dir}/flight_descent.png")


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
