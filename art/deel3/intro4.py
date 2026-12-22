"""GGW 3 v0.33 (author's feedback on v0.32, fields 3, 4 and 13): the
RETURN TO SENDER with her airlocks numbered along the belly (1-4; the Rust
in Peace docks at 3), and the docking close-up (pic 4, also room 13) as a
true close-up of pic 3: the same stretch of hull at twice the size, so the
lettering runs on (SERVICE with the grey patch over its C, the envelope
logo, EVENTUALLY.), airlocks 2, 3 and 4 and the slanted stern with her
dead nozzles at the right edge.

freighter_pic()  pic 3
dock_pic()       pic 4
"""

import random

from agi import *
import postship
from postship import text, HULL_TOP, HULL_BOT, STERN

AIRLOCKS = {1: 82, 2: 100, 3: 118, 4: 136}   # hatch centres on pic 3 (x)
AL_Y = HULL_BOT - 10                        # hatch top on pic 3 (7 x 7)
ZOOM_X0 = 68                                # pic 4 = 2 x (pic 3 from x 68, y 58)
HATCH = (100, 2 * (AL_Y + 3 - HULL_TOP) + 4)   # airlock 3 on pic 4 (centre)
HULL_B = 2 * (HULL_BOT - HULL_TOP) + 4        # the belly's bottom on pic 4


def to4(x, y):
    return 2 * (x - ZOOM_X0), 2 * (y - HULL_TOP) + 4


def airlocks3(v):
    """Small hazard-framed hatches with their numbers above them."""
    for n, cx in AIRLOCKS.items():
        x1, y1 = cx - 3, AL_Y
        v.rect(x1, y1, x1 + 6, y1 + 6, BLACK)
        for y in range(y1 + 1, y1 + 6):
            for x in range(x1 + 1, x1 + 6):
                v.px(x, y, YELLOW if ((x * 2 + y) // 3) % 2 else BLACK)
        v.rect(x1 + 2, y1 + 2, x1 + 4, y1 + 4, LGREY)
        v.px(cx, y1 + 2, LRED if n == 3 else DGREY)
        text(v, cx - 1, y1 - 7, str(n), YELLOW if n == 3 else LGREY)


def freighter_layer():
    """Pic 3's freighter on a black layer, with the airlocks and the grey
    patch exactly over the C of SERVICE."""
    lay = Layer(BLACK)
    postship.draw(lay)
    lay.rect(98, HULL_TOP + 6, 101, HULL_TOP + 8, LGREY)     # the patch on the C
    lay.px(102, HULL_TOP + 7, LGREY)
    lay.px(99, HULL_TOP + 9, LGREY)
    # running lights along the deck edge and the stern
    for x in range(6, STERN, 20):
        lay.px(x, HULL_TOP + 1, LGREEN if x % 40 == 6 else LRED)
    airlocks3(lay)
    return lay


def nebula(v, rnd):
    """A faint cloud far behind (solid bands, a dithered edge only where two
    colours meet) and a small ringed planet."""
    for y in range(112, 168):
        for x in range(0, 90):
            if v.a[y, x] != BLACK:
                continue
            d = ((x - 18) / 64) ** 2 + ((y - 168) / 40) ** 2
            for lim, c in ((0.25, LMAGENTA), (0.55, MAGENTA), (1.0, BLUE)):
                edge = lim - 0.06
                if d < edge or (d < lim and (x + y) % 2 == 0):
                    v.px(x, y, c)
                    break
    for _ in range(18):
        x, y = rnd.randrange(0, 80), rnd.randrange(130, 168)
        if v.a[y, x] in (BLUE, MAGENTA):
            v.px(x, y, WHITE)
    cx, cy = 146, 146
    v.ellipse(cx, cy, 7, 11, LRED)
    for y in range(cy - 11, cy + 12):
        for x in range(cx - 7, cx + 8):
            if v.a[y, x] == LRED and (x - cx) * 1.6 + (y - cy) * 0.5 > 4:
                v.px(x, y, RED)
    for y in (cy - 4, cy + 3):
        for x in range(cx - 6, cx + 7):
            if v.a[y, x] == LRED:
                v.px(x, y, YELLOW if y < cy else BROWN)
    v.line(130, cy + 6, 159, cy - 5, YELLOW)
    v.line(131, cy + 7, 159, cy - 4, BROWN)


def freighter_pic():
    rnd = random.Random(303)
    p = Picture()
    lay = Layer(BLACK)
    lay.a[:] = BLACK
    postship.stars(lay, rnd, 60)
    nebula(lay, rnd)
    f = freighter_layer()
    m = f.a != BLACK
    lay.a[m] = f.a[m]
    p.vis.a[:] = lay.a
    return p


# ---------------------------------------------------------------------------

def dock_pic():
    rnd = random.Random(404)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(110):
        v.px(rnd.randrange(160), rnd.randrange(124, 168), rnd.choice((WHITE, LGREY, DGREY, DGREY)))
    f = freighter_layer()
    # the window of pic 3, twice the size
    for y4 in range(0, HULL_B + 1):
        y3 = (y4 - 4) // 2 + HULL_TOP
        if y4 < 4:
            y3 = HULL_TOP - 1
        for x4 in range(160):
            x3 = x4 // 2 + ZOOM_X0
            c = f.a[y3, x3] if 0 <= x3 < 160 else BLACK
            v.px(x4, y4, c)
    # finer detail at full size: rivet rows, a highlight under each seam,
    # extra rust
    for y in (to4(0, HULL_TOP + 20)[1], to4(0, HULL_TOP + 36)[1]):
        for x in range(1, 160, 4):
            if v.a[y, x] == LGREY:
                v.px(x, y, DGREY)
    for x in range(160):
        for y in range(4, HULL_B):
            if v.a[y, x] == DGREY and x + 1 < 160 and v.a[y, x + 1] == LGREY and \
                    v.a[y, x - 1] == LGREY:
                v.px(x + 1, y, WHITE)                # light edge beside a seam
    for x, y0, n in ((14, 52, 10), (46, 76, 8), (118, 74, 9), (150, 50, 6), (80, 40, 5)):
        for k in range(n):
            if v.a[y0 + k, x] in (LGREY, WHITE):
                v.px(x, y0 + k, BROWN if k < n - 2 else RED)
    v.hline(0, 159, 3, BLACK)
    # the airlocks redrawn properly at this size
    for n, cx3 in AIRLOCKS.items():
        cx, cy = to4(cx3, AL_Y + 3)
        x1, y1, x2, y2 = cx - 7, cy - 7, cx + 7, cy + 7
        v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                v.px(x, y, YELLOW if ((x * 2 + y) // 4) % 2 else BLACK)
        v.rect(x1 + 3, y1 + 3, x2 - 3, y2 - 3, BLACK)
        v.rect(x1 + 4, y1 + 4, x2 - 4, y2 - 4, LGREY)
        v.hline(x1 + 4, x2 - 4, cy, DGREY)
        v.hline(x1 + 4, x2 - 4, y1 + 4, WHITE)
        v.rect(cx - 1, y1 + 5, cx, y1 + 5, LRED if n == 3 else DGREY)
        # the number in a yellow plate above it (twice the font)
        lay = Layer(255)
        text(lay, 0, 0, str(n), 1)
        px0, py0 = cx - 3, y1 - 15
        v.rect(px0 - 4, py0 - 3, px0 + 10, py0 + 12, BLACK)
        v.rect(px0 - 3, py0 - 2, px0 + 9, py0 + 11, YELLOW if n == 3 else LGREY)
        for yy in range(5):
            for xx in range(3):
                if lay.a[yy, xx] != 255:
                    v.rect(px0 + 1 + xx * 2, py0 + yy * 2, px0 + 2 + xx * 2, py0 + 1 + yy * 2, BLACK)
    # bits of post drifting past
    for x, y in ((12, 142), (40, 128), (130, 150), (150, 130)):
        v.rect(x, y, x + 3, y + 2, WHITE)
        v.px(x + 1, y + 1, LGREY)
    v.rect(24, 156, 27, 159, BROWN)
    v.vline(25, 156, 159, YELLOW)
    return p


if __name__ == "__main__":
    import sys
    import gib3kit
    S = sys.argv[1]
    gib3kit.preview({3: freighter_pic(), 4: dock_pic()}, S, [3, 4], cols=2, scale=3)


# --- the warp exit (room 2's first shots) ---------------------------------

def warp_exit_pic():
    """Pic 102: deep space just where the Rust in Peace drops out of warp:
    a spiral galaxy far off, a band of cloud, many stars."""
    rnd = random.Random(102)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    # a milky band across the sky: it swells and narrows, solid steps,
    # dithered only where two colours meet
    import math
    import gib3kit
    for x in range(160):
        c = 60 + 30 * ((x - 80) / 80) + 6 * math.sin(x / 13)
        w = 20 + 9 * math.sin(x / 9 + 1) + 4 * math.sin(x / 4.3)
        for y in range(168):
            d = abs(y - c) / w
            for lim, col in ((0.22, LMAGENTA), (0.5, MAGENTA), (0.85, BLUE)):
                if d < lim - 0.08 or (d < lim and gib3kit.dith((lim - d) / 0.08, x, y)):
                    v.px(x, y, col)
                    break
    for _ in range(240):
        x, y = rnd.randrange(160), rnd.randrange(168)
        if v.a[y, x] == BLACK:
            v.px(x, y, rnd.choice((DGREY, DGREY, LGREY, LGREY, WHITE, LCYAN, YELLOW)))
    for _ in range(60):                                       # dust in the band
        x = rnd.randrange(160)
        y = round(60 + 30 * ((x - 80) / 80) + rnd.randint(-6, 6))
        v.px(x, y, rnd.choice((WHITE, LMAGENTA, LCYAN)))
    # a spiral galaxy, tilted, top right
    gx, gy = 130, 26
    for t in range(0, 900):
        a = t / 140
        r = 1.5 + t / 42
        for arm in (0, math.pi):
            for dr in (0, 1.2):
                x = gx + (r + dr) * math.cos(a + arm)
                y = gy + (r + dr) * math.sin(a + arm) * 0.45 * 1.6
                c = WHITE if r < 6 else LGREY if r < 14 else DGREY
                if v.a[round(y), round(x)] in (BLACK, DGREY, BLUE):
                    v.px(round(x), round(y), c)
    v.ellipse(gx, gy, 4, 3, LCYAN)
    v.ellipse(gx, gy, 2, 2, WHITE)
    v.px(gx, gy, YELLOW)
    # a few bright stars with crosses
    for x, y in ((20, 20), (60, 140), (148, 120), (96, 12), (36, 96)):
        v.px(x, y, WHITE)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            v.px(x + dx, y + dy, LCYAN)
        for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            v.px(x + dx, y + dy, BLUE)
    return p


def flash_cels():
    """The flash where she drops out of warp: a point, a star, a burst,
    a ring, a fading ring (32 x 30, centre (16, 15))."""
    import intro3
    cels = []
    for k in range(6):
        def d(l, k=k):
            cx, cy = 16, 15
            if k == 0:
                l.rect(cx - 1, cy - 1, cx + 1, cy + 1, WHITE)
                l.hline(cx - 5, cx + 5, cy, LCYAN)
            elif k in (1, 2):
                r = 6 + 6 * k
                l.hline(cx - r, cx + r, cy, WHITE)
                l.vline(cx, cy - r // 2 - 2, cy + r // 2 + 2, WHITE)
                l.line(cx - r // 2, cy - r // 3, cx + r // 2, cy + r // 3, LCYAN)
                l.line(cx - r // 2, cy + r // 3, cx + r // 2, cy - r // 3, LCYAN)
                l.ellipse(cx, cy, 2 + k * 2, 2 + k * 2, WHITE)
                l.ellipse(cx, cy, k, k + 1, YELLOW)
            elif k == 3:
                l.ellipse(cx, cy, 10, 13, LCYAN)
                l.ellipse(cx, cy, 8, 11, WHITE)
                l.ellipse(cx, cy, 5, 7, 255)
                l.hline(0, 31, cy, WHITE)
            elif k == 4:
                l.ellipse(cx, cy, 14, 14, BLUE)
                l.ellipse(cx, cy, 13, 13, LCYAN)
                l.ellipse(cx, cy, 11, 11, 255)
            else:
                for i in range(0, 360, 30):
                    import math
                    x = cx + round(14 * math.cos(math.radians(i)))
                    y = cy + round(14 * math.sin(math.radians(i)))
                    l.px(x, y, BLUE)
        cels.append(intro3.layer_cel(d, 32, 30))
    return cels
