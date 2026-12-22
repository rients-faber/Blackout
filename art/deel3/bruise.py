"""GGW 3, round 10 drafts (not in the game yet): the Bruise and the pod.

A  the Rust in Peace in the Bruise, the purple nebula, glurbs stuck all
   over her (yellow squid-like things that eat metal).
B  the corridor of the Rust in Peace, framed like the cockpit (pic 2): a
   window cut in her rusty hull; inside, a glurb tentacle across the way,
   another round the door of the BROOM CLOSET (which is the escape pod;
   only Plum knew), the fire extinguisher's bracket; glurbs on the hull.
C  the pod seen inside (the closet door open): a one-person capsule full
   of Gorp's junk, the seat, the LAUNCH button.
D  the four of them crammed into the pod (seat out, junk gone, PIDGE
   folded up like a parcel).
E  the pod as a cut-away floating through space, everyone crammed inside,
   one glurb on the roof; far behind, what is left of the Rust in Peace.

`python3 art/bruise.py` writes drafts/v0.9_bruise.png (all five).
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402
import rip_cockpit                                   # noqa: E402

GLURB = [
    "..kkkkk..",
    ".kyyyyyk.",
    "kyWkyWkyk",
    "kyyyyyyyk",
    "kyyoyyoyk",
    ".kyyyyyk.",
    "ky.y.y.yk",
    "y.k.y.k.y",
]
GLURB_MAP = {"k": BLACK, "y": YELLOW, "W": WHITE, "o": BROWN}


def glurb(v, x, y, flip=False):
    rows = [r[::-1] for r in GLURB] if flip else GLURB
    v.sprite(x, y, rows, GLURB_MAP)


def space(v, rnd, n=80):
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, DGREY)))


def nebula(v, rnd, cx=80, cy=84, scale=1.0):
    """The Bruise: flat layered clouds, dark blue outside, magenta, a pale
    pink heart (clean shapes, no speckle)."""
    r = random.Random(4)
    blobs = [(r.uniform(-1, 1), r.uniform(-0.7, 0.7), r.uniform(0.5, 1.0)) for _ in range(14)]
    c = BRUISE_COLS
    for col, k in ((c[0], 1.0), (c[1], 0.7), (c[2], 0.38)):
        for bx, by, bs in blobs:
            x = cx + int(bx * 60 * k * scale)
            y = cy + int(by * 40 * k * scale)
            v.ellipse(x, y, max(2, int(26 * bs * k * scale)), max(2, int(15 * bs * k * scale)), col)
    for _ in range(25):
        x, y = rnd.randrange(160), rnd.randrange(168)
        if v.a[y, x] in c[:2]:
            v.px(x, y, WHITE)


# v0.38 (author: the ship got lost in the purple): the Bruise is rust red.
BRUISE_COLS = (BROWN, RED, LRED, WHITE)


def nebula2(v, cx=80, cy=84, w=90, h=60, seed=0, stars=25, cols=None):
    """v0.37: the Bruise as one flowing cloud: a smooth field in clean
    bands (dark blue, magenta, pink, a white heart), a dither only on the
    seams; dark lanes run through it."""
    import math
    from ash3 import dith
    cols = cols or BRUISE_COLS
    levels = tuple(zip((0.22, 0.48, 0.72, 0.93), cols))
    for y in range(168):
        for x in range(160):
            dx, dy = (x - cx) / float(w), (y - cy) / float(h)
            r = dx * dx + dy * dy
            f = math.exp(-r * 1.6)
            f *= (1 + 0.32 * math.sin(x * 0.085 + y * 0.05 + seed)
                  + 0.22 * math.sin(x * 0.031 - y * 0.12 + 2 + seed)
                  + 0.16 * math.sin((x + 2 * y) * 0.055 + 1 + seed))
            lane = math.sin(x * 0.045 - y * 0.09 + seed * 0.7)
            if lane > 0.86:
                f *= 0.55                                   # a dark dust lane
            c = None
            for k, (t, col) in enumerate(levels):
                if f >= t + 0.012:
                    c = col
                elif f >= t - 0.012 and dith(x, y, (f - t + 0.012) / 0.024):
                    c = col
            if c is not None:
                v.px(x, y, c)
    r = random.Random(40 + seed)
    for _ in range(stars):
        x, y = r.randrange(160), r.randrange(168)
        if v.a[y, x] in cols[:2]:
            v.px(x, y, WHITE)


def sprite2(v, x, y, rows, cmap, k=2):
    """A sprite at k times the size (close-ups)."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in cmap:
                v.rect(x + i * k, y + j * k, x + i * k + k - 1, y + j * k + k - 1, cmap[ch])


def tentacle(v, pts, r0=4, r1=1, col=YELLOW):
    """A fat tentacle along pts, tapering from r0 to r1, with suckers."""
    n = len(pts) - 1
    seg = []
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        steps = max(abs(x2 - x1), abs(y2 - y1), 1)
        for s in range(steps):
            seg.append((x1 + (x2 - x1) * s / steps, y1 + (y2 - y1) * s / steps))
    seg.append(pts[-1])
    m = len(seg)
    for j, (x, y) in enumerate(seg):
        r = r0 + (r1 - r0) * j / max(1, m - 1)
        v.ellipse(int(x), int(y), int(r) + 1, int(r) + 1, BLACK)
    for j, (x, y) in enumerate(seg):
        r = r0 + (r1 - r0) * j / max(1, m - 1)
        v.ellipse(int(x), int(y), int(r), int(r), col)
    for j in range(3, m - 2, 5):
        x, y = seg[j]
        v.px(int(x), int(y) + 1, LMAGENTA)


# --------------------------------------------------------------------- A
GLURB_SPOTS = ((40, 86, 0.8), (84, 62, 0.9), (124, 70, 0.8), (100, 100, 0.7))

def bruise_pic(glurbs=True):
    rnd = random.Random(10)
    p = Picture()
    v = p.vis
    space(v, rnd)
    if NEW_115:
        nebula2(v, cx=84, cy=80, w=110, h=80, seed=3)
    else:
        nebula(v, rnd)
    from ploxx_rooms import rip_full
    lay = Layer(255)
    rip_full(lay)
    lay.a[127:, :] = 255
    lay.a[119:, 82:100] = 255
    for y in range(168):
        for x in range(160):
            c = lay.a[y, x]
            if c != 255:
                v.px(x, y - 12, int(c))
    for k, (x, y, sc) in enumerate(GLURB_SPOTS if glurbs else ()):
        big_glurb(v, x, y, sc, 1.4, seed=k + 1)
    text_lbl(v)
    return p


def text_lbl(v):
    pass


# --------------------------------------------------------------------- B
def corridor_pic(game=False):
    rnd = random.Random(303)
    p = Picture()
    v = p.vis
    space(v, rnd, 60)
    rip_cockpit.hull(v, rnd)
    WX1, WY1, WX2, WY2, FLOOR = (rip_cockpit.WX1, rip_cockpit.WY1, rip_cockpit.WX2,
                                 rip_cockpit.WY2, rip_cockpit.FLOOR)
    v.rect(WX1 - 3, WY1 - 3, WX2 + 3, WY2 + 3, BLACK)
    v.rect(WX1 - 2, WY1 - 2, WX2 + 2, WY2 + 2, DGREY)
    v.frame(WX1 - 1, WY1 - 1, WX2 + 1, WY2 + 1, BLACK)
    v.rect(WX1, WY1, WX2, FLOOR, BLUE)
    v.rect(WX1, WY1, WX2, WY1 + 6, DGREY)
    v.hline(WX1, WX2, WY1 + 6, BLACK)
    for x in range(WX1 + 14, WX2, 20):
        v.vline(x, WY1 + 7, FLOOR - 1, BLACK)
    v.hline(WX1, WX2, WY1 + 28, BLACK)
    v.rect(WX1, WY1 + 8, WX2, WY1 + 9, LGREY)                 # the ceiling pipe
    v.hline(WX1, WX2, WY1 + 10, BLACK)
    v.rect(WX1, FLOOR, WX2, WY2, DGREY)                       # the grating
    v.hline(WX1, WX2, FLOOR, BLACK)
    for y in range(FLOOR + 4, WY2, 4):
        v.hline(WX1, WX2, y, BLACK)
    for x in range(WX1 + 4, WX2, 6):
        v.vline(x, FLOOR + 1, WY2, BLACK)
    # left: the door to the cockpit (open)
    v.rect(WX1, 58, WX1 + 14, FLOOR, BLACK)
    v.rect(WX1 + 1, 59, WX1 + 13, FLOOR, DGREY)
    text(v, WX1 + 1, 52, "COCKPIT", WHITE)
    # the extinguisher's bracket on the wall (the extinguisher itself is a view)
    v.rect(35, 78, 45, 80, LGREY)
    v.frame(35, 78, 45, 80, BLACK)
    v.rect(35, 94, 45, 95, BLACK)
    text(v, 30, 101, "FIRE", LRED)
    if not game:
        ext_draw(v, 37, 73)
    # right: the BROOM CLOSET door, hand-painted over ESCAPE POD
    dx1, dx2 = 104, 140
    v.rect(dx1 - 2, 56, dx2 + 2, FLOOR, BLACK)
    v.rect(dx1, 58, dx2, FLOOR, LGREY)
    for y in range(60, FLOOR, 2):
        for x in (dx1, dx2):
            v.px(x, y, YELLOW if (y // 2) % 2 else BLACK)
    v.rect(dx1 + 3, 63, dx2 - 3, 69, WHITE)
    text(v, dx1 + 4, 64, "ESCAPE", DGREY)
    v.rect(dx1 + 2, 72, dx2 - 2, 78, BROWN)                    # Gorp's sign
    text(v, dx1 + 3, 73, "BROOM", WHITE)
    v.ellipse(dx2 - 5, 90, 2, 2, BLACK)                        # the handle
    v.rect(dx1 + 7, 98, dx2 - 7, 100, BLACK)                   # the letterbox
    # holes in the hull, tentacles through them
    v.ellipse(66, 46, 6, 4, BLACK)
    v.ellipse(146, 70, 3, 5, BLACK)
    if not game:
        tentacle(v, TENT1[0], 5, 1)
        tentacle(v, TENT2[0], 4, 1)
    # glurbs crawling over the hull outside
    big_glurb(v, 30, 14, 0.8, 1.6, seed=7)
    big_glurb(v, 116, 144, 0.8, 1.6, seed=8)
    if game:
        corridor_control(p)
    return p


TENT1 = ([(66, 46), (70, 60), (64, 76), (70, 92), (74, 106), (78, 118), (90, 125), (100, 123)],
         [(66, 46), (68, 60), (66, 76), (72, 92), (76, 106), (80, 118), (91, 124), (100, 126)])
TENT2 = ([(146, 70), (143, 78), (130, 84), (118, 90), (112, 100), (116, 108), (124, 110)],
         [(146, 70), (142, 79), (131, 86), (119, 92), (113, 101), (118, 108), (126, 108)])


def ext_draw(v, x, y):
    """The red fire extinguisher (11 x 26), top-left at x, y."""
    v.rect(x + 1, y, x + 5, y + 3, DGREY)          # the valve
    v.frame(x + 1, y, x + 5, y + 3, BLACK)
    v.line(x + 6, y + 1, x + 10, y + 9, BLACK)      # the hose
    v.rect(x, y + 4, x + 6, y + 25, LRED)
    v.frame(x, y + 4, x + 6, y + 25, BLACK)
    v.rect(x + 1, y + 10, x + 5, y + 13, WHITE)
    v.vline(x + 1, y + 5, y + 24, RED)


def corridor_control(p):
    """The grating is the walkway: block lines round it."""
    WX1, WX2, FLOOR, WY2 = rip_cockpit.WX1, rip_cockpit.WX2, rip_cockpit.FLOOR, rip_cockpit.WY2
    p.pri.hline(WX1, WX2, FLOOR + 1, 0)
    p.pri.hline(WX1, WX2, WY2, 0)
    p.pri.vline(WX1, FLOOR + 1, WY2, 0)
    p.pri.vline(WX2, FLOOR + 1, WY2, 0)


def text(v, x, y, s, c):
    import postship
    return postship.text(v, x, y, s, c)


# --------------------------------------------------------------------- C/D
POD = (80, 82)              # the pod's centre on the close-ups


def pod_inside(v, crammed=False):
    """A one-person capsule, seen straight in through the open hatch."""
    cx, cy = POD
    v.ellipse(cx, cy, 46, 60, BLACK)
    v.ellipse(cx, cy, 44, 58, BROWN)
    v.ellipse(cx, cy, 38, 52, WHITE)               # the cream padding
    for k in range(-30, 31, 10):
        v.line(cx + k, cy - 50, cx + k * 1.2, cy + 48, LGREY)
    v.ellipse(cx, cy - 40, 7, 7, BLACK)            # the porthole
    v.ellipse(cx, cy - 40, 5, 5, BLUE)
    v.px(cx - 2, cy - 42, WHITE)
    v.rect(cx + 18, cy - 20, cx + 30, cy - 6, DGREY)    # the panel
    v.frame(cx + 18, cy - 20, cx + 30, cy - 6, BLACK)
    v.ellipse(cx + 24, cy - 13, 3, 3, LRED)        # LAUNCH
    text(v, cx + 15, cy - 27, "LAUNCH", DGREY)
    v.rect(cx - 30, cy - 24, cx - 18, cy - 21, BLACK)
    text(v, cx - 29, cy - 30, "SEATS 1", BROWN)
    if not crammed:
        # the seat
        v.rect(cx - 9, cy - 10, cx + 9, cy + 30, BLACK)
        v.rect(cx - 8, cy - 9, cx + 8, cy + 18, DGREY)
        v.rect(cx - 12, cy + 18, cx + 12, cy + 26, BLACK)
        v.rect(cx - 11, cy + 19, cx + 11, cy + 25, DGREY)
        v.vline(cx, cy + 27, cy + 44, BLACK)
        v.hline(cx - 6, cx + 6, cy + 44, BLACK)
    v.hline(cx - 34, cx + 34, cy + 46, BLACK)      # the floor
    v.rect(cx - 33, cy + 47, cx + 33, cy + 52, DGREY)


def junk(v):
    """Gorp's broom closet: a mop, a bucket, a tyre, a crate, a rubber duck,
    a stack of magazines."""
    cx, cy = POD
    v.vline(cx - 26, cy - 34, cy + 40, BROWN)                  # the mop
    v.rect(cx - 29, cy + 38, cx - 23, cy + 44, WHITE)
    v.rect(cx - 22, cy + 28, cx - 10, cy + 45, BLACK)          # the bucket
    v.rect(cx - 21, cy + 29, cx - 11, cy + 44, LBLUE)
    v.ellipse(cx + 2, cy + 34, 11, 10, BLACK)                  # the tyre
    v.ellipse(cx + 2, cy + 34, 9, 8, DGREY)
    v.ellipse(cx + 2, cy + 34, 4, 3, BROWN)
    v.rect(cx + 12, cy + 24, cx + 30, cy + 45, BLACK)          # the crate
    v.rect(cx + 13, cy + 25, cx + 29, cy + 44, BROWN)
    v.line(cx + 13, cy + 25, cx + 29, cy + 44, BLACK)
    v.rect(cx - 6, cy + 10, cx + 6, cy + 16, LGREY)            # magazines
    v.rect(cx - 5, cy + 7, cx + 5, cy + 10, LRED)
    v.ellipse(cx + 20, cy + 18, 3, 2, YELLOW)                  # the duck
    v.ellipse(cx + 18, cy + 15, 2, 2, YELLOW)
    v.px(cx + 16, cy + 15, BROWN)
    v.rect(cx - 16, cy - 4, cx - 10, cy + 6, LGREEN)           # a glurb-spray can, empty
    text(v, cx - 15, cy - 1, "G", BLACK)


def crew(v, cx, cy, k=1, parcel=True):
    """The four of them, crammed (cx, cy = bottom centre): Binny at the
    bottom, Plum squashed on his head, Stanley wedged in beside them, his
    arm round Plum; PIDGE folded up like a parcel on top."""
    import droid
    import plum
    import stanley
    put = (lambda x, y, r, m: sprite2(v, x, y, r, m, k)) if k > 1 else v.sprite
    binny = droid.front()
    st = stanley.FRONT
    pl = plum.FRONT_FRAMES[0]
    put(cx - 13 * k, cy - len(st) * k, st, stanley.UNIFORM)
    put(cx - 6 * k, cy - len(binny) * k + 2 * k, binny, droid.CMAP)
    put(cx - 1 * k, cy - (len(binny) + len(pl) - 14) * k, pl, plum.CMAP)
    if not parcel:
        return
    # PIDGE as a parcel: a blue box with brown string, two eyes peeping out
    px, py = cx - 12 * k, cy - (len(st) + 6) * k

    def box(l):
        l.rect(0, 0, 9, 6, BLACK)
        l.rect(1, 1, 8, 5, BLUE)
        l.vline(4, 1, 5, BROWN)
        l.hline(1, 8, 3, BROWN)
        l.px(2, 2, WHITE)
        l.px(6, 2, WHITE)
    lay = Layer(255)
    box(lay)
    rows = ["".join("x" if lay.a[j, i] == 255 else "%x" % lay.a[j, i] for i in range(10))
            for j in range(7)]
    cmap = {"%x" % c: c for c in range(16)}
    put(px, py, rows, cmap)


def pod_junk_pic():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    pod_inside(v)
    junk(v)
    return p


def pod_crammed_pic():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    pod_inside(v, crammed=True)
    crew(v, POD[0] + 4, POD[1] + 47, 2)
    return p


# --------------------------------------------------------------------- glurbs
def big_glurb(v, cx, cy, s=1.0, spread=1.0, seed=1, phase=0.0):
    """A big glurb (author: no head, just the tentacles): a writhing knot of
    yellow tentacles, thick where they meet, curling at the tips, brown
    suckers. cx, cy = the knot. spread > 1 flattens it (clinging)."""
    import math
    r = random.Random(seed)
    arms = []
    n = 8
    for k in range(n):
        a = 2 * math.pi * k / n + r.uniform(-0.3, 0.3)
        L = (20 + r.uniform(-4, 6)) * s
        x, y = float(cx), float(cy)
        pts = [(x, y)]
        ang = a
        curl = r.choice((-1, 1)) * r.uniform(0.25, 0.45)
        wob = r.uniform(-0.25, 0.25)
        for t in range(7):
            x += math.cos(ang) * L / 7 * spread
            y += math.sin(ang) * L / 7
            pts.append((x, y))
            ang += (wob if t < 3 else curl) + phase * (0.12 if k % 2 else -0.12)
        arms.append(pts)
    r.shuffle(arms)
    for pts in arms:
        tentacle(v, [(int(a), int(b)) for a, b in pts], max(2, int(4 * s)), 1)
    v.ellipse(cx, cy, int(4 * s), int(3 * s), YELLOW)       # the knot
    v.px(cx - 1, cy, BROWN)
    v.px(cx + 2, cy + 1, BROWN)


# --------------------------------------------------------------------- the pod
def rot_cw(rows):
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, ".") for r in rows]
    return ["".join(rows[len(rows) - 1 - j][i] for j in range(len(rows))) for i in range(w)]


def rot_ccw(rows):
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, ".") for r in rows]
    return ["".join(rows[j][w - 1 - i] for j in range(len(rows))) for i in range(w)]


def parcel_rows():
    """PIDGE folded up as a parcel: blue box, brown string, two eyes."""
    rows = ["kkkkkkkkkk",
            "kbbbbsbbbk",
            "kbWbbsbWbk",
            "kssssssssk",
            "kbbbbsbbbk",
            "kbbbbsbbbk",
            "kkkkkkkkkk"]
    return rows, {"k": BLACK, "b": BLUE, "s": BROWN, "W": WHITE}


POD_X1, POD_X2, POD_Y1, POD_Y2 = 8, 140, 46, 146     # the body
WIN = (58, 58, 141, 135)                            # the cut-away window


def pod_side(v, crew_in=True, wrecked=False, closed=False):
    """The pod from the side, after the author's mock-up: an orange rocket,
    rounded nose to the left, a cream band with a porthole, fins and a
    nozzle at the back; a cut-away in the middle shows the four of them
    wedged in, with depth (side walls, a darker back wall)."""
    x1, x2, y1, y2 = POD_X1, POD_X2, POD_Y1, POD_Y2
    cy = (y1 + y2) // 2
    h = (y2 - y1) // 2
    # fins (behind the body)
    for sgn in (-1, 1):
        yb = cy + sgn * (h - 6)
        tip = cy + sgn * (h + 32)
        pts = [(108, yb), (128, yb), (150, tip), (138, tip)]
        v.poly(pts, BLACK)
        v.poly([(110, yb), (127, yb), (147, tip - sgn), (139, tip - sgn)], WHITE)
        v.line(118, yb, 143, tip - sgn, BROWN)
        v.line(119, yb, 144, tip - sgn, BROWN)
    # nozzle
    v.rect(x2 - 2, cy - 22, x2 + 12, cy + 22, BLACK)
    v.rect(x2 - 1, cy - 21, x2 + 11, cy + 21, DGREY)
    for y in (cy - 12, cy - 4, cy + 4, cy + 12):
        v.rect(x2 + 4, y - 1, x2 + 10, y + 1, BLACK)
    v.rect(x2 + 12, cy - 16, x2 + 17, cy + 16, BLACK)
    v.rect(x2 + 12, cy - 15, x2 + 16, cy + 15, BROWN)
    # the body: a long capsule
    v.rect(x1 + 30, y1, x2, y2, BLACK)
    v.rect(x1 + 30, y1 + 1, x2 - 1, y2 - 1, BROWN)
    v.ellipse(x1 + 32, cy, 32, h, BLACK)                 # the nose
    v.ellipse(x1 + 32, cy, 31, h - 1, BROWN)
    v.rect(x1 + 32, y1 + 1, x2 - 1, y2 - 1, BROWN)
    # shading: a darker belly, a highlight along the top
    for y in range(cy + h // 2, y2):
        for x in range(x1, x2):
            if v.a[y, x] == BROWN:
                v.px(x, y, RED)
    # the nose seam and vents
    v.vline(x1 + 34, y1 + 2, y2 - 2, BLACK)
    for y in (cy - 6, cy, cy + 6):
        v.rect(x1 + 10, y - 1, x1 + 24, y + 1, BLACK)
    # the cream band with the porthole
    v.rect(x1 + 36, y1 + 14, 56, y2 - 14, BLACK)
    v.rect(x1 + 37, y1 + 15, 55, y2 - 15, WHITE)
    for x, y in ((x1 + 40, y1 + 18), (52, y1 + 18), (x1 + 40, y2 - 18), (52, y2 - 18)):
        v.px(x, y, DGREY)
    pcx = (x1 + 37 + 55) // 2
    v.ellipse(pcx, cy, 9, 13, BLACK)
    v.ellipse(pcx, cy, 8, 12, DGREY)
    v.ellipse(pcx, cy, 6, 9, BLACK)
    v.ellipse(pcx, cy, 5, 8, BLUE)
    v.ellipse(pcx - 2, cy - 3, 1, 2, LBLUE)
    for a in range(0, 360, 60):
        import math
        v.px(pcx + int(7 * math.cos(math.radians(a))), cy + int(10 * math.sin(math.radians(a))), LGREY)
    # rivets along the body
    for x in range(64, x2 - 2, 10):
        v.px(x, y1 + 3, BLACK)
        v.px(x, y2 - 3, BLACK)
    if closed:
        portholes(v)
        return
    # the cut-away: thick hull edge, side walls in perspective, back wall
    wx1, wy1, wx2, wy2 = WIN
    d = 7
    v.rect(wx1 - 1, wy1 - 1, wx2 + 1, wy2 + 1, BLACK)
    v.rect(wx1, wy1, wx2, wy2, WHITE)                    # the hull's cut edge
    v.rect(wx1 + 2, wy1 + 2, wx2 - 2, wy2 - 2, BLACK)
    bx1, by1, bx2, by2 = wx1 + 2 + d, wy1 + 2 + d, wx2 - 2 - d, wy2 - 2 - d
    v.poly([(wx1 + 2, wy1 + 2), (wx2 - 2, wy1 + 2), (bx2, by1), (bx1, by1)], LGREY)   # ceiling
    v.poly([(wx1 + 2, wy2 - 2), (wx2 - 2, wy2 - 2), (bx2, by2), (bx1, by2)], DGREY)   # floor
    v.poly([(wx1 + 2, wy1 + 2), (bx1, by1), (bx1, by2), (wx1 + 2, wy2 - 2)], WHITE)   # left wall
    v.poly([(wx2 - 2, wy1 + 2), (bx2, by1), (bx2, by2), (wx2 - 2, wy2 - 2)], DGREY)   # right wall
    v.rect(bx1, by1, bx2, by2, BROWN)                    # the back wall, padded
    for x in range(bx1 + 6, bx2, 8):
        v.vline(x, by1, by2, RED)
    v.line(wx1 + 2, wy1 + 2, bx1, by1, BLACK)
    v.line(wx2 - 2, wy1 + 2, bx2, by1, BLACK)
    v.line(wx1 + 2, wy2 - 2, bx1, by2, BLACK)
    v.line(wx2 - 2, wy2 - 2, bx2, by2, BLACK)
    v.frame(bx1, by1, bx2, by2, BLACK)
    v.rect(bx2 - 12, by1 + 4, bx2 - 4, by1 + 10, DGREY)  # the LAUNCH button
    v.ellipse(bx2 - 8, by1 + 7, 2, 2, LRED)
    if crew_in:
        import droid
        import plum
        import stanley
        st = stanley.FRONT
        pr, pm = parcel_rows()
        sprite2(v, wx1 + 2, wy2 - 2 - 14, pr, pm)                      # PIDGE
        sprite2(v, wx1 + 1, wy2 - 2 - 14 - 62 + 2, st, stanley.UNIFORM)   # Stanley on her
        bn = rot_cw(droid.front())
        sprite2(v, wx2 - 2 - 2 * len(bn[0]) + 4, wy2 - 2 * len(plum.FRONT_FRAMES[0][0]) - 2 * len(bn) + 2, bn, droid.CMAP)  # Binny on his side
        pl = rot_ccw(plum.FRONT_FRAMES[0])
        sprite2(v, wx2 - 2 - 2 * len(pl[0]) + 2, wy2 - 2 * len(pl) - 1, pl, plum.CMAP)  # Plum
    # the cut edge again on top: they are INSIDE
    v.rect(wx1 - 1, wy1 - 1, wx2 + 1, wy1, BLACK)
    v.rect(wx1, wy1, wx2, wy1 + 1, WHITE)


PORTS = ((86, 90), (120, 90))       # Stanley's window, Plum's window


def portholes(v):
    """v0.10 (author): on the landing the pod is closed; two round windows,
    Stanley's head behind the one, Plum's behind the other."""
    import plum
    import stanley
    heads = ((stanley.FRONT[:12], stanley.UNIFORM, 0), (plum.FRONT_FRAMES[0][:13], plum.CMAP, 2))
    for (cx, cy), (rows, cmap, dy) in zip(PORTS, heads):
        v.ellipse(cx, cy, 15, 26, BLACK)
        v.ellipse(cx, cy, 14, 25, LGREY)                 # the rim
        v.ellipse(cx, cy, 12, 21, BLACK)
        glass = Layer(255)
        glass.ellipse(cx, cy, 11, 20, LBLUE)
        glass.ellipse(cx, cy + 6, 11, 14, BLUE)         # the dim inside
        w = max(len(r) for r in rows)
        sprite2(glass, cx - w, cy - 12 + dy, rows, cmap)
        inside = Layer(0)
        inside.ellipse(cx, cy, 11, 20, 1)
        m = (inside.a == 1) & (glass.a != 255)
        v.a[m] = glass.a[m]
        v.line(cx + 5, cy - 17, cx + 8, cy - 11, WHITE)  # a glint
        for a in range(0, 360, 45):
            import math
            v.px(cx + int(13 * math.cos(math.radians(a))), cy + int(23 * math.sin(math.radians(a))), DGREY)


def float_pic():
    rnd = random.Random(55)
    p = Picture()
    v = p.vis
    space(v, rnd, 90)
    nebula(v, rnd, cx=34, cy=20, scale=0.4)
    pod_side(v)
    big_glurb(v, 34, 30, 1.2, 1.3, seed=5)                   # one glurb on the roof
    return p


# --------------------------------------------------------------------- the planet
def jagged(v, x1, x2, base, top, rnd, light=True):
    """A rugged, angular rock: a jagged top edge; every column is shaded by
    the slope above it (rising = dark grey with a light rim, falling =
    black), black outline: no round smooth stones.
    With ash3.ON: ash3.rock, lit and shadowed facets."""
    import ash3
    if ash3.ON:
        return ash3.rock(v, x1, x2, base, top, rnd, light)
    n = max(3, (x2 - x1) // 5)
    xs = [x1] + sorted(rnd.sample(range(x1 + 1, x2), min(n, x2 - x1 - 1))) + [x2]
    pts = [(x1, base)]
    for k, x in enumerate(xs[1:-1]):
        t = k / max(1, len(xs) - 3)
        hump = 1 - abs(t - 0.4) * 1.5
        pts.append((x, base - int((base - top) * max(0.12, hump) * rnd.uniform(0.6, 1.0))))
    pts.append((x2, base))
    for k in range(len(pts) - 1):
        (xa, ya), (xb, yb) = pts[k], pts[k + 1]
        for x in range(xa, xb + 1):
            y = ya + (yb - ya) * (x - xa) // max(1, xb - xa)
            if yb < ya:                       # rising: lit
                v.vline(x, y, base, DGREY)
                if light:
                    v.vline(x, y, min(base, y + 2), LGREY)
            else:
                v.vline(x, y, base, BLACK)
            v.px(x, y, BLACK)
    for k in range(1, len(pts) - 1):             # cracks and ledges
        x, y = pts[k]
        if base - y > 6:
            v.hline(x - 2, x + 2, y + (base - y) // 2, BLACK)
    v.hline(x1, x2, base, BLACK)


def planet_pic(game=False):
    """The brown sand planet (author, after a desert photo): a pale, empty
    sky, warm brown sand, rugged angular rocks in greys and black, nothing
    else. Sober. The wind blows sand about all the time (streaks; in the
    game they will move). The pod lies wrecked in it."""
    import math
    rnd = random.Random(78)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, WHITE)                        # pale dusty sky
    hor = 70
    import ash3
    if ash3.ON:
        ash3.sky(v, rnd, hor)
        ash3.far(v, rnd, hor - 2, 20)
    for x in range(160 if not ash3.ON else 0):           # far low dunes
        yy = hor - int(5 + 4 * math.sin(x / 17.0) + 2 * math.sin(x / 6.1))
        v.vline(x, yy, 167, LGREY)
    # the rock ridges on the horizon (as in the photo)
    jagged(v, 0, 52, hor + 2, hor - 34, rnd)
    jagged(v, 46, 100, hor + 2, hor - 26, rnd)
    jagged(v, 104, 124, hor + 2, hor - 12, rnd)
    jagged(v, 130, 159, hor + 2, hor - 18, rnd)
    if ash3.ON:
        ash3.dunes(v, rnd, hor + 2)
    else:
        v.rect(0, hor + 3, 159, 167, LGREY)               # the flat sand (grey, round 20)
        for y in range(hor + 14, 168, 12):               # faint ripples
            for x in range(rnd.randrange(10), 160, 40):
                v.hline(x, x + 8, y + rnd.randrange(3), DGREY)
    # rocks in the sand: big and small, all rugged
    solid = []
    for x1, x2, base, top in ((0, 46, 160, 104), (116, 159, 164, 118), (56, 70, 96, 84),
                              (96, 104, 88, 81), (138, 152, 104, 92), (12, 24, 96, 86),
                              (80, 88, 156, 148), (108, 114, 120, 114)):
        before = v.a.copy()
        jagged(v, x1, x2, base, top, rnd)
        if base >= PLANET_TOP:
            solid.append((v.a != before, x1, x2, base))
    # the wrecked pod (v0.27: the new pod, art/pod3.py), on its side,
    # nozzles in the sand, the airbags limp beside her
    before = v.a.copy()
    import pod3
    if pod3.NEW_POD:
        for x, y, rx, ry in ((70, 140, 9, 4), (104, 132, 8, 3), (60, 130, 6, 3)):
            v.ellipse(x, y, rx + 1, ry + 1, BLACK)
            v.ellipse(x, y, rx, ry, WHITE)
            v.hline(x - rx + 2, x + rx - 2, y + 1, LGREY)
        pod3.pod_layer(v, 88, 122, 40, 13, 68)
        v.poly([(54, 132), (48, 142), (74, 146), (66, 138)], LGREY)       # sand heaped on her
    else:
        v.poly([(62, 128), (104, 108), (112, 122), (70, 142)], BLACK)
        v.poly([(64, 128), (103, 110), (110, 121), (71, 140)], BROWN)
        v.poly([(67, 134), (108, 116), (110, 121), (71, 140)], RED)        # the belly
        v.poly([(80, 121), (86, 118), (92, 131), (86, 134)], WHITE)         # the cream band
        v.ellipse(86, 126, 2, 3, BLUE)
        v.poly([(104, 110), (112, 100), (116, 102), (110, 114)], WHITE)     # a fin, bent
        v.line(106, 109, 113, 102, BROWN)
        v.poly([(58, 130), (50, 140), (76, 146), (70, 142)], LGREY)           # sand heaped on it
    wreck = v.a != before
    for k, (x, y) in enumerate(((114, 104), (118, 96), (116, 88), (122, 80))):
        v.ellipse(x, y, 2 + k, 2 + k, DGREY if k % 2 else BLACK)
    # wind: streaks of blowing sand
    for _ in range(22):
        x, y = rnd.randrange(150), rnd.randrange(30, 160)
        n = rnd.randrange(8, 20)
        c = LGREY if y < hor - 10 else WHITE
        if ash3.ON and y < hor:
            continue
        if not game or y < PLANET_TOP - 30:
            v.hline(x, min(159, x + n), y, c)
    if game:
        for m, x1, x2, base in solid:
            p.pri.a[m] = band(base)
            p.pri.rect(x1 + 1, base - 2, x2 - 1, base, 0)
        p.pri.a[wreck] = 11
        import numpy as np
        for x in range(160):                         # her lowest pixels: control
            ys = np.nonzero(wreck[:, x])[0]
            if len(ys):
                p.pri.vline(x, int(ys.max()) - 1, int(ys.max()), 0)
        p.pri.hline(0, 159, PLANET_TOP, 0)
    return p


PLANET_TOP = 100        # Stanley walks below this line


# ======================================================================== game
# v0.9: pictures 15-20 (+115, 117, 118) and views 17-21.

def cel_of(draws, recolour=None):
    """Cels from draw functions on a full-screen transparent layer, all
    cropped to the same box (so they line up); returns (cels, (x, y)) with
    x, y the bottom-left corner to position the object at."""
    import numpy as np
    lays = []
    for d in draws:
        lay = Layer(255)
        d(lay)
        if recolour:
            a = lay.a.copy()
            for c1, c2 in recolour.items():
                a[lay.a == c1] = c2
            lay.a = a
        lays.append(lay)
    m = np.zeros_like(lays[0].a, dtype=bool)
    for lay in lays:
        m |= lay.a != 255
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    cels = []
    for lay in lays:
        a = lay.a[y0:y1 + 1, x0:x1 + 1]
        c = Cel.__new__(Cel)
        c.pix = [[None if v == 255 else int(v) for v in row] for row in a]
        c.w, c.h = int(x1 - x0 + 1), int(y1 - y0 + 1)
        cels.append(c)
    return cels, (int(x0), int(y1))


FROZEN = {YELLOW: LCYAN, LMAGENTA: WHITE, BROWN: LBLUE}
HOT = {YELLOW: LRED, LMAGENTA: YELLOW, BROWN: RED}
POS = {}


def cockpit_nebula_pic():
    """Pic 115: the cockpit (pic 2) with the Bruise in the windscreen and a
    glurb's tentacle stuck across the glass. v0.37: the cross-section of
    the Rust in Peace (rip_cut.nose_pic), the Bruise and the tentacle seen
    through her canopy."""
    import rip_cut
    if getattr(rip_cut, "NOSE", None) is not None and NEW_115:
        def outside(dom):
            import numpy as np
            ys, xs = np.nonzero(dom)
            x1, x2, y1, y2 = xs.min(), xs.max(), ys.min(), ys.max()
            lay = Layer(BLACK)
            rnd = random.Random(21)
            space(lay, rnd, 60)
            nebula2(lay, cx=(x1 + x2) // 2 - 30, cy=(y1 + y2) // 2 - 30, w=120, h=90, seed=1)
            w, h = x2 - x1, y2 - y1
            pts = [(x2 + 6, y1 + h // 5), (x2 - w // 5, y1 + h // 3), (x1 + w // 2, y1 + h // 2),
                   (x1 + w // 3, y1 + h * 2 // 3), (x1 + 2, y1 + h * 4 // 5)]
            tentacle(lay, pts, 4, 1)
            return lay
        p = rip_cut.nose_pic(outside=outside)
        out = Layer(BLACK)                       # all round her: the Bruise
        rnd = random.Random(22)
        space(out, rnd, 40)
        nebula2(out, cx=74, cy=60, w=120, h=90, seed=1)
        m = p.pri.a == 4
        p.vis.a[m] = out.a[m]
        return p
    return _cockpit_nebula_pic_old()


NEW_115 = True      # v0.37: approved ("Beelden goed")


def _cockpit_nebula_pic_old():
    """Pic 115: the cockpit (pic 2) with the Bruise in the windscreen and a
    glurb's tentacle stuck across the glass."""
    import intro3
    p = intro3.cockpit_pic()
    m = intro3.glass_mask().a == 1
    neb = Layer(BLACK)
    rnd = random.Random(21)
    space(neb, rnd, 20)
    nebula(neb, rnd, cx=134, cy=58, scale=0.55)
    tent = Layer(255)
    tentacle(tent, [(160, 40), (146, 46), (136, 58), (138, 72), (128, 84), (120, 90)], 4, 1)
    p.vis.a[m] = neb.a[m]
    t = m & (tent.a != 255)
    p.vis.a[t] = tent.a[t]
    return p


def pod_bay_pic():
    """Pic 117: the four of them crammed into the pod, still in its launch
    tube (dark grey ribs)."""
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    for x in range(4, 160, 16):
        v.rect(x, 0, x + 9, 167, DGREY)
        v.vline(x, 0, 167, BLACK)
    for y in (20, 150):
        v.rect(0, y, 159, y + 3, LGREY)
    pod_side(v, crew_in=True)
    p.pri.rect(0, 0, 159, 167, 15)
    return p


def float_game_pic():
    """Pic 18: the pod floating out into the Bruise (the glurb is a view)."""
    rnd = random.Random(55)
    p = Picture()
    v = p.vis
    space(v, rnd, 90)
    nebula(v, rnd, cx=34, cy=20, scale=0.4)
    pod_side(v)
    return p


def asteroid(v, cx, cy, r, seed):
    """A lumpy, angular rock in space."""
    import math
    rr = random.Random(seed)
    pts = []
    for k in range(9):
        a = 2 * math.pi * k / 9
        d = r * rr.uniform(0.7, 1.0)
        pts.append((int(cx + d * math.cos(a)), int(cy + d * math.sin(a) * 0.8)))
    v.poly(pts, BLACK)
    inner = [(int(cx + (x - cx) * 0.85), int(cy + (y - cy) * 0.85)) for x, y in pts]
    v.poly(inner, DGREY)
    lit = [(x, y) for x, y in inner if x <= cx or y <= cy]
    if len(lit) > 2:
        v.poly(lit + [(cx, cy)], LGREY)
    v.px(cx + r // 3, cy + r // 4, BLACK)


def asteroid_pic():
    """Pic 118: an asteroid field (the pod and the near rocks are views)."""
    import pod4
    if pod4.ON:
        return pod4.asteroid_pic()
    rnd = random.Random(118)
    p = Picture()
    v = p.vis
    space(v, rnd, 90)
    nebula(v, rnd, cx=150, cy=20, scale=0.3)
    for k in range(14):
        asteroid(v, rnd.randrange(160), rnd.randrange(10, 160), rnd.randrange(3, 9), k)
    return p


def landing_pic():
    """Pic 19: the pod falling through the sand planet's pale, dusty sky,
    high up (v0.10, author: no ground yet, and the pod closed: two round
    windows with Stanley's and Plum's heads)."""
    rnd = random.Random(19)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, LGREY)
    v.rect(0, 0, 159, 6, DGREY)
    for y in range(7, 12, 2):
        v.hline(0, 159, y, DGREY)
    for _ in range(22):                                  # blowing dust
        x, y = rnd.randrange(150), rnd.randrange(12, 166)
        v.hline(x, min(159, x + rnd.randrange(6, 18)), y, DGREY)
    for _ in range(10):                                  # air rushing past
        x, y = rnd.randrange(150), rnd.randrange(12, 166)
        v.vline(x, y, min(167, y + rnd.randrange(6, 14)), WHITE)
    pod_side(v, crew_in=False, closed=True)
    p.pri.rect(0, 0, 159, 167, 15)
    return p


def view_glurbs():
    """View 17: 0 a glurb flying (small), 1 the glurb on the pod's roof,
    2 the same glowing red-hot, 3 smoke."""
    small = [lambda l, ph=ph: big_glurb(l, 20, 16, 0.45, 1.2, seed=3, phase=ph) for ph in (0, 1.5)]
    c0, _ = cel_of(small)
    roof = [lambda l, ph=ph: big_glurb(l, 34, 30, 1.2, 1.3, seed=5, phase=ph) for ph in (0, 1.0)]
    c1, POS["roof"] = cel_of(roof)
    c2, _ = cel_of(roof, HOT)

    def puff(k):
        def d(l):
            for j in range(k + 1):
                l.ellipse(12 + j * 3, 14 - j * 3, 3 + j, 3 + j, DGREY if j % 2 else LGREY)
        return d
    c3 = []
    for k in range(3):
        cc, _ = cel_of([puff(k)])
        c3 += cc
    return build_view([c0, c1, c2, c3], "Glurbs")


def view_corridor():
    """View 18: 0 the extinguisher, 1/2 the tentacle across the corridor
    (wriggling / frozen), 3/4 the one round the closet door, 5 foam."""
    e, POS["ext"] = cel_of([lambda l: ext_draw(l, 37, 73)])
    t1 = [lambda l, k=k: tentacle(l, TENT1[k], 5, 1) for k in (0, 1)]
    l1, POS["t1"] = cel_of(t1)
    f1, _ = cel_of(t1[:1], FROZEN)
    t2 = [lambda l, k=k: tentacle(l, TENT2[k], 4, 1) for k in (0, 1)]
    l2, POS["t2"] = cel_of(t2)
    f2, _ = cel_of(t2[:1], FROZEN)

    def foam(k):
        def d(l):
            rr = random.Random(k)
            for _ in range(9):
                x, y = rr.randrange(4, 18), rr.randrange(3, 12)
                l.ellipse(x, y, 3, 2, BLACK)
            for _ in range(9):
                x, y = rr.randrange(4, 18), rr.randrange(3, 12)
                l.ellipse(x, y, 2, 1, WHITE)
        return d
    fo, _ = cel_of([foam(1), foam(2)])
    return build_view([e, l1, f1, l2, f2, fo], "Corridor things")


def view_pod_things():
    """View 19: 0 Gorp's junk in the pod, 1 the seat."""
    j, POS["junk"] = cel_of([junk])
    cx, cy = POD

    def seat(v):
        v.rect(cx - 9, cy - 10, cx + 9, cy + 30, BLACK)
        v.rect(cx - 8, cy - 9, cx + 8, cy + 18, DGREY)
        v.rect(cx - 12, cy + 18, cx + 12, cy + 26, BLACK)
        v.rect(cx - 11, cy + 19, cx + 11, cy + 25, DGREY)
        v.vline(cx, cy + 27, cy + 44, BLACK)
        v.hline(cx - 6, cx + 6, cy + 44, BLACK)
    st, POS["seat"] = cel_of([seat])
    return build_view([j, st], "Pod junk and seat")


def view_flight():
    """View 20: 0 the pod, small, flying left (2 cels: the flame), 1 three
    asteroids, 2 the retro rockets firing at the nose, 3 the airbags."""
    import numpy as np
    big = Layer(255)
    pod_side(big, crew_in=False)
    k = 4
    a = big.a

    def small(flame):
        def d(l):
            for j in range(0, 168, k):
                for i in range(0, 160, k):
                    blk = a[j:j + k, i:i + k]
                    if (blk != 255).mean() > 0.4:
                        vals = blk[blk != 255]
                        c = np.bincount(vals).argmax()
                        l.px(10 + i // k, 10 + j // k, int(c))
            fl = 8 if flame else 5
            l.hline(10 + 158 // k, 10 + 158 // k + fl, 10 + 96 // k, YELLOW)
            l.hline(10 + 158 // k, 10 + 158 // k + fl - 2, 10 + 96 // k - 1, LRED)
            l.hline(10 + 158 // k, 10 + 158 // k + fl - 2, 10 + 96 // k + 1, LRED)
        return d
    pod, _ = cel_of([small(True), small(False)])
    rocks = []
    for n, r in enumerate((12, 8, 5)):
        cc, _ = cel_of([lambda l, r=r, n=n: asteroid(l, 40, 40, r, 30 + n)])
        rocks += cc

    def flame(n):
        def d(l):
            for x in (44, 84, 124):
                ln = 14 + (n if x != 84 else 3 - n)
                l.poly([(x - 5, 147), (x + 5, 147), (x, 147 + ln)], LRED)
                l.poly([(x - 3, 147), (x + 3, 147), (x, 147 + ln - 5)], YELLOW)
                l.hline(x - 6, x + 6, 147, DGREY)
        return d
    fl, POS["retro"] = cel_of([flame(0), flame(3)])

    def bags(l):
        for x, y, r in ((20, 150, 14), (60, 156, 16), (104, 156, 16), (140, 150, 12)):
            l.ellipse(x, y, r + 1, 10, BLACK)
            l.ellipse(x, y, r, 9, WHITE)
            l.ellipse(x - r // 3, y - 4, 3, 2, LGREY)
    bg, POS["bags"] = cel_of([bags])
    return build_view([pod, rocks, fl, bg], "Pod flight")


def view_sand():
    """View 21: blowing sand: 0 brown streaks (sky), 1 pale streaks (ground)."""
    loops = []
    for col in (LGREY, WHITE):
        cels = []
        for k in range(3):
            def d(l, k=k):
                rr = random.Random(k * 7 + col)
                for _ in range(4):
                    x, y = rr.randrange(0, 18), rr.randrange(0, 6)
                    l.hline(x, x + rr.randrange(4, 10), y, col)
                l.px(0, 0, col)
                l.px(27, 6, col)
            cc, _ = cel_of([d])
            cels += cc
        loops.append(cels)
    return build_view(loops, "Blowing sand")


def build(out_dir, preview_dir=None):
    pics = {15: bruise_pic(glurbs=False), 115: cockpit_nebula_pic(),
            16: corridor_pic(game=True), 17: pod_closet_pic(), 117: pod_bay_pic(),
            18: float_game_pic(), 118: asteroid_pic(), 19: landing_pic(),
            20: planet_pic(game=True)}
    import intro3
    if intro3.NEW_INTRO:                   # v0.33: the corridor in her stern
        import rip_cut
        pics[16] = rip_cut.stern_pic(game=True)
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    views = {17: view_glurbs(), 18: view_corridor(), 19: view_pod_things(),
             20: view_flight(), 21: view_sand()}
    for n, data in views.items():
        with open(f"{out_dir}/view/{n}.agiview", "wb") as f:
            f.write(data)
    import pod3
    if pod3.NEW_POD:
        pod3.build_pod(out_dir, preview_dir)
    if os.environ.get("BRUISE_POS"):
        print(POS)


def pod_closet_pic():
    """Pic 17: the escape pod seen through the closet door (no seat, no
    junk: those are view 19)."""
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    pod_inside(v, crammed=True)
    p.pri.rect(0, 0, 159, 167, 4)
    return p


# ---------------------------------------------------------------------------

def draft(out=os.path.join(HERE, "..", "drafts")):
    from PIL import Image, ImageDraw
    os.makedirs(out, exist_ok=True)
    pics = [("A de Bruise", bruise_pic()), ("B de gang", corridor_pic()),
            ("C de pod (bezemkast)", pod_junk_pic()), ("E de pod zweeft", float_pic()),
            ("F de zandplaneet", planet_pic())]
    imgs = [render(pic.vis.a, 3) for _, pic in pics]
    w, h = imgs[0].width, imgs[0].height
    sheet = Image.new("RGB", (w * 3 + 16, (h + 14) * 2 + 8), (40, 40, 40))
    d = ImageDraw.Draw(sheet)
    for i, ((name, _), im) in enumerate(zip(pics, imgs)):
        x, y = (i % 3) * (w + 8), (i // 3) * (h + 22)
        sheet.paste(im, (x, y + 14))
        d.text((x + 4, y + 1), name, fill=(255, 255, 255))
    sheet.save(f"{out}/v0.9_bruise.png")


if __name__ == "__main__":
    draft()
