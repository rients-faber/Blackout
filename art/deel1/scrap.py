"""Shared drawing for the scrap planet (part 3): a dry yellow world under two
burning suns, a hot orange sky, mountains of scrap on the horizon, yellow
sand with wind ripples, and heaps of junk everywhere: hull plates, tyres,
pipes, broken robots, the odd tail fin. Clean flat shapes with black
outlines, calm bands instead of speckle.

Each field module picks its own heaps and exits; see scrap_fields.py.
"""

import math
import random

from agi import *
from jungle import dith

HORIZON = 80           # where the sand meets the sky
WALK_TOP = 90          # Stanley walks below this


def desert_sky(v, suns=((118, 20, 9), (34, 32, 5)), horizon=HORIZON):
    """A hot sky in calm bands: brown-orange at the top, red, then a
    yellow glow at the horizon; two white suns with yellow rims."""
    for y in range(0, horizon + 1):
        t = y / horizon
        if t < 0.35:
            c1, c2, d = BROWN, LRED, (t / 0.35) * 0.5
        elif t < 0.7:
            c1, c2, d = LRED, YELLOW, ((t - 0.35) / 0.35) * 0.5
        else:
            c1, c2, d = YELLOW, WHITE, ((t - 0.7) / 0.3) * 0.25
        level = round(d * 4) / 4          # calm, stepped bands
        for x in range(160):
            v.px(x, y, c2 if dith(x, y, level) else c1)
    for cx, cy, r in suns:
        v.ellipse(cx, cy, r + 2, round((r + 2) * 1.6), YELLOW)
        v.ellipse(cx, cy, r, round(r * 1.6), WHITE)


def junk_tower(v, cx, base, h, rnd, c=BROWN, edge=DGREY):
    """A tall tower of junk stacked up anyhow (boxes, slabs, a pole on
    top), seen from far off as a flat silhouette."""
    y = base
    w = rnd.randint(10, 16)
    x = cx
    while y > base - h:
        bh = rnd.randint(3, 7)
        bw = max(4, w + rnd.randint(-5, 4))
        x0 = x - bw // 2 + rnd.randint(-2, 2)
        v.rect(x0, y - bh, x0 + bw, y, c)
        v.hline(x0, x0 + bw, y - bh, edge)
        if rnd.random() < 0.3:
            v.px(x0 + rnd.randint(1, bw - 1), y - bh + 2, edge)
        y -= bh
        w = max(5, w - rnd.randint(0, 2))
        x += rnd.randint(-2, 2)
    if rnd.random() < 0.6:
        v.vline(x, y - rnd.randint(6, 12), y, edge)
    return x, y


def far_scrap(p, seed, horizon=HORIZON):
    """The skyline of the scrap planet (after the author's reference
    pictures): low hills of junk along the horizon, and tall towers of
    junk stacked up anyhow, with sagging cables between them. Far ones
    in brown, a few nearer ones darker."""
    v = p.vis
    rnd = random.Random(seed)
    # low hills
    x = -4
    while x < 164:
        w = rnd.randint(14, 30)
        h = rnd.randint(4, 10)
        pts = [(x, horizon)]
        for k in range(1, 6):
            pts.append((x + w * k // 6, horizon - h + rnd.randint(-3, 2)))
        pts.append((x + w, horizon))
        v.poly(pts, BROWN)
        x += w - rnd.randint(2, 6)
    # towers, far (brown) then near (grey)
    tops = []
    for k in range(rnd.randint(4, 6)):
        cx = rnd.randint(4, 156)
        tops.append(junk_tower(v, cx, horizon, rnd.randint(16, 40), rnd))
    for k in range(rnd.randint(1, 2)):
        cx = rnd.randint(10, 150)
        junk_tower(v, cx, horizon + 2, rnd.randint(26, 48), rnd, DGREY, BLACK)
    # cables between some of the towers
    tops.sort()
    for (xa, ya), (xb, yb) in zip(tops, tops[1:]):
        if rnd.random() < 0.6 and abs(xb - xa) < 50:
            n = max(1, abs(xb - xa))
            for i in range(n + 1):
                xx = xa + (xb - xa) * i // n
                yy = round(ya + (yb - ya) * i / n + 5 * math.sin(math.pi * i / n)) + 4
                v.px(xx, yy, DGREY)
    v.hline(0, 159, horizon, BROWN)


def sand(p, seed, horizon=HORIZON):
    """Yellow sand with a few brown wind ripples, and the priority bands."""
    v, pr = p.vis, p.pri
    rnd = random.Random(seed)
    v.rect(0, horizon + 1, 159, 167, YELLOW)
    for _ in range(26):
        y = rnd.randint(horizon + 4, 165)
        x = rnd.randint(-10, 150)
        n = rnd.randint(6, 18) + (y - horizon) // 6
        for i in range(n):
            v.px(x + i, y + round(math.sin(i / 3) * 0.8), BROWN)
    for y in range(horizon + 1, 168):
        pr.hline(0, 159, y, band(y))


def solid(p, before, base, x0=None, x1=None):
    """Everything drawn since 'before' gets the priority of its base line;
    a priority-0 footprint along the base keeps Stanley out."""
    p.pri.a[p.vis.a != before] = band(base)
    if x0 is not None:
        p.pri.hline(max(0, x0), min(159, x1), base, 0)


def plate_shape(v, x, y, w, h, c=LGREY, lean=0):
    """A piece of hull plating: a quadrilateral with rivets."""
    pts = [(x, y + h), (x + lean, y), (x + w + lean, y), (x + w, y + h)]
    v.poly(pts, c)
    for i in range(len(pts)):
        v.line(*pts[i], *pts[(i + 1) % 4], BLACK)
    for k in range(2, w - 1, 4):
        v.px(x + k + lean // 2, y + 1, DGREY)


def tyre(v, cx, cy, r):
    v.ellipse(cx, cy, r, round(r * 1.5), BLACK)
    v.ellipse(cx, cy, max(1, r - 2), max(1, round((r - 2) * 1.5)), DGREY)
    v.ellipse(cx, cy, max(1, r // 3), max(1, round(r / 3 * 1.5)), LGREY)


def robot_head(v, x, y):
    v.rect(x, y, x + 6, y + 4, LGREY)
    v.frame(x, y, x + 6, y + 4, BLACK)
    v.px(x + 2, y + 2, LRED)
    v.px(x + 4, y + 2, LRED)
    v.vline(x + 3, y - 2, y - 1, BLACK)


def fridge(v, x, y, w, h, c=WHITE):
    v.rect(x, y - h, x + w, y, c)
    v.frame(x, y - h, x + w, y, BLACK)
    v.hline(x, x + w, y - h + h // 3, BLACK)
    v.vline(x + w - 2, y - h + 2, y - h + h // 3 - 2, DGREY)
    v.vline(x + w - 2, y - h + h // 3 + 2, y - 2, DGREY)
    v.px(x + 2, y - h + 1, BROWN)


def crate(v, x, y, w, h, c=BROWN):
    v.rect(x, y - h, x + w, y, c)
    v.frame(x, y - h, x + w, y, BLACK)
    v.line(x, y - h, x + w, y, BLACK)
    if w > 5:
        v.hline(x + 1, x + w - 1, y - h // 2, BLACK)


def barrel(v, x, y, w, h, c=DGREY):
    v.rect(x, y - h, x + w, y, c)
    v.frame(x, y - h, x + w, y, BLACK)
    for yy in (y - h + 2, y - 2):
        v.hline(x + 1, x + w - 1, yy, BLACK if c != BLACK else DGREY)
    v.vline(x + 1, y - h + 1, y - 1, LGREY if c == DGREY else YELLOW)


def corrugated(v, x, y, w, h, c=BLUE, lean=0):
    pts = [(x, y), (x + lean, y - h), (x + w + lean, y - h), (x + w, y)]
    v.poly(pts, c)
    for k in range(0, w, 2):
        v.line(x + k, y, x + k + lean, y - h, LBLUE if c == BLUE else BLACK)
    for i in range(4):
        v.line(*pts[i], *pts[(i + 1) % 4], BLACK)


ITEMS = ("plate", "plate", "tyre", "pipe", "robot", "fridge", "crate", "crate",
         "barrel", "barrel", "sheet", "sheet")
RUST = (BROWN, BROWN, LRED, RED, DGREY)


def junk_heap(p, cx, base, w, h, seed, solid_heap=True):
    """A heap of junk with volume: a dark mound of rubble, and on it, from
    the back to the front, all sorts of things piled up anyhow: fridges,
    crates, barrels, blue corrugated sheets, rusty hull plates, tyres,
    pipes, the odd robot head. Solid: Stanley walks round it."""
    v = p.vis
    rnd = random.Random(seed)
    before = v.a.copy()

    def env(x):
        """The height of the heap at x."""
        t = (x - (cx - w / 2)) / w
        if not 0 <= t <= 1:
            return 0
        return round(h * math.sin(math.pi * t) ** 0.6)

    # the mound of rubble
    pts = [(cx - w // 2, base)]
    for k in range(1, 10):
        x = round(cx - w / 2 + w * k / 10)
        pts.append((x, base - env(x) + rnd.randint(-2, 1)))
    pts.append((cx + w // 2, base))
    mound = rnd.choice((BROWN, BROWN, DGREY))
    v.poly(pts, mound)
    for i in range(len(pts) - 1):
        v.line(*pts[i], *pts[i + 1], BLACK)
    for _ in range(w // 2):
        x = rnd.randint(cx - w // 2 + 2, cx + w // 2 - 2)
        y = rnd.randint(base - env(x), base)
        if 0 <= x < 160 and 0 <= y < 168 and v.a[y, x] == mound:
            v.px(x, y, rnd.choice((BROWN, BLACK, DGREY, RED)))
    # the things on it, back (high) to front (low)
    things = []
    for _ in range(max(6, w // 3)):
        x = rnd.randint(cx - w // 2 + 1, cx + w // 2 - 9)
        top = base - env(x + 4)
        y = rnd.randint(top + 1, max(top + 2, base))
        things.append((y, x, rnd.choice(ITEMS)))
    for y, x, kind in sorted(things):
        if kind == "plate":
            plate_shape(v, x, y - 7, rnd.randint(8, 15), rnd.randint(5, 9),
                        rnd.choice((LGREY, BROWN, LRED, LCYAN)), rnd.randint(-3, 3))
        elif kind == "tyre":
            tyre(v, x + 4, y - 4, rnd.randint(3, 5))
        elif kind == "pipe":
            x2 = x + rnd.randint(-8, 10)
            y2 = y - rnd.randint(6, 14)
            v.line(x, y, x2, y2, BLACK)
            v.line(x + 1, y, x2 + 1, y2, LGREY)
            v.line(x + 2, y, x2 + 2, y2, BLACK)
        elif kind == "robot":
            robot_head(v, x, y - 5)
        elif kind == "fridge":
            fridge(v, x, y, rnd.randint(6, 9), rnd.randint(11, 17),
                   rnd.choice((WHITE, LGREY, LCYAN)))
        elif kind == "crate":
            crate(v, x, y, rnd.randint(7, 12), rnd.randint(5, 9), rnd.choice(RUST))
        elif kind == "barrel":
            barrel(v, x, y, rnd.randint(5, 7), rnd.randint(8, 11),
                   rnd.choice((DGREY, BROWN, LRED, BLUE)))
        else:
            corrugated(v, x, y, rnd.randint(9, 16), rnd.randint(6, 10),
                       rnd.choice((BLUE, BLUE, LRED, LGREY)), rnd.randint(-3, 3))
    if solid_heap:
        solid(p, before, min(base, 167), cx - w // 2 + 2, cx + w // 2 - 2)
    else:
        p.pri.a[v.a != before] = band(base)


def tracks(p, pts, seed, width=3):
    """The tracks of a crawler that works the scrap fields: two treads of
    churned sand along a curve through pts, with tread marks across them.
    The paths people take, here made by machines."""
    v = p.vis
    # a smooth curve through the points (Catmull-Rom)
    curve = []
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        n = max(4, int(math.hypot(p2[0] - p1[0], p2[1] - p1[1])))
        for k in range(n):
            t = k / n
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t * t
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t ** 3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t * t
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t ** 3)
            curve.append((x, y))
    for i in range(1, len(curve)):
        (xa, ya), (xb, yb) = curve[i - 1], curve[i]
        dx, dy = xb - xa, yb - ya
        d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d * 0.6           # flatter across, for perspective
        scale = 0.7 + 0.6 * (ya - HORIZON) / (167 - HORIZON)
        for side in (-1, 1):
            for k in range(width):
                off = side * (3 + k) * scale * 1.6
                x, y = round(xa + nx * off), round(ya + ny * off)
                if 0 <= x < 160 and HORIZON < y < 168 and v.a[y, x] == YELLOW:
                    v.px(x, y, BROWN if (i + k) % 3 else YELLOW)
    return curve


def hot_edge(x0, x1, y, seed):
    """The wavy edge of the hot sand at row y: (left, right)."""
    wob = round(6 * math.sin(y / 7 + seed) + 3 * math.sin(y / 2.7 + seed * 2))
    if x0 <= 0:
        return 0, x1 + wob
    return x0 + wob, x1


def hot_sand(p, x0, x1, seed, horizon=HORIZON):
    """The deadly bit: soft, glowing sand that ripples and bubbles in the
    heat, with a wavy, crumbling edge. Everything sinks into it."""
    v = p.vis
    rnd = random.Random(seed)
    for y in range(horizon + 1, 168):
        lo, hi = hot_edge(x0, x1, y, seed)
        for x in range(max(0, lo - 3), min(159, hi + 3) + 1):
            inside = lo <= x <= hi
            if not inside:
                # a crumbling fringe of darker sand
                if dith(x, y, 0.5):
                    v.px(x, y, BROWN)
                continue
            wave = math.sin(x / 5 + y / 3) + math.sin(y / 2 - x / 9)
            v.px(x, y, LRED if wave > 1.1 else (YELLOW if wave > -0.6 else BROWN))
    for _ in range(14):
        y = rnd.randint(horizon + 6, 162)
        lo, hi = hot_edge(x0, x1, y, seed)
        if hi - lo < 8:
            continue
        x = rnd.randint(lo + 3, hi - 3)
        v.ellipse(x, y, 2, 1, WHITE)
        v.px(x, y, LRED)
    # half-sunk junk: the tip of a fin, slowly going under
    fx = (max(0, x0) + x1) // 2
    v.poly([(fx, 130), (fx + 4, 120), (fx + 6, 130)], DGREY)
    v.line(fx, 130, fx + 4, 120, BLACK)
    v.line(fx + 4, 120, fx + 6, 130, BLACK)


def guard_tower(p, x, base, facing=1):
    """A guard tower with a robot sentry and a laser gun on top."""
    v = p.vis
    before = v.a.copy()
    v.rect(x - 2, base - 40, x + 2, base, DGREY)
    v.frame(x - 2, base - 40, x + 2, base, BLACK)
    for y in range(base - 36, base, 6):
        v.line(x - 2, y, x + 2, y + 5, BLACK)
    v.rect(x - 8, base - 50, x + 8, base - 40, LGREY)
    v.frame(x - 8, base - 50, x + 8, base - 40, BLACK)
    v.hline(x - 9, x + 9, base - 51, BLACK)
    # the sentry
    v.rect(x - 3, base - 58, x + 3, base - 51, DGREY)
    v.frame(x - 3, base - 58, x + 3, base - 51, BLACK)
    v.px(x - 1, base - 56, LRED)
    v.px(x + 1, base - 56, LRED)
    v.line(x + facing * 3, base - 54, x + facing * 11, base - 55, BLACK)
    v.px(x + facing * 12, base - 55, LRED)
    v.hline(x - 6, x + 6, base - 44, YELLOW)
    v.hline(x - 6, x + 6, base - 43, BLACK)
    solid(p, before, base, x - 3, x + 3)


def fence(p, y, x0=0, x1=159, hole=None, weak=None, front=False):
    """A tall chain-link fence along the back of a field, posts every 20
    pixels, barbed wire on top. hole: (x0, x1) of a cut opening; weak: the
    rusty, sagging stretch where it can be cut (drawn while still whole).
    front: the fence runs along the bottom of the screen, in front of
    Stanley (its pixels get priority 15)."""
    v, pr = p.vis, p.pri
    top = y - 30
    before = v.a.copy()
    for x in range(x0, x1 + 1):
        if hole and hole[0] <= x <= hole[1]:
            continue
        rusty = weak and weak[0] <= x <= weak[1]
        for yy in range(top, y + 1):
            if (x + yy) % 4 == 0 or (x - yy) % 4 == 0:
                if rusty:
                    sag = abs(x - (weak[0] + weak[1]) // 2) < 8 and yy < top + 4
                    if not sag:
                        v.px(x, yy, BROWN if (x * 3 + yy) % 5 < 3 else LGREY)
                else:
                    v.px(x, yy, LGREY)
    for x in range(x0, x1 + 1, 20):
        v.rect(x, top - 3, x + 1, y, DGREY)
        v.vline(x, top - 3, y, BLACK)
    for x in range(x0, x1 + 1):
        v.px(x, top - 4 + (x % 3 == 0), BLACK)
        if x % 5 == 0:
            v.px(x, top - 5, LGREY)
    if hole:
        hx0, hx1 = hole
        v.line(hx0, top + 8, hx0 + 3, y, LGREY)
        v.line(hx1, top + 8, hx1 - 3, y, LGREY)
        v.hline(hx0, hx1, top + 6, LGREY)
    if front:
        pr.a[v.a != before] = 15
    fence_barrier(p, y, x0, x1, hole, front)


def fence_barrier(p, y, x0=0, x1=159, hole=None, front=False):
    """Nobody walks through the fence (except through the hole). Drawn
    again at the very end of a picture, so nothing drawn later breaks it."""
    if front:
        # Stanley stays above the fence, or walks down through the hole
        top = y - 33
        for x in range(x0, x1 + 1):
            if not (hole and hole[0] + 2 <= x <= hole[1] - 2):
                p.pri.px(x, top, 0)
        if hole:
            p.pri.vline(hole[0] + 1, top, 167, 0)
            p.pri.vline(hole[1] - 1, top, 167, 0)
    for yy in (y + 1, y + 2):
        if yy > 167:
            continue
        for x in range(x0, x1 + 1):
            if not (hole and hole[0] + 2 <= x <= hole[1] - 2):
                p.pri.px(x, yy, 0)
            elif yy == y + 1:
                p.pri.px(x, yy, band(yy))


def frame(v, seed=3009):
    rnd = random.Random(seed)
    for x in range(160):
        v.vline(x, 0, rnd.randint(0, 1), BLACK)
        v.vline(x, 166 + rnd.randint(0, 1), 167, BLACK)
