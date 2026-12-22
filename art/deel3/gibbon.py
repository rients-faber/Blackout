"""GGW 3, round 34: GIBBONIA, Plum's home planet, and the end of the game.

A beautiful planet (the author): lakes and beaches, lovely trees and fruit,
two moons, one salmon and one red.

Pics (room n draws pic 100+n unless said otherwise):
 144 Gibbonia from space: blue oceans, green islands with white beaches,
     the salmon moon and the red moon (films 44 and 50).
 145 the beach: a lagoon, palms, the painted SCARLET THUNDER parked at the
     back on the left, the NOPEFRUIT bush in front on the right.
 245 the same beach without the ship (film 44 lands her there).
 146 the tallest tree: Gibbonia's village up in one giant tree, treehouses
     with red roofs, rope bridges, a ladder, a POST box on the trunk.
 147 the forest path: tall trunks, ferns, light through the leaves (Gloat's
     trap is an object).
 148 the lake shore at high water, the island at the back with Gloat's
     yacht; 248 the same at low water: a sandbank runs to the island.
 149 the island: sand, palms, Gloat's big yacht at the back on the right.
 150 dusk over the lake (film 50: the SCARLET THUNDER takes off).
View 36 (Gibbonians): 0 Grandma BANYA (2 cels: talking), 1/2 cheering
 Gibbonians (2 cels: hop), 3 PIP the little cousin (2 cels, facing left),
 4 eyes in the leaves (2 cels: blink), 5 the cousins' cage (0 shut with
 three little ones, 1 open and empty), 6 LOT 7's cage (0 open and empty,
 1 open with the sunfruit, 2 open with Gloat eating, 3 shut with Gloat,
 4 shut with the RETURN TO SENDER label), 7 Plum hugging (2 cels).
View 37 (things): 0 Gloat's trap (0 sunfruit, 1 nopefruit, 2 snapped
 shut), 1 the salmon moon, 2 the red moon, 3 the net cannon, 4 the net,
 5 Gloat standing (2 cels: talking), 6 Gloat walking left (2 cels), 7 the
 painted ship small from the front (0 plain, 1 jets), 8 a speed streak,
 9 the painted ship as on pic 145 (0 jets, 1 landed), 10 a Gibbonian
 waving (2 cels), 11 the Glimmorian tow ship (2 cels).
"""

import os
import random
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402

# spots (bottom-left corners for position())
SHIP145 = (4, 107)          # the painted ship on the beach (view 37 loop 9 in film 44)
BUSH = (118, 158)           # the nopefruit bush (its left foot)
TREE = {"mailbox": (80, 112), "granny": (62, 126), "kin1": (100, 126), "kin2": (116, 128),
        "eyes1": (20, 40), "eyes2": (118, 30), "eyes3": (70, 18), "ladder": (58, 118)}
TRAP = (92, 138)            # Gloat's trap (view 37 loop 0)
TRAP_ZONE = (84, 118, 126, 144)    # tx1, tx2, ty1, ty2: walking in = snapped
PIP = (132, 138)
MOONS = {"salmon": (22, 30), "red": (118, 22), "kiss_salmon": (64, 26), "kiss_red": (78, 20)}
BANK = (66, 96)             # low water: the sandbank's columns at the shore
ISLE = {"cousins": (14, 126), "cage": (60, 130), "cannon": (108, 126), "gloat": (128, 130),
        "gloat_cage": (64, 128)}
ISLE_DANGER = 100           # past this x Gloat nets you


# ---------------------------------------------------------------- helpers
def lay_cel(draw, w, h):
    lay = Layer(255)
    draw(lay)
    a = lay.a[:h, :w]
    c = Cel.__new__(Cel)
    c.pix = [[None if p == 255 else int(p) for p in row] for row in a]
    c.w, c.h = w, h
    return c


def crop_cel(lay):
    """A cel from everything drawn on a transparent layer."""
    ys, xs = np.nonzero(lay.a != 255)
    sub = lay.a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    c = Cel.__new__(Cel)
    c.pix = [[None if p == 255 else int(p) for p in row] for row in sub]
    c.w, c.h = sub.shape[1], sub.shape[0]
    return c


def stamp(v, cel, x, base):
    """Draw a cel with its bottom-left corner at (x, base)."""
    for j, row in enumerate(cel.pix):
        for i, p in enumerate(row):
            if p is not None:
                v.px(x + i, base - cel.h + 1 + j, p)


def stamp_pri(pri, cel, x, base, val):
    for j, row in enumerate(cel.pix):
        for i, p in enumerate(row):
            if p is not None:
                pri.px(x + i, base - cel.h + 1 + j, val)


def text(v, x, y, s, c):
    import croak
    croak.text(v, x, y, s, c)


def ship_layer(k):
    """The painted SCARLET THUNDER from the front, shrunk by k (2 = half)."""
    import croak
    big = Layer(255)
    croak.thunder_painted(big, 80, 126, 2)
    a = big.a
    out = Layer(255)
    for j in range(0, 168 - k + 1, k):
        for i in range(0, 160 - k + 1, k):
            blk = a[j:j + k, i:i + k]
            if (blk != 255).mean() >= 0.5:
                vals = blk[blk != 255]
                out.px(int(i / k), int(j / k), int(np.bincount(vals).argmax()))
    return out


def ship_cel(k, jets=False):
    lay = ship_layer(k)
    c = crop_cel(lay)
    if jets:                       # blue-white jets under the engine pods
        w, h = c.w, c.h
        rows = [list(r) for r in c.pix] + [[None] * w for _ in range(4)]
        for cx in (w // 5, w - 1 - w // 5):
            for d in range(4):
                for dx in range(-1 + d // 2, 2 - d // 2):
                    if 0 <= cx + dx < w:
                        rows[h + d][cx + dx] = WHITE if d < 2 else LCYAN
        c.pix = rows
        c.h = h + 4
    return c


def moon(v, cx, cy, r, kind):
    """The salmon moon (LRED with a pale, dithered lit side) or the red one."""
    base, lit, spot = (LRED, WHITE, RED) if kind == "salmon" else (RED, LRED, BROWN)
    v.ellipse(cx, cy, r, r, base)
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            dx, dy = x - cx, y - cy
            if dx * dx + dy * dy <= r * r and (dx + r * 0.35) ** 2 + (dy + r * 0.35) ** 2 < (r * 0.75) ** 2:
                if (x + y) % 2 == 0:
                    v.px(x, y, lit)
    rnd = random.Random(r * 7 + cx)
    for _ in range(max(2, r // 2)):
        a = rnd.uniform(0, 6.28)
        d = rnd.uniform(0, r * 0.7)
        x, y = int(cx + d * np.cos(a)), int(cy + d * np.sin(a))
        v.px(x, y, spot)
        if r > 7:
            v.px(x + 1, y, spot)


def day_sky(v, y2, rnd, clouds=True):
    v.rect(0, 0, 159, y2, LCYAN)
    for y in range(0, min(y2, 14)):
        for x in range(160):
            if y < 8 or (x + y) % 2 == 0:
                v.px(x, y, LBLUE)
    for y in range(y2 - 5, y2 + 1):
        for x in range(160):
            if (x + y) % (2 if y > y2 - 3 else 4) == 0:
                v.px(x, y, WHITE)
    if clouds:
        for cx, cy, w in ((40, 20, 14), (112, 12, 18), (146, 30, 10), (78, 34, 8)):
            if cy + 4 < y2:
                v.ellipse(cx, cy, w, 3, WHITE)
                v.ellipse(cx - w // 3, cy - 2, w // 2, 3, WHITE)
                v.hline(cx - w + 2, cx + w - 2, cy + 3, LCYAN)


def sea(v, y1, y2, rnd):
    """A lagoon from the horizon (y1) to the foam (y2)."""
    v.rect(0, y1, 159, y2, CYAN)
    for y in range(y1, y1 + 4):
        v.hline(0, 159, y, BLUE if y < y1 + 2 else CYAN)
        if y >= y1 + 2:
            for x in range(0, 160, 2):
                v.px(x + y % 2, y, BLUE)
    for _ in range((y2 - y1) * 4):
        y = rnd.randrange(y1 + 3, y2)
        x = rnd.randrange(160)
        ln = 1 + (y - y1) // 6
        v.hline(x, x + ln, y, LCYAN)
    for y in range(y2 - 6, y2):
        for x in range(160):
            if (x + y) % (2 if y > y2 - 3 else 3) == 0:
                v.px(x, y, LCYAN)


def foam(v, y, rnd, x1=0, x2=159):
    for x in range(x1, x2 + 1):
        yy = y + int(round(1.2 * np.sin(x / 7.0)))
        v.px(x, yy, WHITE)
        v.px(x, yy + 1, WHITE if x % 3 else LCYAN)


def sand(v, y1, y2, rnd, x1=0, x2=159, wet=True):
    v.rect(x1, y1, x2, y2, WHITE)
    if wet:
        for y in range(y1, y1 + 4):
            for x in range(x1, x2 + 1):
                if (x + y) % 2 == 0:
                    v.px(x, y, LGREY)
    for _ in range((x2 - x1) * (y2 - y1) // 18):
        x, y = rnd.randrange(x1, x2 + 1), rnd.randrange(y1 + 4, y2 + 1)
        v.px(x, y, rnd.choice((YELLOW, YELLOW, LGREY)))
    for _ in range(6):                                   # shells
        x, y = rnd.randrange(x1 + 4, x2 - 4), rnd.randrange(y1 + 8, y2)
        c = rnd.choice((LMAGENTA, LRED, YELLOW))
        v.px(x, y, c)
        v.px(x + 1, y, c)
        v.px(x, y - 1, c)


def frond(v, x, y, dx, dy, n, c1=GREEN, c2=LGREEN):
    """One palm leaf from (x, y), drooping."""
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((x + dx * t, y + dy * t + (n * 0.5) * t * t))
    for i, (px, py) in enumerate(pts):
        w = max(1, int(3 * (1 - i / (n + 1)) + 1))
        for j in range(-w, w + 1):
            v.px(int(px), int(py) + j, BLACK)
    for i, (px, py) in enumerate(pts):
        w = max(0, int(3 * (1 - i / (n + 1))))
        for j in range(-w, w + 1):
            v.px(int(px), int(py) + j, c2 if j < 0 else c1)
        if i % 2 == 0 and w > 0:
            v.px(int(px), int(py) + w, BLACK)            # the leaflets' notches


def palm(v, x, base, h, lean, rnd, pri=None, pval=15, fruit=LRED):
    """A palm: a curved, ringed trunk and a crown of fronds with fruit."""
    top = None
    marks = []
    for i in range(h):
        t = i / h
        cx = int(round(x + lean * t * t))
        y = base - i
        v.hline(cx - 2, cx + 2, y, BLACK)
        v.hline(cx - 1, cx + 1, y, BROWN)
        v.px(cx - 1, y, YELLOW if i % 4 else BLACK)
        if i % 4 == 0:
            v.hline(cx - 1, cx + 1, y, BLACK)
        marks.append((cx, y))
        top = (cx, y)
    tx, ty = top
    for dx, dy, n in ((-18, 2, 14), (18, 2, 14), (-12, -6, 10), (12, -6, 10), (-22, 8, 16),
                      (22, 8, 16), (0, -8, 6), (-6, 10, 10), (6, 10, 10)):
        frond(v, tx, ty, dx, dy, n)
    for fx, fy in ((-2, 2), (1, 3), (3, 1), (-1, 4)):
        v.px(tx + fx, ty + fy, fruit)
        v.px(tx + fx + 1, ty + fy, fruit if fruit != LRED else RED)
    if pri is not None:
        # the palm's own pixels get pval (computed from a mask drawn the same way)
        m = Layer(255)
        for (cx, y) in marks:
            m.hline(cx - 2, cx + 2, y, 1)
        for dx, dy, n in ((-18, 2, 14), (18, 2, 14), (-12, -6, 10), (12, -6, 10),
                          (-22, 8, 16), (22, 8, 16), (0, -8, 6), (-6, 10, 10), (6, 10, 10)):
            frond(m, tx, ty, dx, dy, n, 1, 1)
        pri.a[m.a != 255] = pval


def fruit_tree(v, cx, base, r, rnd, fruit=(LRED, YELLOW, LMAGENTA)):
    v.rect(cx - 2, base - r - 4, cx + 2, base, BLACK)
    v.rect(cx - 1, base - r - 4, cx + 1, base, BROWN)
    cy = base - r - 6
    v.ellipse(cx, cy, r + 1, r * 2 // 3 + 1, BLACK)
    v.ellipse(cx, cy, r, r * 2 // 3, GREEN)
    v.ellipse(cx - r // 3, cy - r // 4, r // 2, r // 3, LGREEN)
    for _ in range(r):
        a = rnd.uniform(0, 6.28)
        d = rnd.uniform(0, 0.8)
        x = int(cx + d * r * np.cos(a))
        y = int(cy + d * r * 0.6 * np.sin(a))
        v.px(x, y, rnd.choice(fruit))


def grass(v, y1, y2, rnd, x1=0, x2=159):
    v.rect(x1, y1, x2, y2, LGREEN)
    for _ in range((x2 - x1) * (y2 - y1) // 10):
        x, y = rnd.randrange(x1, x2 + 1), rnd.randrange(y1, y2 + 1)
        v.px(x, y, GREEN)
        v.px(x, y - 1, GREEN)
    for _ in range((x2 - x1) // 3):
        x, y = rnd.randrange(x1, x2 + 1), rnd.randrange(y1 + 2, y2 + 1)
        c = rnd.choice((LMAGENTA, YELLOW, WHITE, LRED))
        v.px(x, y, c)
        v.px(x - 1, y + 1, GREEN)
        v.px(x + 1, y + 1, GREEN)


def fern(v, x, base, s, flip=1, c1=GREEN, c2=LGREEN):
    for k, (dx, dy) in enumerate(((10, -10), (14, -4), (6, -14), (16, 2), (2, -16))):
        n = s
        for i in range(n):
            t = i / n
            px = x + flip * dx * t * s / 8
            py = base + dy * t * s / 8 + 3 * t * t * s / 8
            v.px(int(px), int(py), BLACK)
            v.px(int(px), int(py) - 1, c2 if k % 2 else c1)
            if i % 2 == 0:
                v.px(int(px), int(py) - 2, c1)
                v.px(int(px) + flip, int(py) + 1, c1)


def nopebush(v, x, base):
    """The NOPEFRUIT bush: dark, round, full of knobbly grey-green fruit."""
    cx = x + 14
    v.ellipse(cx, base - 9, 15, 10, BLACK)
    v.ellipse(cx, base - 9, 14, 9, GREEN)
    v.ellipse(cx - 4, base - 12, 7, 4, LGREEN)
    v.hline(x + 2, x + 26, base, BLACK)
    for fx, fy in ((4, 8), (12, 14), (20, 9), (16, 4), (8, 3), (24, 5)):
        nopefruit(v, x + fx, base - fy)


def nopefruit(v, x, y):
    v.rect(x - 1, y - 1, x + 2, y + 2, BLACK)
    v.rect(x, y, x + 1, y + 1, LGREY)
    v.px(x, y, DGREY)
    v.px(x + 1, y - 2, BROWN)


def sunfruit(v, x, y):
    v.ellipse(x, y, 2, 2, BLACK)
    v.ellipse(x, y, 1, 1, YELLOW)
    v.px(x - 1, y - 1, WHITE)
    v.px(x, y - 3, GREEN)
    v.px(x + 1, y - 3, LGREEN)


def mailbox(v, x, y):
    """A POST box on the trunk (the postal service's red and yellow)."""
    v.rect(x, y, x + 13, y + 14, BLACK)
    v.rect(x + 1, y + 1, x + 12, y + 13, RED)
    v.rect(x + 1, y + 1, x + 12, y + 3, LRED)
    v.rect(x + 3, y + 5, x + 10, y + 6, BLACK)             # the slot
    v.rect(x + 1, y + 8, x + 12, y + 12, YELLOW)
    text(v, x + 0, y + 8, "POST", BLACK)


def treehouse(v, cx, base, r, rnd):
    v.rect(cx - r - 3, base, cx + r + 3, base + 2, BLACK)    # its platform
    v.rect(cx - r - 2, base + 1, cx + r + 2, base + 1, YELLOW)
    v.ellipse(cx, base - r + 2, r, r, BLACK)
    v.rect(cx - r, base - r + 2, cx + r, base, BLACK)
    v.ellipse(cx, base - r + 2, r - 1, r - 1, BROWN)
    v.rect(cx - r + 1, base - r + 2, cx + r - 1, base - 1, BROWN)
    for y in range(base - r - 1, base, 3):
        v.hline(cx - r + 1, cx + r - 1, y, BLACK if y % 2 else BROWN)
    v.ellipse(cx, base - 4, 2, 3, BLACK)                     # a round door
    v.rect(cx - 2, base - 4, cx + 2, base - 1, BLACK)
    v.poly([(cx - r - 4, base - r + 1), (cx + r + 4, base - r + 1), (cx, base - 2 * r - 6)], BLACK)
    v.poly([(cx - r - 2, base - r), (cx + r + 2, base - r), (cx, base - 2 * r - 4)], LRED)
    for i in range(3):
        v.line(cx, base - 2 * r - 4, cx - r + i * r, base - r, RED)
    v.px(cx + r - 3, base - r - 2, YELLOW)                   # a lit window
    v.px(cx + r - 2, base - r - 2, YELLOW)


def rope_bridge(v, x1, y1, x2, y2, sag):
    n = abs(x2 - x1)
    for i in range(n + 1):
        t = i / n
        x = int(x1 + (x2 - x1) * t)
        y = int(y1 + (y2 - y1) * t + sag * 4 * t * (1 - t))
        v.px(x, y, BROWN)
        v.px(x, y - 4, BROWN)
        if i % 3 == 0:
            v.px(x, y + 1, YELLOW)
            v.vline(x, y - 4, y, BROWN)


def stars(v, rnd, n=90):
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, LGREY, DGREY)))


# ---------------------------------------------------------------- pictures
def space_pic():
    """Pic 144: Gibbonia from space."""
    rnd = random.Random(144)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd, 110)
    cx, cy, r = 104, 132, 74
    isl = random.Random(1440)
    blobs = [(isl.uniform(-1, 1), isl.uniform(-1, 1), isl.uniform(0.05, 0.16)) for _ in range(16)]
    for y in range(cy - r - 2, 168):
        for x in range(160):
            dx, dy = (x - cx) / r, (y - cy) / r
            d2 = dx * dx + dy * dy
            if d2 > 1.03:
                continue
            if d2 > 1.0:
                if (x + y) % 2 == 0 and dx < 0.3:
                    v.px(x, y, LCYAN)                       # the atmosphere's rim
                continue
            land = any((dx - bx) ** 2 + ((dy - by) * 1.3) ** 2 < br * br for bx, by, br in blobs)
            shore = any(br * br <= (dx - bx) ** 2 + ((dy - by) * 1.3) ** 2 < (br + 0.025) ** 2
                        for bx, by, br in blobs)
            light = -0.7 * dx - 0.7 * dy                     # lit from the upper left
            if land:
                c = LGREEN if light > 0.25 else GREEN
            elif shore:
                c = WHITE
            else:
                c = LBLUE if light > 0.45 else BLUE
                if light > 0.2 and light <= 0.45 and (x + y) % 2 == 0:
                    c = LBLUE
            if light < -0.35:
                c = BLACK if (x + y) % 2 == 0 or light < -0.55 else c
            v.px(x, y, c)
    for (ax, ay, ln) in ((70, 80, 26), (60, 100, 18), (96, 70, 30), (84, 118, 22), (120, 96, 16)):
        for i in range(ln):                                  # cloud swirls
            x = ax + i
            y = ay + int(2 * np.sin(i / 4.0))
            if (x - cx) ** 2 + (y - cy) ** 2 < (r - 2) ** 2 and -0.7 * (x - cx) - 0.7 * (y - cy) > -0.35 * r:
                v.px(x, y, WHITE)
                if i % 3:
                    v.px(x, y + 1, WHITE)
    moon(v, 30, 34, 14, "salmon")
    moon(v, 62, 18, 7, "red")
    return p


def beach_pic(ship=True):
    """Pic 145 (and 245 without the ship): the beach."""
    rnd = random.Random(145)
    p = Picture()
    v = p.vis
    day_sky(v, 46, rnd)
    moon(v, 54, 16, 8, "salmon")
    moon(v, 70, 24, 4, "red")
    # a far island on the horizon
    v.ellipse(122, 47, 20, 4, GREEN)
    v.rect(100, 47, 144, 48, GREEN)
    for x in (112, 124, 134):
        v.vline(x, 38, 46, BROWN)
        v.hline(x - 3, x + 3, 38, GREEN)
        v.px(x - 4, 39, GREEN)
        v.px(x + 4, 39, GREEN)
    sea(v, 47, 88, rnd)
    foam(v, 88, rnd)
    sand(v, 91, 167, rnd)
    # footprints from the ship to the right
    for i, x in enumerate(range(52, 150, 7)):
        y = 118 + (i % 2) * 3 + i // 3
        v.px(x, y, LGREY)
        v.px(x + 1, y, LGREY)
    # palms at the back
    palm(v, 96, 92, 30, 6, rnd, fruit=YELLOW)
    palm(v, 82, 94, 24, -5, rnd)
    # a fruit tree and flowers at the right, back
    fruit_tree(v, 140, 100, 10, rnd)
    if ship:
        c = ship_cel(3)
        x0, base = SHIP145
        stamp(v, c, x0, base)
        p.pri.a[base - 2:base + 1, x0 + 2:x0 + c.w - 2] = 0           # her feet are solid
        stamp_pri(p.pri, c, x0, base - 3, band(base))
    # the nopefruit bush, front right
    bx, bb = BUSH
    nopebush(v, bx, bb)
    m = Layer(255)
    nopebush(m, bx, bb)
    p.pri.a[m.a != 255] = band(bb)
    p.pri.hline(bx + 3, bx + 25, bb, 0)
    # front palms, left and right, over everything
    palm(v, 2, 167, 70, 18, rnd, pri=p.pri, fruit=LRED)
    palm(v, 158, 167, 64, -16, rnd, pri=p.pri, fruit=YELLOW)
    sw = ship_cel(3).w
    p.pri.hline(SHIP145[0] + sw, 159, 104, 0)                 # the water's edge
    if ship:                                                  # (the ship lands in the gap)
        p.pri.hline(0, SHIP145[0] + sw, 104, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


def tree_pic():
    """Pic 146: the tallest tree, Gibbonia's village."""
    rnd = random.Random(146)
    p = Picture()
    v = p.vis
    day_sky(v, 70, rnd, clouds=False)
    # far hills and a glimpse of the lake
    v.rect(0, 70, 159, 86, LCYAN)
    for y in range(70, 86, 3):
        v.hline(rnd.randrange(0, 60), rnd.randrange(80, 159), y, WHITE)
    for x in range(160):
        h = int(8 + 5 * np.sin(x / 13.0) + 3 * np.sin(x / 5.0))
        v.vline(x, 78 - h, 80, GREEN)
        v.px(x, 78 - h, LGREEN)
    for x in range(0, 160, 9):
        fruit_tree(v, x + rnd.randrange(4), 96, 5, rnd)
    grass(v, 96, 167, rnd)
    # a sandy path along the front
    for y in range(132, 158):
        w = 6 + (y - 132) // 2
        for x in range(160):
            off = int(6 * np.sin(x / 20.0))
            if abs(y - 145 - off) < w // 2:
                v.px(x, y, YELLOW if (x * 3 + y) % 7 else BROWN)
    # the giant trunk with its roots
    for y in range(18, 122):
        w = 15 + max(0, (y - 96)) // 2 + (2 if y < 40 else 0)
        cx = 80 + int(2 * np.sin(y / 15.0))
        v.hline(cx - w - 1, cx + w + 1, y, BLACK)
        v.hline(cx - w, cx + w, y, BROWN)
        for gx in range(-w + 3, w - 1, 5):                   # bark grooves
            v.px(cx + gx + (y // 7) % 2, y, BLACK)
        v.px(cx - w + 1, y, YELLOW)
    for dx, ln in ((-1, 14), (1, 14), (-1, 24), (1, 22)):    # roots
        for i in range(ln):
            x = 80 + dx * (14 + i)
            y = 114 + i // 3
            v.rect(x - 1, y - 2, x + 1, y + 2, BLACK)
            v.px(x, y, BROWN)
            v.px(x, y - 1, BROWN)
    # branches to the treehouses
    for (x1, y1, x2, y2) in ((66, 64, 22, 66), (94, 56, 136, 58), (70, 34, 40, 30), (92, 30, 124, 26)):
        for t in np.linspace(0, 1, 60):
            x = int(x1 + (x2 - x1) * t)
            y = int(y1 + (y2 - y1) * t - 6 * t * (1 - t))
            v.rect(x - 1, y - 2, x + 1, y + 2, BLACK)
            v.vline(x, y - 1, y + 1, BROWN)
    # the canopy
    for cx, cy, rx, ry in ((80, 10, 50, 16), (20, 14, 30, 14), (140, 12, 30, 14), (50, 26, 20, 8),
                           (112, 22, 22, 9), (6, 34, 14, 8), (154, 36, 14, 8)):
        v.ellipse(cx, cy, rx + 1, ry + 1, BLACK)
    for cx, cy, rx, ry in ((80, 10, 50, 16), (20, 14, 30, 14), (140, 12, 30, 14), (50, 26, 20, 8),
                           (112, 22, 22, 9), (6, 34, 14, 8), (154, 36, 14, 8)):
        v.ellipse(cx, cy, rx, ry, GREEN)
        v.ellipse(cx - rx // 4, cy - ry // 3, rx // 2, ry // 3, LGREEN)
    for _ in range(70):                                      # fruit in the leaves
        x, y = rnd.randrange(4, 156), rnd.randrange(2, 38)
        if v.a[y, x] in (GREEN, LGREEN):
            c = rnd.choice((LRED, YELLOW, LMAGENTA, LRED))
            v.px(x, y, c)
            v.px(x + 1, y, c)
    treehouse(v, 22, 66, 9, rnd)
    treehouse(v, 136, 58, 10, rnd)
    treehouse(v, 40, 30, 6, rnd)
    treehouse(v, 124, 26, 6, rnd)
    rope_bridge(v, 31, 63, 64, 62, 5)
    rope_bridge(v, 96, 54, 126, 55, 4)
    rope_bridge(v, 46, 28, 116, 24, 8)
    # the rope ladder down the trunk
    lx = TREE["ladder"][0]
    v.vline(lx, 64, 118, BROWN)
    v.vline(lx + 5, 64, 118, BROWN)
    for y in range(66, 118, 4):
        v.hline(lx, lx + 5, y, YELLOW)
    # the POST box on the trunk
    mailbox(v, 74, 96)
    # fruit baskets at the foot of the tree
    for bx, c in ((104, LRED), (114, YELLOW)):
        v.rect(bx, 116, bx + 7, 121, BLACK)
        v.rect(bx + 1, 117, bx + 6, 120, BROWN)
        v.hline(bx + 1, bx + 6, 116, c)
        v.px(bx + 3, 115, c)
    # ferns in front (over Stanley)
    for fx, fb, s, fl in ((0, 167, 12, 1), (159, 167, 12, -1), (30, 167, 6, 1)):
        m = Layer(255)
        fern(m, fx, fb, s, fl, 1, 1)
        fern(v, fx, fb, s, fl)
        p.pri.a[m.a != 255] = 15
    p.pri.hline(0, 159, 123, 0)                               # the foot of the tree
    p.pri.hline(0, 159, 166, 0)
    return p


def forest_pic():
    """Pic 147: the forest path."""
    rnd = random.Random(147)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, GREEN)
    for y in range(0, 110):                                  # deep shade far off
        for x in range(160):
            if (x + y) % 2 == 0 and y > 30:
                v.px(x, y, BLACK if y > 60 and (x // 9) % 3 == 0 else GREEN)
    for x in range(-4, 164, 12):                             # far trunks
        h = rnd.randrange(80, 110)
        v.rect(x, 0, x + 3, h, DGREY)
        v.vline(x + 1, 0, h, BROWN)
    for _ in range(90):                                      # far leaves
        x, y = rnd.randrange(160), rnd.randrange(0, 70)
        v.ellipse(x, y, rnd.randrange(3, 8), rnd.randrange(2, 4), rnd.choice((GREEN, LGREEN, GREEN)))
    for x in (8, 46, 130, 150):                              # big near trunks at the back
        w = 6
        v.rect(x - w - 1, 0, x + w + 1, 118, BLACK)
        v.rect(x - w, 0, x + w, 118, BROWN)
        for gy in range(0, 118, 6):
            v.px(x - w + 2 + (gy // 6) % 3 * 3, gy, BLACK)
            v.px(x - w + 2 + (gy // 6) % 3 * 3, gy + 1, BLACK)
        v.vline(x - w + 1, 0, 118, YELLOW)
        v.rect(x - w - 3, 116, x + w + 3, 120, BLACK)
        v.rect(x - w - 2, 116, x + w + 2, 118, BROWN)
    for _ in range(20):                                      # big leaves at the top
        x, y = rnd.randrange(160), rnd.randrange(0, 22)
        v.ellipse(x, y, rnd.randrange(8, 16), rnd.randrange(3, 6), BLACK)
    for _ in range(26):
        x, y = rnd.randrange(160), rnd.randrange(0, 22)
        v.ellipse(x, y, rnd.randrange(6, 12), rnd.randrange(2, 5), rnd.choice((GREEN, LGREEN)))
    for x0 in (60, 90, 112):                                 # light falling through
        for y in range(10, 120):
            x = x0 + y // 3
            if (x + y) % 3 == 0:
                for d in range(4):
                    if v.a[y, x + d] not in (BLACK, BROWN):
                        v.px(x + d, y, LGREEN if (x + d + y) % 2 else YELLOW)
    # hanging fruit
    for fx, fy, c in ((24, 30, LRED), (66, 22, LMAGENTA), (100, 34, YELLOW), (140, 26, LRED)):
        v.vline(fx, 0, fy, GREEN)
        v.ellipse(fx, fy + 2, 2, 2, BLACK)
        v.ellipse(fx, fy + 2, 1, 1, c)
    grass(v, 118, 167, rnd)
    for y in range(118, 168):                                # the path
        w = 10 + (y - 118) // 2
        cx = 80 + int(10 * np.sin(y / 14.0))
        for x in range(160):
            if abs(x - cx) < w or (y > 128 and abs(y - 140 - int(4 * np.sin(x / 12))) < 6):
                v.px(x, y, BROWN if (x * 7 + y * 3) % 11 == 0 else YELLOW)
    for fx, fb, s, fl in ((0, 167, 13, 1), (159, 167, 13, -1), (130, 128, 6, 1), (24, 126, 6, -1)):
        m = Layer(255)
        fern(m, fx, fb, s, fl, 1, 1)
        fern(v, fx, fb, s, fl)
        if fb > 150:
            p.pri.a[m.a != 255] = 15
    # mushrooms, big and spotted
    for mx, mb in ((40, 124), (146, 126)):
        v.rect(mx - 1, mb - 5, mx + 1, mb, WHITE)
        v.ellipse(mx, mb - 6, 5, 3, BLACK)
        v.ellipse(mx, mb - 6, 4, 2, LMAGENTA)
        v.px(mx - 2, mb - 7, WHITE)
        v.px(mx + 2, mb - 6, WHITE)
    p.pri.hline(0, 159, 120, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


def lake_pic(low=False):
    """Pic 148 (high water) and 248 (low water: the sandbank)."""
    rnd = random.Random(148)
    p = Picture()
    v = p.vis
    day_sky(v, 50, rnd)
    # the far shore: green hills
    for x in range(160):
        h = int(5 + 3 * np.sin(x / 11.0) + 2 * np.sin(x / 3.7))
        v.vline(x, 50 - h, 52, GREEN)
        v.px(x, 50 - h, LGREEN)
    water_top = 52
    v.rect(0, water_top, 159, 120, CYAN)
    for _ in range(260):
        y = rnd.randrange(water_top + 1, 120)
        x = rnd.randrange(160)
        v.hline(x, x + 1 + (y - water_top) // 12, y, LCYAN)
    for x in range(0, 160, 2):
        v.px(x, water_top, BLUE)
    # the island at the back
    v.ellipse(80, 72, 34, 6, BLACK)
    v.ellipse(80, 72, 33, 5, WHITE)
    v.ellipse(80, 70, 30, 4, YELLOW if low else WHITE)
    v.ellipse(76, 66, 18, 5, GREEN)
    v.ellipse(72, 64, 10, 3, LGREEN)
    for px_, h in ((60, 14), (70, 18), (88, 12)):
        v.vline(px_, 70 - h, 69, BROWN)
        for dx in (-4, -3, -2, 2, 3, 4):
            v.px(px_ + dx, 70 - h + abs(dx) // 2, GREEN)
        v.px(px_, 70 - h - 1, LGREEN)
    v.ellipse(102, 66, 10, 3, BLACK)                          # Gloat's yacht, moored
    v.ellipse(102, 66, 9, 2, MAGENTA)
    v.hline(94, 110, 66, YELLOW)
    v.ellipse(104, 63, 3, 2, LCYAN)
    v.rect(86, 66, 90, 70, BLACK)                             # a little cage
    for x in (86, 88, 90):
        v.vline(x, 66, 70, LGREY)
    if low:
        # the water draws back: the lake shrinks, a sandbank runs to the island
        for y in range(78, 121):
            t = (y - 78) / 42
            half = int(5 + 12 * t)
            cx = 81 + int(2 * np.sin(y / 6.0))
            for x in range(cx - half - 2, cx + half + 3):
                if 0 <= x < 160:
                    edge = abs(x - cx) > half
                    v.px(x, y, LGREY if edge else (YELLOW if (x + y) % 5 else BROWN))
        for y in range(108, 121):                             # wet shallows at the shore
            for x in range(160):
                if v.a[y, x] == CYAN and (x + y) % 2 == 0:
                    v.px(x, y, LGREY)
        for fx, fy in ((70, 100), (92, 94), (78, 86)):        # stranded fish, flapping
            v.hline(fx, fx + 3, fy, LRED)
            v.px(fx + 4, fy - 1, LRED)
            v.px(fx + 4, fy + 1, LRED)
            v.px(fx, fy, BLACK)
        for sx, sy in ((84, 106), (74, 92), (88, 82)):        # seaweed
            v.px(sx, sy, GREEN)
            v.px(sx + 1, sy - 1, GREEN)
            v.px(sx + 2, sy, GREEN)
    # the shore in front
    foam(v, 119, rnd)
    sand(v, 121, 167, rnd)
    for x0, s, fl in ((0, 1, 1), (159, 1, -1)):               # reeds left and right
        for i in range(16):
            x = x0 + fl * (2 + i * 2)
            top = 100 + (i * 7) % 14
            v.vline(x, top, 130, GREEN)
            v.px(x, top, LGREEN)
            if i % 3 == 0:
                v.rect(x, top - 4, x + 1, top, BROWN)
    for rx, ry in ((30, 150), (128, 156), (110, 134)):        # rocks
        v.ellipse(rx, ry, 5, 3, BLACK)
        v.ellipse(rx, ry, 4, 2, LGREY)
        v.px(rx - 1, ry - 1, WHITE)
    palm(v, 150, 167, 62, -14, rnd, pri=p.pri)
    p.pri.hline(0, 159, 122, 0)
    if low:
        p.pri.hline(BANK[0], BANK[1], 122, 4)
        p.pri.vline(BANK[0] - 1, 108, 122, 0)
        p.pri.vline(BANK[1] + 1, 108, 122, 0)
    p.pri.hline(0, 159, 166, 0)
    return p


def isle_pic():
    """Pic 149: the island, Gloat's camp."""
    rnd = random.Random(149)
    p = Picture()
    v = p.vis
    day_sky(v, 40, rnd)
    for x in range(160):
        h = int(4 + 3 * np.sin(x / 9.0 + 1))
        v.vline(x, 40 - h, 42, GREEN)
        v.px(x, 40 - h, LGREEN)
    v.rect(0, 42, 159, 80, CYAN)
    for _ in range(140):
        y = rnd.randrange(43, 80)
        x = rnd.randrange(160)
        v.hline(x, x + 1 + (y - 42) // 10, y, LCYAN)
    foam(v, 80, rnd)
    sand(v, 82, 167, rnd)
    # Gloat's yacht, landed at the back on the right: a big purple-and-gold
    # teardrop with a bubble canopy, legs and a ramp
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
    v.poly([(110, 90), (120, 90), (124, 100), (106, 100)], BLACK)       # the ramp
    v.poly([(111, 91), (119, 91), (122, 99), (108, 99)], LGREY)
    text(v, 132, 77, "GLOAT", YELLOW)
    # crates of loot
    for cx, cy in ((82, 100), (90, 98), (86, 93)):
        v.rect(cx - 4, cy - 5, cx + 4, cy, BLACK)
        v.rect(cx - 3, cy - 4, cx + 3, cy - 1, BROWN)
        v.line(cx - 3, cy - 4, cx + 3, cy - 1, YELLOW)
    palm(v, 20, 104, 40, 10, rnd)
    palm(v, 46, 100, 30, -6, rnd, fruit=YELLOW)
    fruit_tree(v, 70, 104, 8, rnd)
    palm(v, 156, 167, 60, -14, rnd, pri=p.pri)
    p.pri.hline(0, 159, 104, 0)
    return p


def dusk_pic():
    """Pic 150: dusk over the lake. The trees along the shore are black
    against a sunset sky (priority 15: the ship rises from behind them)."""
    rnd = random.Random(150)
    p = Picture()
    v = p.vis
    bands = [(0, BLUE), (16, MAGENTA), (34, LMAGENTA), (50, LRED), (70, YELLOW)]
    for i, (y0, c) in enumerate(bands):
        y1 = bands[i + 1][0] if i + 1 < len(bands) else 96
        v.rect(0, y0, 159, y1, c)
        if i + 1 < len(bands):
            c2 = bands[i + 1][1]
            for y in range(y1 - 4, y1):
                for x in range(160):
                    if (x + y) % (2 if y > y1 - 3 else 4) == 0:
                        v.px(x, y, c2)
    for _ in range(26):
        v.px(rnd.randrange(160), rnd.randrange(0, 16), WHITE)
    v.ellipse(80, 96, 16, 10, WHITE)                          # the setting sun
    v.ellipse(80, 96, 14, 9, YELLOW)
    moon(v, 110, 26, 10, "salmon")
    moon(v, 126, 18, 5, "red")
    for cx, cy, w in ((40, 46, 20), (120, 58, 16), (20, 64, 10)):
        v.hline(cx - w, cx + w, cy, MAGENTA)
        v.hline(cx - w + 4, cx + w - 6, cy + 1, MAGENTA)
    # the lake reflecting the sky
    v.rect(0, 97, 159, 140, MAGENTA)
    for y in range(97, 141):
        for _ in range(6):
            x = rnd.randrange(160)
            ln = 2 + (y - 97) // 6
            c = YELLOW if abs(x - 80) < 18 - (y - 97) // 4 else rnd.choice((LMAGENTA, LRED, BLUE))
            v.hline(x, x + ln, y, c)
    for y in range(98, 140, 2):
        w = max(1, 14 - (y - 97) // 3)
        v.hline(80 - w, 80 + w, y, YELLOW)
    # black trees along the far shore and big black palms in front
    m = Layer(255)
    for x in range(160):
        h = int(8 + 4 * np.sin(x / 7.0) + 3 * np.sin(x / 3.1))
        if 52 < x < 108:
            h = 4 + int(2 * np.sin(x / 3.0))
        m.vline(x, 100 - h, 104, 1)
    for tx_, th in ((12, 26), (30, 20), (128, 24), (146, 30)):
        m.ellipse(tx_, 100 - th, 8, 6, 1)
        m.vline(tx_, 100 - th, 102, 1)
    # the beach where the ship stands, then the near shore black
    for x in range(160):
        h = int(6 + 3 * np.sin(x / 9.0))
        m.vline(x, 167 - 18 - h, 167, 1)
    palm(m, 4, 167, 80, 20, rnd)
    palm(m, 156, 167, 70, -18, rnd)
    shape = m.a != 255
    v.a[shape] = BLACK
    p.pri.a[shape] = 15
    # Gibbonians waving on the shore, in silhouette
    for gx in (40, 52, 60, 100, 112, 124):
        v.rect(gx, 140, gx + 3, 146, BLACK)
        v.rect(gx - 1, 136, gx + 4, 140, BLACK)
        v.px(gx - 2, 134 - (gx % 3), BLACK)
        v.px(gx + 5, 134 - (gx % 2), BLACK)
        v.line(gx - 1, 139, gx - 2, 134, BLACK)
        v.line(gx + 4, 139, gx + 5, 134, BLACK)
    return p


# ---------------------------------------------------------------- characters
def gibbon_rows(rows, tuft=None, spots=None, strap=False, brows=False):
    """Plum's frames turned into another Gibbonian."""
    out = []
    for y, row in enumerate(rows):
        r = list(row if strap else row.replace("b", "m").replace("g", "m"))
        for x, c in enumerate(r):
            if c != "m":
                continue
            if tuft and y <= 1:
                r[x] = tuft
            elif spots and y >= 13 and (x * 3 + y * 5) % 6 == 0:
                if all(0 <= x + i < len(r) and r[x + i] != "k" for i in (-1, 1)):
                    r[x] = spots
        out.append("".join(r))
    return out


def granny_cels():
    """GRANDMA BANYA: Plum's face, a grey tuft and grey cheeks, a flower
    behind her ear, a walking stick and a shawl of leaves."""
    import plum
    cm = dict(plum.CMAP)
    cm.update({"G": LGREY, "F": LRED, "Y": YELLOW, "L": LGREEN, "N": GREEN})
    out = []
    for k in (0, 1):
        rows = gibbon_rows(plum.front_frame("stand"), tuft="G")
        rows = [list(r) for r in rows]
        W_ = len(rows[0])
        for y in range(len(rows)):                      # the shawl: rows 13-16
            for x in range(W_):
                if 13 <= y <= 15 and rows[y][x] == "m":
                    rows[y][x] = "L" if (x + y) % 2 else "N"
        rows[2][1] = "F" if rows[2][1] != "." else rows[2][1]
        base = Cel(["".join(r) for r in rows], cm)
        c = lay_cel(lambda l: None, W_ + 4, base.h)
        for j, row in enumerate(base.pix):
            for i, p_ in enumerate(row):
                if p_ is not None:
                    c.pix[j][i] = p_
        c.pix[1][2] = LRED                              # a flower behind her ear
        c.pix[0][2] = LRED
        c.pix[1][1] = YELLOW
        for j in range(12, base.h):                     # the walking stick
            c.pix[j][W_ + 1] = BROWN
        c.pix[11][W_ + 1] = BROWN
        c.pix[11][W_] = BROWN
        if k == 1:                                      # her mouth opens
            mouth_y = 9
            for i in range(4, 7):
                if c.pix[mouth_y][i] is not None:
                    c.pix[mouth_y][i] = BLACK
        out.append(c)
    return out


def cheer_cels(tuft, spots, fur=None):
    import plum
    cm = dict(plum.CMAP)
    if fur is not None:
        cm["m"] = fur
    up = Cel(gibbon_rows(plum.front_frame("stand", True, True), tuft, spots), cm)
    down = Cel(gibbon_rows(plum.front_frame("stand"), tuft, spots), cm)
    a = lay_cel(lambda l: None, up.w, up.h + 2)
    b = lay_cel(lambda l: None, up.w, up.h + 2)
    for j, row in enumerate(up.pix):
        for i, p_ in enumerate(row):
            if p_ is not None:
                a.pix[j][i] = p_
    for j, row in enumerate(down.pix):
        for i, p_ in enumerate(row):
            if p_ is not None:
                b.pix[j + 2][i] = p_
    return [a, b]


PIP_ROWS = [
    "...kkk...",
    "..kmWmk..",
    ".kmmmmmk.",
    "kssksmmk.",
    "ksssssmk.",
    ".kssssk..",
    "..kkmmk..",
    ".kmmmmmk.",
    "kmmmmmmmk",
    "kmkmmmkmk",
    "ksk.mmksk",
    ".kmmmmk..",
    ".kmk.kmk.",
    ".ss...ss.",
]
PIP_ROWS2 = PIP_ROWS[:12] + [
    "..kmkmk..",
    "..ss.ss..",
]


def pip_cels():
    import plum
    cm = dict(plum.CMAP)
    return [Cel(PIP_ROWS, cm), Cel(PIP_ROWS2, cm)]


def eyes_cels():
    def eyes(l, k):
        l.ellipse(9, 4, 9, 4, BLACK)
        l.ellipse(9, 4, 8, 3, GREEN)
        for ex in (6, 12):
            if k == 0:
                l.rect(ex - 1, 3, ex, 4, WHITE)
                l.px(ex, 4, BLACK)
            else:
                l.hline(ex - 1, ex, 4, BLACK)
    return [lay_cel(lambda l, k=k: eyes(l, k), 19, 9) for k in (0, 1)]


def cousins_cage(open_):
    import plum
    cm = dict(plum.CMAP)
    kid = Cel(PIP_ROWS, cm)

    def draw(l):
        l.frame(0, 0, 30, 20, BLACK)
        if not open_:
            for i, x in enumerate((2, 11, 20)):
                for j, row in enumerate(kid.pix):
                    for ii, p_ in enumerate(row):
                        if p_ is not None and 19 - kid.h + 1 + j >= 1:
                            l.px(x + ii, 19 - kid.h + 1 + j + (i % 2), p_)
            for x in range(1, 30, 3):
                l.vline(x, 1, 19, LGREY)
        else:
            for x in range(1, 30, 3):
                l.vline(x, 1, 3, LGREY)
                l.vline(x, 17, 19, LGREY)
            l.rect(-6, 2, 0, 18, BLACK)                    # the door swung open
        l.rect(0, 0, 30, 1, YELLOW)
        l.rect(0, 19, 30, 20, YELLOW)
    return lay_cel(draw, 31, 21)


def gloat_stand(v, cx, base, k, walk=None):
    """MAXIMILIAN GLOAT on his feet: a pale bald egg of a head, gold
    spectacles, a curled moustache, a purple velvet coat with a white fur
    collar and a gold chain, short legs."""
    import figs3
    if figs3.ON:
        return figs3.gloat_stand(v, cx, base, k, walk)
    if walk is None:
        v.rect(cx - 3, base - 5, cx - 1, base, BLACK)
        v.rect(cx + 1, base - 5, cx + 3, base, BLACK)
    else:
        v.line(cx - 2, base - 5, cx - 2 - (2 if walk else 0), base, BLACK)
        v.line(cx - 1, base - 5, cx - 1 - (2 if walk else 0), base, BLACK)
        v.line(cx + 2, base - 5, cx + 2 + (0 if walk else 2), base, BLACK)
        v.line(cx + 1, base - 5, cx + 1 + (0 if walk else 2), base, BLACK)
    v.rect(cx - 7, base - 22, cx + 7, base - 5, BLACK)
    v.rect(cx - 6, base - 21, cx + 6, base - 6, MAGENTA)
    v.vline(cx, base - 18, base - 6, BLACK)
    v.rect(cx - 7, base - 23, cx + 7, base - 21, WHITE)          # fur collar
    v.hline(cx - 6, cx + 6, base - 6, WHITE)                     # fur hem
    v.line(cx - 3, base - 20, cx, base - 14, YELLOW)
    v.line(cx + 3, base - 20, cx, base - 14, YELLOW)
    # arms
    v.rect(cx - 9, base - 20, cx - 7, base - 11, BLACK)
    v.vline(cx - 8, base - 19, base - 12, MAGENTA)
    v.px(cx - 8, base - 11, WHITE)
    if k == 0:
        v.rect(cx + 7, base - 20, cx + 9, base - 11, BLACK)
        v.vline(cx + 8, base - 19, base - 12, MAGENTA)
        v.px(cx + 8, base - 11, WHITE)
    else:                                                       # wagging a finger
        v.line(cx + 7, base - 19, cx + 11, base - 27, BLACK)
        v.line(cx + 8, base - 19, cx + 12, base - 27, MAGENTA)
        v.px(cx + 12, base - 29, WHITE)
        v.px(cx + 12, base - 28, WHITE)
    v.ellipse(cx, base - 29, 5, 6, BLACK)
    v.ellipse(cx, base - 29, 4, 5, WHITE)
    v.ellipse(cx - 1, base - 32, 2, 1, LGREY)
    v.px(cx - 2, base - 29, BLACK)
    v.px(cx + 2, base - 29, BLACK)
    v.hline(cx - 3, cx - 1, base - 30, YELLOW)
    v.hline(cx + 1, cx + 3, base - 30, YELLOW)
    v.hline(cx - 2, cx + 2, base - 26, BLACK)
    v.px(cx - 3, base - 27, BLACK)
    v.px(cx + 3, base - 27, BLACK)
    if k == 1:
        v.hline(cx - 1, cx + 1, base - 25, LRED)


def lot7_cage(state):
    """LOT 7's cage on the island: 0 open and empty, 1 open with the
    sunfruit, 2 open with Gloat eating, 3 shut with Gloat, 4 shut and
    labelled RETURN TO SENDER."""
    def draw(l):
        W_, H_ = 30, 42
        l.frame(0, 0, W_, H_, BLACK)
        if state == 1:
            sunfruit(l, 15, H_ - 6)
        if state >= 2:
            gloat_stand(l, 15, H_ - 3, 1 if state == 2 else 0)
            if state == 2:
                sunfruit(l, 25, H_ - 26)
        for x in range(1, W_, 3):
            if state >= 3:
                l.vline(x, 3, H_ - 3, LGREY)
                l.vline(x + 1, 3, H_ - 3, BLACK)
            else:
                l.vline(x, 3, 6, LGREY)
                l.vline(x, H_ - 6, H_ - 3, LGREY)
        if state < 3:                                         # the open door
            l.rect(W_ + 1, 3, W_ + 7, H_ - 3, BLACK)
            for y in range(4, H_ - 3, 3):
                l.hline(W_ + 2, W_ + 6, y, LGREY)
        l.rect(0, 0, W_, 2, YELLOW)
        l.rect(0, H_ - 2, W_, H_, YELLOW)
        l.rect(10, H_ - 9, 20, H_ - 4, BLACK)                  # the gold plate
        l.rect(11, H_ - 8, 19, H_ - 5, YELLOW)
        l.px(13, H_ - 7, BLACK)
        l.px(15, H_ - 7, BLACK)
        l.px(17, H_ - 7, BLACK)
        if state == 4:                                         # the label
            l.rect(1, 10, 29, 26, BLACK)
            l.rect(2, 11, 28, 25, WHITE)
            text(l, 4, 12, "RETURN", RED)
            l.hline(4, 20, 19, BLACK)
            l.hline(4, 16, 21, BLACK)
            l.rect(22, 19, 26, 23, LRED)                       # PIDGE's stamp
    return lay_cel(draw, 38, 43)


def plum_hug_cels():
    """Plum with his arms up: a hug (two cels)."""
    import plum
    cm = plum.CMAP
    return [Cel(plum.front_frame("stand", True, True), cm), Cel(plum.front_frame("stand"), cm)]


# ---------------------------------------------------------------- things
def trap(v, state):
    """Gloat's trap: a cage of sticks, its door propped up on a twig, the
    bait inside. 0 a golden sunfruit, 1 a nopefruit, 2 snapped shut."""
    W_, H_ = 26, 22
    for x in range(0, W_, 4):
        v.vline(x, 4, H_, BLACK)
        v.vline(x + 1, 4, H_, BROWN)
    v.rect(0, 2, W_, 4, BLACK)
    v.hline(0, W_, 3, BROWN)
    v.rect(0, H_ - 1, W_, H_, BLACK)
    if state == 0:
        sunfruit(v, 13, H_ - 4)
    elif state == 1:
        nopefruit(v, 12, H_ - 4)
    if state < 2:
        # the door, propped up in front on a twig
        v.rect(W_ + 1, 0, W_ + 9, 4, BLACK)
        v.hline(W_ + 2, W_ + 8, 2, BROWN)
        v.line(W_ + 6, 4, W_ + 6, H_, BROWN)
        v.px(W_ + 7, H_, BLACK)
    else:
        for x in range(2, W_, 4):
            v.vline(x, 4, H_, BLACK)
        v.rect(W_ - 1, 4, W_ + 1, H_, BLACK)
    v.rect(4, 6, 10, 9, WHITE)                               # a little tag
    v.px(5, 7, BLACK)
    v.px(7, 7, BLACK)
    v.px(9, 7, BLACK)


def trap_cel(state):
    def draw(l):
        trap(_Off(l, 0, 6), state)
    return lay_cel(draw, 36, 29)


class _Off:
    """Draw on a layer with an offset."""
    def __init__(self, lay, dx, dy):
        self.lay, self.dx, self.dy = lay, dx, dy
        self.a = lay.a

    def __getattr__(self, name):
        f = getattr(self.lay, name)
        if name in ("px",):
            return lambda x, y, c: f(x + self.dx, y + self.dy, c)
        if name in ("rect", "line"):
            return lambda x1, y1, x2, y2, c: f(x1 + self.dx, y1 + self.dy, x2 + self.dx,
                                               y2 + self.dy, c)
        if name == "hline":
            return lambda x1, x2, y, c: f(x1 + self.dx, x2 + self.dx, y + self.dy, c)
        if name == "vline":
            return lambda x, y1, y2, c: f(x + self.dx, y1 + self.dy, y2 + self.dy, c)
        if name == "ellipse":
            return lambda cx, cy, rx, ry, c: f(cx + self.dx, cy + self.dy, rx, ry, c)
        return f


def moon_cel(kind, r):
    return lay_cel(lambda l: moon(l, r, r, r, kind), 2 * r + 1, 2 * r + 1)


def cannon_cel():
    def draw(l):
        l.line(8, 12, 2, 22, BLACK)                          # the tripod
        l.line(10, 12, 10, 22, BLACK)
        l.line(12, 12, 18, 22, BLACK)
        l.rect(2, 4, 20, 11, BLACK)                          # the barrel, pointing left
        l.rect(3, 5, 19, 10, LGREY)
        l.hline(3, 19, 5, WHITE)
        l.rect(0, 3, 3, 12, BLACK)
        l.rect(1, 4, 2, 11, DGREY)
        l.rect(14, 3, 17, 12, YELLOW)
        l.rect(15, 0, 16, 3, BLACK)
        l.px(15, 0, LRED)
    return lay_cel(draw, 21, 23)


def net_cel():
    def draw(l):
        l.ellipse(10, 17, 10, 17, BLACK)
        for y in range(0, 35):
            for x in range(0, 21):
                if l.a[y, x] == BLACK and (x % 3 and y % 3):
                    l.a[y, x] = 255
        for y in range(0, 35, 3):
            for x in range(21):
                if (x - 10) ** 2 / 100 + (y - 17) ** 2 / 289 <= 1:
                    l.px(x, y, LGREY)
        for x in range(0, 21, 3):
            for y in range(35):
                if (x - 10) ** 2 / 100 + (y - 17) ** 2 / 289 <= 1:
                    l.px(x, y, LGREY)
        l.rect(8, 0, 12, 2, BLACK)
    return lay_cel(draw, 21, 35)


def streak_cel():
    def draw(l):
        for i in range(70):
            c = WHITE if i > 58 else (LCYAN if i > 30 else LBLUE)
            if i > 20 or i % 2 == 0:
                l.px(i, 1, c)
            if i > 40:
                l.px(i, 0, LCYAN if i < 64 else WHITE)
                l.px(i, 2, LCYAN if i < 64 else WHITE)
    return lay_cel(draw, 70, 3)


def waver_cels():
    """A Gibbonian waving with one arm (two cels)."""
    import plum
    cm = plum.CMAP
    rows1 = gibbon_rows(plum.front_frame("stand", False, True), None, "s")
    rows2 = gibbon_rows(plum.front_frame("stand"), None, "s")
    return [Cel(rows1, cm), Cel(rows2, cm)]


def towship_cels():
    """The Glimmorian tow ship: green and blue, with a tow beam (cel 1)."""
    out = []
    for k in (0, 1):
        def draw(l, k=k):
            l.ellipse(20, 8, 20, 6, BLACK)
            l.ellipse(20, 8, 19, 5, GREEN)
            l.ellipse(20, 6, 14, 2, LGREEN)
            l.hline(2, 38, 9, BLUE)
            l.ellipse(20, 4, 5, 3, BLACK)
            l.ellipse(20, 4, 4, 2, LCYAN)
            for x in (6, 14, 26, 34):
                l.px(x, 12, YELLOW)
            if k:
                for y in range(14, 40):
                    w = 2 + (y - 14) // 4
                    for x in range(20 - w, 21 + w):
                        if (x + y) % 2 == 0:
                            l.px(x, y, LCYAN)
        out.append(lay_cel(draw, 41, 40))
    return out


# ---------------------------------------------------------------- views
def view_gibbonians():
    loops = [
        granny_cels(),
        cheer_cels("W", "s"),
        cheer_cels("Y", None, BLUE),
        pip_cels(),
        eyes_cels(),
        [cousins_cage(False), cousins_cage(True)],
        [lot7_cage(s) for s in range(5)],
        plum_hug_cels(),
    ]
    return build_view(loops, "Gibbonians")


def view_things():
    stand = [lay_cel(lambda l, k=k: gloat_stand(l, 12, 31, k), 25, 32) for k in (0, 1)]
    walkr = [lay_cel(lambda l, k=k: gloat_stand(l, 12, 31, 0, walk=k), 25, 32) for k in (0, 1)]
    loops = [
        [trap_cel(s) for s in range(3)],
        [moon_cel("salmon", 9)],
        [moon_cel("red", 5)],
        [cannon_cel()],
        [net_cel()],
        stand,
        [c.mirrored() for c in walkr],
        [ship_cel(5), ship_cel(5, True)],
        [streak_cel()],
        [ship_cel(3, True), ship_cel(3)],
        waver_cels(),
        towship_cels(),
    ]
    return build_view(loops, "Gibbonia things")


NEW_LOOK3 = True      # v0.31: art/gibbon3.py, organic and layered (approved)
NEW_LOOK = True       # v0.30: art/gibbon2.py, domes on stems after the author's references


def build(out_dir, preview_dir=None):
    if NEW_LOOK:
        import gibbon2
        pics = gibbon2.all_pics()
        if NEW_LOOK3:
            import gibbon3
            pics.update(gibbon3.all_pics())
    else:
        pics = {144: space_pic(), 145: beach_pic(True), 245: beach_pic(False), 146: tree_pic(),
                147: forest_pic(), 148: lake_pic(False), 248: lake_pic(True), 149: isle_pic(),
                150: dusk_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    with open(f"{out_dir}/view/36.agiview", "wb") as f:
        f.write(view_gibbonians())
    with open(f"{out_dir}/view/37.agiview", "wb") as f:
        f.write(view_things())


if __name__ == "__main__":
    from PIL import Image
    out = os.path.join(HERE, "..", "drafts")
    fs = [space_pic, beach_pic, tree_pic, forest_pic, lambda: lake_pic(False),
          lambda: lake_pic(True), isle_pic, dusk_pic]
    ims = [render(f().vis.a, 2) for f in fs]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * 4 + 24, h * 2 + 8), (40, 40, 40))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % 4) * (w + 8), (i // 4) * (h + 8)))
    sheet.save(os.path.join(out, "v0.29_gibbonia.png"))
    print("drafts/v0.29_gibbonia.png")
