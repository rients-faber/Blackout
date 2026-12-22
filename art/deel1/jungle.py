"""Shared drawing for the jungle screens, in the look of the author's
reference pictures (room 8 was the model): a night jungle under a huge pale
moon, lilac fog glowing where a trail leads off, giant tree-mushrooms with
dark leafy tops and turquoise glowing gills, little glowing pink mushrooms
with white spots, purple moss, grey stony trails, turquoise water, teal,
orange and green fronds, dark curling vines and black jagged edges.

Each room module picks its own trails, trees, water and so on and calls
these functions in the usual order (see room8_arrival.build_pic).
"""

import math
import random

from agi import *

HORIZON = 96          # the back of the walkable ground
WALL_PRI = 6          # the jungle wall at the back: smoke behind it hides


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def dith(x, y, t):
    """True where an ordered dither of density t (0..1) is set."""
    return BAYER[y % 4][x % 4] < t * 16


def near(mask, x, y, d):
    y0, y1 = max(0, y - d), min(H, y + d + 1)
    x0, x1 = max(0, x - d), min(W, x + d + 1)
    return mask[y0:y1, x0:x1].any()


def trail(mask, pts, w0, w1, horizon=HORIZON):
    """Thick trail along a polyline, width going from w0 to w1."""
    n = len(pts) - 1
    for i, ((xa, ya), (xb, yb)) in enumerate(zip(pts, pts[1:])):
        steps = max(abs(xb - xa), abs(yb - ya), 1)
        for s in range(steps + 1):
            t = (i + s / steps) / n
            x = xa + (xb - xa) * s / steps
            y = ya + (yb - ya) * s / steps
            hw = (w0 + (w1 - w0) * t) / 2
            hh = max(1, hw / 3)
            for yy in range(round(y - hh), round(y + hh) + 1):
                for xx in range(round(x - hw), round(x + hw) + 1):
                    if 0 <= xx < W and horizon <= yy < H:
                        mask[yy, xx] = True


def walk_mask(trails, horizon=HORIZON):
    m = np.zeros((H, W), dtype=bool)
    for pts, w0, w1 in trails:
        trail(m, pts, w0, w1, horizon)
    return m


def path_mask(path):
    """Mask of a river-like path given as [(y, x, half width), ...]."""
    m = np.zeros((H, W), dtype=bool)
    for y, x, w in path:
        if 0 <= y < H:
            m[y, max(0, round(x - w)):max(0, round(x + w) + 1)] = True
    return m


# ---------------------------------------------------------------------------
# The background
# ---------------------------------------------------------------------------

def sky(v, moon=(118, 26, 22), seed=808):
    """Deep blue night sky with stars and a huge pale moon (cx, cy, r)."""
    v.rect(0, 0, 159, 167, BLUE)
    rnd = random.Random(seed)
    for _ in range(40):
        v.px(rnd.randint(0, 159), rnd.randint(0, 60), WHITE if rnd.random() < 0.5 else LCYAN)
    if not moon:
        return
    cx, cy, r = moon
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            dx, dy = (x - cx) * 2, (y - cy)
            if dx * dx + dy * dy <= r * r and 0 <= y < H and 0 <= x < W:
                # the lit crescent on the right, the rest faintly visible
                lx, ly = (x - cx + 7) * 2, (y - cy + 3)
                lit = lx * lx + ly * ly > (r - 2) ** 2
                c = LCYAN if lit else (LBLUE if (x + y) % 2 else BLUE)
                if lit and dx * dx + dy * dy > (r - 2) ** 2:
                    c = WHITE
                v.px(x, y, c)


def fog(v, glows=(80,), horizon=HORIZON):
    """Fog thickening towards the horizon, a lilac glow where a trail leads
    off at each x in glows."""
    for y in range(44, horizon + 1):
        t = ((y - 44) / (horizon - 44)) ** 1.5
        for x in range(160):
            if v.a[y, x] == BLUE and dith(x, y, t):
                v.a[y, x] = LBLUE
    for gx in glows:
        for y in range(horizon - 40, horizon + 1):
            for x in range(gx - 30, gx + 31):
                if not 0 <= x < W:
                    continue
                d = (((x - gx) / 26) ** 2 + ((y - horizon) / 40) ** 2) ** 0.5
                if d <= 1 and v.a[y, x] in (BLUE, LBLUE):
                    if dith(x, y, (1 - d) * 0.9):
                        v.a[y, x] = LMAGENTA
                    if d < 0.35 and dith(x + 1, y, (0.35 - d) * 2.5):
                        v.a[y, x] = WHITE


def tree_mushroom(p, cx, top, rx, base, trunk_w, far=False, pri=None):
    """A giant tree-like mushroom: a tall trunk, a dark leafy canopy, and
    underneath it a fan of gills that glows turquoise, narrowing down to the
    trunk. pri overrides the priority (default: the band of its base)."""
    v, pr = p.vis, p.pri
    if pri is None:
        pri = band(base) if not far else WALL_PRI
    trunk, edge = (BLUE, BLACK) if not far else (LBLUE, BLUE)
    depth = max(3, rx * 2 // 3)
    for y in range(top + depth - 1, base + 1):
        t = (y - top) / max(1, base - top)
        w = round(trunk_w * (0.7 + 0.8 * t ** 4))
        x0 = cx + round(1.5 * math.sin(y / 15))
        v.hline(x0 - w, x0 + w, y, trunk)
        if not far:
            for k in range(-w + 2, w - 1, 3):
                v.px(x0 + k + (y // 9) % 2, y, BLACK)
            v.px(x0 + w - 1, y, LBLUE)
        v.px(x0 - w, y, edge)
        v.px(x0 + w, y, edge)
        pr.hline(x0 - w, x0 + w, y, pri)
    # the glowing fan of gills: rays from the trunk top to the rim
    tip = (cx, top + depth)
    v.poly([(cx - rx, top), (cx + rx, top), tip], CYAN if not far else LCYAN)
    pr.poly([(cx - rx, top), (cx + rx, top), tip], pri)
    for i in range(-rx, rx + 1, 2):
        v.line(*tip, cx + i, top, LCYAN if not far else WHITE)
    for i in range(-rx + 1, rx, 4):
        v.line(cx + i, top, cx + round(i * 0.7), top + 2, WHITE)
    # the canopy on top: a dark leafy dome with a fringe hanging over the rim
    hgt = max(2, rx // 3)
    for i in range(-rx - 2, rx + 3):
        x = cx + i
        if not 0 <= x < W:
            continue               # (Layer.rect wraps negative x round)
        h = round(hgt * max(0, 1 - (i / (rx + 3)) ** 2) ** 0.5) + 1 + \
            round(1.2 * math.sin(i * 1.7) + math.sin(i / 2.2))
        h = max(1, h)
        v.vline(x, top - h, top, GREEN if not far else BLUE)
        pr.vline(x, top - h, top, pri)
        if not far:
            v.px(x, top - h, LGREEN if i % 3 else GREEN)
            if i % 3 == 0:
                v.px(x, top - h + 1, BLACK)
            if i % 5 == 0:
                v.vline(x, top, top + 1 + abs(i) % 3, GREEN)
                pr.vline(x, top, top + 1 + abs(i) % 3, pri)


def back_trees(p, specs, horizon=HORIZON):
    """Paler giant mushrooms further away in the fog: [(cx, top, rx), ...]."""
    for cx, top, rx in specs:
        tree_mushroom(p, cx, top, rx, horizon - 4, 1, far=True)


def jungle_wall(p, openings=(80,), dips=(), seed=81, horizon=HORIZON):
    """A dark wall of leaves along the back, with an opening at each x in
    openings (where a trail goes in) and a dip at each x in dips (where
    smoke can be seen rising behind it)."""
    v, pr = p.vis, p.pri
    rnd = random.Random(seed)
    for x in range(160):
        t = horizon - 14 + round(3 * math.sin(x / 6 + seed) + 2 * math.sin(x / 2.3))
        for dx in dips:
            if abs(x - dx) < 10:
                t += round(6 * math.cos((x - dx) / 10 * math.pi / 2))
        for ox in openings:
            if abs(x - ox) < 14:
                t = max(t, horizon - 2 + round(abs(x - ox) < 9))
        v.vline(x, t, horizon + 1, BLUE)
        v.px(x, t, CYAN if x % 3 else LCYAN)
        pr.vline(x, t, horizon - 1, WALL_PRI)
    for _ in range(90):
        x = rnd.randint(0, 159)
        if any(abs(x - ox) < 12 for ox in openings):
            continue
        y = rnd.randint(horizon - 10, horizon)
        frond(v, x, y, rnd.choice((-1, 1)), rnd.randint(3, 5), rnd.choice((CYAN, GREEN, BLACK)))


def frond(v, x, y, side, n, c, rib=None):
    """A drooping leaf: a curved fan of short strokes."""
    for i in range(n):
        xx = x + side * i
        yy = y - round(1.5 * math.sin(i / n * math.pi)) + i // 3
        v.px(xx, yy, c)
        v.px(xx, yy + 1, c)
        if rib is not None and i % 2:
            v.px(xx, yy, rib)


# ---------------------------------------------------------------------------
# The ground
# ---------------------------------------------------------------------------

def ground(p, walk, seed=88, horizon=HORIZON):
    """Purple moss with grey stony trails; priority bands on the ground."""
    v, pr = p.vis, p.pri
    rnd = random.Random(seed)
    for y in range(horizon, 168):
        t = (y - horizon) / (167 - horizon)
        for x in range(160):
            # purple moss, darker and bluer in the distance
            v.a[y, x] = MAGENTA if dith(x, y, 0.35 + 0.6 * t) else BLUE
        pr.hline(0, 159, y, band(y))
    ys, xs = np.nonzero(walk)
    for y, x in zip(ys, xs):
        v.a[y, x] = DGREY
    for _ in range(len(xs) // 30):
        i = rnd.randrange(len(xs))
        x, y = xs[i], ys[i]
        c = rnd.choice((LGREY, LGREY, BLACK, MAGENTA))
        v.hline(x, min(x + rnd.randint(0, 1), 159), y, c)


def water(v, path):
    """Turquoise glowing water along a path [(y, x, half width), ...]."""
    for y, x, w in path:
        for xx in range(round(x - w), round(x + w) + 1):
            if 0 <= xx < W and 0 <= y < H:
                edge = abs(xx - x) > w - 1
                v.a[y, xx] = CYAN if edge else (LCYAN if (xx * 3 + y) % 9 else WHITE)


def stepping_stones(v, stones):
    for sx, sy in stones:
        v.ellipse(sx, sy, 3, 2, DGREY)
        v.hline(sx - 2, sx + 1, sy - 2, LGREY)
        v.hline(sx - 1, sx, sy - 1, LGREY)
        v.hline(sx - 2, sx + 2, sy + 2, BLACK)
        v.hline(sx - 3, sx + 3, sy + 3, CYAN)


def plants(p, walk, wet, count=46, seed=818, horizon=HORIZON, keep_out=None):
    """Bushes of big leaves along the trails: teal, orange and green, and a
    dark rim along the trails so they read as paths through the bush.
    wet: mask of water that the leaves stay off; keep_out likewise."""
    v = p.vis
    keep = v.a.copy()
    rnd = random.Random(seed)
    off = wet if keep_out is None else (wet | keep_out)
    placed = tries = 0
    while placed < count and tries < 20000:
        tries += 1
        x, y = rnd.randint(0, 159), rnd.randint(horizon + 3, 166)
        if walk[y, x] or off[y, x] or not near(walk, x, y, 6):
            continue
        placed += 1
        c, rib = rnd.choice(((CYAN, LCYAN), (CYAN, LCYAN), (GREEN, LGREEN),
                             (BROWN, YELLOW), (LCYAN, WHITE)))
        n = rnd.randint(4, 8)
        for side in (-1, 1):
            for k in range(2):
                frond(v, x, y - k * 2, side, n - k * 2, c, rib)
        v.vline(x, y - 2, y + 1, BLACK)
    v.a[walk] = keep[walk]
    v.a[off] = keep[off]
    for y in range(horizon, 168):
        for x in range(160):
            if not walk[y, x] and not off[y, x] and near(walk, x, y, 1):
                v.a[y, x] = BLACK


def glow_mushrooms(p, specs):
    """Little glowing mushrooms with white spots: [(cx, base, r), ...]."""
    v, pr = p.vis, p.pri
    for cx, base, r in specs:
        h = r + 2
        cy = base - h
        v.rect(cx, cy, cx + 1, base, WHITE)
        v.vline(cx + 1, cy + 1, base, LMAGENTA)
        for y in range(cy - r - 1, cy + 1):
            t = (cy - y) / (r + 1)
            w = round(r * 1.6 * (1 - t * t) ** 0.5)
            v.hline(cx - w, cx + w + 1, y, LMAGENTA)
        v.hline(cx - round(r * 1.6), cx + round(r * 1.6) + 1, cy, WHITE)
        for k in range(-r, r + 1, 2):
            v.px(cx + k, cy - 1 - abs(k) % 2 - (r // 2 if abs(k) < r else 0), WHITE)
        pr.rect(max(0, cx - 2 * r), cy - r - 1, min(159, cx + 2 * r), base, band(base))


def blocks(p, walk, horizon=HORIZON):
    """Priority 0 around the walkable area, so Stanley stays on the trails.
    Left open where a trail leaves the screen."""
    pr = p.pri
    for y in range(horizon, 168):
        for x in range(160):
            if not walk[y, x] and near(walk, x, y, 1):
                pr.a[y, x] = 0


# ---------------------------------------------------------------------------
# Foreground
# ---------------------------------------------------------------------------

def vines(p, specs, seed=80):
    """Dark, twisted vines hanging from the top, curling at their ends:
    [(x, length, curl direction), ...]."""
    v = p.vis
    rnd = random.Random(seed)
    for x0, length, curl in specs:
        prev = (x0, 0)
        for y in range(1, length):
            x = x0 + round(2 * math.sin(y / 6 + x0))
            v.line(*prev, x, y, BLACK)
            v.px(x + 1, y, BLACK)
            if y % 5 == 0:
                v.px(x - 1, y, GREEN if rnd.random() < 0.6 else LGREEN)
            prev = (x, y)
        cx, cy = prev
        for a in range(0, 330, 30):
            r = 3 - a / 180
            v.px(cx + curl * round(2 * r * math.cos(math.radians(a))),
                 cy + round(r * math.sin(math.radians(a))), BLACK)
    for x in range(160):
        v.vline(x, 0, rnd.randint(0, 3) + (1 if 40 < x < 120 else 3), BLACK)


FERN_COLOURS = {"teal": (CYAN, LCYAN), "orange": (BROWN, YELLOW), "green": (GREEN, LGREEN)}


def ferns(p, specs):
    """Big ferns in front: [(x, y, angles, scale, colour name), ...]."""
    v, pr = p.vis, p.pri
    for bx, by, angles, scale, colour in specs:
        c1, c2 = FERN_COLOURS[colour]
        for ang in angles:
            a = math.radians(ang)
            n = round(30 * scale)
            pts = []
            for i in range(n):
                t = i / n
                pts.append((round(bx + math.cos(a) * i),
                            round(by - math.sin(a) * i * 0.7 + t * t * n * 0.6)))
            for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
                v.line(xa, ya, xb, yb, BLACK)
                pr.line(xa, ya, xb, yb, 15)
            for i, (x, y) in enumerate(pts[2:-1]):
                ln = max(1, round(4 * (1 - i / n)))
                for d in (-1, 1):
                    v.line(x, y, x + d * ln, y + ln - 1, c1 if i % 2 else c2)
                    pr.line(x, y, x + d * ln, y + ln - 1, 15)


def frame(v, seed=89):
    rnd = random.Random(seed)
    for x in range(160):
        v.vline(x, 165 - rnd.randint(0, 2), 167, BLACK)
    for y in range(168):
        v.hline(0, rnd.randint(0, 2), y, BLACK)
        v.hline(159 - rnd.randint(0, 2), 159, y, BLACK)
