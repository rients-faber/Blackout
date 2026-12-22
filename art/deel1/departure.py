"""Part 3, the end: the patched-up Finders Keepers leaves the scrap planet.

PIC 60: outside the hangar: the ship comes out of the big door; on a junk
        tower on the right the hunter in black throws a tracker.
PIC 62: in space: the yellow planet behind, then the jump to warp.
VIEW 83: the patched ship flying right (0 big, 1 smaller), flames
         flickering (2 cels each).
VIEW 84: 0 the tracker (blinking, 2 cels), 1 the warp streak.
"""

import random

from agi import *
from part3_ship import patch_rows, stars
from room23_parking import SHIP_MAP, ship_rows
from scrap import desert_sky, far_scrap, sand, junk_heap
from scrap_fields import hangar_bldg

HUNTER_SPOT = (126, 74)    # where the hunter stands on the junk tower (bottom-left)


def pic60():
    p = Picture()
    v, pr = p.vis, p.pri
    desert_sky(v, suns=((100, 18, 8), (30, 28, 5)), horizon=84)
    far_scrap(p, 6000, horizon=84)
    sand(p, 6001, horizon=84)
    hangar_bldg(p, 10, 96, 128, door=(30, 70))
    # the hunter's junk tower on the right
    rnd = random.Random(6060)
    v.poly([(116, 167), (120, 90), (124, 76), (150, 76), (154, 92), (159, 167)], BROWN)
    for _ in range(50):
        x, y = rnd.randint(118, 158), rnd.randint(78, 165)
        if v.a[y, x] == BROWN:
            v.rect(x, y, x + rnd.randint(1, 5), y + rnd.randint(1, 3),
                   rnd.choice((DGREY, LGREY, BLUE, BLACK, RED, WHITE)))
    v.line(120, 90, 124, 76, BLACK)
    v.hline(124, 150, 76, BLACK)
    v.line(150, 76, 154, 92, BLACK)
    v.line(116, 167, 120, 90, BLACK)
    junk_heap(p, 100, 150, 34, 18, 6062)
    junk_heap(p, 20, 160, 40, 16, 6063)
    return p


def pic62():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, 6262, n=90)
    cx, cy, r = 26, 150, 30
    for y in range(cy - round(r * 1.6), 168):
        for x in range(0, cx + r + 1):
            d = ((x - cx) / r) ** 2 + ((y - cy) / (r * 1.6)) ** 2
            if d <= 1:
                v.px(x, y, YELLOW if (y // 6) % 3 != 1 else BROWN)
    return p


def flying(sc, flames):
    return patch_rows(ship_rows(sc, flames, legs=False), sc)


def view83():
    big = [Cel(flying(0.7, f), SHIP_MAP) for f in (1, 2)]
    small = [Cel(flying(0.4, f), SHIP_MAP) for f in (1, 2)]
    return [big, small]


def view84():
    tracker = [Cel(["kRk", "RRR", "kRk"], {"k": BLACK, "R": LRED}),
               Cel(["kkk", "krk", "kkk"], {"k": BLACK, "r": RED})]
    rnd = random.Random(84)
    rows = []
    for y in range(9):
        r = ["."] * 60
        x = rnd.randint(0, 10)
        while x < 60:
            n = rnd.randint(6, 18)
            for i in range(x, min(60, x + n)):
                r[i] = "w" if y % 3 else "c"
            x += n + rnd.randint(3, 9)
        rows.append("".join(r))
    streak = [Cel(rows, {"w": WHITE, "c": LCYAN})]
    return [tracker, streak]


def build(out_dir, preview_dir=None):
    for n, fn in ((60, pic60), (62, pic62)):
        p = fn()
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    for n, fn in ((83, view83), (84, view84)):
        loops = fn()
        open(f"{out_dir}/view/{n}.agiview", "wb").write(build_view(loops))
        if preview_dir:
            preview_cels([c for l in loops for c in l], f"{preview_dir}/view{n}.png", scale=4)
