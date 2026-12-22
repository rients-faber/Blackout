"""GGW 3, round 30: the escape pod again (v0.27: in the game, NEW_POD).

The author (14-12-2026): the cut-away pod with everyone crammed inside
doesn't look good. Instead: a real escape pod falling towards the planet,
black space with stars, the planet underneath, the pod TUMBLING (after
three reference pictures: a barrel-shaped capsule, a cluster of nozzles at
one end, a domed hatch at the other, panel lines, a porthole), in the
colours of the Rust in Peace (light grey and white hull, brown and red
rust streaks, dark grey underside, black outlines). And the inside, seen
through the open closet door, as a real cabin with depth.

The pod is drawn analytically (pod_layer): every pixel is turned back into
the pod's own coordinates (u along the axis, nozzles at -L/2, dome at
+L/2; w across), so it can be drawn at any angle and any size and still be
clean. Light always comes from the upper left of the screen.

`python3 art/pod3.py` writes drafts/v0.23_pod.png.
"""

import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402

LIGHT = (-0.6, -0.8)          # towards the light, screen coordinates
NEW_POD = True                # bruise.build() takes pics 17/117/18/19 and view 19 from here


# ------------------------------------------------------------------ the pod
def _streaks(seed=7):
    """Rust streaks in the pod's own coordinates: (w, u_top, length) with
    w and u as fractions of R and L."""
    r = random.Random(seed)
    return [(r.uniform(-0.85, 0.85), r.uniform(-0.25, 0.4), r.uniform(0.08, 0.22))
            for _ in range(9)]


STREAKS = _streaks()


def pod_layer(lay, cx, cy, L, R, angle, glurb=0, flame=0, bags=False, phase=None):
    """Draw the pod on `lay` centred at (cx, cy). angle in degrees: 0 = the
    dome points up, the nozzles down; it turns clockwise. glurb: 0 none,
    1 a glurb on the dome, 2 the same glowing red-hot. flame: 0 none,
    1/2 retro flames from the nozzles (two lengths). bags: the airbags."""
    a = math.radians(angle)
    ax, ay = math.sin(a), -math.cos(a)            # screen direction of +u (the dome)
    wx, wy = -ay, ax                               # screen direction of +w
    lw = wx * LIGHT[0] + wy * LIGHT[1]             # how much +w faces the light
    half = L / 2.0
    dome = R * 0.75                                # height of the dome
    noz = L * 0.22                                 # nozzle length
    reach = half + noz + R + 12
    inside = {}
    gl = set()

    def radius(u):
        # a barrel: widest a little below the middle
        t = (u + half * 0.1) / half
        return R * (1.0 - 0.12 * t * t)

    def shade(w, base=(WHITE, LGREY, DGREY)):
        t = (w / R) * lw
        if t > 0.35:
            return base[0]
        if t > -0.35:
            return base[1]
        return base[2]

    def colour(u, w):
        """The pod's colour at (u, w), or None outside."""
        top = half - dome
        # the dome with its hatch
        if u > top:
            if ((u - top) / dome) ** 2 + (w / radius(top)) ** 2 > 1.0:
                return None
            if ((u - top - dome * 0.55) / (dome * 0.3)) ** 2 + (w / (R * 0.35)) ** 2 < 1.0:
                return DGREY if abs(w) > R * 0.12 else BLACK     # the top hatch
            return shade(w)
        # the barrel
        if u >= -half:
            if abs(w) > radius(u):
                return None
            if abs(u - top) < 0.7 or abs(u + half * 0.55) < 0.7:
                return BLACK                                    # seams
            if -half * 0.25 < u < -half * 0.05:                 # the red band
                return LRED if (w / R) * lw > -0.35 else RED
            # the porthole
            pu, pw = half * 0.28, -R * 0.25
            d = math.hypot((u - pu) / (R * 0.32), (w - pw) / (R * 0.32))
            if d < 1.0:
                if d > 0.72:
                    return BLACK
                return WHITE if (u - pu) > R * 0.08 and (w - pw) < 0 else LCYAN
            for sw, su, sl in STREAKS:
                if abs(w - sw * R) < 0.6 and su * L - sl * L < u < su * L:
                    return BROWN if u > su * L - sl * L * 0.6 else LRED
            # side thruster nubs
            if abs(u - half * 0.05) < R * 0.18 and abs(w) > radius(u) - 1.2:
                return DGREY
            if u < -half * 0.55:
                return shade(w, (LGREY, DGREY, DGREY))          # the dark skirt
            return shade(w)
        # three nozzles, the middle one in front
        d = -half - u                                  # 0 at the base, noz at the tip
        if d > noz:
            return None
        flare = 0.12 + 0.2 * (d / noz) ** 1.5          # a bell, widening at the mouth
        for k in (0, -1, 1):
            cw = k * R * 0.62
            if abs(w - cw) < R * flare:
                if d > noz - 1.6:
                    return BLACK                        # the dark mouth
                return LGREY if (w - cw) * lw > 0 else DGREY
        return None

    def extra(u, w):
        """Things outside the hull: the glurb, the flames, the airbags."""
        if flame:
            d = -half - noz - u
            ln = R * (1.3 if flame == 1 else 1.8)
            for k in (0, -1, 1):
                cw = k * R * 0.55
                if 0 <= d < ln and abs(w - cw) < R * 0.3 * (1 - d / ln):
                    return YELLOW if abs(w - cw) < R * 0.14 * (1 - d / ln) else LRED
        if bags:
            for bu, bw in ((-half - noz * 0.4, 0), (-half * 0.6, -R * 1.0), (-half * 0.6, R * 1.0),
                           (-half - noz * 0.2, -R * 0.9), (-half - noz * 0.2, R * 0.9)):
                if ((u - bu) / (R * 0.55)) ** 2 + ((w - bw) / (R * 0.55)) ** 2 < 1.0:
                    return WHITE if (w - bw) * lw > 0 else LGREY
        return None

    ph = math.radians(angle) * 3 if phase is None else phase
    gu = half + R * 0.25                        # the glurb's knot, on the dome

    def glurb_px(u, w):
        """The glurb (v0.28: with tentacles): a knot on the dome, four arms
        hugging the pod down its sides, two waving free above it."""
        if not glurb:
            return None
        body = YELLOW if glurb == 1 else LRED
        dark = BROWN if glurb == 1 else RED
        if ((u - gu) / (R * 0.5)) ** 2 + (w / (R * 0.72)) ** 2 < 1.0:
            if abs(u - gu - R * 0.08) < 0.9 and abs(abs(w) - R * 0.22) < 0.9:
                return WHITE if glurb == 1 else YELLOW
            return body
        hug = dome + L * 0.22
        for side in (-1, 1):
            # two arms clinging to the hull, wriggling
            for k, (w0, w1) in enumerate(((0.22, 0.5), (0.55, 1.02))):
                t = (gu - u) / hug
                if 0 <= t <= 1:
                    wc = side * R * (w0 + (w1 - w0) * t) + math.sin(t * 7 + ph + side + k * 2) * R * 0.1
                    tw = R * 0.14 * (1 - 0.5 * t) + 0.7
                    if abs(w - wc) < tw:
                        return dark if abs(w - wc) < 0.5 and int(t * 12) % 3 == 0 else body
            # one arm waving free above the knot, curling at the tip
            t = (u - gu) / (R * 0.8)
            if 0 <= t <= 1:
                wc = side * R * (0.35 + 0.55 * t) + math.sin(t * 5 + ph * 1.3 + side) * R * 0.18 * t
                tw = R * 0.14 * (1 - 0.5 * t) + 0.75
                if abs(w - wc) < tw:
                    return body
        return None

    rr = int(reach) + 2
    for y in range(int(cy) - rr, int(cy) + rr + 1):
        for x in range(int(cx) - rr, int(cx) + rr + 1):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            u = dx * ax + dy * ay
            w = dx * wx + dy * wy
            c = glurb_px(u, w)
            if c is not None:
                gl.add((x, y))
            else:
                c = colour(u, w)
            if c is None:
                c = extra(u, w)
            if c is not None:
                inside[(x, y)] = c
    nb = ((1, 0), (-1, 0), (0, 1), (0, -1))
    for (x, y), c in inside.items():
        edge = any((x + i, y + j) not in inside for i, j in nb)
        # the glurb gets a black outline against the hull too
        if (x, y) not in gl and any((x + i, y + j) in gl for i, j in nb) and R > 7:
            edge = True
        lay.px(x, y, BLACK if edge else c)


def pod_cels(L, R, n=8, **kw):
    """n cels of the pod turning once, all the same size, centred."""
    size = int(L / 2 + L * 0.16 + R * 2 + 14) * 2
    cels = []
    for k in range(n):
        lay = Layer(255)
        pod_layer(lay, size // 2, size // 2, L, R, 360.0 * k / n, **kw)
        cels.append(lay)
    import numpy as np
    m = np.zeros((168, 160), dtype=bool)
    for lay in cels:
        m |= lay.a != 255
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    out = []
    for lay in cels:
        a = lay.a[y0:y1 + 1, x0:x1 + 1]
        c = Cel.__new__(Cel)
        c.pix = [[None if v == 255 else int(v) for v in row] for row in a]
        c.w, c.h = int(x1 - x0 + 1), int(y1 - y0 + 1)
        out.append(c)
    return out


# ---------------------------------------------------------------- the space
def stars(v, rnd, n=90, y2=167):
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(y2 + 1), rnd.choice((WHITE, WHITE, LGREY, DGREY)))


def grey_planet(v, cx=80, cy=330, r=210):
    """The grey planet below: a huge curve across the bottom, grey sand,
    darker ripples, a thin white rim of air."""
    rnd = random.Random(21)
    v.ellipse(cx, cy, r + 2, r + 2, WHITE)
    v.ellipse(cx, cy, r, r, LGREY)
    for _ in range(26):                                   # dark plains and ripples
        x = rnd.randint(-10, 170)
        top = cy - int(math.sqrt(max(0, r * r - (x - cx) ** 2)))
        y = rnd.randint(top + 6, 168)
        w = rnd.randint(6, 22)
        v.ellipse(x, y, w, max(1, w // 5), DGREY)
    for _ in range(14):                                   # craters
        x = rnd.randint(0, 159)
        top = cy - int(math.sqrt(max(0, r * r - (x - cx) ** 2)))
        y = rnd.randint(top + 4, 168)
        s = rnd.randint(2, 4)
        v.ellipse(x, y, s, max(1, s // 2), DGREY)
        v.hline(x - s + 1, x + s - 1, y - max(1, s // 2), WHITE)
    # keep the rim clean
    for x in range(160):
        dy = r * r - (x - cx) ** 2
        if dy > 0:
            top = cy - int(math.sqrt(dy))
            for y in range(top, top + 3):
                if 0 <= y < 168:
                    v.px(x, y, LGREY if y > top else WHITE)


def fall_pic():
    """Pic 19 (proposal): space, stars, the grey planet underneath."""
    import pod4
    if pod4.ON:
        return pod4.fall_pic()
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, random.Random(19))
    grey_planet(v)
    p.pri.rect(0, 0, 159, 167, 4)
    return p


def eject_pic():
    """Pic 18 (proposal): the Bruise far behind, black space, stars, the
    grey planet small and far below."""
    import bruise
    import pod4
    if pod4.ON:
        return pod4.eject_pic()
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, random.Random(18))
    bruise.nebula(v, random.Random(3), 128, 34, 0.55)
    grey_planet(v, 40, 520, 380)
    p.pri.rect(0, 0, 159, 167, 4)
    return p


# ---------------------------------------------------------- the cabin inside
CAB = (80, 86)                 # the cabin's centre (hatch and back wall)
HATCH = (50, 64)               # the hatch opening, radii
BACK = (24, 28)                # the back wall, radii
BACKC = (80, 76)               # the back wall's centre (a little higher: we look down)


def ring(t):
    """The cabin's cross-section at depth t (0 = the hatch, 1 = back wall)."""
    cx = CAB[0] + (BACKC[0] - CAB[0]) * t
    cy = CAB[1] + (BACKC[1] - CAB[1]) * t
    rx = HATCH[0] + (BACK[0] - HATCH[0]) * t
    ry = HATCH[1] + (BACK[1] - HATCH[1]) * t
    return cx, cy, rx, ry


def cabin(v, hatch_open=True):
    """The pod's cabin through the open hatch: a padded tube that goes back
    in perspective, ribs, a light strip in the ceiling, a grated floor, the
    back wall with a porthole full of stars and the console with LAUNCH."""
    import pod4
    if pod4.ON:                       # round 38: the clean cabin
        return pod4.cabin(v, hatch_open)
    rnd = random.Random(17)
    # the corridor wall of the Rust in Peace around the hatch
    v.rect(0, 0, 159, 167, LGREY)
    for x in (0, 40, 120):
        v.vline(x + 19, 0, 167, DGREY)
    for y in (24, 150):
        v.hline(0, 159, y, DGREY)
    for _ in range(40):
        x, y0 = rnd.randrange(160), rnd.randrange(160)
        for k in range(rnd.randint(2, 8)):
            v.px(x, y0 + k, rnd.choice((BROWN, BROWN, LRED)))
    for x, y in ((6, 6), (153, 6), (6, 160), (153, 160)):
        v.px(x, y, DGREY)
    # the tube: rings from the hatch to the back wall
    steps = 90
    for i in range(steps + 1):
        t = i / steps
        cx, cy, rx, ry = ring(t)
        for y in range(int(cy - ry), int(cy + ry) + 1):
            dy = (y + 0.5 - cy) / ry
            if abs(dy) > 1:
                continue
            dx = rx * math.sqrt(1 - dy * dy)
            for x in range(int(round(cx - dx)), int(round(cx + dx)) + 1):
                ang = math.degrees(math.atan2(y + 0.5 - cy, x + 0.5 - cx))   # 0 right, 90 down
                # ceiling (-135..-45), floor (45..135), walls in between
                rib = abs((t * 5) - round(t * 5)) < 0.035
                if -128 < ang < -52:
                    c = DGREY
                    if abs(ang + 90) < 7:
                        c = YELLOW if not rib else WHITE        # the light strip
                elif 52 < ang < 128:
                    c = DGREY if int(t * 24) % 2 else BLACK     # the floor grating
                else:
                    sector = int((ang + 180) / 12)
                    c = WHITE if sector % 2 else LGREY          # quilted padding
                    if abs(abs(ang) - 52) < 4 or abs(abs(ang) - 128) < 4:
                        c = BROWN                               # the trim
                if rib and not (52 < ang < 128):
                    c = BLACK
                v.px(x, y, c)
    # the back wall
    cx, cy, rx, ry = ring(1.0)
    rx, ry = int(rx), int(ry)
    v.ellipse(int(cx), int(cy), rx, ry, BLACK)
    v.ellipse(int(cx), int(cy), rx - 1, ry - 1, LGREY)
    v.ellipse(int(cx), int(cy) - 12, 8, 8, BLACK)                # porthole
    v.ellipse(int(cx), int(cy) - 12, 6, 6, DGREY)
    v.ellipse(int(cx), int(cy) - 12, 5, 5, BLACK)
    for sx, sy in ((-2, -14), (2, -10), (3, -15), (-3, -9)):
        v.px(int(cx) + sx, int(cy) + sy, WHITE)
    v.rect(int(cx) - 16, int(cy) + 2, int(cx) + 16, int(cy) + 14, BLACK)   # the console
    v.rect(int(cx) - 15, int(cy) + 3, int(cx) + 15, int(cy) + 13, DGREY)
    v.rect(int(cx) - 13, int(cy) + 5, int(cx) - 6, int(cy) + 9, LGREEN)
    v.rect(int(cx) - 4, int(cy) + 5, int(cx) + 3, int(cy) + 9, LCYAN)
    v.ellipse(int(cx) + 10, int(cy) + 8, 3, 3, BLACK)               # LAUNCH
    v.ellipse(int(cx) + 10, int(cy) + 8, 2, 2, LRED)
    v.px(int(cx) - 12, int(cy) + 11, YELLOW)
    v.px(int(cx) - 9, int(cy) + 11, LRED)
    v.px(int(cx) - 6, int(cy) + 11, LGREEN)
    # the hatch ring and its door, swung open to the left
    hx, hy = CAB
    for k, c in ((5, BLACK), (4, DGREY), (2, LGREY), (1, DGREY), (0, BLACK)):
        pass
    _ring(v, hx, hy, HATCH[0] + 5, HATCH[1] + 5, HATCH[0], HATCH[1], DGREY)
    _ellipse_frame(v, hx, hy, HATCH[0] + 5, HATCH[1] + 5, BLACK)
    _ellipse_frame(v, hx, hy, HATCH[0], HATCH[1], BLACK)
    for k in range(12):
        a = math.radians(k * 30 + 15)
        v.px(int(hx + (HATCH[0] + 2.5) * math.cos(a)), int(hy + (HATCH[1] + 2.5) * math.sin(a)),
             LGREY)
    if hatch_open:
        dx = hx - HATCH[0] - 14
        v.poly([(dx, hy - 52), (dx + 9, hy - 62), (dx + 9, hy + 62), (dx, hy + 52)], BLACK)
        v.poly([(dx + 1, hy - 51), (dx + 8, hy - 59), (dx + 8, hy + 59), (dx + 1, hy + 51)], LGREY)
        v.vline(dx + 4, hy - 50, hy + 50, DGREY)
        v.rect(dx + 5, hy - 4, dx + 7, hy + 4, LRED)               # the handle
        for y in (hy - 40, hy + 40):
            v.rect(dx + 9, y - 2, hx - HATCH[0] - 4, y + 2, BLACK)     # hinges
            v.rect(dx + 9, y - 1, hx - HATCH[0] - 4, y + 1, DGREY)
    # the old label, now on the hatch rim
    import bruise
    bruise.text(v, hx - 12, hy - HATCH[1] - 12, "SEATS 1", BLACK)


def _ellipse_frame(v, cx, cy, rx, ry, c):
    for k in range(360 * 2):
        a = math.radians(k / 2)
        v.px(int(round(cx + rx * math.cos(a))), int(round(cy + ry * math.sin(a))), c)


def _ring(v, cx, cy, rx1, ry1, rx2, ry2, c):
    for y in range(cy - ry1, cy + ry1 + 1):
        for x in range(cx - rx1, cx + rx1 + 1):
            o = ((x - cx) / rx1) ** 2 + ((y - cy) / ry1) ** 2
            i = ((x - cx) / rx2) ** 2 + ((y - cy) / ry2) ** 2
            if o <= 1.0 and i > 1.0:
                v.px(x, y, c)


def seat(v):
    """The pilot's seat on the cabin floor, facing the console."""
    cx, cy, rx, ry = ring(0.55)
    fx, fy = int(cx), int(cy + ry * 0.92)        # the floor at that depth
    v.rect(fx - 9, fy - 34, fx + 9, fy - 12, BLACK)         # the backrest (we see its back)
    v.rect(fx - 8, fy - 33, fx + 8, fy - 13, DGREY)
    v.rect(fx - 5, fy - 40, fx + 5, fy - 33, BLACK)         # the headrest
    v.rect(fx - 4, fy - 39, fx + 4, fy - 34, DGREY)
    v.vline(fx - 4, fy - 31, fy - 14, LRED)                 # the harness
    v.vline(fx + 4, fy - 31, fy - 14, LRED)
    v.rect(fx - 11, fy - 13, fx + 11, fy - 9, BLACK)        # the seat pan
    v.rect(fx - 10, fy - 12, fx + 10, fy - 10, LGREY)
    v.rect(fx - 1, fy - 8, fx + 1, fy - 1, BLACK)           # the post
    v.hline(fx - 7, fx + 7, fy, BLACK)


def cabin_pic(with_seat=True, crew=False, parcel=True):
    p = Picture()
    v = p.vis
    cabin(v)
    if with_seat:
        seat(v)
    if crew:
        import bruise
        cx, cy, rx, ry = ring(0.45)
        bruise.crew(v, int(cx) + 4, int(cy + ry * 0.95), 2, parcel)
    p.pri.rect(0, 0, 159, 167, 4)
    return p


# ------------------------------------------------------------------- the game
def junk(v):
    """Gorp's junk on the cabin floor, piled in and on the seat: a mop, a
    bucket, a tyre, a crate with magazines, a rubber duck, an empty
    glurb-spray can."""
    v.line(58, 82, 66, 126, BLACK)                          # the mop
    v.line(59, 82, 67, 126, BROWN)
    v.rect(61, 125, 71, 131, BLACK)
    v.rect(62, 126, 70, 130, WHITE)
    for x in (63, 66, 69):
        v.vline(x, 128, 131, LGREY)
    v.rect(70, 113, 84, 132, BLACK)                         # the bucket
    v.rect(71, 114, 83, 131, LBLUE)
    v.hline(71, 83, 116, BLUE)
    v.line(70, 113, 77, 106, BLACK)
    v.line(77, 106, 84, 113, BLACK)
    v.ellipse(93, 121, 11, 10, BLACK)                       # the tyre
    v.ellipse(93, 121, 9, 8, DGREY)
    v.ellipse(93, 121, 4, 3, BROWN)
    v.ellipse(93, 108, 3, 2, BLACK)                         # the duck on it
    v.ellipse(93, 108, 2, 1, YELLOW)
    v.ellipse(91, 105, 2, 2, YELLOW)
    v.px(89, 105, BROWN)
    v.px(91, 104, BLACK)
    v.rect(102, 106, 120, 132, BLACK)                       # the crate
    v.rect(103, 107, 119, 131, BROWN)
    v.line(103, 107, 119, 131, BLACK)
    v.line(119, 107, 103, 131, BLACK)
    v.rect(104, 101, 116, 106, BLACK)                       # magazines
    v.rect(105, 102, 115, 103, LRED)
    v.rect(105, 104, 115, 105, LGREY)
    v.rect(48, 118, 56, 132, BLACK)                         # the spray can, empty
    v.rect(49, 119, 55, 131, LGREEN)
    v.rect(51, 116, 53, 118, DGREY)
    import bruise
    bruise.text(v, 51, 123, "G", BLACK)


def view_pod_things():
    """View 19 (v0.27): 0 Gorp's junk, 1 the seat, on the cabin's floor."""
    import bruise
    j, bruise.POS["junk"] = bruise.cel_of([junk])
    st, bruise.POS["seat"] = bruise.cel_of([seat])
    return build_view([j, st], "Pod junk and seat")


def _group(loops, cx=80, cy=84):
    """loops: per loop a list of pod_layer keyword dicts, all drawn round the
    same centre and cropped to one box, so switching loops keeps the pod in
    place. Returns (cel loops, (dx, dy)): position the object at
    (centre_x - dx, centre_y + dy)."""
    import numpy as np
    lays = [[] for _ in loops]
    for li, specs in enumerate(loops):
        for kw in specs:
            lay = Layer(255)
            pod_layer(lay, cx, cy, **kw)
            lays[li].append(lay)
    m = np.zeros((168, 160), dtype=bool)
    for ll in lays:
        for lay in ll:
            m |= lay.a != 255
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    out = []
    for ll in lays:
        cels = []
        for lay in ll:
            a = lay.a[y0:y1 + 1, x0:x1 + 1]
            c = Cel.__new__(Cel)
            c.pix = [[None if v == 255 else int(v) for v in row] for row in a]
            c.w, c.h = int(x1 - x0 + 1), int(y1 - y0 + 1)
            cels.append(c)
        out.append(cels)
    return out, (int(cx - x0), int(y1 - cy))


def _turn(L, R, n=8, **kw):
    return [dict(L=L, R=R, angle=360.0 * k / n, **kw) for k in range(n)]


POD_POS = {}


def view_pod():
    """View 34, the tumbling pod: 0 medium, 1 medium with the glurb (film
    18); 2 big with the glurb, 3 the glurb red-hot, 4 big without it, 5
    upright with the retro flames (2 cels), 6 upright with the airbags
    (room 19); 7 small (the asteroid field, 118). Loops 0-1 share one box,
    2-6 another, so a loop switch keeps the pod where it is."""
    med, POD_POS["med"] = _group([_turn(30, 10), _turn(30, 10, glurb=1)])
    big, POD_POS["big"] = _group([_turn(46, 15, glurb=1), _turn(46, 15, glurb=2),
                                  _turn(46, 15),
                                  [dict(L=46, R=15, angle=0, flame=1),
                                   dict(L=46, R=15, angle=0, flame=2)],
                                  [dict(L=46, R=15, angle=0, bags=True)]])
    small, POD_POS["small"] = _group([_turn(16, 5, glurb=1)])
    return build_view(med + big + small, "The escape pod tumbling")


RIP_AT = (90, 17)             # the Rust in Peace's top-left corner on pic 18
RIP_CELS = []


def view_rip_breakup():
    """View 35 (v0.27, the author: the Rust in Peace should go to pieces in
    the background, together with the yellow glurbs): 0 one loop of ten
    cels: glurbs cling to her, flashes, she breaks in three, the pieces
    drift apart and crumble, the glurbs with them, then only bits."""
    import fuzzbol
    import bruise
    src = fuzzbol.view48()[0][0]
    W, H = src.w, src.h
    ox, oy = RIP_AT
    cuts = (0, W * 35 // 100, W * 68 // 100, W)
    # per piece: drift per step (dx, dy)
    drift = ((-1.6, 0.9), (0.2, 1.3), (1.7, -0.6))
    rnd = random.Random(35)
    keep = [[rnd.random() for _ in range(W)] for _ in range(H)]
    glurb_spots = ((W * 18 // 100, 4, 0), (W * 52 // 100, H - 4, 1), (W * 84 // 100, 6, 2))

    def frame(k):
        def d(l):
            split = max(0, k - 1)                  # steps since she broke
            erode = max(0.0, (k - 5) * 0.22)       # how much of her has crumbled
            for p in range(3):
                dx, dy = drift[p]
                sx, sy = int(round(dx * split * 2.2)), int(round(dy * split * 2.2))
                for j in range(H):
                    for i in range(cuts[p], cuts[p + 1]):
                        c = src.pix[j][i]
                        if c is None or keep[j][i] < erode:
                            continue
                        edge = k >= 2 and (i in (cuts[p], cuts[p + 1] - 1))
                        l.px(ox + i + sx, oy + j + sy, BLACK if edge else c)
            if k < 9:
                for gx, gy, p in glurb_spots:
                    dx, dy = drift[p]
                    s = 0.2 + 0.03 * min(k, 3)
                    if k >= 7:
                        s *= 0.6
                    bruise.big_glurb(l, ox + gx + int(dx * max(0, k - 1) * 2.2),
                                     oy + gy + int(dy * max(0, k - 1) * 2.2),
                                     s, 1.2, seed=7 + p, phase=k * 0.7)
            if k in (1, 2, 4, 6):                   # flashes
                fx = ox + cuts[1 + (k // 2) % 2] + (2 if k > 2 else 0)
                fy = oy + H // 2
                l.ellipse(fx, fy, 4 + k // 2, 3 + k // 3, LRED)
                l.ellipse(fx, fy, 2 + k // 3, 2, YELLOW)
                l.px(fx, fy, WHITE)
            if k >= 3:                              # flying bits
                r2 = random.Random(100 + k)
                for _ in range(6 + k * 2):
                    a = r2.uniform(0, 6.28)
                    dist = r2.uniform(2, 6 + k * 3)
                    l.px(int(ox + W / 2 + math.cos(a) * dist * 1.6),
                         int(oy + H / 2 + math.sin(a) * dist),
                         r2.choice((LGREY, DGREY, BROWN, YELLOW)))
        return d
    cels, pos = bruise.cel_of([frame(k) for k in range(11)])
    POD_POS["rip"] = pos
    RIP_CELS[:] = cels
    return build_view([cels], "The Rust in Peace goes to pieces")


def build_pod(out_dir, preview_dir=None):
    """Called by bruise.build() when NEW_POD is set."""
    pics = {17: cabin_pic(with_seat=False), 117: cabin_pic(False, True),
            18: eject_pic(), 19: fall_pic(),
            217: cabin_pic(False, True, parcel=False)}       # the three in, PIDGE outside
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    views = {19: view_pod_things(), 34: view_pod(), 35: view_rip_breakup()}
    for n, data in views.items():
        with open(f"{out_dir}/view/{n}.agiview", "wb") as f:
            f.write(data)
    if os.environ.get("BRUISE_POS"):
        print("POD", POD_POS)


# ------------------------------------------------------------------- drafts
def draft(out=os.path.join(HERE, "..", "drafts")):
    from PIL import Image, ImageDraw
    os.makedirs(out, exist_ok=True)
    # 1 the turning pod, big, eight cels
    big = []
    for k in range(8):
        lay = Layer(255)
        pod_layer(lay, 80, 84, 46, 15, k * 45)
        big.append(lay)
    # 2 the scenes
    p18 = eject_pic()
    import bruise
    for x, y, ang, s in ((120, 40, 30, 0.6),):
        pass
    pod_layer(p18.vis, 70, 92, 30, 10, 200, glurb=1)
    p19a = fall_pic()
    pod_layer(p19a.vis, 80, 70, 46, 15, 125, glurb=2)
    p19b = fall_pic()
    pod_layer(p19b.vis, 80, 74, 46, 15, 0, flame=2)
    p19c = fall_pic()
    pod_layer(p19c.vis, 80, 74, 46, 15, 0, bags=True)
    scenes = [("18 de pod los (tuimelt, glurb op de koepel)", p18.vis.a),
              ("19 vallen naar de grijze planeet (glurb gloeit)", p19a.vis.a),
              ("19 retroraketten: hij staat stil", p19b.vis.a),
              ("19 airbags", p19c.vis.a),
              ("17 binnen: de cabine door het open luik", cabin_pic().vis.a),
              ("117 met z'n vieren erin gepropt", cabin_pic(False, True).vis.a)]
    imgs = [render(a, 3) for _, a in scenes]
    w, h = imgs[0].width, imgs[0].height
    # the cels strip
    strip = Image.new("RGB", (w * 2 + 8, 130), (40, 40, 40))
    for k, lay in enumerate(big):
        sub = lay.a[44:124, 40:120].copy()
        sub[sub == 255] = DGREY
        im = render(sub, 3)
        im = im.resize((120, 120), Image.NEAREST)
        strip.paste(im, (6 + k * 125, 4))
    sheet = Image.new("RGB", (w * 2 + 8, (h + 22) * 3 + 150), (40, 40, 40))
    d = ImageDraw.Draw(sheet)
    d.text((6, 2), "de pod tuimelt: 8 standen (zelfde tekening, elke hoek)", fill=(255, 255, 255))
    sheet.paste(strip, (0, 14))
    for i, ((name, _), im) in enumerate(zip(scenes, imgs)):
        x, y = (i % 2) * (w + 8), 150 + (i // 2) * (h + 22)
        sheet.paste(im, (x, y + 16))
        d.text((x + 4, y + 2), name, fill=(255, 255, 255))
    sheet.save(f"{out}/v0.23_pod.png")


if __name__ == "__main__":
    draft()
