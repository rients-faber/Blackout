"""GGW 3, v0.31: GIBBONIA, the third look (behind gibbon.NEW_LOOK3).

The author on v0.30: "Still dull and neat: round trees, perfectly straight
rows of trees. I miss creativity. It's the finale: more beautiful than
beautiful; get the utmost out of AGI."

Everything here is organic and layered (art/gib3kit.py): far coasts in
hazy blue, floating rock islands with waterfalls, palms whose ringed
trunks curve over the water, jellyfish trees trailing glowing tendrils,
fiddlehead trees rolled into spirals, lumpy canopies lit lump by lump,
the pink dome houses of the Gibbonians grown on mushroom stems, a sky in
ordered dither. Spots and control lines are those of gibbon2 (the logic
is unchanged).
"""

import math
import random

import numpy as np

from agi import *                                    # noqa: F401,F403
from gib3kit import *                                # noqa: F401,F403
import gibbon as G
import gibbon2 as G2

SHIP145 = G2.SHIP145
BUSH = G2.BUSH
HOUSE = G2.HOUSE
TRAP = G2.TRAP
TRAP_ZONE = G2.TRAP_ZONE
TRAP_WARN = G2.TRAP_WARN
MOONS = G2.MOONS
BANK = G2.BANK
ISLE = G2.ISLE
ISLE_DANGER = G2.ISLE_DANGER

SKY_DAY = [CYAN, LCYAN, WHITE]


def day_sky(v, y2, top=0):
    """Teal day sky: CYAN high up, LCYAN lower, a white haze at the horizon."""
    h = y2 - top
    bands(v, top, y2, [(top, CYAN), (top + int(h * 0.42), LCYAN), (y2 - 3, WHITE)], trans=5)


def soft_cloud(v, rnd, cx, cy, w, h=4, cols=(LCYAN, WHITE, WHITE)):
    """A cloud made of lumps, flat at the bottom, lit from above."""
    bl = []
    for i in range(6):
        t = i / 5
        bl.append((cx - w + 2 * w * t, cy - h * 0.6 * math.sin(t * math.pi) * rnd.uniform(0.8, 1.3),
                   w * rnd.uniform(0.28, 0.4), h * rnd.uniform(0.8, 1.2)))
    clip = YY <= cy + 1
    lumps(v, bl, list(cols), ol=None, light=(0, -1), seam=False, clip=clip)


def far_domes(v, rnd, y, xs, c, l=None, scale=1.0):
    """Little dome houses on stems along a far coast (one flat colour)."""
    for x in xs:
        r = int(rnd.uniform(2, 4) * scale)
        st = int(rnd.uniform(2, 5) * scale)
        v.rect(x - 1, y - st, x + 1, y, c)
        m = ell(x, y - st, r, r * 1.7) & (YY <= y - st)
        put(v, m, c)
        if l is not None:
            v.px(x - r // 2, y - st - r, l)
            v.px(x, y - st - 1, l)


def far_spire(v, x, y, h, w, c, l=None):
    for i in range(h):
        t = i / h
        ww = max(0, int(w * (1 - t) ** 0.8 + 0.5 * math.sin(i * 0.7)))
        v.hline(x - ww, x + ww, y - i, c)
        if l is not None and i % 3 == 0:
            v.px(x - ww, y - i, l)


def arch(v, rnd, x1, x2, base, h, thick):
    """A natural rock arch standing in the water."""
    pts = []
    n = 24
    for i in range(n + 1):
        t = i / n
        x = x1 + (x2 - x1) * t
        y = base - h * math.sin(t * math.pi) ** 0.6
        pts.append((x, y))
    inner = []
    for i in range(n, -1, -1):
        t = i / n
        x = x1 + thick + (x2 - x1 - 2 * thick) * t
        y = base - (h - thick * 0.9) * math.sin(t * math.pi) ** 0.7
        if 0.0 < t < 1.0:
            inner.append((x, y))
    poly = pts + [(x2 - 1, base), (x2 - thick, base)] + inner + [(x1 + thick, base), (x1, base)]
    return rock_mass(v, poly, rnd=rnd)


# ===================================================================== 145
def tide_pool(v, cx, cy, rx, ry):
    m = ell(cx, cy, rx, ry)
    put(v, m, CYAN)
    put(v, m & ell(cx - 1, cy - 1, rx - 2, max(1, ry - 1)), LCYAN)
    put(v, m & ell(cx - rx // 3, cy - 1, rx // 3, 1), WHITE)
    outline(v, m, LGREY)


def conch(v, x, y, flip=False):
    """A big pink spiral shell lying in the sand."""
    s = -1 if flip else 1
    m = ell(x, y, 5, 3)
    put(v, m, LMAGENTA)
    put(v, m & (YY > y), MAGENTA)
    outline(v, m, BLACK)
    for i in range(14):
        a = i * 0.5
        r = 4.5 - i * 0.3
        v.px(int(x + s * math.cos(a) * r), int(y + math.sin(a) * r * 0.55), MAGENTA if i % 2 else WHITE)
    v.px(x - s * 6, y + 1, BLACK)
    v.px(x - s * 7, y + 1, LMAGENTA)


def beach_pic(ship=True):
    rnd = random.Random(31450)
    p = Picture()
    v = p.vis
    HZ = 56                                         # the horizon
    day_sky(v, HZ)
    G2.moon(v, 26, 18, 12, "salmon")
    G2.moon(v, 48, 8, 4, "red")
    soft_cloud(v, rnd, 126, 30, 14, 4)
    soft_cloud(v, rnd, 22, 42, 10, 3)
    soft_cloud(v, rnd, 60, 48, 8, 2)
    # far coast: hazy blue hills with domes and spires
    far_coast(v, HZ, 6, LBLUE, 0.6, 0, 159, top=LCYAN)
    for x, h in ((10, 13), (34, 8), (118, 16), (128, 9)):
        far_spire(v, x, HZ - 3, h, 2, LBLUE, LCYAN)
    far_domes(v, rnd, HZ - 4, (20, 46, 54, 104, 140, 148), LBLUE, LCYAN)
    # a little floating island far off, and a big one with a waterfall
    float_isle(v, rnd, 40, 30, 5, 5, grass=(LBLUE, LCYAN), fall=False)
    rm, fall = float_isle(v, rnd, 84, 16, 19, 16)
    lumps(v, canopy(rnd, 72, 8, 6, 8, 6, 0.5, 0.5), [GREEN, GREEN, LGREEN, LGREEN, YELLOW])
    lumps(v, canopy(rnd, 96, 10, 5, 6, 5, 0.5, 0.5), [MAGENTA, MAGENTA, LMAGENTA, LMAGENTA, WHITE])
    jelly(v, rnd, 84, 15, 10, 4, cols=(BLUE, LBLUE, WHITE), tend=LBLUE)
    waterfall(v, 101, 17, HZ + 1, 1)
    # the lagoon
    bands(v, HZ + 1, 97, [(HZ + 1, LCYAN), (HZ + 8, CYAN)], trans=4)
    for _ in range(100):
        y = rnd.randrange(HZ + 2, 97)
        x = rnd.randrange(W)
        v.hline(x, x + 1 + (y - HZ) // 9, y, LCYAN if y > HZ + 9 else WHITE)
    reflect(v, HZ - 18, HZ + 1, 97)
    arch(v, rnd, 46, 70, 72, 20, 5)
    reflect(v, 50, 74, 94, x1=40, x2=76)
    for x in range(44, 73):                          # foam round the arch's feet
        if x % 3:
            v.px(x, 73, WHITE)
    for bx, by in ((22, 84), (34, 92), (78, 88), (90, 80), (66, 94)):   # floating glow-blossoms
        v.hline(bx - 2, bx + 2, by, BLACK)
        v.hline(bx - 1, bx + 1, by - 1, LMAGENTA)
        v.px(bx, by - 2, YELLOW)
        v.hline(bx - 1, bx + 1, by, MAGENTA)
    # the beach: a wet band, soft dune shadows
    put(v, YY >= 98, WHITE)
    for y in range(98, 103):
        for x in range(W):
            if dith(0.6 - (y - 98) * 0.12, x, y):
                v.px(x, y, LGREY)
    ripple_band(v, 97, WHITE, WHITE)
    for (cx, cy, rx, ph) in ((40, 124, 40, 0.3), (118, 142, 44, 1.7), (50, 160, 46, 3.1)):
        for x in range(cx - rx, cx + rx + 1):          # dune shadows: soft crescents
            t = (x - cx) / rx
            th = 3.2 * (1 - t * t)
            y0 = cy + 2 * math.sin(x / 13.0 + ph)
            for y in range(int(y0), int(y0 + th) + 1):
                lvl = 1.0 - (y - y0) / max(1, th) * 0.6
                if 0 <= x < W and 0 <= y < H and dith(lvl * (0.4 + 0.6 * (1 - abs(t))), x, y):
                    v.px(x, y, LGREY)
    tide_pool(v, 70, 150, 9, 3)
    conch(v, 36, 140)
    for (x, y, n) in ((6, 128, 5), (12, 131, 4), (88, 112, 4), (104, 120, 5), (98, 162, 4), (24, 164, 5)):
        dune_grass(v, x, y, n)
    for (x, y) in ((50, 128), (52, 129), (130, 150), (120, 124), (122, 125), (14, 150)):
        v.px(x, y, DGREY)
        v.px(x + 1, y, LGREY)
    for _ in range(8):                               # shells and pink starfish
        x, y = rnd.randrange(30, 110), rnd.randrange(110, 165)
        c = rnd.choice((LMAGENTA, LRED, LCYAN, YELLOW))
        v.px(x, y, c)
        v.px(x - 1, y, c)
        v.px(x + 1, y, c)
        v.px(x, y - 1, c)
    for i, x in enumerate(range(56, 150, 7)):        # footprints from the ship
        y = 118 + (i % 2) * 3 + i // 3
        v.px(x, y, LGREY)
        v.px(x + 1, y, DGREY)
    # the grassy point on the right, reaching into the lagoon
    pt = Layer(255)
    pt.poly([(96, 104), (104, 96), (118, 88), (140, 84), (160, 82), (160, 104)], 1)
    pm = pt.a == 1
    put(v, pm, LGREEN)
    put(v, pm & (YY > 98), GREEN)
    outline(v, pm, BLACK)
    for x in range(98, 160):                         # a pink sandy rim
        for y in range(103, 106):
            if v.a[y, x] in (GREEN, LGREEN, BLACK):
                v.px(x, y, LMAGENTA if (x + y) % 3 else WHITE)
    jelly(v, rnd, 146, 90, 30, 8, bend=-3)
    jelly(v, rnd, 120, 94, 20, 6, cols=(BLUE, LBLUE, WHITE), tend=LBLUE, bend=2)
    lumps(v, canopy(rnd, 104, 98, 6, 5, 6, 0.5, 0.6), [MAGENTA, MAGENTA, LMAGENTA, LMAGENTA, WHITE])
    lumps(v, canopy(rnd, 134, 98, 8, 6, 6, 0.5, 0.6), [GREEN, GREEN, LGREEN, LGREEN, YELLOW])
    # the great palm on the point, curving up into the top right corner
    palm(v, rnd, 114, 104, 70, 22, n=10, size=1.6, fruit=YELLOW)
    if ship:
        c = G.ship_cel(3)
        x0, base = SHIP145
        G.stamp(v, c, x0, base)
        p.pri.a[base - 2:base + 1, x0 + 2:x0 + c.w - 2] = 0
        G.stamp_pri(p.pri, c, x0, base - 3, band(base))
    bx, bb = BUSH                                    # the nopefruit plant
    G2.nopeplant(v, bx, bb)
    p.pri.a[G2.nope_mask(bx, bb)] = band(bb)
    # solid under its whole crown, and as deep as the crown hangs: Stanley
    # passes in front of it or well behind it, never through the fruit
    nm = G2.nope_mask(bx, bb)
    nx = np.where(nm.any(axis=0))[0]
    ny = np.where(nm.any(axis=1))[0]
    p.pri.rect(int(nx[0]) + 1, int(ny[0]) + 1, int(nx[-1]) - 1, bb, 0)

    def top_fronds(l):
        for a, ln, dr in ((0.1, 30, 1.1), (0.5, 24, 1.3), (0.95, 16, 1.6), (-0.25, 34, 0.9)):
            leaf(l, -6, -3, a, ln, dr, 4.0)
    solid(p, top_fronds, 15)

    def front_right(l):
        r2 = random.Random(9)
        lumps(l, canopy(r2, 152, 160, 12, 10, 8, 0.5, 0.6), [MAGENTA, MAGENTA, LMAGENTA, LMAGENTA, WHITE])
        fern(l, 140, 167, 12, flip=True)
    solid(p, front_right, 15)
    sw = G.ship_cel(3).w
    p.pri.hline(SHIP145[0] + sw, 95, 104, 0)
    p.pri.line(96, 104, 104, 106, 0)
    p.pri.hline(104, 159, 106, 0)
    if ship:
        p.pri.hline(0, SHIP145[0] + sw, 104, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


# ===================================================================== 146
def dome3(v, cx, base, r, stem, rnd, door=True, steps=True, wins=5, small=False, chimney=True,
          cols=(MAGENTA, LMAGENTA, WHITE), lit=None):
    """A Gibbonian dome house, grown rather than built: a ribbed pink dome
    on a waisted mushroom stem with roots, round framed teal windows with
    flower boxes, a teal door with a peephole up a flight of steps, a curly
    chimney, a lantern. Returns (mask, door_xy)."""
    dk, md, hi = cols
    if small:
        door = False
    dtop = base - stem
    ry = r * (2.0 if not small else 1.6)
    # roots at the foot of the stem
    if not small:
        for k, (dx, ln) in enumerate(((-1, 9), (1, 9), (-1, 5), (1, 6))):
            x0 = cx + dx * r * 0.32
            ex = x0 + dx * ln
            curve(v, [(x0, base - 3), (x0 + dx * ln * 0.5, base - 1), (ex, base + 1)], BLACK, w=1)
            curve(v, [(x0, base - 3), (x0 + dx * ln * 0.5, base - 1), (ex, base + 1)], LGREY)
    # the stem: flared at the foot, waisted, flared under the dome
    sm = np.zeros((H, W), bool)
    for y in range(int(dtop), base + 1):
        t = (y - dtop) / max(1, stem)
        w = r * (0.24 + 0.17 * (2 * t - 1) ** 2) + (2 if t > 0.88 else 0)
        sm[y, max(0, int(cx - w)):min(W, int(cx + w) + 1)] = True
    left = np.where(sm, XX, 999).min(axis=1, keepdims=True)
    right = np.where(sm, XX, -1).max(axis=1, keepdims=True)
    tt = (XX - left) / np.maximum(1, right - left)
    ramp(v, sm, 1.0 - tt * 0.9, [LGREY, WHITE, WHITE] if not small else [LGREY, WHITE])
    outline(v, sm, BLACK)
    if not small:                                   # ivy climbing the stem
        for y in range(int(dtop) + 3, base - 2, 2):
            xx = int(cx - r * 0.22 + 2.5 * math.sin(y / 2.5))
            v.px(xx, y, GREEN)
            v.px(xx + (1 if (y // 2) % 2 else -1), y - 1, LGREEN)
    # the dome
    dm = ell(cx, dtop, r, ry) & (YY <= dtop + 2)
    nx = (XX - cx) / r
    ny = (YY - dtop) / ry
    lev = 0.55 - 0.45 * nx - 0.5 * ny * 0.6 + 0.25 * np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1))
    ramp(v, dm, lev, [dk, md, md] if not small else [dk, md])
    outline(v, dm, BLACK)
    if not small:                                   # ribs: the dome grew in segments
        for k in (-0.62, -0.25, 0.25, 0.62):
            for y in range(int(dtop - ry * 0.95), int(dtop)):
                f = 1 - ((y - dtop) / ry) ** 2
                if f <= 0:
                    continue
                x = int(round(cx + k * r * math.sqrt(f)))
                if dm[y, x]:
                    v.px(x, y, dk)
    if small:
        v.hline(int(cx - r + 1), int(cx + r - 1), int(dtop), CYAN)
        v.hline(int(cx - r), int(cx + r), int(dtop) + 1, BLACK)
    else:
        v.hline(int(cx - r + 1), int(cx + r - 1), int(dtop) - 1, BLACK)       # the rim band
        v.hline(int(cx - r + 2), int(cx + r - 2), int(dtop), YELLOW if lit else LCYAN)
        v.hline(int(cx - r + 2), int(cx + r - 2), int(dtop) + 1, CYAN)
        v.hline(int(cx - r + 1), int(cx + r - 1), int(dtop) + 2, BLACK)
    if not small:                                   # scallops hanging from the rim
        for x in range(int(cx - r + 2), int(cx + r - 1), 3):
            v.px(x, int(dtop) + 3, BLACK)
            v.px(x + 1, int(dtop) + 3, BLACK)
            v.px(x, int(dtop) + 4, BLACK)
    for i in range(int(r * 0.6)):                   # a shine
        a = math.pi * (0.6 + 0.2 * i / max(1, r * 0.6))
        v.px(int(cx + 0.7 * r * math.cos(a)), int(dtop - 0.7 * ry * math.sin(a)), WHITE)
    # the top: a sprout with a glowing bud
    tp = int(dtop - ry)
    if small:
        v.px(cx, tp - 1, YELLOW if chimney else BLACK)
    else:
        curve(v, [(cx, tp), (cx + 1, tp - 3), (cx + 3, tp - 5)], BLACK, w=0)
        v.px(cx + 3, tp - 6, YELLOW)
        v.px(cx + 4, tp - 6, BLACK)
        v.px(cx + 2, tp - 6, BLACK)
    # chimney: a curly pipe on the right with a smoke spiral
    if chimney and not small:
        hx = int(cx + r * 0.55)
        hy = int(dtop - ry * 0.8)
        v.rect(hx - 1, hy - 5, hx + 2, hy, BLACK)
        v.rect(hx, hy - 4, hx + 1, hy, CYAN)
        v.hline(hx - 2, hx + 3, hy - 6, BLACK)
        for i in range(10):
            v.px(hx + int(2 * math.sin(i * 0.9)), hy - 8 - i, WHITE if i % 3 else LGREY)
    # round framed windows
    wr = 1 if small else (2 if r < 16 else 3)
    spots = []
    if wins:
        for i in range(wins):
            if door and wins % 2 == 1 and i == wins // 2:
                continue
            a = math.pi * (0.22 + 0.56 * (i + 0.5) / wins)
            wx = int(cx + 0.64 * r * math.cos(math.pi - a))
            wy = int(dtop - 0.4 * ry * math.sin(a)) - 1
            spots.append((wx, wy))
    for wx, wy in spots:
        if small:
            v.px(wx, wy, YELLOW if rnd.random() < 0.5 else LCYAN)
            v.px(wx, wy - 1, BLACK)
            continue
        v.ellipse(wx, wy, wr + 1, int((wr + 1) * 1.5), BLACK)
        v.ellipse(wx, wy, wr, int(wr * 1.5), YELLOW if lit else LCYAN)
        if not lit:
            v.hline(wx - wr + 1, wx + wr - 1, wy + 1, CYAN)
            v.px(wx - 1, wy - 2, WHITE)
        v.vline(wx, wy - int(wr * 1.5), wy + int(wr * 1.5), BLACK)     # a cross bar
        v.rect(wx - wr - 1, wy + int(wr * 1.5) + 1, wx + wr + 1, wy + int(wr * 1.5) + 2, BLACK)
        for fx in range(wx - wr, wx + wr + 1):                         # flower box
            v.px(fx, wy + int(wr * 1.5) + 1, rnd.choice((YELLOW, LCYAN, WHITE, LRED)))
    door_xy = None
    if door:
        dw = 2 if small else max(3, int(r / 5))
        dh = 3 if small else max(6, int(ry * 0.5))
        x1, x2 = cx - dw, cx + dw
        y2 = int(dtop) - 1
        y1 = y2 - dh
        v.rect(x1 - 1, y1 + 1, x2 + 1, y2, BLACK)
        v.ellipse(cx, y1 + 1, dw + 1, dw + 1, BLACK)
        v.rect(x1, y1 + 2, x2, y2, CYAN)
        v.ellipse(cx, y1 + 2, dw, dw, CYAN)
        v.vline(x1, y1 + 1, y2, LCYAN)
        if not small:
            v.ellipse(cx, y1 + dw, 1, 1, BLACK)       # the peephole
            v.px(cx, y1 + dw, YELLOW)
            v.px(x2 - 1, (y1 + y2) // 2 + 2, YELLOW)   # the knob
            v.hline(x1, x2, y2 - 1, BLUE)
            # a lantern hanging beside the door
            lx = x2 + 4
            v.vline(lx, y1 - 1, y1 + 2, BLACK)
            v.rect(lx - 1, y1 + 3, lx + 1, y1 + 6, BLACK)
            v.px(lx, y1 + 4, YELLOW)
            v.px(lx, y1 + 5, WHITE)
        door_xy = (cx, y2)
        if steps and not small:
            n = max(3, stem // 4)
            for k in range(n):
                sy = int(dtop) + 3 + k * (stem - 3) // n
                sw = dw + k // 2
                v.rect(cx - sw - 1, sy - 1, cx + sw + 1, sy + 2, BLACK)
                v.rect(cx - sw, sy, cx + sw, sy + 1, LGREY)
                v.hline(cx - sw, cx + sw, sy, WHITE)
    return (sm | dm), door_xy


def rope_bridge(v, x1, y1, x2, y2, sag, c=BROWN):
    n = int(abs(x2 - x1)) + 1
    for i in range(n + 1):
        t = i / n
        x = x1 + (x2 - x1) * t
        y = y1 + (y2 - y1) * t + sag * math.sin(t * math.pi)
        v.px(int(x), int(y), c)
        v.px(int(x), int(y) - 3, BLACK if i % 4 else c)
        if i % 3 == 0:
            v.vline(int(x), int(y) - 3, int(y), c)
        if i % 9 == 4:
            v.px(int(x), int(y) + 1, YELLOW)


def stones(v, pts, rnd, r0=2, r1=5):
    """Round stepping stones along a path of points, growing towards the
    front."""
    for i, (x, y) in enumerate(pts):
        t = i / max(1, len(pts) - 1)
        r = r0 + (r1 - r0) * (y - 100) / 66
        m = ell(x, y, r, max(1, r * 0.5))
        put(v, m, LGREY)
        put(v, m & ell(x - r * 0.2, y - 1, r * 0.7, max(1, r * 0.3)), WHITE)
        outline(v, m, DGREY)


def house_pic():
    rnd = random.Random(31460)
    p = Picture()
    v = p.vis
    HZ = 70
    day_sky(v, HZ)
    G2.moon(v, 138, 14, 8, "salmon")
    G2.moon(v, 152, 6, 3, "red")
    soft_cloud(v, rnd, 34, 14, 14, 4)
    soft_cloud(v, rnd, 100, 26, 10, 3)
    # far: hazy blue mountains and a cliff on the left with a tall waterfall
    far_coast(v, HZ - 2, 14, LBLUE, 2.2, 0, 159, f=(23.0, 9.0, 3.1), top=LCYAN)
    cliff = [(0, 24), (8, 22), (16, 26), (22, 34), (26, 50), (30, 66), (34, 80), (0, 80)]
    rock_mass(v, cliff, cols=(BROWN, RED, LRED), rnd=random.Random(4))
    lumps(v, canopy(rnd, 10, 22, 12, 6, 7, 0.5, 0.6), [GREEN, GREEN, LGREEN, LGREEN, YELLOW])
    waterfall(v, 20, 26, 78, 2)
    for x, h in ((128, 26), (146, 34), (156, 18)):
        G2.spire(v, x, HZ + 4, h, 4, random.Random(x))
    # rolling hills with the village: domes high and low, rope bridges
    for x in range(0, W):
        h = int(10 + 5 * math.sin(x / 17.0 + 0.8) + 2 * math.sin(x / 6.0))
        v.vline(x, HZ + 6 - h, HZ + 12, GREEN)
        v.px(x, HZ + 6 - h, LGREEN)
    for x in range(0, W):
        h = int(5 + 4 * math.sin(x / 11.0 + 2.6) + 1.5 * math.sin(x / 4.0))
        v.vline(x, HZ + 14 - h, HZ + 22, LGREEN)
        v.px(x, HZ + 14 - h, WHITE if x % 5 == 0 else LGREEN)
    houses = [(44, 66, 5, 14), (60, 70, 4, 6), (104, 64, 5, 16), (120, 72, 4, 5), (140, 68, 5, 10)]
    for hx, hb, hr, hs in houses:
        dome3(v, hx, hb, hr, hs, rnd, steps=False, wins=3, small=True)
    rope_bridge(v, 47, 50, 101, 46, 6)
    rope_bridge(v, 107, 46, 137, 56, 4)
    G2.shroom_tower(v, 88, 74, 30, 7)
    spiral(v, 30, 84, 22, 5)
    spiral(v, 152, 82, 20, 4, flip=True)
    jelly(v, rnd, 124, 86, 18, 5, bend=2)
    lumps(v, canopy(rnd, 70, 84, 8, 6, 6, 0.5, 0.6), [MAGENTA, MAGENTA, LMAGENTA, LMAGENTA, WHITE])
    # the meadow
    meadow3(v, 92, 167, rnd)
    shadow(v, 78, 124, 22, 4, on=(LGREEN, GREEN), c=GREEN)
    shadow(v, 30, 125, 15, 3)
    shadow(v, 124, 125, 14, 3)
    shadow(v, 146, 126, 12, 3)
    grass_tufts(v, rnd, 0, 160, 104, 166, 70)
    flowerbed(v, rnd, 0, 160, 104, 166, [YELLOW, LCYAN, WHITE, LMAGENTA, LRED], 50)
    # stepping stones from both edges to Grandma's steps
    stones(v, [(4, 150), (14, 146), (25, 143), (37, 140), (48, 136), (58, 132), (66, 128), (72, 125)], rnd)
    stones(v, [(156, 152), (144, 148), (132, 144), (120, 141), (108, 137), (96, 133), (86, 129),
               (80, 125)], rnd)
    # Grandma's house
    m, door = dome3(v, 76, 122, 18, 24, rnd, wins=5)
    p.pri.a[m] = band(122)
    # her garden: glowing bells, pink lumps, a fiddlehead, a jelly tree, the post box
    for (x0, y0, x1, y1) in ((44, 124, 52, 104), (100, 124, 94, 106), (108, 124, 116, 108)):
        tube(v, bez([(x0, y0), (x0, y1 - 4), (x1, y1 - 2), (x1, y1)], 20), 1.0, 0.6, [GREEN, GREEN, LGREEN])
        bell(v, x1, y1)
    bush(v, rnd, 30, 124, 13, 12)
    bush(v, rnd, 124, 124, 12, 11)
    spiral(v, 14, 124, 34, 8, w=1.8)
    jelly(v, rnd, 144, 124, 34, 9, bend=-3)
    bx = 104
    v.rect(bx, 104, bx + 9, 114, BLACK)                       # a GPS post box on a pole
    v.rect(bx + 1, 105, bx + 8, 113, RED)
    v.rect(bx + 1, 109, bx + 8, 112, YELLOW)
    v.hline(bx + 2, bx + 7, 107, BLACK)
    v.vline(bx + 4, 115, 124, BLACK)
    v.vline(bx + 5, 115, 124, DGREY)

    def front(l):
        r2 = random.Random(5)
        lumps(l, canopy(r2, 8, 164, 14, 10, 8, 0.5, 0.6), [MAGENTA, MAGENTA, LMAGENTA, LMAGENTA, WHITE])
        fern(l, 26, 167, 12)
        lumps(l, canopy(r2, 154, 160, 12, 12, 8, 0.5, 0.6), [GREEN, GREEN, LGREEN, LGREEN, YELLOW])
        for a, ln, dr in ((3.0, 28, 1.0), (2.6, 22, 1.4), (3.35, 30, 0.7)):
            leaf(l, 166, -4, a, ln, dr, 4.0)
    solid(p, front, 15)
    p.pri.hline(0, 159, 126, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


# ===================================================================== 147
HUES = {"green": [GREEN, GREEN, LGREEN, LGREEN, YELLOW], "yellow": [BROWN, LRED, YELLOW, YELLOW, WHITE],
        "teal": [BLUE, CYAN, LCYAN, LCYAN, WHITE], "pink": [MAGENTA, MAGENTA, LMAGENTA, LMAGENTA, WHITE],
        "far": [LBLUE], "mist": [LCYAN], "haze": [CYAN, LCYAN, LCYAN, WHITE],
        "hazepink": [LBLUE, LMAGENTA, LMAGENTA, WHITE], "hazegreen": [CYAN, LGREEN, LGREEN, WHITE]}


def lolly3(v, rnd, x, base, h, r, hue="green", lean=0, vines=0, fruit=None, n=10, trunk_c=None,
           roots=True, heads=1, ol=BLACK):
    """A Gibbonian lollipop tree: a curving trunk with a root flare and a
    lumpy crown (or several), vines and glowing fruit hanging from it."""
    cols = HUES[hue]
    tc = trunk_c or [BROWN, BROWN, LRED]
    if len(cols) == 1:
        tc = cols * 2
    top = (x + lean, base - h)
    path = bez([(x, base), (x - lean * 0.3, base - h * 0.5), top], 40)
    w0 = max(1.0, r * 0.12)
    tube(v, path, w0 * 1.3, w0 * 0.7, tc, ol=ol)
    if roots and r > 6:
        for d in (-1, 1):
            curve(v, [(x, base - 3), (x + d * r * 0.25, base - 1), (x + d * r * 0.45, base)], ol or tc[0], w=1)
    crowns = [(top[0], top[1] - r * 1.1)]
    if heads > 1:
        for k in range(1, heads):
            a = -math.pi / 2 + (1 if k % 2 else -1) * rnd.uniform(0.6, 1.0)
            cx_ = top[0] + math.cos(a) * r * 1.6
            cy_ = top[1] + r * 0.2 + math.sin(a) * r * 0.9
            tube(v, bez([(top[0], top[1] + r * 0.6), (cx_, cy_ + r * 0.5)], 15), w0 * 0.8, w0 * 0.5, tc, ol=ol)
            crowns.append((cx_, cy_ - r * 0.3))
    ms = None
    for k, (cx, cy) in enumerate(crowns):
        rr = r if k == 0 else r * 0.65
        bl = canopy(rnd, cx, cy, rr, rr * 1.5, n, 0.42)
        m = lumps(v, bl, cols if len(cols) > 1 else cols * 2, ol=ol, seam=len(cols) > 1)
        ms = m if ms is None else ms | m
        if len(cols) > 1:
            for i in range(vines):
                vx = cx + rnd.uniform(-rr * 0.45, rr * 0.45)
                ys = np.nonzero(m[:, int(vx)])[0]
                if not len(ys):
                    continue
                vy = ys.max()
                ln = rnd.uniform(4, rr * 1.6)
                p_ = curve(v, [(vx, vy), (vx + rnd.uniform(-2, 2), vy + ln * 0.5), (vx + rnd.uniform(-1, 1), vy + ln)],
                           GREEN)
                ex, ey = p_[-1]
                if fruit:
                    v.px(int(ex), int(ey) + 1, BLACK)
                    v.px(int(ex), int(ey) + 2, fruit)
                    v.px(int(ex) + 1, int(ey) + 2, BLACK)
                    v.px(int(ex) - 1, int(ey) + 2, BLACK)
                    v.px(int(ex), int(ey) + 3, BLACK)
    return ms


def light_shafts(v, shafts, on, to):
    """Diagonal shafts of sunlight: lighten colours in 'on' to 'to' (a
    dict) with a sparse ordered dither inside slanted bands."""
    for (x0, w, slope, lvl) in shafts:
        for y in range(H):
            xc = x0 + y * slope
            for x in range(int(xc - w), int(xc + w) + 1):
                if 0 <= x < W:
                    c = v.a[y, x]
                    if c in on and dith(lvl * (1 - abs(x - xc) / (w + 1)), x, y):
                        v.a[y, x] = to[c]


def path3(v, pts, w0, w1, rnd, c=WHITE, mid=LGREY, edge=GREEN):
    """A winding sandy path through pts (widening towards the front), a
    soft darker edge, pebbles."""
    n = len(pts) - 1
    m = np.zeros((H, W), bool)
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        st = int(max(abs(x2 - x1), abs(y2 - y1)) * 2) + 1
        for k in range(st + 1):
            t = k / st
            x = x1 + (x2 - x1) * t
            y = y1 + (y2 - y1) * t
            w = w0 + (w1 - w0) * (y - 100) / 66
            m |= ell(x, y, w * 1.8, w * 0.7)
    put(v, m, c)
    edge_m = outline(v, m, edge)
    pad = np.pad(m, 2)
    inner = m & ~(pad[:-4, 2:-2] & pad[4:, 2:-2])
    for y, x in zip(*np.nonzero(inner)):
        if dith(0.5, x, y):
            v.a[y, x] = mid
    for _ in range(30):
        ys, xs = np.nonzero(m)
        k = rnd.randrange(len(ys))
        v.px(xs[k], ys[k], rnd.choice((LGREY, LMAGENTA, DGREY)))
    return m


def grove_pic():
    rnd = random.Random(31470)
    p = Picture()
    v = p.vis
    HZ = 96
    day_sky(v, HZ)
    soft_cloud(v, rnd, 96, 20, 14, 4)
    # far: a misty forest in hazy blue, two soft masses of crowns
    for k, (yb, top_y, c, l, tc) in enumerate(((HZ, HZ - 30, LBLUE, LCYAN, BLUE), (HZ + 8, HZ - 14, LCYAN, WHITE, LBLUE))):
        frnd = random.Random(70 + k)
        bl = []
        x = -6
        while x < 168:
            r = frnd.uniform(5, 9) - k
            cy = top_y + frnd.uniform(-6, 6) + r
            bl.append((x, cy, r, r * 1.5))
            if frnd.random() < 0.5:
                v.vline(int(x), int(cy), yb, tc)
            x += frnd.uniform(5, 9)
        m = np.zeros((H, W), bool)
        for (bx, by, rx, ry) in bl:
            m |= ell(bx, by, rx, ry)
        m &= YY <= yb
        put(v, m, c)
        pad = np.pad(m, 1)
        put(v, m & ~pad[0:H, 1:W + 1], l)
        put(v, (YY > yb - 6) & (YY <= yb) & m & np.array([[dith(0.5, x_, y_) for x_ in range(W)] for y_ in range(H)]), l)
        if k == 0:
            for x, h in ((36, 40), (120, 48)):
                far_spire(v, x, top_y + 10, h // 3, 1, BLUE)
                put(v, ell(x, top_y + 10 - h // 3, 8, 3) & (YY <= top_y + 10 - h // 3), BLUE)
    bands(v, HZ + 6, 167, [(HZ + 6, LCYAN), (HZ + 10, GREEN), (HZ + 16, LGREEN), (150, GREEN)], trans=4)
    # three depths of trees, every kind mixed, never in a row
    far = [(26, 100, 18, 4, "hazegreen"), (62, 98, 14, 3, "hazepink"), (88, 101, 20, 4, "haze"),
           (108, 99, 12, 3, "hazegreen"), (140, 100, 16, 4, "hazepink")]
    for (x, b, h, r, hue) in far:
        lolly3(v, rnd, x, b, h, r, hue, lean=rnd.uniform(-3, 3), n=7, roots=False,
               trunk_c=[LBLUE, LBLUE, LCYAN])
    G2.shroom_tower(v, 48, 102, 26, 6, LCYAN, CYAN, WHITE)
    G2.shroom_tower(v, 122, 100, 34, 7, LCYAN, CYAN, WHITE)
    bands(v, 102, 106, [(102, GREEN)], trans=0)
    mid = [("lolly", 38, 110, 30, 7, "pink", 3), ("jelly", 70, 108, 24, 6, None, -2),
           ("lolly", 98, 111, 26, 6, "yellow", -3), ("spiral", 116, 109, 22, 5, None, 0),
           ("lolly", 142, 112, 34, 8, "teal", -4), ("jelly", 16, 112, 20, 5, None, 2)]
    for (kind, x, b, h, r, hue, lean) in mid:
        shadow(v, x, b + 1, r * 1.1, 2, on=(LGREEN, GREEN), c=GREEN)
        if kind == "lolly":
            lolly3(v, rnd, x, b, h, r, hue, lean=lean, vines=2, fruit=YELLOW, n=9)
        elif kind == "jelly":
            jelly(v, rnd, x, b, h, r, cols=(BLUE, LBLUE, WHITE) if x < 40 else (MAGENTA, LMAGENTA, WHITE),
                  tend=LBLUE if x < 40 else LMAGENTA, bend=lean)
        else:
            spiral(v, x, b, h, r, w=1.6)
    for (x, y, rx, hue) in ((54, 112, 7, "g"), (84, 113, 6, None), (128, 113, 7, "g"), (6, 114, 6, None)):
        bush(v, rnd, x, y, rx, rx * 0.9, cols=HUES["green"] if hue else HUES["pink"],
             dots=(YELLOW, WHITE) if hue else (WHITE, YELLOW))
    near = [(58, 121, 50, 12, "green", 5, 2), (110, 120, 40, 10, "pink", -4, 1)]
    for (x, b, h, r, hue, lean, heads) in near:
        shadow(v, x, b + 1, r * 1.2, 3, on=(LGREEN, GREEN), c=GREEN)
        lolly3(v, rnd, x, b, h, r, hue, lean=lean, vines=4, fruit=LMAGENTA if hue == "green" else YELLOW,
               n=12, heads=heads)
    for (x, y, rx, hue) in ((44, 122, 8, None), (124, 122, 8, "g"), (76, 122, 6, "g")):
        bush(v, rnd, x, y, rx, rx * 0.9, cols=HUES["green"] if hue else HUES["pink"],
             dots=(YELLOW, WHITE) if hue else (WHITE, YELLOW))
    for (cx, cy, rx, ry) in ((20, 130, 24, 5), (140, 132, 24, 6), (30, 148, 18, 4), (136, 156, 22, 5),
                             (70, 128, 14, 3), (100, 160, 12, 3)):
        m = ell(cx, cy, rx, ry)                       # dappled shade of the big crowns
        for k in range(5):
            m &= ~ell(cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry), rnd.uniform(2, 5), rnd.uniform(1, 2))
        for y, x in zip(*np.nonzero(m)):
            if v.a[y, x] == LGREEN and dith(0.55, x, y):
                v.a[y, x] = GREEN
    # the path, from left to right past the trap's spot
    path3(v, [(0, 154), (24, 150), (52, 144), (80, 140), (100, 140), (124, 144), (146, 150), (160, 153)],
          4.5, 6.5, rnd)
    grass_tufts(v, rnd, 0, 160, 124, 166, 60)
    flowerbed(v, rnd, 0, 160, 124, 166, [YELLOW, LCYAN, WHITE, LMAGENTA], 36)
    # glowing mushrooms in the grass
    for (x, y, c) in ((30, 132, LCYAN), (62, 160, LMAGENTA), (134, 130, YELLOW), (118, 162, LCYAN),
                      (14, 160, YELLOW)):
        v.rect(x, y - 2, x, y, WHITE)
        put(v, ell(x, y - 3, 2, 2) & (YY <= y - 3), c)
        outline(v, ell(x, y - 3, 2, 2) & (YY <= y - 3), BLACK)
        v.px(x - 1, y - 4, WHITE)
    for _ in range(14):                              # pollen in the light
        v.px(rnd.randrange(W), rnd.randrange(40, 120), YELLOW)

    # in front (over Stanley): a great gnarled lollipop on the left, its crown
    # across the top; a teal one on the right with vines; ferns
    def front(l):
        r2 = random.Random(77)
        lolly3(l, r2, 4, 167, 110, 18, "green", lean=14, vines=5, fruit=LMAGENTA, n=16)
        lolly3(l, r2, 157, 167, 100, 15, "teal", lean=-10, vines=4, fruit=YELLOW, n=14)
        fern(l, 40, 167, 10)
        fern(l, 122, 167, 11, flip=True)
    solid(p, front, 15)
    p.pri.hline(0, 159, 121, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


# ===================================================================== 148
def yacht(v, cx, cy, s=1.0):
    """Gloat's gold-trimmed pink saucer yacht (small, far away)."""
    m = ell(cx, cy, 10 * s, 3 * s)
    put(v, m, MAGENTA)
    put(v, m & (YY < cy), LMAGENTA)
    outline(v, m, BLACK)
    v.hline(int(cx - 9 * s), int(cx + 9 * s), cy, YELLOW)
    d = ell(cx + 2 * s, cy - 3 * s, 3.5 * s, 3 * s) & (YY <= cy - 2)
    put(v, d, LCYAN)
    outline(v, d, BLACK)
    v.px(int(cx + 1 * s), int(cy - 4 * s), WHITE)


def lake_pic(low=False):
    rnd = random.Random(31480)
    p = Picture()
    v = p.vis
    HZ = 52
    day_sky(v, HZ)
    soft_cloud(v, rnd, 60, 10, 12, 3)
    soft_cloud(v, rnd, 150, 40, 9, 3)
    # far: a hazy blue coast with the village, and a floating isle with a waterfall
    far_coast(v, HZ, 9, LBLUE, 1.4, 0, 159, top=LCYAN)
    for x, h in ((8, 18), (24, 10), (152, 22), (102, 12)):
        far_spire(v, x, HZ - 4, h, 2, LBLUE, LCYAN)
    far_domes(v, rnd, HZ - 5, (36, 44, 58, 90, 126, 134), LBLUE, LCYAN)
    # the lake
    WT = HZ + 1
    bands(v, WT, 119, [(WT, LCYAN), (WT + 10, CYAN), (104, CYAN)], trans=5)
    for _ in range(140):
        y = rnd.randrange(WT + 1, 119)
        x = rnd.randrange(W)
        v.hline(x, x + 1 + (y - WT) // 10, y, LCYAN if y > WT + 10 else WHITE)
    reflect(v, HZ - 14, WT, 80)
    # the island at the back: pink sand, a curving red spire, trees, Gloat's yacht
    isl = ell(80, 74, 36, 6)
    put(v, isl, LMAGENTA)
    put(v, isl & (YY > 75), WHITE)
    outline(v, isl, BLACK)
    hill = [(56 + i * 3, 66 - 5 * math.sin(i / 10 * math.pi) + rnd.uniform(-0.5, 0.5), 5, 6) for i in range(11)]
    lumps(v, hill, [GREEN, GREEN, LGREEN, LGREEN], clip=YY <= 73)
    G2.spire(v, 60, 72, 34, 5, random.Random(2))
    lolly3(v, rnd, 74, 64, 12, 5, "pink", lean=2, n=8, roots=False)
    lolly3(v, rnd, 84, 66, 10, 4, "yellow", lean=-2, n=7, roots=False)
    lolly3(v, rnd, 68, 70, 7, 3, "teal", lean=1, n=6, roots=False)
    jelly(v, rnd, 50, 72, 12, 3)
    yacht(v, 104, 68)
    v.rect(84, 67, 90, 72, BLACK)                             # the cages
    for x in (84, 86, 88, 90):
        v.vline(x, 67, 72, LGREY)
    v.rect(92, 69, 96, 72, BLACK)
    for x in (92, 94, 96):
        v.vline(x, 69, 72, YELLOW)
    reflect(v, 40, 81, 100, x1=40, x2=120)
    for x in range(44, 118):                                   # foam round the island
        if (x * 7) % 5:
            v.px(x, 80 + int(math.sin(x / 4.0)), WHITE)
    for bx, by in ((22, 92), (40, 104), (124, 98), (140, 110), (110, 88), (16, 112)):
        v.hline(bx - 2, bx + 2, by, BLACK)
        v.hline(bx - 1, bx + 1, by - 1, LMAGENTA)
        v.px(bx, by - 2, YELLOW)
        v.hline(bx - 1, bx + 1, by, MAGENTA)
    if low:
        for y in range(80, 121):                                # the sandbank
            t = (y - 80) / 40
            half = 5 + 12 * t
            cx = 81 + 2 * math.sin(y / 6.0)
            for x in range(int(cx - half - 2), int(cx + half + 3)):
                if 0 <= x < W:
                    edge = abs(x - cx) > half
                    v.px(x, y, LGREY if edge else WHITE)
        for y in range(108, 121):                               # the shallows dry out
            for x in range(W):
                if v.a[y, x] in (CYAN, LCYAN, WHITE, BLUE) and abs(x - 81) > 6 + (y - 80) * 0.3 + 2:
                    v.px(x, y, LGREY if y > 111 or dith((y - 107) / 4, x, y) else v.a[y, x])
        for y in (113, 116, 119):
            for x in range(W):
                if v.a[y, x] == LGREY and (x // 3 + y) % 4 == 0:
                    v.px(x, y, WHITE)
        for fx, fy in ((70, 100), (92, 94), (78, 88), (100, 108)):   # stranded fish
            v.hline(fx, fx + 3, fy, LRED)
            v.px(fx + 4, fy - 1, LRED)
            v.px(fx + 4, fy + 1, LRED)
            v.px(fx, fy, BLACK)
        for rx_, ry_ in ((40, 114), (122, 112), (60, 108)):      # rocks out of the water
            m = ell(rx_, ry_, 4, 2) & (YY <= ry_)
            put(v, m, RED)
            put(v, m & (XX < rx_), LRED)
            outline(v, m, BLACK)
    ripple_band(v, 119)
    # the near shore: pink sand, red rocks, bushes, bells
    put(v, YY >= 121, WHITE)
    for y in range(121, 125):
        for x in range(W):
            if dith(0.5 - (y - 121) * 0.12, x, y):
                v.px(x, y, LGREY)
    for (cx, cy, rx) in ((60, 146, 40), (120, 160, 34)):
        for x in range(cx - rx, cx + rx + 1):
            t = (x - cx) / rx
            y0 = cy + 2 * math.sin(x / 11.0)
            for y in range(int(y0), int(y0 + 3 * (1 - t * t)) + 1):
                if 0 <= x < W and y < H and dith(0.45 * (1 - abs(t)), x, y):
                    v.px(x, y, LGREY)
    for rx_, ry_ in ((30, 150), (112, 134)):
        rock_mass(v, [(rx_ - 7, ry_), (rx_ - 5, ry_ - 6), (rx_ - 1, ry_ - 9), (rx_ + 4, ry_ - 7),
                      (rx_ + 8, ry_)], rnd=random.Random(rx_))
    bush(v, rnd, 14, 132, 12, 10)
    bush(v, rnd, 132, 130, 9, 8, cols=HUES["green"], dots=(YELLOW, WHITE))
    conch(v, 92, 150, flip=True)
    tide_pool(v, 54, 160, 8, 2)
    for (x, y, n) in ((24, 152, 4), (40, 130, 5), (100, 138, 4), (118, 162, 5), (72, 164, 4)):
        dune_grass(v, x, y, n)

    def front(l):
        r2 = random.Random(11)
        lolly3(l, r2, 152, 167, 96, 15, "pink", lean=-10, vines=4, fruit=YELLOW, n=14)
        bush(l, r2, 6, 166, 14, 12, cols=HUES["green"], dots=(YELLOW, LMAGENTA))
        fern(l, 128, 167, 11, flip=True)
    solid(p, front, 15)
    # the shore: low enough that Stanley stands on the sand, not in the lake
    p.pri.hline(0, 159, 127, 0)
    if low:
        p.pri.hline(BANK[0], BANK[1], 127, 4)
        p.pri.vline(BANK[0] - 1, 108, 127, 0)
        p.pri.vline(BANK[1] + 1, 108, 127, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


# ===================================================================== 149
def parasol(v, x, base, c=LMAGENTA, d=MAGENTA):
    v.vline(x, base - 16, base, BLACK)
    m = ell(x, base - 16, 9, 5) & (YY <= base - 16)
    put(v, m, c)
    for k in (-6, -2, 2, 6):
        v.line(x, base - 21, x + k, base - 16, d)
    outline(v, m, BLACK)
    for i in range(-9, 10, 3):
        v.px(x + i, base - 15, YELLOW)


def lounger(v, x, base):
    """Gloat's sun lounger, gold, with a striped cushion, and a drink."""
    v.line(x, base - 4, x + 14, base - 4, BLACK)
    v.line(x + 14, base - 4, x + 18, base - 10, BLACK)
    for i in range(14):
        v.px(x + i, base - 5, LMAGENTA if (i // 2) % 2 else WHITE)
    for i in range(6):
        v.px(x + 14 + i * 4 // 6, base - 5 - i, LMAGENTA if i % 2 else WHITE)
    for lx in (x + 1, x + 12):
        v.vline(lx, base - 3, base, YELLOW)
    v.rect(x - 6, base - 6, x - 2, base - 6, BLACK)               # a little table
    v.vline(x - 4, base - 5, base, YELLOW)
    v.px(x - 4, base - 8, LCYAN)                                 # the glass
    v.px(x - 4, base - 7, LCYAN)
    v.px(x - 3, base - 9, LMAGENTA)                              # a paper umbrella


def isle_pic():
    rnd = random.Random(31490)
    p = Picture()
    v = p.vis
    HZ = 40
    day_sky(v, HZ)
    soft_cloud(v, rnd, 70, 10, 12, 3)
    # across the lake: the village shore, a floating isle and its waterfall
    far_coast(v, HZ, 12, LBLUE, 0.4, 0, 159, f=(19.0, 7.0, 2.7), top=LCYAN)
    for x in range(0, W):
        h = int(4 + 2 * math.sin(x / 8.0 + 1) + math.sin(x / 3.0))
        v.vline(x, HZ - h, HZ, GREEN)
        v.px(x, HZ - h, LGREEN)
    for hx, hb, hr, hs in ((24, 37, 3, 4), (40, 38, 3, 3), (70, 36, 4, 6), (98, 38, 3, 3), (150, 37, 3, 4)):
        dome3(v, hx, hb, hr, hs, rnd, steps=False, wins=1, small=True)
    float_isle(v, rnd, 118, 16, 10, 8)
    lumps(v, canopy(rnd, 114, 10, 4, 5, 5, 0.5), HUES["green"])
    lumps(v, canopy(rnd, 123, 12, 3, 3, 4, 0.5), HUES["pink"])
    waterfall(v, 126, 17, HZ, 1)
    WT = HZ + 1
    bands(v, WT, 80, [(WT, LCYAN), (WT + 8, CYAN)], trans=4)
    for _ in range(70):
        y = rnd.randrange(WT + 1, 80)
        x = rnd.randrange(W)
        v.hline(x, x + 1 + (y - WT) // 8, y, LCYAN if y > WT + 8 else WHITE)
    reflect(v, HZ - 14, WT, 62)
    ripple_band(v, 80)
    # the island's sand
    put(v, YY >= 82, WHITE)
    for y in range(82, 86):
        for x in range(W):
            if dith(0.5 - (y - 82) * 0.12, x, y):
                v.px(x, y, LGREY)
    for (cx, cy, rx) in ((80, 120, 50), (60, 150, 46), (130, 156, 30)):
        for x in range(cx - rx, cx + rx + 1):
            t = (x - cx) / rx
            y0 = cy + 2 * math.sin(x / 12.0)
            for y in range(int(y0), int(y0 + 3 * (1 - t * t)) + 1):
                if 0 <= x < W and y < H and dith(0.45 * (1 - abs(t)), x, y):
                    v.px(x, y, LGREY)
    # a great rock arch on the left (the cousins' cage stands under it)
    arch(v, random.Random(149), 0, 46, 104, 74, 9)
    lumps(v, canopy(rnd, 22, 32, 10, 5, 7, 0.5, 0.6), HUES["green"], clip=YY <= 34)
    for i in range(5):                                         # vines from the arch
        x0 = 12 + i * 6
        curve(v, [(x0, 40 + (i % 2) * 4), (x0 + 1, 52), (x0 - 1, 60 + i * 3)], GREEN)
        v.px(x0 - 1, 61 + i * 3, LMAGENTA)
    # Gloat's yacht, landed at the back on the right
    v.ellipse(124, 78, 34, 13, BLACK)
    v.ellipse(124, 78, 33, 12, MAGENTA)
    v.ellipse(122, 73, 28, 6, LMAGENTA)
    v.hline(92, 156, 80, YELLOW)
    v.hline(94, 154, 81, YELLOW)
    v.ellipse(132, 67, 9, 6, BLACK)
    v.ellipse(132, 67, 8, 5, LCYAN)
    v.px(129, 65, WHITE)
    v.px(130, 64, WHITE)
    for lx in (102, 146):
        v.line(lx, 88, lx - 3, 98, BLACK)
        v.rect(lx - 6, 98, lx, 99, BLACK)
    v.poly([(110, 90), (120, 90), (124, 100), (106, 100)], BLACK)
    v.poly([(111, 91), (119, 91), (122, 99), (108, 99)], LGREY)
    G.text(v, 132, 77, "GLOAT", YELLOW)
    # Gloat's camp: crates, a parasol and a sun lounger
    for cx, cy in ((82, 100), (90, 98), (86, 93)):
        v.rect(cx - 4, cy - 5, cx + 4, cy, BLACK)
        v.rect(cx - 3, cy - 4, cx + 3, cy - 1, BROWN)
        v.line(cx - 3, cy - 4, cx + 3, cy - 1, YELLOW)
    parasol(v, 70, 102)
    lounger(v, 52, 102)
    bush(v, rnd, 150, 100, 8, 7)
    tide_pool(v, 86, 146, 9, 2)
    conch(v, 40, 156)
    for (x, y, n) in ((6, 112, 5), (50, 108, 4), (96, 112, 5), (144, 116, 4), (120, 160, 5), (10, 162, 4)):
        dune_grass(v, x, y, n)
    for _ in range(8):
        x, y = rnd.randrange(20, 140), rnd.randrange(108, 165)
        c = rnd.choice((LMAGENTA, LRED, LCYAN, YELLOW))
        v.px(x, y, c)
        v.px(x - 1, y, c)
        v.px(x + 1, y, c)
        v.px(x, y - 1, c)

    def front(l):
        r2 = random.Random(14)
        for a, ln, dr in ((3.0, 30, 1.0), (2.6, 22, 1.4), (3.35, 34, 0.7)):
            leaf(l, 166, -4, a, ln, dr, 4.0)
        bush(l, r2, 152, 166, 10, 8, cols=HUES["green"], dots=(YELLOW, LMAGENTA))
    solid(p, front, 15)
    p.pri.hline(0, 159, 104, 0)
    return p


# ===================================================================== 150
def dusk_pic():
    """The ending at dusk: everything black against the sunset. Only the
    near shore has priority 15 (the ship rises from behind it); the far
    shore, its spires and the floating isles keep the picture's own
    priority, so the ship passes in front of the horizon."""
    rnd = random.Random(31500)
    p = Picture()
    v = p.vis
    bands(v, 0, 97, [(0, BLUE), (18, MAGENTA), (36, LMAGENTA), (54, LRED), (72, YELLOW)], trans=6)
    for _ in range(30):
        v.px(rnd.randrange(W), rnd.randrange(0, 18), rnd.choice((WHITE, LCYAN)))
    sun = ell(80, 97, 18, 13)
    put(v, sun, WHITE)
    put(v, ell(80, 97, 15, 11), YELLOW)
    put(v, ell(80, 97, 18, 13) & ~ell(80, 97, 16, 12) & np.array(
        [[dith(0.5, x, y) for x in range(W)] for y in range(H)]), YELLOW)
    G2.moon(v, 112, 26, 10, "salmon")
    G2.moon(v, 128, 17, 4, "red")
    for cx, cy, w in ((36, 46, 22), (124, 60, 16), (20, 66, 10), (90, 30, 12)):
        v.hline(cx - w, cx + w, cy, MAGENTA)
        v.hline(cx - w + 4, cx + w - 6, cy + 1, MAGENTA)
        v.hline(cx - w + 6, cx + w - 2, cy - 1, LMAGENTA)
    # the lake mirrors the sky
    bands(v, 98, 156, [(98, YELLOW), (102, LRED), (110, MAGENTA), (126, BLUE)], trans=4)
    for y in range(99, 150):
        for _ in range(5):
            x = rnd.randrange(W)
            ln = 2 + (y - 98) // 6
            v.hline(x, x + ln, y, rnd.choice((LMAGENTA, LRED, YELLOW, MAGENTA)))
    for y in range(99, 140, 2):
        w = max(1, 15 - (y - 98) // 3)
        v.hline(80 - w, 80 + w, y, YELLOW if y < 120 else LRED)
    # silhouettes: the far shore with domes on stems, spires, floating isles
    m = Layer(255)
    for x in range(W):
        h = int(5 + 3 * math.sin(x / 7.0) + 2 * math.sin(x / 3.1))
        if 54 < x < 106:
            h = 3 + int(1.5 * math.sin(x / 3.0))
        m.vline(x, 100 - h, 104, 1)
    for sx_, h, w in ((8, 36, 4), (146, 42, 5), (40, 20, 3)):
        G2.spire(m, sx_, 100, h, w, random.Random(sx_))
    for hx, hb, hr, hs in ((26, 98, 8, 10), (124, 98, 9, 12), (138, 99, 5, 6)):
        dome3(m, hx, hb, hr, hs, rnd, steps=False, wins=0, door=False, small=True, chimney=False)
    for x, hue_h, r in ((52, 18, 5), (110, 16, 4)):
        lolly3(m, rnd, x, 100, hue_h, r, "green", lean=2, n=7, roots=False)
    float_isle(m, rnd, 40, 30, 10, 8, fall=False)
    float_isle(m, rnd, 140, 36, 7, 6, fall=False)
    v.a[m.a != 255] = BLACK                  # far away: the ship rises in FRONT of it
    m = Layer(255)
    # the near shore: a palm, a jelly tree, a great lollipop, ferns
    for x in range(W):
        h = int(6 + 3 * math.sin(x / 9.0))
        m.vline(x, 167 - 18 - h, 167, 1)
    palm(m, rnd, 6, 167, 90, 20, n=10, size=1.6)
    jelly(m, rnd, 150, 160, 50, 12, bend=-4)
    fern(m, 40, 150, 10)
    fern(m, 118, 150, 10, flip=True)
    shape = m.a != 255
    v.a[shape] = BLACK
    p.pri.a[shape] = 15
    # Gibbonians waving on the shore (black)
    for gx in (40, 52, 60, 100, 112, 124):
        v.rect(gx, 140, gx + 3, 146, BLACK)
        v.rect(gx - 1, 136, gx + 4, 140, BLACK)
        v.px(gx - 2, 134 - (gx % 3), BLACK)
        v.px(gx + 5, 134 - (gx % 2), BLACK)
        v.line(gx - 1, 139, gx - 2, 134, BLACK)
        v.line(gx + 4, 139, gx + 5, 134, BLACK)
    for (fx, fy) in ((30, 120), (70, 110), (96, 128), (130, 116), (20, 104), (140, 132)):   # fireflies
        v.px(fx, fy, YELLOW)
    return p


def all_pics():
    return {145: beach_pic(True), 245: beach_pic(False), 146: house_pic(), 147: grove_pic(), 148: lake_pic(False), 248: lake_pic(True), 149: isle_pic(), 150: dusk_pic()}


if __name__ == "__main__":
    import os
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/g3.png"
    pics = all_pics()
    preview(pics, out, sorted(pics), cols=2)
