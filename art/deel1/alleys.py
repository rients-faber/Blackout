"""PICs 25, 26, 27: the three dead-end alleys off the city streets, seen in
one-point perspective: two tall walls running back to a fence, the towers
of the city above it, a narrow strip of sky. Each alley has its own alien
muck. Stanley comes in at the bottom; the mugger (logic 84, view 66) does the
rest.

25 off street 15 (Grub): green slime oozing from organic pipes, glowing
   alien graffiti, pod-shaped bins.
26 off street 20 (Knuckles): a heap of robot scrap, blinking red warning
   lights, a dented garage door.
27 off street 21 (the Trench Coat): purple fog, one bulb over a doorway,
   tentacle vines growing out of the cracks.

The geometry is a box seen from the front: a point at depth d (1 at the
back, about 4 at the front edge of the screen) and back-plane coordinates
(u, s) lies on screen at VP + (u - VPX, s - VPY) * d.
"""

import math
import random

from agi import *
from city import far_towers, night_sky, text, neon_sign
from jungle import dith, frond, tree_mushroom

VPX, VPY = 80, 76     # vanishing point
BACK_Y = 100          # the foot of the fence at the back
FAR_L, FAR_R = 60, 100
WALL_TOP = 44         # top of the walls at the back
FENCE_TOP = 64
NEAR_L, NEAR_R = 6, 153   # kept for logic reference: floor edges near the bottom
MESSY = True          # rubble(), the dumpster and the tree in alley 26 (v0.30)


def pt(u, s, d):
    """Back-plane point (u, s) brought forward to depth d."""
    return round(VPX + (u - VPX) * d), round(VPY + (s - VPY) * d)


def floor_edge(side, y):
    """x of the foot of a side wall at screen row y >= BACK_Y."""
    d = (y - VPY) / (BACK_Y - VPY)
    u = FAR_L if side == "L" else FAR_R
    return round(VPX + (u - VPX) * d)


def depth_of_x(side, x):
    """Depth of the wall column at screen x (left wall x < FAR_L, right
    wall x > FAR_R)."""
    u = FAR_L if side == "L" else FAR_R
    return (x - VPX) / (u - VPX)


def wall_line(v, side, s, c, d0=1.0, d1=6.0):
    """A line along a wall at back-plane height s, from depth d0 to d1."""
    u = FAR_L if side == "L" else FAR_R
    v.line(*pt(u, s, d0), *pt(u, s, d1), c)


def wall_quad(v, side, d0, d1, s0, s1, c):
    """A rectangle on a wall between depths d0..d1 and heights s0..s1."""
    u = FAR_L if side == "L" else FAR_R
    v.poly([pt(u, s0, d0), pt(u, s0, d1), pt(u, s1, d1), pt(u, s1, d0)], c)


def floor_ellipse(v, u, d, rx, c):
    """A flat ellipse on the floor at lateral back-plane position u."""
    x, y = pt(u, BACK_Y, d)
    v.ellipse(x, y, max(1, round(rx * d)), max(1, round(rx * d / 4)), c)


def alley_base(p, wall, seam, floor, seed, dark=BLACK, wall_top=WALL_TOP):
    """Sky and towers above, the two side walls, the floor and the fence."""
    v, pr = p.vis, p.pri
    rnd = random.Random(seed)
    night_sky(v, moon=None, seed=seed, horizon=FENCE_TOP + 4)
    far_towers(p, seed=seed + 1, horizon=FENCE_TOP + 6)
    # the fence at the back
    for x in range(FAR_L, FAR_R + 1):
        if x % 3 == 0:
            v.vline(x, FENCE_TOP, BACK_Y, DGREY)
            v.px(x, FENCE_TOP - 1, LGREY)
    for y in (FENCE_TOP + 2, 82, BACK_Y - 3):
        v.hline(FAR_L, FAR_R, y, DGREY)
    # back walls of the buildings beside the fence
    for y in range(wall_top, BACK_Y + 1):
        pass
    for y in range(168):
        pr.hline(0, 159, y, band(max(y, BACK_Y)))
    # the floor: wet stone slabs in perspective
    for y in range(BACK_Y, 168):
        xl, xr = floor_edge("L", y), floor_edge("R", y)
        v.hline(max(0, xl), min(159, xr), y, floor if y > BACK_Y + 5 else dark)
    for d in (1.0, 1.18, 1.4, 1.66, 1.98, 2.36, 2.84, 3.42):
        y = pt(0, BACK_Y, d)[1]
        if y < 168:
            v.hline(max(0, floor_edge("L", y)), min(159, floor_edge("R", y)), y, dark)
    for u in range(FAR_L + 8, FAR_R, 8):
        v.line(*pt(u, BACK_Y, 1.0), *pt(u, BACK_Y, 3.6), dark)
    # the walls
    for side in ("L", "R"):
        xs = range(0, FAR_L) if side == "L" else range(FAR_R + 1, 160)
        u = FAR_L if side == "L" else FAR_R
        for x in xs:
            d = depth_of_x(side, x)
            top = round(VPY + (wall_top - VPY) * d)
            bot = round(VPY + (BACK_Y - VPY) * d)
            foot = band(min(167, bot))
            for y in range(max(0, top), min(167, bot) + 1):
                # the last stretch before the back lies in the shadow
                v.px(x, y, wall if d > 1.25 else dark)
                pr.px(x, y, foot)
            if 0 <= top < 168:
                v.px(x, top, seam)
        # courses along the wall (they meet at the vanishing point)
        for s in range(wall_top + 6, BACK_Y, 6):
            wall_line(v, side, s, dark)
        # seams between the panels, closer together towards the back
        for d in (1.0, 1.25, 1.55, 1.9, 2.35, 2.9, 3.6):
            x0, y0 = pt(u, wall_top, d)
            x1, y1 = pt(u, BACK_Y, d)
            if 0 <= x0 < 160:
                v.line(x0, y0, x1, y1, seam)
        # the foot of the wall
        wall_line(v, side, BACK_Y, BLACK)
    # the back corners
    v.vline(FAR_L, wall_top, BACK_Y, BLACK)
    v.vline(FAR_R, wall_top, BACK_Y, BLACK)
    # barriers: the walls and the fence
    for y in range(BACK_Y, 168):
        for side, dx in (("L", (1, 2)), ("R", (-1, -2))):
            for k in dx:
                x = floor_edge(side, y) + k
                if 0 <= x < 160:
                    pr.px(x, y, 0)
    pr.hline(FAR_L, FAR_R, BACK_Y + 2, 0)
    return rnd


def bin_pod(p, u, d, c, glow):
    """An alien rubbish bin shaped like a seed pod, standing on the floor;
    solid (a priority-0 footprint)."""
    v, pr = p.vis, p.pri
    x, base = pt(u, BACK_Y, d)
    r = max(3, round(2.2 * d))
    h = round(r * 1.4)
    v.ellipse(x, base - h, r + 1, h + 1, BLACK)
    v.ellipse(x, base - h, r, h, c)
    v.hline(x - r + 1, x + r - 1, base - 2 * h + 1, glow)
    v.px(x - r // 2, base - h, glow)
    v.px(x + r // 3, base - h + 2, glow)
    v.line(x - 1, base - 2 * h, x + 1, base - 2 * h - 2, BLACK)
    for y in range(base - 2 * h - 2, base + 1):
        for xx in range(x - r - 1, x + r + 2):
            if v.a[y, xx] in (c, glow, BLACK):
                pr.a[y, xx] = band(base)
    pr.hline(x - r, x + r, base, 0)


# ---------------------------------------------------------------------------
# 25: Grub's alley
# ---------------------------------------------------------------------------

def pic25():
    p = Picture()
    v, pr = p.vis, p.pri
    rnd = alley_base(p, BROWN, DGREY, DGREY, 2525)
    # fat organic pipes along the left wall, oozing slime
    for s in (58, 66, 84):
        u = FAR_L
        for d10 in range(10, 60):
            d = d10 / 10
            x, y = pt(u, s + 2 * math.sin(d10 / 3), d)
            th = max(1, round(d))
            if th <= x < 160 - th and y < 168 - th:
                v.rect(x - th, y - th, x + th, y + th, GREEN)
                v.px(x, y - th, LGREEN)
        for d in (1.6, 2.4, 3.3):
            x, y = pt(u, s, d)
            if 0 <= x < 160:
                v.vline(x, y + 2, min(166, y + 4 + round(4 * d)), LGREEN)
    # a pipe joint that bulges and breathes
    x, y = pt(FAR_L, 66, 2.0)
    v.ellipse(x, y, 4, 3, GREEN)
    v.ellipse(x, y, 2, 1, LGREEN)
    # glowing alien graffiti on the right wall
    for (d, s, word, c) in ((1.5, 60, "ZOG", LGREEN), (2.1, 70, "GRU", LMAGENTA),
                            (3.0, 66, "XXX", LCYAN)):
        x, y = pt(FAR_R, s, d)
        if x < 150:
            text(v, x, y, word, c)
    # a spiral symbol, sprayed big
    cx, cy = pt(FAR_R, 84, 2.6)
    for i in range(40):
        a = i / 4
        v.px(cx + round(a * math.cos(a)), cy + round(a * math.sin(a) * 0.8), LGREEN)
    # slime puddles on the floor
    for u, d, r in ((70, 1.5, 4), (88, 2.2, 3), (66, 3.0, 4), (92, 3.4, 3)):
        floor_ellipse(v, u, d, r, GREEN)
        floor_ellipse(v, u, d, r * 0.5, LGREEN)
    # a neon arrow on the left wall, pointing at nothing good
    neon_sign(p, 10, 34, "EATS", LRED)
    v.line(28, 44, 34, 48, LRED)
    bin_pod(p, 94, 2.3, MAGENTA, LMAGENTA)
    bin_pod(p, 97, 1.5, BROWN, YELLOW)
    return p


# ---------------------------------------------------------------------------
# 26: Knuckles' alley
# ---------------------------------------------------------------------------

def pic26():
    p = Picture()
    v, pr = p.vis, p.pri
    rnd = alley_base(p, BLUE, LBLUE, DGREY, 2626, wall_top=64 if MESSY else WALL_TOP)
    # a dented garage door in the right wall
    wall_quad(v, "R", 1.5, 2.1, 70, BACK_Y, DGREY)
    for s in range(72, BACK_Y, 4):
        u = FAR_R
        v.line(*pt(u, s, 1.5), *pt(u, s, 2.1), LGREY)
    x, y = pt(FAR_R, 84, 1.8)
    v.ellipse(x, y, 2, 3, BLACK)
    v.px(x, y, LGREY)
    # blinking red warning lights on the walls, with yellow-black stripes
    for side, d, s in ((("L", 1.4, 66), ("R", 2.6, 64), ("L", 3.1, 68)) if MESSY else
                       (("L", 1.4, 56), ("R", 2.6, 54), ("L", 3.1, 60))):
        x, y = pt(FAR_L if side == "L" else FAR_R, s, d)
        if 1 <= x < 159:
            v.ellipse(x, y, 1, 1, LRED)
            v.px(x, y, WHITE)
    for k in range(6):
        d0, d1 = 1.0 + k * 0.4, 1.2 + k * 0.4
        wall_quad(v, "L", d0, d1, 92, 96, YELLOW if k % 2 else BLACK)
    # a big fist-shaped dent in the left wall
    x, y = pt(FAR_L, 72, 2.4)
    v.ellipse(x, y, 5, 4, BLACK)
    v.ellipse(x, y, 4, 3, DGREY)
    for i in range(4):
        v.px(x - 3 + 2 * i, y - 2, BLACK)
    for a in range(0, 360, 45):
        r = math.radians(a)
        v.line(x + round(5 * math.cos(r)), y + round(4 * math.sin(r)),
               x + round(8 * math.cos(r)), y + round(6 * math.sin(r)), BLACK)
    # the scrap heap on the right: robot heads, arms, wheels
    heap = []
    for k in range(26):
        d = 2.2 + rnd.random() * 1.4
        u = 88 + rnd.randint(0, 12)
        x, y = pt(u, BACK_Y, d)
        y -= rnd.randint(0, round(3 * d))
        heap.append((y, x, rnd.random()))
    for y, x, kind in sorted(heap):
        if x > 154:
            continue
        if kind < 0.35:
            v.rect(x, y - 5, x + 6, y, LGREY)
            v.frame(x, y - 5, x + 6, y, BLACK)
            v.px(x + 2, y - 3, LRED)
            v.px(x + 4, y - 3, LRED)
            v.vline(x + 3, y - 8, y - 6, LGREY)
        elif kind < 0.6:
            v.ellipse(x, y - 2, 3, 3, BLACK)
            v.ellipse(x, y - 2, 2, 2, DGREY)
            v.px(x, y - 2, LGREY)
        else:
            v.line(x, y, x + 7, y - 5, LGREY)
            v.line(x, y + 1, x + 7, y - 4, BLACK)
            v.rect(x + 7, y - 7, x + 9, y - 4, LGREY)
    # the heap is solid; its pixels hide Stanley when he walks behind it
    xl, yt = pt(86, BACK_Y, 2.1)
    for y in range(yt - 12, 168):
        for x in range(xl - 2, 160):
            if v.a[y, x] in (LGREY, LRED) or (v.a[y, x] == BLACK and y < floor_edge("R", y) + 30):
                if x > floor_edge("R", min(167, max(y, BACK_Y))) - 40:
                    pr.a[y, x] = band(min(167, y + 6))
    for d10 in range(21, 37):
        x, y = pt(86, BACK_Y, d10 / 10)
        pr.hline(x, min(159, floor_edge("R", y)), y, 0)
    if MESSY:
        rubble(p, rnd)
    return p


# ---------------------------------------------------------------------------
# 27: the Trench Coat's alley
# ---------------------------------------------------------------------------

def chunk(v, x, y, w, h, c):
    """One lump of broken concrete or brick, lit from the top left."""
    v.rect(x, y - h, x + w, y, c)
    v.hline(x, x + w, y - h, {LGREY: WHITE, DGREY: LGREY, BROWN: YELLOW,
                             RED: LRED}.get(c, c))
    v.hline(x, x + w, y, BLACK)
    v.vline(x + w, y - h, y, BLACK)


def rubble(p, rnd):
    """(Draft.) Make the alley a proper mess: plaster fallen off the walls
    showing the bricks, cracks, heaps of rubble along both walls and in
    the front corners, a burst pipe, a broken crate, a tyre, a tipped-over
    bin and rubbish all over the floor."""
    v = p.vis
    # holes in the plaster with bricks showing, and cracks
    for side, d, s, r in (("L", 1.6, 68, 3), ("L", 2.7, 72, 4), ("R", 1.5, 66, 3),
                          ("R", 2.5, 66, 3), ("L", 2.1, 92, 3), ("R", 3.4, 86, 3)):
        u = FAR_L if side == "L" else FAR_R
        x, y = pt(u, s, d)
        if not 2 <= x < 158:
            continue
        rx, ry = max(3, round(r * d / 1.4)), max(2, round(r * d / 2))
        for yy in range(y - ry, y + ry + 1):
            for xx in range(x - rx, x + rx + 1):
                if ((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2 <= 1 and 0 <= xx < 160:
                    brick = (yy % 3 == 0) or ((xx + (yy // 3) * 2) % 5 == 0)
                    v.px(xx, yy, BLACK if brick else (RED if (xx + yy) % 4 else BROWN))
        for k in range(3):
            cx, cy = x, y + ry
            for _ in range(rnd.randint(3, 6)):
                nx, ny = cx + rnd.randint(-2, 2), cy + rnd.randint(1, 3)
                v.line(cx, cy, nx, ny, BLACK)
                cx, cy = nx, ny
    # a burst pipe along the left wall, dripping
    wall_line(v, "L", 80, LGREY, 1.3, 2.6)
    wall_line(v, "L", 81, DGREY, 1.3, 2.6)
    x, y = pt(FAR_L, 80, 2.6)
    v.line(x, y, x + 3, y + 6, LGREY)
    v.line(x + 1, y, x + 4, y + 6, DGREY)
    for k in range(3):
        v.px(x + 4, y + 9 + k * 3, LCYAN)
    # heaps of rubble against both walls, bigger towards the front: a
    # mound of grit with lumps of concrete and brick on it
    for side, depths in (("L", (1.35, 2.05, 3.0)), ("R", (1.2, 3.25))):
        for d in depths:
            y = pt(0, BACK_Y, d)[1]
            e = floor_edge(side, y)
            rx, ry = round(4 * d), round(2.6 * d)
            for yy in range(y - ry, y + 1):
                for xx in range(e - rx, e + rx + 1):
                    if not 0 <= xx < 160 or ((xx - e) / rx) ** 2 + ((yy - y) / ry) ** 2 > 1:
                        continue
                    if (side == "L" and xx < floor_edge("L", max(yy, BACK_Y)) - 1) or \
                       (side == "R" and xx > floor_edge("R", max(yy, BACK_Y)) + 1):
                        if yy < y - ry // 2:
                            continue
                    v.px(xx, yy, BROWN if dith(xx, yy, 0.3) else (WHITE if dith(xx + 2, yy, 0.12) else LGREY))
            for _ in range(round(6 * d)):
                cx = e + rnd.randint(-rx + 2, rx - 2)
                cy = y - rnd.randint(0, ry - 1)
                if 0 <= cx < 156:
                    chunk(v, cx, cy, rnd.randint(1, 1 + round(d)), rnd.randint(1, round(d)),
                          rnd.choice((LGREY, DGREY, BROWN, RED, LGREY)))
    for side in ("L", "R"):
        for _ in range(28):
            d = 1.05 + rnd.random() ** 0.7 * 2.6
            y = pt(0, BACK_Y, d)[1] + rnd.randint(-1, 2)
            if y > 165:
                continue
            e = floor_edge(side, y)
            reach = round(2 + 5 * d)
            x = e + rnd.randint(1, reach) if side == "L" else e - rnd.randint(1, reach) - 3
            w = rnd.randint(1, 2 + round(d))
            h = rnd.randint(1, 1 + round(d * 0.8))
            chunk(v, x, y, w, h, rnd.choice((LGREY, LGREY, DGREY, BROWN, RED)))
    # a big heap in the front left corner, with rebar sticking out
    for _ in range(40):
        x = rnd.randint(0, 34)
        y = rnd.randint(146, 167)
        if x > 34 - (167 - y) * 1.2:
            continue
        chunk(v, x, y, rnd.randint(2, 5), rnd.randint(2, 4),
              rnd.choice((LGREY, DGREY, LGREY, BROWN)))
    for x0, y0, x1, y1 in ((8, 150, 4, 138), (14, 152, 18, 141), (22, 158, 27, 150)):
        v.line(x0, y0, x1, y1, BROWN)
        v.px(x1, y1, BLACK)
    # a big jungle tree-mushroom pushing up through the cracks at the back
    # on the right, a leafy bush round its foot
    x, y = pt(90, BACK_Y, 1.12)
    tree_mushroom(p, x, 36, 18, y, 3)
    x, y = pt(92, BACK_Y, 1.3)
    blobs = ((x - 8, y - 3, 7), (x + 7, y - 2, 8), (x, y - 8, 7))
    for bx, by, r in blobs:
        v.ellipse(bx, by, r + 1, r, BLACK)
    for bx, by, r in blobs:
        for yy in range(by - r + 1, by + r):
            for xx in range(bx - r, bx + r + 1):
                if ((xx - bx) / r) ** 2 + ((yy - by) / (r - 0.5)) ** 2 <= 1:
                    v.px(xx, yy, BLACK if dith(xx, yy, 0.35) else
                         (LGREEN if yy < by - r + 3 and dith(xx + 1, yy, 0.5) else
                          (BLUE if yy > by + 2 else GREEN)))
    for k in range(6):
        frond(v, x - 13 + k * 5, y - 5 - k % 2 * 4, (-1) ** k, 6,
              (CYAN, BROWN)[k % 3 == 2], (LCYAN, YELLOW)[k % 3 == 2])
    v.vline(x - 9, y - 4, y - 1, WHITE)
    v.hline(x - 11, x - 7, y - 5, LMAGENTA)
    # a green dumpster against the left wall
    d0, d1 = 1.55, 2.05
    u0, u1, st = FAR_L, FAR_L + 9, 86
    v.poly([pt(u0, st, d1), pt(u1, st, d1), pt(u1, BACK_Y, d1), pt(u0, BACK_Y, d1)], GREEN)
    v.poly([pt(u1, st, d0), pt(u1, st, d1), pt(u1, BACK_Y, d1), pt(u1, BACK_Y, d0)], GREEN)
    v.poly([pt(u0, st, d0), pt(u1, st, d0), pt(u1, st, d1), pt(u0, st, d1)], BLACK)
    v.line(*pt(u0, st + 1, d1), *pt(u1, st + 1, d1), LGREEN)
    v.line(*pt(u1, st, d0), *pt(u1, BACK_Y, d0), BLACK)
    v.line(*pt(u1, st, d1), *pt(u1, BACK_Y, d1), BLACK)
    v.line(*pt(u0, BACK_Y, d1), *pt(u1, BACK_Y, d1), BLACK)
    x, y = pt(u0 + 2, st + 4, d1)
    text(v, x, y, "SLIME", WHITE)
    v.line(*pt(u1, st, d1), *pt(u1 + 2, st - 6, d1 - 0.2), DGREY)      # the lid, ajar
    # solid: its pixels take the band of its front edge, a footprint there
    xa, ya = pt(u0, BACK_Y, d1)
    xb, _ = pt(u1, BACK_Y, d1)
    xt, yt = pt(u0, st - 7, d0)
    for yy in range(max(0, yt), ya + 1):
        for xx in range(max(0, min(xa, xt) - 1), xb + 2):
            if v.a[yy, xx] in (GREEN, LGREEN, WHITE) or (v.a[yy, xx] == BLACK and yy > yt + 2):
                p.pri.a[yy, xx] = band(ya)
    p.pri.hline(max(0, floor_edge("L", ya)), xb, ya, 0)
    # a broken crate and a tyre on the left
    x, y = pt(68, BACK_Y, 2.3)
    v.rect(x, y - 8, x + 9, y, BROWN)
    v.frame(x, y - 8, x + 9, y, BLACK)
    v.line(x, y - 8, x + 9, y, BLACK)
    v.line(x + 9, y - 8, x + 12, y - 10, BROWN)
    v.line(x + 3, y - 8, x + 1, y - 12, YELLOW)
    x, y = pt(72, BACK_Y, 1.25)
    v.ellipse(x, y - 3, 4, 3, BLACK)
    v.ellipse(x, y - 3, 2, 1, DGREY)
    # a tipped-over bin with its rubbish spilling out
    x, y = pt(78, BACK_Y, 2.9)
    v.ellipse(x, y - 4, 6, 4, DGREY)
    v.ellipse(x - 5, y - 4, 2, 4, BLACK)
    for k in range(12):
        v.px(x - 8 - rnd.randint(0, 10), y - rnd.randint(0, 4),
             rnd.choice((WHITE, YELLOW, LGREEN, LRED, LGREY)))
    # rubbish strewn across the floor: papers, cans, bottles, a fish bone
    for _ in range(70):
        d = 1.05 + rnd.random() * 2.7
        y = pt(0, BACK_Y, d)[1] + rnd.randint(0, 2)
        if y > 166:
            continue
        x = rnd.randint(floor_edge("L", y) + 2, floor_edge("R", y) - 2)
        k = rnd.random()
        if k < 0.4:
            v.hline(x, x + 1, y, WHITE)
        elif k < 0.6:
            v.px(x, y, rnd.choice((LRED, LGREEN, YELLOW)))
            v.px(x + 1, y, LGREY)
        elif k < 0.8:
            v.hline(x, x + 2, y, DGREY)
            v.px(x + 1, y - 1, LGREY)
        else:
            v.px(x, y, BLACK)
    for u, d, rx in ((74, 3.4, 4), (88, 1.9, 3)):
        floor_ellipse(v, u, d, rx, BLUE)
    x, y = pt(84, BACK_Y, 3.2)
    v.hline(x, x + 6, y, WHITE)
    for k in range(1, 6, 2):
        v.px(x + k, y - 1, WHITE)
        v.px(x + k, y + 1, WHITE)
    v.ellipse(x + 8, y, 1, 1, WHITE)


def pic27():
    p = Picture()
    v, pr = p.vis, p.pri
    rnd = alley_base(p, MAGENTA, LMAGENTA, DGREY, 2727, dark=BLACK)
    # a doorway in the right wall, a single bulb above it
    wall_quad(v, "R", 1.6, 2.2, 74, BACK_Y, BLACK)
    u = FAR_R
    v.line(*pt(u, 74, 1.6), *pt(u, 74, 2.2), DGREY)
    v.line(*pt(u, 74, 1.6), *pt(u, BACK_Y, 1.6), DGREY)
    v.line(*pt(u, 74, 2.2), *pt(u, BACK_Y, 2.2), DGREY)
    bx, by = pt(u, 68, 1.9)
    v.hline(bx - 3, bx, by - 2, DGREY)
    v.ellipse(bx - 4, by, 1, 1, YELLOW)
    v.px(bx - 4, by, WHITE)
    # tentacle vines out of the cracks
    for x0, y0, sgn in ((4, 40, 1), (20, 110, 1), (156, 50, -1), (140, 70, -1), (40, 66, 1)):
        prev = (x0, y0)
        for i in range(1, 20):
            x = x0 + sgn * i
            y = y0 + round(4 * math.sin(i / 3)) + i // 4
            v.line(*prev, x, y, BLACK)
            v.px(x, y - 1, LMAGENTA)
            prev = (x, y)
        v.ellipse(prev[0], prev[1], 1, 1, LMAGENTA)
    # a sign that has given up
    neon_sign(p, 112, 30, "HOTEL", LCYAN)
    v.px(118, 33, BLACK)
    v.px(130, 33, BLACK)
    # the fog, thickest near the floor
    for y in range(BACK_Y - 10, 168):
        for x in range(160):
            if v.a[y, x] in (BLACK, DGREY) and dith(x, y, 0.1 + 0.1 * math.sin(x / 11 + y / 6)):
                v.px(x, y, MAGENTA)
    # a puddle that reflects the bulb
    floor_ellipse(v, 76, 2.6, 4, DGREY)
    x, y = pt(76, BACK_Y, 2.6)
    v.px(x, y, YELLOW)
    return p


PICS = {26: pic26}


def build(out_dir, preview_dir=None):
    for n, fn in PICS.items():
        p = fn()
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
