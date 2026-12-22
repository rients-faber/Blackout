"""PIC 23: the spaceport parking lot (row 0 on the author's map), full of
parked spaceships: a saucer, a bubble car, a needle rocket, a rusty old
freighter and, on the right, Vendo Grabbz's own ship, the Finders Keepers:
a sleek orange rocket with blue fins and stripes, a cockpit canopy, round
portholes and twin engines. Exit: down to the street (room 22).

PIC 28: close-up of the Finders Keepers' belly: the hatch is open, the
boarding ramp comes down towards us. Plum waits in the hatch.

PIC 24: the take-off: the city from a distance under the moon, the
spaceport pad in front.

VIEW 70: the Finders Keepers.
  0 standing on the pad (1 cel)
  1 lifting off: engines firing (2 cels)
  2 further away (half size, 2 cels), 3 a speck (2 cels)
"""

import math
import random

from agi import *
from city import (FONT, far_towers, frame, front_planters, lamp, night_sky, neon_sign,
                  open_front, text, walls, FRONT_WALK)

FRONT = (68, 92)            # the way down to the street (room 22)
FK_X, FK_BASE = 94, 146     # left edge and feet of the Finders Keepers in the lot
FK_SCALE = 0.85
CLOSE_SCALE = 2.6           # the close-up in room 28
CLOSE_X, CLOSE_TOP = -28, 22

SHIP_MAP = {"k": BLACK, "s": BROWN, "S": LGREY, "o": DGREY, "O": RED, "y": YELLOW,
            "c": LCYAN, "C": CYAN, "w": WHITE, "f": LRED, "F": YELLOW, "b": BLUE,
            "r": LRED}


def freighter_rows(ramp_down=False, flames=0):
    """Somebody's old freighter as a grid of letters, 66x30: fat, boxy and
    rusty, a cockpit bubble at the front (right), engines at the back
    (left), landing legs and a ramp."""
    w, h = 66, 30
    g = [["."] * w for _ in range(h)]

    def put(x, y, c):
        if 0 <= x < w and 0 <= y < h:
            g[y][x] = c

    def rect(x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                put(x, y, c)

    # the hull
    rect(8, 6, 56, 20, "s")
    rect(10, 4, 50, 5, "s")
    for x in range(56, 64):
        for y in range(8 + (x - 56) // 2, 20 - (x - 56) // 3):
            put(x, y, "s")
    rect(8, 6, 56, 6, "S")
    rect(10, 4, 50, 4, "S")
    # outline
    for y in range(4, 21):
        put(7, y, "k")
    for x in range(8, 57):
        put(x, 21, "k")
    for x in range(9, 51):
        put(x, 3, "k")
    # rust patches
    rnd = random.Random(70)
    for _ in range(30):
        put(rnd.randint(9, 55), rnd.randint(7, 19), rnd.choice(("o", "o", "O")))
    # the cockpit bubble
    for y in range(9, 15):
        for x in range(54, 62 - (14 - y) // 2):
            put(x, y, "c" if (x + y) % 5 else "w")
    put(58, 10, "w")
    # windows
    for x in range(14, 50, 7):
        rect(x, 8, x + 2, 9, "C")
    # engines at the back
    rect(2, 8, 7, 11, "S")
    rect(2, 15, 7, 18, "S")
    put(1, 9, "k")
    put(1, 16, "k")
    if flames:
        for (y0) in (8, 15):
            for k in range(4):
                n = 3 + (k + flames) % 3
                for x in range(1 - n, 1):
                    put(x + 1, y0 + k, "F" if x > -2 else "f")
    # landing legs
    for x0 in (14, 46):
        rect(x0, 22, x0 + 1, 26, "s")
        rect(x0 - 2, 27, x0 + 3, 27, "k")
    # the ramp
    if ramp_down:
        for k in range(8):
            rect(18 + k * 2 - 2, 21 + k, 32 + k * 2, 21 + k, "S" if k % 2 else "s")
        put(17, 21, "k")
    return ["".join(r) for r in g]


def stretch(rows, f=2.2):
    """Taller copy of a grid of letters: the Finders Keepers is a fat ship."""
    return [rows[min(len(rows) - 1, int(y / f))] for y in range(round(len(rows) * f))]


def shrink(rows, f):
    """A smaller copy of a grid of letters (nearest neighbour)."""
    h, w = len(rows), len(rows[0])
    nh, nw = max(1, round(h * f)), max(1, round(w * f))
    return ["".join(rows[min(h - 1, int(y / f))][min(w - 1, int(x / f))] for x in range(nw))
            for y in range(nh)]


def stamp(layer, x, bottom, rows, cmap):
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in cmap:
                layer.px(x + i, bottom - len(rows) + 1 + j, cmap[ch])


SAUCER = [
    "......kkkk......",
    "....kkccccck....",
    "..kkSSSSSSSSkk..",
    "kSSSSySSSSySSSSk",
    ".kkSSSSSSSSSSkk.",
    "...kkkkkkkkkk...",
    "....k......k....",
]

ROCKET = [
    "....k....",
    "...kSk...",
    "...kSk...",
    "..kSSSk..",
    "..kScSk..",
    "..kSSSk..",
    "..kSSSk..",
    "..krrrk..",
    "..kSSSk..",
    "..kSSSk..",
    ".krSSSrk.",
    "krrSSSrrk",
    "kk.kkk.kk",
]

BUBBLE = [
    "...kkkkk...",
    "..kcccwck..",
    ".kcccccck..",
    "kyyyyyyyyyk",
    "kyykyyykyyk",
    ".kkk...kkk.",
]


# ---------------------------------------------------------------------------
# The Finders Keepers
# ---------------------------------------------------------------------------

SHIP_MAP.update({"b": BLUE, "B": LBLUE, "g": LGREY, "d": DGREY, "h": BLACK})


def ship_rows(sc=1.0, flames=0, legs=True, hatch=False):
    """The Finders Keepers as a grid of letters, worked out pixel by pixel
    from its shape at scale sc (about 74x31 at sc=1): an orange body with a
    blue stripe and a blue nose cone, a cockpit canopy, round portholes,
    swept blue fins and twin engines at the back (left)."""
    ox, c = 8, 16                       # where the body starts; its centre line
    w, h = round(74 * sc), round(35 * sc)
    g = [["."] * w for _ in range(h)]

    def half(x):
        """Half the height of the body at x."""
        if x < 10 or x > 62:
            return -1
        if x < 16:
            return 6 + (x - 10) / 3
        if x < 42:
            return 8
        return 8 * max(0.0, 1 - ((x - 42) / 20.5) ** 1.8) ** 0.5

    def shape(x, y):
        dy = y - c
        hh = half(x)
        # the canopy, sitting on top of the body
        if ((x - 46) / 8) ** 2 + ((y - (c - 7.5)) / 4.8) ** 2 <= 1 and dy < -5:
            if ((x - 43.5) ** 2 + (y - (c - 10)) ** 2) < 1.8:
                return "w"
            return "c" if x > 41 or dy < -10 else "C"
        if hh >= 0 and abs(dy) <= hh:
            for px in (20, 28, 36):
                r = math.hypot(x - px, (y - (c - 2)))
                if r < 1.7:
                    return "C" if r < 1.0 else "B"
                if r < 2.5:
                    return "k"
            if hatch and 31 <= x <= 37 and dy > hh - 1.5:
                return "k"
            if x > 55:
                return "B" if dy < -hh + 1.8 else "b"
            if dy < -hh + 1.2:
                return "y"
            if dy > hh - 1.4:
                return "O"
            if 2 <= dy <= 4.5:
                return "B" if dy < 2.8 else "b"
            return "s"
        # swept fins, top and bottom
        for sgn in (-1, 1):
            t = sgn * dy - 7
            if 0 <= t <= 9 and 7 + t * 0.6 <= x <= 26 - t * 1.2:
                return "B" if t > 7.8 or x < 9 + t * 0.6 else "b"
        # the engines
        for ey in (c - 4, c + 4):
            if abs(y - ey) <= 2.5 and 3 <= x <= 10:
                return "d" if x < 5 else ("g" if abs(y - ey) < 2 else "d")
            if flames and abs(y - ey) <= 2:
                n = 9 + 3 * (flames % 2)
                t = (3 - x) / n
                if 0 < t <= 1 and abs(y - ey) <= 2.2 * (1 - t) + 0.3:
                    return "F" if abs(y - ey) <= 1.2 * (1 - t) else "f"
        # landing legs
        if legs:
            for lx, dx in ((22, -1), (48, 1)):
                t = y - (c + 8)
                if 0 <= t <= 9 and abs(x - (lx + dx * t * 0.35)) < 0.9:
                    return "g"
                if t == 9 or (8.5 <= t <= 9.5):
                    if abs(x - (lx + dx * 3.2)) <= 2.2:
                        return "k"
        return "."

    for j in range(h):
        for i in range(w):
            g[j][i] = shape(i / sc - ox, (j + 0.5) / sc)
    # a black outline round everything except the flames
    out = [r[:] for r in g]
    for j in range(h):
        for i in range(w):
            if g[j][i] == ".":
                for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    ii, jj = i + di, j + dj
                    if 0 <= ii < w and 0 <= jj < h and g[jj][ii] not in ".fFk":
                        out[j][i] = "k"
                        break
    return ["".join(r) for r in out]


def pads(p):
    """Landing pads on the apron: flat ellipses with yellow markings."""
    v = p.vis
    for cx, cy, rx in ((22, 124, 18), (124, 144, 34), (60, 126, 14), (146, 122, 12)):
        v.ellipse(cx, cy, rx, max(2, rx // 5), LGREY)
        v.ellipse(cx, cy, rx - 2, max(1, rx // 5 - 1), DGREY)
        v.hline(cx - rx // 2, cx + rx // 2, cy, YELLOW)


def solid(p, x0, x1, base, top):
    """Make a parked ship solid: its drawn pixels hide Stanley behind it, and
    a priority-0 footprint keeps him out of it."""
    v, pr = p.vis, p.pri
    for y in range(top, base + 1):
        for x in range(max(0, x0), min(159, x1) + 1):
            if v.a[y, x] != DGREY:
                pr.a[y, x] = band(base + 1)
    pr.hline(max(0, x0 + 2), min(159, x1 - 2), base, 0)


def pic23():
    p = Picture()
    v, pr = p.vis, p.pri
    night_sky(v, moon=(140, 14, 10), seed=2323, horizon=104)
    far_towers(p, seed=2324, horizon=104)
    # the apron
    v.rect(0, 108, 159, 167, DGREY)
    for y in range(104, 168):
        pr.hline(0, 159, y, band(y))
    for x in range(-40, 200, 20):
        v.line(80 + (x - 80) // 3, 108, x, 167, BLACK)
    for y in (114, 124, 138, 156):
        v.hline(0, 159, y, BLACK)
    # the fence at the back, floodlight masts and the sign
    for x in range(0, 160, 4):
        v.vline(x, 98, 107, LGREY)
    v.hline(0, 159, 98, LGREY)
    v.hline(0, 159, 102, LGREY)
    v.hline(0, 159, 107, BLACK)
    neon_sign(p, 22, 86, "SPACEPORT PARKING - NO REFUNDS", LCYAN)
    for x in (8, 150):
        v.vline(x, 60, 107, LGREY)
        v.rect(x - 3, 58, x + 3, 61, WHITE)
        v.hline(x - 3, x + 3, 62, YELLOW)
    pads(p)
    # the other ships, back to front
    rk = shrink(ROCKET, 2)
    stamp(v, 138, 120, rk, SHIP_MAP)
    solid(p, 138, 138 + len(rk[0]), 120, 120 - len(rk) + 1)
    sc = shrink(SAUCER, 2)
    stamp(v, 6, 124, sc, SHIP_MAP)
    solid(p, 6, 6 + len(sc[0]), 124, 124 - len(sc) + 1)
    bb = shrink(BUBBLE, 2)
    stamp(v, 50, 128, bb, SHIP_MAP)
    solid(p, 50, 50 + len(bb[0]), 128, 128 - len(bb) + 1)
    fr = shrink(stretch(freighter_rows()), 0.6)
    stamp(v, 2, 156, fr, SHIP_MAP)
    solid(p, 2, 2 + len(fr[0]), 156, 156 - len(fr) + 1)
    # the Finders Keepers, hatch open
    fk = ship_rows(FK_SCALE, hatch=True)
    stamp(v, FK_X, FK_BASE, fk, SHIP_MAP)
    solid(p, FK_X + 8, FK_X + len(fk[0]) - 6, FK_BASE, FK_BASE - len(fk) + 1)
    # its little boarding ladder under the hatch
    hx = FK_X + round((8 + 34) * FK_SCALE)
    hy = FK_BASE - len(fk) + 1 + round((16 + 8) * FK_SCALE)
    for y in range(hy, FK_BASE + 1):
        v.px(hx - 2, y, LGREY)
        v.px(hx + 2, y, LGREY)
        if y % 2 == 0:
            v.hline(hx - 1, hx + 1, y, LGREY)
    front_planters(p, gaps=[FRONT], seed=2390)
    walls(p, left=True, right=True)
    pr.hline(0, 159, 109, 0)
    open_front(p, *FRONT)
    frame(v)
    return p


def pic28():
    """Close-up: the belly of the Finders Keepers, the hatch open, the
    boarding ramp coming down towards us."""
    p = Picture()
    v, pr = p.vis, p.pri
    night_sky(v, moon=(20, 12, 9), seed=2828, horizon=96)
    far_towers(p, seed=2829, horizon=96)
    v.rect(0, 100, 159, 167, DGREY)
    for y in range(96, 168):
        pr.hline(0, 159, y, band(y))
    for x in range(-80, 260, 24):
        v.line(80 + (x - 80) // 4, 100, x, 167, BLACK)
    for y in (106, 118, 136, 160):
        v.hline(0, 159, y, BLACK)
    # the ship's shadow on the apron
    v.ellipse(80, 128, 78, 8, BLACK)
    fk = ship_rows(CLOSE_SCALE, legs=True, hatch=True)
    stamp(v, CLOSE_X, CLOSE_TOP + len(fk) - 1, fk, SHIP_MAP)
    # the open hatch, lit from inside
    hx = CLOSE_X + round((8 + 34) * CLOSE_SCALE)
    hy = CLOSE_TOP + round((16 + 6) * CLOSE_SCALE)
    v.rect(hx - 9, hy, hx + 9, hy + 6, BLACK)
    v.rect(hx - 7, hy + 1, hx + 7, hy + 6, YELLOW)
    v.rect(hx - 5, hy + 2, hx + 5, hy + 6, WHITE)
    # the ramp, coming down towards us
    top_y, foot_y = hy + 7, 146
    for y in range(top_y, foot_y + 1):
        t = (y - top_y) / (foot_y - top_y)
        hw = round(8 + 10 * t)
        v.hline(hx - hw, hx + hw, y, LGREY if (y - top_y) % 4 else DGREY)
        v.px(hx - hw, y, BLACK)
        v.px(hx + hw, y, BLACK)
        pr.hline(hx - hw, hx + hw, y, band(y))
    v.hline(hx - 18, hx + 18, foot_y + 1, BLACK)
    # side rails
    v.line(hx - 9, top_y, hx - 19, foot_y - 6, BLACK)
    v.line(hx + 9, top_y, hx + 19, foot_y - 6, BLACK)
    # the ship's legs are solid; the ramp is the way in
    for y in range(0, 168):
        for x in range(160):
            if y < 118 and v.a[y, x] not in (DGREY, BLUE) and y > CLOSE_TOP:
                pr.a[y, x] = max(pr.a[y, x], band(130))
    # the barrier along the back, with a gap at the top of the ramp (Stanley
    # only gets there by climbing it: logic 28 takes over at its foot)
    pr.hline(0, 159, 120, 0)
    pr.hline(hx - 12, hx + 12, 120, band(120))
    pr.vline(hx - 13, 120, 131, 0)
    pr.vline(hx + 13, 120, 131, 0)
    lamp(p, 150, 160)
    frame(v)
    return p


def pic24():
    """The city from afar, the spaceport pad in front, ready for take-off."""
    p = Picture()
    night_sky(p.vis, moon=(30, 20, 14), seed=2424, horizon=130)
    far_towers(p, seed=2425, horizon=130)
    v = p.vis
    v.rect(0, 131, 159, 167, DGREY)
    v.ellipse(80, 150, 50, 8, LGREY)
    v.ellipse(80, 150, 46, 6, DGREY)
    v.hline(50, 110, 150, YELLOW)
    for x in range(0, 160, 6):
        v.vline(x, 124, 130, LGREY)
    v.hline(0, 159, 124, LGREY)
    frame(v)
    return p


def view70():
    on_pad = [Cel(ship_rows(1.0), SHIP_MAP)]
    firing = [Cel(ship_rows(1.0, 1), SHIP_MAP), Cel(ship_rows(1.0, 2), SHIP_MAP)]
    half = [Cel(ship_rows(0.5, 1, legs=False), SHIP_MAP),
            Cel(ship_rows(0.5, 2, legs=False), SHIP_MAP)]
    speck = [Cel(ship_rows(0.22, 1, legs=False), SHIP_MAP),
             Cel(ship_rows(0.22, 2, legs=False), SHIP_MAP)]
    return [on_pad, firing, half, speck]


def build(out_dir, preview_dir=None):
    for n, fn in ((23, pic23), (24, pic24), (28, pic28)):
        p = fn()
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    loops = view70()
    open(f"{out_dir}/view/70.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels([c for l in loops for c in l], f"{preview_dir}/views_fk.png", scale=4)
