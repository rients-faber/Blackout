"""Shared drawing for the city screens: a futuristic city at night, under
the same pale moon as the jungle, in the manner of the author's reference
pictures. In the distance tall futuristic towers (saucer tops on thin stems,
needles, domes, glass tubes between them) in a lilac haze; nearer, lower
buildings with awnings, shop windows and neon signs; in front a pedestrian
promenade, with planters full of jungle plants along the back and a row of
planters in the foreground that Stanley walks behind.

Each room module picks its own buildings, signs and exits and calls these
functions (see room16_street.build_pic for the usual order).
"""

import math
import random

from agi import *
from jungle import dith, frond, tree_mushroom

HORIZON = 104          # the foot of the buildings
DAY = True             # the city by day (the author's LSL2 references): a
                       # light sky, light towers, fresh green planters
JUNGLE = True          # (v0.30) the planters, hedges and trees in the jungle's own
                       # colours (dark leaves, turquoise glowing fans,
                       # purple moss, pink glowing mushrooms): the author's
                       # v0.29 notes
HEDGE_KERB = 124       # the stone kerb of the planters along the back
BACK_WALK = 128        # Stanley can't walk further back than this...
FRONT_WALK = 158       # ...or further forward than this (except at exits)
FRONT_BOX = 160        # top of the planters in the foreground

# a tiny 3x5 pixel font for the neon signs
FONT = {
    "A": ["###", "#.#", "###", "#.#", "#.#"], "B": ["##.", "#.#", "##.", "#.#", "##."],
    "C": ["###", "#..", "#..", "#..", "###"], "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "E": ["###", "#..", "##.", "#..", "###"], "F": ["###", "#..", "##.", "#..", "#.."],
    "G": ["###", "#..", "#.#", "#.#", "###"], "H": ["#.#", "#.#", "###", "#.#", "#.#"],
    "I": ["###", ".#.", ".#.", ".#.", "###"], "J": ["..#", "..#", "..#", "#.#", "###"],
    "K": ["#.#", "#.#", "##.", "#.#", "#.#"], "L": ["#..", "#..", "#..", "#..", "###"],
    "M": ["#.#", "###", "###", "#.#", "#.#"], "N": ["##.", "#.#", "#.#", "#.#", "#.#"],
    "O": ["###", "#.#", "#.#", "#.#", "###"], "P": ["###", "#.#", "###", "#..", "#.."],
    "Q": ["###", "#.#", "#.#", "###", "..#"], "R": ["###", "#.#", "##.", "#.#", "#.#"],
    "S": ["###", "#..", "###", "..#", "###"], "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "U": ["#.#", "#.#", "#.#", "#.#", "###"], "V": ["#.#", "#.#", "#.#", "#.#", ".#."],
    "W": ["#.#", "#.#", "###", "###", "#.#"], "X": ["#.#", "#.#", ".#.", "#.#", "#.#"],
    "Y": ["#.#", "#.#", ".#.", ".#.", ".#."], "Z": ["###", "..#", ".#.", "#..", "###"],
    "0": ["###", "#.#", "#.#", "#.#", "###"], "1": [".#.", "##.", ".#.", ".#.", "###"],
    "2": ["###", "..#", "###", "#..", "###"], "3": ["###", "..#", ".##", "..#", "###"],
    "4": ["#.#", "#.#", "###", "..#", "..#"], "5": ["###", "#..", "###", "..#", "###"],
    "!": [".#.", ".#.", ".#.", "...", ".#."], "-": ["...", "...", "###", "...", "..."],
    " ": ["...", "...", "...", "...", "..."], "'": [".#.", ".#.", "...", "...", "..."],
    "$": [".##", "##.", ".#.", ".##", "##."], ">": ["#..", ".#.", "..#", ".#.", "#.."],
    "<": ["..#", ".#.", "#..", ".#.", "..#"],
    ":": ["...", ".#.", "...", ".#.", "..."], ".": ["...", "...", "...", "...", ".#."],
    "6": ["###", "#..", "###", "#.#", "###"], "7": ["###", "..#", ".#.", ".#.", ".#."],
    "8": ["###", "#.#", "###", "#.#", "###"], "9": ["###", "#.#", "###", "..#", "###"],
}

PLANT_COLOURS = ((CYAN, LCYAN), (CYAN, LCYAN), (GREEN, LGREEN), (BROWN, YELLOW),
                 (LCYAN, WHITE))


def text(v, x, y, s, c):
    """Write s with the tiny font; returns the width in pixels."""
    for i, ch in enumerate(s.upper()):
        g = FONT.get(ch, FONT[" "])
        for j, row in enumerate(g):
            for k, px in enumerate(row):
                if px == "#":
                    v.px(x + i * 4 + k, y + j, c)
    return len(s) * 4 - 1


def neon_sign(p, x, y, s, c, frame=BLACK, pri=None):
    """A neon sign: glowing letters on a black board with a coloured rim."""
    v, pr = p.vis, p.pri
    w = len(s) * 4 + 3
    v.rect(x, y, x + w - 1, y + 8, frame)
    v.frame(x, y, x + w - 1, y + 8, c)
    text(v, x + 2, y + 2, s, WHITE if c in (LRED, LMAGENTA, LCYAN, YELLOW, LGREEN) else c)
    for i in range(len(s)):
        v.px(x + 2 + i * 4 + 1, y + 7, c)
    if pri is not None:
        pr.rect(x, y, x + w - 1, y + 8, pri)
    return w


# ---------------------------------------------------------------------------
# The sky and the futuristic skyline
# ---------------------------------------------------------------------------

def day_sky(v, seed=1500, horizon=HORIZON):
    """A bright, hazy morning sky: light cyan, paler towards the horizon,
    a few flat white clouds."""
    rnd = random.Random(seed)
    for y in range(0, 168):
        t = min(1.0, y / max(1, horizon - 10))
        level = 0 if t < 0.35 else (0.25 if t < 0.6 else (0.5 if t < 0.85 else 0.75))
        for x in range(160):
            v.px(x, y, WHITE if dith(x, y, level) else LCYAN)
    for _ in range(4):
        cx, cy = rnd.randint(0, 159), rnd.randint(6, 34)
        w = rnd.randint(10, 22)
        v.ellipse(cx, cy, w, 2, WHITE)
        v.ellipse(cx + rnd.randint(-5, 5), cy - 2, w // 2, 2, WHITE)


def night_sky(v, moon=(130, 18, 12), seed=1500, horizon=HORIZON):
    """Night sky with stars and the moon; the city's glow lights up the
    bottom of the sky in lilac and pink. (By day: day_sky.)"""
    if DAY:
        day_sky(v, seed, horizon)
        return
    v.rect(0, 0, 159, 167, BLUE)
    rnd = random.Random(seed)
    for _ in range(30):
        v.px(rnd.randint(0, 159), rnd.randint(0, 40), WHITE if rnd.random() < 0.5 else LCYAN)
    if moon:
        cx, cy, r = moon
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                dx, dy = (x - cx) * 2, (y - cy)
                if dx * dx + dy * dy <= r * r and 0 <= y < H and 0 <= x < W:
                    lx, ly = (x - cx + 6) * 2, (y - cy + 3)
                    lit = lx * lx + ly * ly > (r - 2) ** 2
                    v.px(x, y, (WHITE if dx * dx + dy * dy > (r - 2) ** 2 else LCYAN)
                         if lit else (LBLUE if (x + y) % 2 else BLUE))
    # the city's glow: a few calm, even bands above the horizon
    for y in range(horizon - 44, horizon):
        t = (y - horizon + 44) / 44
        level = 0.25 if t < 0.45 else (0.5 if t < 0.75 else 0.75)
        for x in range(160):
            if dith(x, y, level):
                v.a[y, x] = MAGENTA if t < 0.75 else LMAGENTA


def saucer_tower(v, cx, top, rx, base, rnd):
    """A thin stem with a saucer on top (and sometimes a smaller one lower
    down), ringed with lights: the city's answer to the giant mushrooms."""
    w = max(1, rx // 5)
    for y in range(top, base + 1):
        v.hline(cx - w, cx + w, y, BLUE)
        v.px(cx + w, y, LBLUE)
        if y % 4 == 0:
            v.px(cx, y, YELLOW if rnd.random() < 0.5 else LCYAN)
    ry = max(2, rx // 4)
    v.ellipse(cx, top, rx, ry, BLUE)
    v.hline(cx - rx, cx + rx, top + ry - 1, LBLUE)
    v.ellipse(cx, top - ry, rx // 2, ry - 1, BLUE)
    v.hline(cx - rx // 2 + 1, cx + rx // 2 - 2, top - ry - 1, LBLUE)
    for x in range(cx - rx + 2, cx + rx - 1, 3):
        v.px(x, top, rnd.choice((YELLOW, LCYAN, LMAGENTA)))
    v.px(cx, top - ry * 2 - 1, LRED)
    if rx > 8 and rnd.random() < 0.6:
        y2 = top + (base - top) // 2
        v.ellipse(cx, y2, rx // 2, max(1, ry // 2), BLUE)
        v.hline(cx - rx // 2, cx + rx // 2, y2 + 1, LBLUE)


def needle_tower(v, cx, top, w, base, rnd):
    """A tall tapering needle with rings of light."""
    for y in range(top, base + 1):
        t = (y - top) / max(1, base - top)
        hw = max(0, round(w * t ** 0.6))
        v.hline(cx - hw, cx + hw, y, BLUE)
        v.px(cx - hw, y, BLACK)
        if hw:
            v.px(cx + hw, y, LBLUE)
        if y % 9 == 0 and hw > 1:
            v.hline(cx - hw + 1, cx + hw - 1, y, LCYAN)
    v.vline(cx, top - 8, top, LGREY)
    v.px(cx, top - 9, LRED)


def dome_tower(v, x0, x1, top, base, rnd):
    """A broad tower with a glass dome on top and rows of lit windows."""
    v.rect(x0, top, x1, base, BLUE)
    v.vline(x0, top, base, BLACK)
    v.vline(x1, top, base, LBLUE)
    cx, rx = (x0 + x1) // 2, (x1 - x0) // 2
    v.ellipse(cx, top, rx, max(2, rx // 2), LBLUE)
    v.ellipse(cx, top, rx - 1, max(1, rx // 2 - 1), CYAN)
    v.px(cx - rx // 3, top - rx // 4, WHITE)
    for y in range(top + 3, base - 1, 3):
        for x in range(x0 + 2, x1 - 1, 2):
            if rnd.random() < 0.4:
                v.px(x, y, rnd.choice((YELLOW, YELLOW, LCYAN, WHITE)))


def alien_tower(v, x0, x1, top, base, c, rnd, lights=False, kind=None):
    """One tall alien tower as a flat silhouette: a bulb on a shaft, a
    needle, a stack of blocks, a shaft with a ring round it, or a saucer on
    a stem. lights: a few lit windows and a red beacon on top."""
    cx, w = (x0 + x1) // 2, x1 - x0
    kind = kind or rnd.choice(("bulb", "needle", "stack", "ring", "saucer", "bulb", "stack"))
    sw = max(1, w // 4)
    if kind == "bulb":
        v.rect(cx - sw, top + w // 2, cx + sw, base, c)
        v.ellipse(cx, top + w // 3, w // 2, max(2, w // 3), c)
        v.vline(cx, top - 6, top, c)
        tip = top - 7
    elif kind == "needle":
        for y in range(top, base + 1):
            t = (y - top) / max(1, base - top)
            hw = round(w / 2 * t ** 0.7)
            v.hline(cx - hw, cx + hw, y, c)
        tip = top - 1
    elif kind == "stack":
        v.rect(x0, top + 10, x1, base, c)
        v.rect(x0 + 2, top + 4, x1 - 2, top + 10, c)
        v.rect(cx - 1, top, cx + 1, top + 4, c)
        tip = top - 1
    elif kind == "ring":
        v.rect(cx - sw - 1, top, cx + sw + 1, base, c)
        for ry in (top + (base - top) // 4, top + (base - top) // 2):
            v.ellipse(cx, ry, w // 2 + 3, 1, c)
        v.ellipse(cx, top, sw + 2, 2, c)
        tip = top - 3
    else:
        v.rect(cx - max(1, sw // 2), top, cx + max(1, sw // 2), base, c)
        v.ellipse(cx, top, w // 2 + 3, 2, c)
        v.ellipse(cx, top - 2, w // 4 + 1, 2, c)
        tip = top - 5
    if lights:
        for y in range(top + 8, base - 6, 5):
            for x in range(cx - w // 2 + 2, cx + w // 2 - 1, 3):
                if 0 <= x < 160 and v.a[y, x] == c and rnd.random() < 0.1 and not DAY:
                    v.px(x, y, rnd.choice((YELLOW, YELLOW, LCYAN)))
        v.px(cx, tip, LRED)


def far_towers(p, seed=1501, horizon=HORIZON, gap=None):
    """The skyline behind everything, calm and flat like the author's
    background picture but tall and alien: a far row of towers in one tone
    of the city's glow, and a few tall dark ones in front of it with only
    a handful of lights. gap is accepted for compatibility and ignored."""
    v = p.vis
    rnd = random.Random(seed)
    base = horizon
    far_c, near_c = (LGREY, CYAN) if DAY else (MAGENTA, BLACK)
    x = rnd.randint(-8, 0)
    while x < 160:
        w = rnd.randint(8, 16)
        alien_tower(v, x, x + w, rnd.randint(38, 62), base, far_c, rnd)
        x += w + rnd.randint(-2, 3)
    x = rnd.randint(-6, 8)
    while x < 165:
        w = rnd.randint(7, 14)
        x0, x1 = x, x + w
        alien_tower(v, x0, x1, rnd.randint(10, 42), base, near_c, rnd, lights=True)
        if DAY:
            # glass: a light edge and rows of windows catching the sun
            shape = v.a.copy()
            for yy in range(0, base):
                for xx in range(max(0, x0), min(160, x1 + 4)):
                    if shape[yy, xx] == near_c:
                        left = xx == 0 or shape[yy, xx - 1] != near_c
                        if left:
                            v.px(xx, yy, LCYAN)
                        elif yy % 4 == 0 and xx % 3 == 1:
                            v.px(xx, yy, BLUE)
        x += w + rnd.randint(10, 24)


def skyway(v, y, seed=1502):
    """A glass tube high up across the whole screen."""
    v.hline(0, 159, y, LCYAN)
    v.hline(0, 159, y + 3, CYAN)
    for x in range(0, 160, 10):
        v.vline(x, y, y + 3, LBLUE)


# ---------------------------------------------------------------------------
# Buildings along the promenade
# ---------------------------------------------------------------------------

LIGHT = {DGREY: LGREY, BLUE: LBLUE, BROWN: YELLOW, CYAN: LCYAN, MAGENTA: LMAGENTA,
         BLACK: DGREY, GREEN: LGREEN, RED: LRED, LGREY: WHITE, LCYAN: WHITE}


def awning(v, x0, x1, y, c1, c2):
    """A striped awning with a scalloped edge."""
    for x in range(x0, x1 + 1):
        c = c1 if ((x - x0) // 3) % 2 == 0 else c2
        v.vline(x, y, y + 4, c)
        if (x - x0) % 3 == 1:
            v.px(x, y + 5, c)
    v.hline(x0, x1, y - 1, BLACK)


def building(p, x0, x1, top, colour=DGREY, seed=0, horizon=HORIZON, door=None,
             windows=True, pri=None, style="plain", awning_c=(LRED, WHITE)):
    """A building on the back of the promenade. style: "plain" (rows of
    windows), "round" (a rounded top), "glass" (a glass front), "shop" (a
    shop on the ground floor: an awning over a lit display window)."""
    v, pr = p.vis, p.pri
    rnd = random.Random(seed or x0 * 13 + top)
    light = LIGHT[colour]
    if style == "round":
        cx, rx = (x0 + x1) // 2, (x1 - x0) // 2
        v.ellipse(cx, top + 2, rx, 6, colour)
        v.ellipse(cx, top + 2, rx, 6, colour)
        for xx in range(x0, x1 + 1):
            d = min(1.0, abs(xx - cx) / max(1, rx))
            yy = round(top + 2 - 6 * (1 - d * d) ** 0.5)
            v.px(xx, yy, BLACK)
            v.px(xx, yy + 1, light)
    v.rect(x0, top, x1, horizon, colour)
    v.vline(x0, top, horizon, BLACK)
    v.vline(x1, top, horizon, BLACK)
    if style != "round":
        v.hline(x0, x1, top, BLACK)
        v.hline(x0, x1, top + 1, light)
    v.vline(x0 + 1, top + 1, horizon - 1, light)
    ground = horizon - (16 if style == "shop" else 10)
    if style == "glass":
        for wy in range(top + 3, ground - 1):
            for wx in range(x0 + 2, x1 - 1):
                if (wx - x0) % 6 == 0 or (wy - top) % 7 == 0:
                    v.px(wx, wy, colour)
                else:
                    v.px(wx, wy, CYAN if (wx + wy) % 9 else WHITE)
                    if rnd.random() < 0.05:
                        v.px(wx, wy, YELLOW)
    elif windows:
        for wy in range(top + 5, ground - 4, 6):
            for wx in range(x0 + 3, x1 - 3, 5):
                lit = rnd.random() < 0.6
                if style == "round":
                    v.rect(wx, wy, wx + 2, wy + 3, YELLOW if lit else BLACK)
                    v.px(wx + 1, wy, colour)
                else:
                    v.rect(wx, wy, wx + 2, wy + 3, YELLOW if lit else BLACK)
                if lit and rnd.random() < 0.3:
                    v.px(wx + 1, wy + 1, rnd.choice((LMAGENTA, LCYAN, WHITE)))
    if style == "shop":
        awning(v, x0 + 1, x1 - 1, ground - 2, *awning_c)
        v.rect(x0 + 3, ground + 4, x1 - 3, horizon - 2, BLACK)
        v.rect(x0 + 4, ground + 5, x1 - 4, horizon - 3, LCYAN)
        for k in range(x0 + 6, x1 - 5, 5):
            v.rect(k, horizon - 7, k + 2, horizon - 3, rnd.choice((LMAGENTA, YELLOW, LRED,
                                                                   LGREEN)))
        v.line(x0 + 5, ground + 6, x0 + 9, ground + 10, WHITE)
    if door:
        dx = door
        v.rect(dx, horizon - 10, dx + 6, horizon, BLACK)
        v.rect(dx + 1, horizon - 9, dx + 5, horizon - 1, LCYAN)
        v.vline(dx + 3, horizon - 9, horizon - 1, CYAN)
        v.hline(dx, dx + 6, horizon - 11, LGREY)
    if pri is not None:
        pr.rect(x0, top, x1, horizon, pri)


def avenue(p, x0, x1, horizon=HORIZON, label=None, label_c=None, bend=1):
    """A lane leading away between two buildings, winding off towards the
    towers between low jungle hedges (the author wanted the roads to wind
    more). bend: 1 or -1, which way it swings first."""
    v = p.vis
    mid = (x0 + x1) // 2
    top = horizon - 20
    # the ground between the buildings: purple moss and hedges
    g1, g2 = (GREEN, LGREEN) if DAY and not JUNGLE else (MAGENTA, BLUE)
    v.rect(x0, top, x1, BACK_WALK - 1, g1)
    for y in range(top, BACK_WALK):
        for x in range(x0, x1 + 1):
            if dith(x, y, 0.3):
                v.px(x, y, g2)
    rows = []
    for y in range(top, BACK_WALK):
        t = (y - top) / (BACK_WALK - 1 - top)            # 0 far, 1 near
        cx = mid + bend * 9 * math.sin(3.4 * (1 - t)) * (1 - t) ** 0.6
        hw = 1.5 + ((x1 - x0) / 2 - 1.5) * t ** 1.4
        rows.append((y, cx, hw))
    # the hedges along the lane
    for y, cx, hw in rows:
        for side in (-1, 1):
            e = round(cx + side * (hw + 1))
            for k in range(1, 3 + round(2 * (y - top) / 20)):
                if x0 <= e + side * k <= x1:
                    if JUNGLE:
                        c = (CYAN, GREEN, LGREEN, GREEN, BLACK)[(y * 3 + k * 5 + x0) % 5]
                    else:
                        c = GREEN if (y + k) % 3 else LGREEN
                    v.px(e + side * k, y, c)
    # the lane itself
    for y, cx, hw in rows:
        xa, xb = round(cx - hw), round(cx + hw)
        v.hline(max(x0, xa), min(x1, xb), y, LGREY)
        if (y - top) % 4 == 0:
            v.hline(max(x0, xa + 1), min(x1, xb - 1), y, DGREY)
        if (y - top) % 6 < 3:
            v.px(round(cx), y, LCYAN)
        v.px(xa, y, BLACK)
        v.px(xb, y, BLACK)
    # little glowing bollards along it
    for y, cx, hw in rows[4::7]:
        for side in (-1, 1):
            x = round(cx + side * (hw + 2))
            if x0 <= x <= x1:
                v.px(x, y - 1, LCYAN)
                v.px(x, y, DGREY)
    if label:
        w = len(label) * 4 - 1
        text(v, mid - w // 2, horizon - 26, label, label_c or (BLUE if DAY else YELLOW))


# ---------------------------------------------------------------------------
# The promenade, the planters and the lamps
# ---------------------------------------------------------------------------

def plant_tuft(v, x, y, rnd, big=False):
    """Some jungle plants in a planter: fronds, moss, a glowing mushroom."""
    c, rib = rnd.choice(PLANT_COLOURS)
    n = rnd.randint(4, 8) if big else rnd.randint(3, 5)
    for side in (-1, 1):
        for k in range(2):
            frond(v, x, y - k * 2, side, n - k * 2, c, rib)
    v.vline(x, y - 2, y, BLACK)
    if rnd.random() < 0.3:
        # a little glowing mushroom
        v.vline(x + 2, y - 3, y, WHITE)
        v.hline(x, x + 4, y - 4, LMAGENTA)
        v.hline(x + 1, x + 3, y - 5, LMAGENTA)
        v.px(x + 2, y - 5, WHITE)


def planter(p, x0, x1, top, bottom, seed, pri=None, tall=False):
    """A stone planter box full of jungle plants (purple moss, fronds, pink
    glowing mushrooms, now and then a little tree-mushroom)."""
    v, pr = p.vis, p.pri
    rnd = random.Random(seed)
    before = v.a.copy()
    v.rect(x0, top, x1, bottom, LGREY)
    v.hline(x0, x1, top, WHITE)
    v.frame(x0, top, x1, bottom, BLACK)
    for x in range(x0 + 4, x1 - 2, 8):
        v.vline(x, top + 1, bottom - 1, DGREY)
    moss, moss2 = (GREEN, LGREEN) if DAY and not JUNGLE else (MAGENTA, LMAGENTA)
    v.rect(x0 + 1, top - 2, x1 - 1, top - 1, moss)          # the moss
    for x in range(x0 + 1, x1):
        if dith(x, top - 2, 0.5):
            v.px(x, top - 2, moss2)
    for x in range(x0 + 2, x1 - 1, rnd.randint(4, 6)):
        plant_tuft(v, x, top - 2, rnd, big=tall)
    if tall and x1 - x0 > 16:
        # a little tree-mushroom with a glowing fan
        cx = (x0 + x1) // 2 + rnd.randint(-4, 4)
        t = top - 22
        v.vline(cx, t + 3, top - 2, BLUE)
        v.vline(cx + 1, t + 3, top - 2, LBLUE)
        v.poly([(cx - 7, t), (cx + 8, t), (cx + 1, t + 5)], CYAN)
        for i in range(-7, 9, 2):
            v.line(cx + 1, t + 5, cx + i, t, LCYAN)
        v.hline(cx - 8, cx + 9, t - 1, GREEN)
        v.hline(cx - 6, cx + 7, t - 2, LGREEN)
    if pri is not None:
        # only where something was drawn, so Stanley isn't hidden behind air
        pr.a[v.a != before] = pri


def promenade(p, seed=1503, horizon=HORIZON, calm=False):
    """The pedestrian promenade: big square tiles with coloured inlays
    (calm: plain tiles, no inlays or specks)."""
    v, pr = p.vis, p.pri
    rnd = random.Random(seed)
    v.rect(0, horizon + 1, 159, 167, LGREY)
    for y in range(horizon + 1, 168):
        row = y - horizon - 1
        if row % 9 == 0:
            v.hline(0, 159, y, DGREY)
        for x in range(0, 160, 12):
            v.px(x + (row // 9) % 2 * 6, y, DGREY)
    for y in range(horizon + 5, 160, 18):
        if not calm:
            v.hline(0, 159, y, LCYAN if (y // 18) % 2 else LMAGENTA)
    for _ in range(0 if calm else 25):
        v.px(rnd.randint(0, 159), rnd.randint(horizon + 2, 158), rnd.choice((DGREY, WHITE)))
    for y in range(horizon + 1, 168):
        pr.hline(0, 159, y, band(y))


def street(p, seed=1503, horizon=HORIZON):
    """(The old name.) The promenade."""
    promenade(p, seed, horizon)


def hedge(p, x0, x1, top, seed):
    """A big raised planter along the back: a stone kerb with lush jungle
    plants growing over it, purple moss, teal fronds, pink flowers and
    glowing mushrooms, now and then a little tree-mushroom."""
    if JUNGLE:
        return jungle_hedge(p, x0, x1, top, seed)
    v, pr = p.vis, p.pri
    rnd = random.Random(seed)
    # the mass of leaves
    for x in range(x0, x1 + 1):
        t = top + round(3 * math.sin((x + seed) / 3.0) + 2 * math.sin(x / 1.7))
        for y in range(max(0, t), HEDGE_KERB):
            depth = (y - t) / max(1, HEDGE_KERB - t)
            if DAY:
                v.px(x, y, LGREEN if depth < 0.25 or dith(x, y, 0.3 - 0.3 * depth)
                     else GREEN)
            elif dith(x, y, 0.75 - 0.4 * depth):
                v.px(x, y, GREEN if depth < 0.6 else MAGENTA)
            else:
                v.px(x, y, LGREEN if depth < 0.3 else (BLUE if depth > 0.6 else GREEN))
        v.px(x, t, LGREEN)
    for _ in range((x1 - x0) // 2):
        x = rnd.randint(x0, x1)
        y = rnd.randint(top + 2, HEDGE_KERB - 3)
        k = rnd.random()
        if k < 0.35:
            c, rib = rnd.choice(PLANT_COLOURS)
            frond(v, x, y, rnd.choice((-1, 1)), rnd.randint(3, 6), c, rib)
        elif k < 0.65:
            v.px(x, y, LMAGENTA)
            v.px(x + 1, y, LMAGENTA)
            v.px(x, y - 1, WHITE)
        elif k < 0.75:
            v.vline(x, y - 2, y, WHITE)
            v.hline(x - 1, x + 1, y - 3, LMAGENTA)
    if x1 - x0 > 20 and rnd.random() < 0.6:
        cx = rnd.randint(x0 + 8, x1 - 8)
        t = top - 18
        v.vline(cx, t + 4, top + 2, BLUE)
        v.vline(cx + 1, t + 4, top + 2, LBLUE)
        v.poly([(cx - 8, t), (cx + 9, t), (cx + 1, t + 6)], CYAN)
        for i in range(-8, 10, 2):
            v.line(cx + 1, t + 6, cx + i, t, LCYAN)
        v.hline(cx - 9, cx + 10, t - 1, GREEN)
        v.hline(cx - 7, cx + 8, t - 2, LGREEN)
        v.px(cx - 3, t - 3, LGREEN)
    # the stone kerb in front
    v.rect(x0, HEDGE_KERB, x1, BACK_WALK - 1, LGREY)
    v.hline(x0, x1, HEDGE_KERB, WHITE)
    v.hline(x0, x1, BACK_WALK - 1, BLACK)
    for x in range(x0 + 5, x1, 10):
        v.vline(x, HEDGE_KERB + 1, BACK_WALK - 2, DGREY)
    v.vline(x0, HEDGE_KERB, BACK_WALK - 1, BLACK)
    v.vline(x1, HEDGE_KERB, BACK_WALK - 1, BLACK)


def glow_shroom(v, x, y, r=1):
    """A little glowing pink mushroom with white spots, as in the jungle."""
    v.vline(x, y - r - 1, y, WHITE)
    w = r + 1
    v.hline(x - w, x + w, y - r - 2, LMAGENTA)
    v.hline(x - w + 1, x + w - 1, y - r - 3, LMAGENTA)
    v.px(x - 1, y - r - 3, WHITE)
    v.px(x + 1, y - r - 2, WHITE)


def leaf_mass(p, x0, x1, top, bottom, seed, trees=True, moss=True):
    """A mound of jungle leaves from top down to bottom: dark leaves (black
    gaps, green and light-green tips, blue in the shade), purple moss at
    the foot, teal and orange fronds hanging over, pink glowing mushrooms,
    and (trees) tree-mushrooms with turquoise glowing gill fans rising out
    of it."""
    v = p.vis
    rnd = random.Random(seed)
    for x in range(x0, x1 + 1):
        t = top + round(3 * math.sin((x + seed) / 3.0) + 2 * math.sin(x / 1.7))
        for y in range(max(0, t), bottom):
            depth = (y - t) / max(1, bottom - t)
            if moss and depth > 0.78:
                v.px(x, y, LMAGENTA if dith(x, y, 0.3) else MAGENTA)
            elif dith(x, y, 0.22 + 0.25 * depth):
                v.px(x, y, BLACK)
            elif depth < 0.2:
                v.px(x, y, LGREEN if dith(x + 1, y, 0.5) else GREEN)
            else:
                v.px(x, y, BLUE if depth > 0.55 and dith(x, y + 1, 0.5) else GREEN)
        v.px(x, t, BLACK)
        if t + 1 < bottom:
            v.px(x, t + 1, LGREEN)
    n = (x1 - x0) // 22 if trees else 0
    for i in range(n):
        if n > 1:
            cx = x0 + 10 + (i * (x1 - x0 - 20)) // (n - 1) + rnd.randint(-3, 3)
        else:
            cx = (x0 + x1) // 2 + rnd.randint(-4, 4)
        rx = rnd.randint(7, 10)
        tree_mushroom(p, cx, top - rnd.randint(14, 22), rx, top + 4, 1)
    for _ in range((x1 - x0) * 2 // 3):
        x = rnd.randint(x0, x1)
        y = rnd.randint(top + 2, bottom - 3)
        k = rnd.random()
        if k < 0.5:
            c, rib = rnd.choice(((CYAN, LCYAN), (CYAN, LCYAN), (LCYAN, WHITE),
                                 (BROWN, YELLOW)))
            frond(v, x, y, rnd.choice((-1, 1)), rnd.randint(3, 6), c, rib)
        elif k < 0.7:
            glow_shroom(v, x, y)
    for x in range(x0 + 3, x1 - 2, rnd.randint(9, 13)):
        glow_shroom(v, x, bottom - 1, rnd.randint(0, 1))


def jungle_hedge(p, x0, x1, top, seed):
    """The jungle version of hedge(): leaf_mass() on a stone kerb."""
    v = p.vis
    leaf_mass(p, x0, x1, top, HEDGE_KERB, seed)
    # the stone kerb in front
    v.rect(x0, HEDGE_KERB, x1, BACK_WALK - 1, LGREY)
    v.hline(x0, x1, HEDGE_KERB, WHITE)
    v.hline(x0, x1, BACK_WALK - 1, BLACK)
    for x in range(x0 + 5, x1, 10):
        v.vline(x, HEDGE_KERB + 1, BACK_WALK - 2, DGREY)
    v.vline(x0, HEDGE_KERB, BACK_WALK - 1, BLACK)
    v.vline(x1, HEDGE_KERB, BACK_WALK - 1, BLACK)


def back_planters(p, gaps=(), seed=1506, horizon=HORIZON):
    """Hedges in raised planters along the back of the promenade, in front
    of the buildings, with gaps for the avenues."""
    x = 0
    for g0, g1 in sorted(gaps) + [(170, 170)]:
        if g0 - 2 > x:
            hedge(p, x, min(159, g0 - 2), horizon - 6 + (x % 5), seed + x)
        x = g1 + 2


def front_planters(p, gaps=(), seed=1507, trail=None):
    """The row of planters in the foreground (Stanley walks behind them), with
    gaps where a way leads down. trail: a gap where the jungle trail goes
    down (drawn as grey stones instead of tiles)."""
    v = p.vis
    rnd = random.Random(seed)
    x = -3
    while x < 160:
        w = rnd.randint(18, 30)
        x1 = min(162, x + w)
        clash = [g for g in gaps if not (x1 < g[0] - 1 or x > g[1] + 1)]
        if clash:
            g0, g1 = clash[0]
            if x < g0 - 6:
                planter(p, max(0, x), g0 - 2, FRONT_BOX, 167, seed + x, pri=15,
                        tall=rnd.random() < 0.2)
            x = g1 + 2
            continue
        planter(p, max(0, x), min(159, x1), FRONT_BOX, 167, seed + x, pri=15,
                tall=rnd.random() < 0.2)
        x = x1 + rnd.randint(2, 4)
    if trail:
        t0, t1 = trail
        v.rect(t0, FRONT_BOX - 1, t1, 167, DGREY)
        for _ in range(12):
            v.px(rnd.randint(t0, t1), rnd.randint(FRONT_BOX, 167), rnd.choice((LGREY, MAGENTA)))
        v.vline(t0 - 1, FRONT_BOX - 1, 167, BLACK)
        v.vline(t1 + 1, FRONT_BOX - 1, 167, BLACK)


def jungle_edge(p, gap=None, seed=1504):
    """(The old name.) Front planters with the jungle trail going down."""
    front_planters(p, gaps=[gap] if gap else [], seed=seed, trail=gap)


def lamp(p, x, base):
    """A futuristic street lamp: a slim curved post with a glowing globe."""
    v, pr = p.vis, p.pri
    top = base - 30
    before = v.a.copy()
    v.vline(x, top + 4, base, DGREY)
    v.vline(x + 1, top + 4, base, BLACK)
    v.line(x, top + 4, x + 4, top, DGREY)
    v.ellipse(x + 5, top, 2, 2, LCYAN)
    v.px(x + 5, top - 1, WHITE)
    v.hline(x - 1, x + 2, base, BLACK)
    # only where something was drawn (a whole rectangle hid Stanley behind
    # thin air), and a footprint so he walks round the post
    pr.a[v.a != before] = band(base)
    pr.hline(x - 1, x + 2, base, 0)


def bench(p, x, base):
    v, pr = p.vis, p.pri
    v.rect(x, base - 5, x + 12, base - 4, BROWN)
    v.hline(x, x + 12, base - 6, YELLOW)
    v.rect(x, base - 9, x + 12, base - 8, BROWN)
    v.vline(x + 1, base - 3, base, BLACK)
    v.vline(x + 11, base - 3, base, BLACK)
    for y in range(base - 9, base + 1):
        for xx in range(x, x + 13):
            if v.a[y, xx] in (BROWN, YELLOW, BLACK):
                pr.a[y, xx] = band(base)
    pr.hline(x, x + 12, base, 0)


def alley_entrance(p, side, width=30, horizon=HORIZON, glow=LGREEN):
    """Where the row of buildings stops (like beside Lefty's in LSL1): a
    side alley going back between this street and the next block. The far
    building's side wall recedes into it, a fence closes it off at the
    back, rubbish bins stand by the fence. The promenade just carries on
    to the edge of the screen: walking on takes Stanley into the alley."""
    v, pr = p.vis, p.pri
    near_x = 0 if side == "left" else 159          # the near corner of the wall
    far_x = width - 10 if side == "left" else 159 - width + 10
    edge_x = width if side == "left" else 159 - width
    lo, hi = sorted((near_x, edge_x))
    fence_top, fence_foot = horizon - 26, horizon - 4
    # the alley floor, wet and dark, running back to the fence
    v.poly([(far_x, fence_foot), (edge_x, fence_foot), (edge_x, BACK_WALK - 1),
            (near_x, BACK_WALK - 1)], DGREY)
    for y in range(fence_foot + 3, BACK_WALK - 1, 5):
        v.hline(lo, hi, y, BLACK)
    # the fence at the back, the city's towers above it
    for x in range(min(far_x, edge_x), max(far_x, edge_x) + 1):
        v.vline(x, fence_top, fence_foot, BROWN if x % 3 else BLACK)
    v.hline(min(far_x, edge_x), max(far_x, edge_x), fence_top + 3, BLACK)
    v.hline(min(far_x, edge_x), max(far_x, edge_x), fence_foot - 4, BLACK)
    # the side wall of the next building, receding to the fence
    top_near, top_far = 22, horizon - 44
    v.poly([(near_x, top_near), (far_x, top_far), (far_x, fence_foot),
            (near_x, BACK_WALK - 1)], BLUE)
    for k in range(0, 9):
        y0 = top_near + k * 12
        y1 = top_far + round(k * (fence_foot - top_far) / 9)
        if y0 < BACK_WALK - 6:
            v.line(near_x, y0, far_x, y1, BLACK)
    v.line(near_x, top_near, far_x, top_far, LBLUE)
    v.vline(far_x, top_far, fence_foot, BLACK)
    # a dim lamp over a back door, a drainpipe, rubbish bins by the fence
    dx = (near_x + far_x) // 2
    dy = horizon - 20
    v.rect(dx - 2, dy, dx + 2, dy + 16, BLACK)
    v.px(dx, dy - 2, glow)
    v.px(dx - 1, dy - 2, glow)
    for i, bx in enumerate((far_x + (4 if side == "left" else -8), far_x + (9 if side == "left" else -13))):
        if lo <= bx <= hi - 4 or lo <= bx + 4 <= hi:
            v.rect(bx, fence_foot - 6 + i, bx + 4, fence_foot + i, LGREY if i else DGREY)
            v.frame(bx, fence_foot - 6 + i, bx + 4, fence_foot + i, BLACK)
            v.hline(bx - 1, bx + 5, fence_foot - 7 + i, BLACK)
    v.px(far_x + (3 if side == "left" else -3), fence_foot - 1, glow)
    # the end of the building on the street side of the alley
    v.vline(edge_x, 30, BACK_WALK - 1, BLACK)
    for y in range(horizon + 1, BACK_WALK):
        for x in range(lo, hi + 1):
            pr.a[y, x] = band(y)


def kerb(p, x0, x1):
    """The low stone kerb along the back of the promenade, where there is
    no hedge: Stanley walks up to it, not over it."""
    v = p.vis
    v.rect(x0, HEDGE_KERB, x1, BACK_WALK - 1, LGREY)
    v.hline(x0, x1, HEDGE_KERB, WHITE)
    v.hline(x0, x1, BACK_WALK - 1, BLACK)
    for x in range(x0 + 5, x1, 10):
        v.vline(x, HEDGE_KERB + 1, BACK_WALK - 2, DGREY)


def solid_pixels(p, before, base, footprint=None):
    """Give everything drawn since 'before' the priority of its base line,
    and lay a priority-0 footprint (x0, x1) on the base line."""
    p.pri.a[p.vis.a != before] = band(base)
    if footprint:
        p.pri.hline(footprint[0], footprint[1], base, 0)


def tree_tub(p, cx, base, seed=0, size=1.0, pri=None, solid=True):
    """An alien street tree in a round white tub: a twisted blue trunk and
    a round crown of jungle leaves with glowing pink fruit."""
    v = p.vis
    rnd = random.Random(seed or cx * 7 + base)
    before = v.a.copy()
    if JUNGLE:
        # a young tree-mushroom: a dark leafy cap over a glowing fan
        rx = round(10 * size)
        tree_mushroom(p, cx, base - 6 - round(24 * size), rx, base - 6, 1)
        glow_shroom(v, cx - 3, base - 7)
        glow_shroom(v, cx + 3, base - 7, 0)
        v.rect(cx - 5, base - 6, cx + 5, base, WHITE)
        v.rect(cx - 4, base - 4, cx + 4, base, LGREY)
        v.frame(cx - 5, base - 6, cx + 5, base, BLACK)
        v.hline(cx - 4, cx + 4, base - 5, MAGENTA)
        if pri is not None:
            p.pri.a[v.a != before] = pri
        else:
            solid_pixels(p, before, base, (cx - 5, cx + 5) if solid else None)
        return
    h = round(26 * size)
    rx, ry = round(10 * size), round(8 * size)
    top = base - 6 - h
    for y in range(top + ry, base - 5):
        x = cx + round(1.5 * math.sin(y / 3))
        v.hline(x - 1, x, y, BLUE)
        v.px(x + 1, y, LBLUE)
    blobs = ((0, 0, 1.0), (-rx // 2, 2, 0.7), (rx // 2, 2, 0.7), (0, -ry // 2, 0.7))
    for dx, dy, r in blobs:
        v.ellipse(cx + dx, top + dy, round(rx * r) + 1, round(ry * r) + 1, BLACK)
    for dx, dy, r in blobs:
        v.ellipse(cx + dx, top + dy, round(rx * r), round(ry * r), GREEN)
    for _ in range(round(10 * size)):
        x = cx + rnd.randint(-rx + 2, rx - 2)
        y = top + rnd.randint(-ry + 2, ry - 2)
        if 0 <= x < 159 and 0 <= y < 168 and v.a[y, x] == GREEN:
            v.px(x, y, LGREEN)
            v.px(x + 1, y, LGREEN)
    for _ in range(3):
        x = cx + rnd.randint(-rx + 3, rx - 3)
        y = top + rnd.randint(-ry + 3, ry - 3)
        if 0 <= x < 160 and 0 <= y < 168 and v.a[y, x] in (GREEN, LGREEN):
            v.px(x, y, LMAGENTA)
    # the tub
    v.rect(cx - 5, base - 6, cx + 5, base, WHITE)
    v.rect(cx - 4, base - 4, cx + 4, base, LGREY)
    v.frame(cx - 5, base - 6, cx + 5, base, BLACK)
    v.hline(cx - 4, cx + 4, base - 5, MAGENTA)
    if pri is not None:
        p.pri.a[v.a != before] = pri
    else:
        solid_pixels(p, before, base, (cx - 5, cx + 5) if solid else None)


def fountain(p, cx, base):
    """A round fountain on the promenade: a wide stone basin of glowing
    water, a column with two alien bowls spilling into each other and a jet
    of water on top."""
    v = p.vis
    before = v.a.copy()
    wy = base - 6                                  # the water surface
    # the water in the basin, seen from a little above
    v.ellipse(cx, wy, 23, 5, BLACK)
    v.ellipse(cx, wy, 22, 4, WHITE)
    v.ellipse(cx, wy, 20, 3, CYAN)
    for x in range(cx - 16, cx + 17, 5):
        v.hline(x, x + 1, wy + (x % 2), LCYAN)
    # the column and the bowls
    v.rect(cx - 1, base - 30, cx + 1, wy, LBLUE)
    v.vline(cx + 1, base - 30, wy, BLUE)
    for y, r in ((base - 18, 9), (base - 28, 5)):
        v.ellipse(cx, y, r + 1, 3, BLACK)
        v.ellipse(cx, y, r, 2, WHITE)
        v.hline(cx - r + 1, cx + r - 1, y - 1, CYAN)
        v.hline(cx - r, cx + r, y + 2, BLUE)
        for sgn in (-1, 1):
            for k in range(1, 8 if r > 6 else 9):
                v.px(cx + sgn * (r + 1 + k // 3), y + 2 + k, LCYAN)
    # the jet on top
    v.vline(cx, base - 38, base - 31, LCYAN)
    for dx, dy in ((-2, -36), (2, -35), (-3, -33), (3, -32), (0, -39)):
        v.px(cx + dx, base + dy, WHITE)
    # the front of the basin
    v.rect(cx - 22, wy + 1, cx + 22, base, BLUE)
    v.hline(cx - 22, cx + 22, wy + 1, LBLUE)
    v.hline(cx - 22, cx + 22, base, BLACK)
    v.vline(cx - 22, wy, base, BLACK)
    v.vline(cx + 22, wy, base, BLACK)
    for x in range(cx - 16, cx + 17, 8):
        v.vline(x, wy + 2, base - 1, BLACK)
    solid_pixels(p, before, base)
    # a footprint all round the basin
    p.pri.hline(cx - 22, cx + 22, base, 0)
    p.pri.vline(cx - 22, wy - 4, base, 0)
    p.pri.vline(cx + 22, wy - 4, base, 0)
    p.pri.hline(cx - 18, cx + 18, wy - 4, 0)


def cafe_table(p, cx, base, c1=LRED, c2=WHITE):
    """A round café table under a striped parasol, with two chairs."""
    v = p.vis
    before = v.a.copy()
    v.vline(cx, base - 22, base, DGREY)
    for y in range(base - 24, base - 18):
        hw = (y - base + 25) * 2
        for x in range(cx - hw, cx + hw + 1):
            v.px(x, y, c1 if ((x - cx) // 3) % 2 == 0 else c2)
    v.hline(cx - 12, cx + 12, base - 18, BLACK)
    v.line(cx, base - 25, cx - 12, base - 19, BLACK)
    v.line(cx, base - 25, cx + 12, base - 19, BLACK)
    v.ellipse(cx, base - 8, 6, 1, WHITE)
    v.hline(cx - 6, cx + 6, base - 7, DGREY)
    v.vline(cx, base - 6, base, BLACK)
    v.hline(cx - 3, cx + 3, base, BLACK)
    for sgn in (-1, 1):
        x = cx + sgn * 9
        x2 = x + sgn * 3
        v.vline(x, base - 10, base, BLACK)
        v.vline(x2, base - 5, base, BLACK)
        v.hline(min(x, x2), max(x, x2), base - 5, c1)
        v.hline(min(x, x2), max(x, x2), base - 4, BLACK)
        v.vline(x, base - 10, base - 6, c1)
    v.vline(cx - 2, base - 11, base - 9, LCYAN)
    v.vline(cx + 3, base - 10, base - 9, YELLOW)
    solid_pixels(p, before, base, (cx - 12, cx + 12))


def statue(p, cx, base):
    """A statue of some alien hero on a pedestal: three eyes, six arms,
    pointing nobly at nothing."""
    v = p.vis
    before = v.a.copy()
    c = CYAN
    v.rect(cx - 3, base - 26, cx + 3, base - 11, c)
    v.ellipse(cx, base - 30, 4, 4, c)
    for i, ex in enumerate((-2, 0, 2)):
        v.px(cx + ex, base - 31 + (i == 1), BLACK)
    for k, (dx, dy) in enumerate(((-8, -6), (8, -8), (-7, -2), (7, 0), (-6, 2), (9, -14))):
        v.line(cx + (3 if dx > 0 else -3), base - 22 + k, cx + dx, base - 22 + k + dy, c)
    v.px(cx + 1, base - 23, LCYAN)
    v.rect(cx - 7, base - 10, cx + 7, base, LGREY)
    v.frame(cx - 7, base - 10, cx + 7, base, BLACK)
    v.hline(cx - 8, cx + 8, base - 10, WHITE)
    text(v, cx - 5, base - 7, "ZOG", DGREY)
    solid_pixels(p, before, base)


def railing(p, x0, x1, top=FRONT_BOX + 1):
    """A low glass railing in the foreground, with posts and a rail."""
    v = p.vis
    before = v.a.copy()
    for y in range(top, 168):
        for x in range(x0, x1 + 1):
            if (x + y) % 4 == 0:
                v.px(x, y, LCYAN)
    v.hline(x0, x1, top, WHITE)
    v.hline(x0, x1, top + 1, LGREY)
    for x in range(x0, x1 + 1, 12):
        v.rect(x, top, x + 1, 167, DGREY)
    p.pri.a[v.a != before] = 15


def flower_bed(p, x0, x1, seed):
    """A low bed of glowing jungle flowers in the foreground."""
    v = p.vis
    rnd = random.Random(seed)
    before = v.a.copy()
    v.rect(x0, FRONT_BOX + 3, x1, 167, MAGENTA)
    v.hline(x0, x1, FRONT_BOX + 2, BLACK)
    for x in range(x0 + 1, x1, 3):
        y = FRONT_BOX + 3 + rnd.randint(0, 3)
        frond(v, x, y + 3, rnd.choice((-1, 1)), 3, GREEN, LGREEN)
        c = rnd.choice((LMAGENTA, YELLOW, LCYAN, WHITE))
        v.px(x, y, c)
        v.px(x, y - 1, LGREEN)
    p.pri.a[v.a != before] = 15


def walls(p, left=True, right=True, horizon=HORIZON):
    """Priority-0 lines keeping Stanley on the promenade: at the back, at the
    front, and at the sides where there is no exit."""
    pr = p.pri
    pr.hline(0, 159, BACK_WALK - 1, 0)
    pr.hline(0, 159, FRONT_WALK + 1, 0)
    if left:
        pr.vline(1, BACK_WALK - 1, FRONT_WALK + 1, 0)
    if right:
        pr.vline(158, BACK_WALK - 1, FRONT_WALK + 1, 0)


def open_back(p, x0, x1):
    """An opening in the back line, for an avenue leading away."""
    for x in range(x0, x1 + 1):
        for y in range(HORIZON + 1, BACK_WALK):
            p.pri.px(x, y, band(y))
    # side walls, so Stanley can't slip behind the back line
    p.pri.vline(x0 - 1, HORIZON + 1, BACK_WALK - 1, 0)
    p.pri.vline(x1 + 1, HORIZON + 1, BACK_WALK - 1, 0)


def open_front(p, x0, x1):
    for x in range(x0, x1 + 1):
        for y in range(FRONT_WALK + 1, 168):
            p.pri.px(x, y, band(y))
    p.pri.vline(x0 - 1, FRONT_WALK + 1, 167, 0)
    p.pri.vline(x1 + 1, FRONT_WALK + 1, 167, 0)


def frame(v, seed=1509):
    rnd = random.Random(seed)
    for x in range(160):
        v.vline(x, 0, rnd.randint(0, 1), BLACK)
        v.vline(x, 166 + rnd.randint(0, 1), 167, BLACK)
