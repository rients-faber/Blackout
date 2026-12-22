"""GGW 3's own title screen (v0.44; ON since the author approved it).

The series logo (GALAXY in gold, GONE WRONG in red, knocked out of line)
over a letter floating in space: an airmail envelope with a postage stamp
that carries the 3, cancelled by wavy lines, and PIDGE (COURIER 4471)
holding it out. The subtitle is a red rubber stamp, RETURN TO SENDER,
slammed onto the envelope by logic 1 (view 39), so it is not in the
picture itself; title_pic(stamped=True) bakes it in for a preview.

Everything on the envelope is drawn flat and then sheared (a row down
every SLOPE pixels), so the lettering stays crisp; the rubber stamp climbs
the other way, every letter at its own height.

View 39 (written by title.build): 0 the rubber stamp, 1 PIDGE's antenna
light, 2 her thruster, 3 her eyes shut, 4 the Rust in Peace at half size.
spots() gives the bottom-left corners logic 1 uses.
"""

import random

from agi import *
import title

ON = True

ENV_W, ENV_H = 128, 68            # the envelope, flat
ENV_X, ENV_Y = 6, 88              # its top-left corner on the picture
SLOPE = 16                        # the envelope drops a row every 16 px
POST = (91, 9, 123, 58)           # the postage stamp on the envelope (flat)
RUB_W, RUB_H = 74, 46             # the rubber stamp, flat
RUB_RISE = 7                      # it climbs a row every 7 px
RUB_AT = (7, 18)                  # its top-left on the envelope (flat)
PIDGE = (147, 130)                # the middle of her head
TRANSPARENT = 255

THREE = [".########.",          # the 3 of the postage stamp, 2 x 2.5 a cell
         "##########",
         "##......##",
         "........##",
         "........##",
         ".......##.",
         "...#####..",
         "...#####..",
         ".......##.",
         "........##",
         "........##",
         "##......##",
         "##########",
         ".########."]
title.FONT.setdefault("D", ["11110", "10001", "10001", "10001", "10001", "10001", "11110"])


# ---------------------------------------------------------------- space

def space(v):
    """A calm sky: mostly faint stars, a handful of bright ones, four
    sparkles and the series' little ringed planet low on the left."""
    rnd = random.Random(33)
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(70):
        x, y = rnd.randrange(160), rnd.randrange(168)
        v.px(x, y, rnd.choice([DGREY, DGREY, DGREY, LGREY, LGREY, WHITE, LCYAN]))
    for x, y in ((8, 52), (3, 100), (60, 163), (156, 110)):
        v.px(x, y, WHITE)
        for d in (-1, 1):
            v.px(x + d, y, LGREY)
            v.px(x, y + d, LGREY)
    title.planet(v, 144, 90, 6, ring=True)


def logo(v):
    galaxy = title.word_masks("GALAXY", 4.0, 5.0, 12, 22)
    title.draw_extruded(v, galaxy, 6, YELLOW, BROWN, WHITE, YELLOW, dx=0.7, dy=0.8)
    wobble = [(0, 0), (-2, 0), (1, 0), (0, 0), (0, 0), (2, 0), (-1, 0), (3, 0),
              (0, 0), (-2, 0)]
    gone = title.word_masks("GONE WRONG", 2.6, 3.4, 4, 62, wobble)
    title.draw_extruded(v, gone, 3, LRED, RED, YELLOW, LRED, dx=0.7, dy=0.8)


# ------------------------------------------------------------- envelope

def _postage(e):
    """The postage stamp: a perforated white edge, a blue field, the 3."""
    x1, y1, x2, y2 = POST
    e.rect(x1, y1, x2, y2, WHITE)
    for x in range(x1, x2 + 1):                      # perforations
        if (x - x1) % 2 == 0:
            e.px(x, y1, LGREY)
            e.px(x, y2, LGREY)
    for y in range(y1, y2 + 1):
        if (y - y1) % 3 == 0:
            e.px(x1, y, LGREY)
            e.px(x2, y, LGREY)
    fx1, fy1, fx2, fy2 = x1 + 2, y1 + 3, x2 - 2, y2 - 3
    e.rect(fx1, fy1, fx2, fy2, BLUE)
    e.frame(fx1, fy1, fx2, fy2, BLACK)
    for x, y in ((fx1 + 3, fy1 + 4), (fx2 - 3, fy2 - 5), (fx2 - 4, fy1 + 7),
                 (fx1 + 4, fy2 - 3)):
        e.px(x, y, LCYAN)
    gx0 = (fx1 + fx2 + 1) // 2 - 11
    gy0 = (fy1 + fy2 + 1) // 2 - 19
    three = {(gx0 + x, gy0 + y) for y in range(35) for x in range(20)
             if THREE[int(y / 2.5)][x // 2] == "#"}
    title.draw_extruded(e, [three], 2, YELLOW, BROWN, WHITE, YELLOW, dx=0.7, dy=0.8)


def _waves(e):
    """The cancellation: four wavy lines running onto the postage stamp."""
    x1, y1 = POST[0], POST[1]
    for k in range(4):
        y = y1 + 6 + 8 * k
        for x in range(x1 - 12, x1 + 5):
            e.px(x, y + (1, 0, -1, 0)[(x // 2) % 4], BLACK)


def envelope_layer():
    e = Layer(WHITE)
    e.a[:] = TRANSPARENT
    e.rect(0, 0, ENV_W - 1, ENV_H - 1, WHITE)
    for y in range(ENV_H):                           # the airmail border
        for x in range(ENV_W):
            if x < 3 or x >= ENV_W - 3 or y < 4 or y >= ENV_H - 4:
                e.px(x, y, (RED, WHITE, BLUE, WHITE)[((x * 2 + y) // 6) % 4])
    _waves(e)
    _postage(e)
    return e


def _rubber_parts():
    """The flat stamp as (x, y, shift-key) pixels: the frame steps every
    RUB_RISE pixels, every letter keeps its own height, so no letter is
    cut in two by a step."""
    w, h = RUB_W, RUB_H
    pts = []
    for x in range(w):
        for y in (0, 1, h - 2, h - 1):
            pts.append((x, y, x))
        if 3 <= x <= w - 4:
            pts.append((x, 4, x))
            pts.append((x, h - 5, x))
    for y in range(h):
        for x in (0, w - 1):
            pts.append((x, y, x))
        if 4 <= y <= h - 5:
            pts.append((3, y, 3))
            pts.append((w - 4, y, w - 4))
    for i, word in enumerate(("RETURN TO", "SENDER")):
        x0 = (w - (7 * len(word) - 1)) // 2
        for k, ch in enumerate(word):                # bold: strokes 2 wide
            for gy, row in enumerate(title.FONT[ch]):
                for gx, bit in enumerate(row):
                    if bit == "1":
                        for dx in (0, 1):
                            for dy in (0, 1):
                                pts.append((x0 + 7 * k + gx + dx,
                                            8 + 16 * i + 2 * gy + dy,
                                            x0 + 7 * k + 3))
    return pts


def rubber_sheared():
    """The rubber stamp as it lands: climbing to the right. A 2-d list
    with None where nothing is printed."""
    rise = (RUB_W - 1) // RUB_RISE
    out = [[None] * RUB_W for _ in range(RUB_H + rise)]
    for x, y, key in _rubber_parts():
        out[y + rise - key // RUB_RISE][x] = RED
    return out


def rubber_spot():
    """Where the sheared stamp's top-left corner goes on the picture."""
    u, w = RUB_AT
    rise = (RUB_W - 1) // RUB_RISE
    return ENV_X + u, ENV_Y + w + u // SLOPE - rise


def rubber_cel():
    rows = rubber_sheared()
    cel = Cel.__new__(Cel)
    cel.pix = rows
    cel.w, cel.h = len(rows[0]), len(rows)
    return cel


def put_envelope(v):
    e = envelope_layer().a
    for y in range(ENV_H):
        for x in range(ENV_W):
            if e[y, x] != TRANSPARENT:
                v.px(ENV_X + x, ENV_Y + y + x // SLOPE, int(e[y, x]))
    # a thin shadow under the paper's bottom edge
    for x in range(ENV_W):
        v.px(ENV_X + x, ENV_Y + ENV_H + x // SLOPE, DGREY)


# ---------------------------------------------------------------- PIDGE

EYES = (-7, -4, 5, 5)             # PIDGE's eyes: a box round both, from her head's middle
LAMP = (-1, -26)                  # her antenna light (3 x 3)
JET = (-3, 26)                    # her thruster's glow (7 x 5)


def _eyes(v, cx, cy, shut=False):
    if shut:
        v.rect(cx + EYES[0], cy + EYES[1], cx + EYES[2], cy + EYES[3], BLUE)
        v.hline(cx - 7, cx - 2, cy + 2, BLACK)
        v.px(cx - 7, cy + 1, BLACK)
        v.px(cx - 2, cy + 1, BLACK)
        v.hline(cx + 2, cx + 5, cy + 3, BLACK)
        return
    v.rect(cx - 7, cy - 4, cx - 2, cy + 5, WHITE)                 # the big eye
    v.rect(cx - 7, cy - 1, cx - 5, cy + 4, BLACK)
    v.px(cx - 6, cy, WHITE)
    v.rect(cx + 2, cy - 1, cx + 5, cy + 5, WHITE)                 # the small one
    v.rect(cx + 2, cy + 1, cx + 3, cy + 4, BLACK)


def _lamp(v, cx, cy, k=0):
    x, y = cx + LAMP[0], cy + LAMP[1]
    v.rect(x, y, x + 2, y + 2, LRED if k == 0 else RED)
    if k == 0:
        v.px(x, y, WHITE)


def _jet(v, cx, cy, k=0):
    x, y = cx + JET[0], cy + JET[1]
    cols = (WHITE, LCYAN, LCYAN, CYAN, CYAN) if k == 0 else (LCYAN, LCYAN, CYAN, BLACK, BLACK)
    for i, c in enumerate(cols):
        v.hline(x, x + 6, y + i, BLACK)
        v.hline(x + (i + 1) // 2, x + 6 - (i + 1) // 2, y + i, c)


def pidge(v):
    """COURIER 4471 at about twice her size: blue head with a shine, one
    big eye and one small, an antenna, a grey half-sphere below with her
    thruster glowing, one thin arm on the envelope."""
    cx, cy = PIDGE
    by = cy + 16                                                  # the half-sphere
    for j in range(0, 9):
        half = round(7 * max(0.0, 1 - (j / 9.0) ** 2) ** 0.5)
        if half > 0:
            v.hline(cx - half, cx + half, by + j, LGREY if j < 5 else DGREY)
    v.hline(cx - 7, cx + 7, by + 2, DGREY)
    v.hline(cx - 5, cx - 2, by + 4, WHITE)
    _jet(v, cx, cy)
    v.ellipse(cx, cy, 9, 16, BLUE)                                # the head
    for y in range(cy - 11, cy - 3):                              # the shine
        v.px(cx - 6 + (1 if y < cy - 9 else 0), y, LBLUE)
    v.hline(cx - 5, cx - 2, cy - 12, LBLUE)
    v.hline(cx - 4, cx - 3, cy - 13, LBLUE)
    _eyes(v, cx, cy)
    v.vline(cx, cy - 23, cy - 17, DGREY)                          # the antenna
    _lamp(v, cx, cy)
    hand_y = ENV_Y + 42 + (ENV_W - 1) // SLOPE                    # the arm that holds
    v.line(cx - 9, cy + 6, ENV_X + ENV_W, hand_y, DGREY)
    v.line(cx - 9, cy + 7, ENV_X + ENV_W, hand_y + 1, DGREY)
    v.rect(ENV_X + ENV_W - 3, hand_y - 3, ENV_X + ENV_W - 1, hand_y + 3, DGREY)
    v.rect(ENV_X + ENV_W - 4, hand_y - 1, ENV_X + ENV_W - 4, hand_y + 1, WHITE)
    v.line(cx + 9, cy + 6, cx + 11, cy + 13, DGREY)               # the other arm
    v.rect(cx + 10, cy + 14, cx + 12, cy + 16, DGREY)
    v.px(cx + 11, cy + 16, BLACK)


# ---------------------------------------------------------------- build

def title_pic(stamped=False):
    p = Picture()
    v = p.vis
    space(v)
    logo(v)
    put_envelope(v)
    pidge(v)
    if stamped:
        x0, y0 = rubber_spot()
        for j, row in enumerate(rubber_sheared()):
            for i, c in enumerate(row):
                if c is not None:
                    v.px(x0 + i, y0 + j, c)
    return p


def _cel(draw, x1, y1, x2, y2):
    """A cel of the box (x1,y1)-(x2,y2), drawn on a transparent layer."""
    lay = Layer(WHITE)
    lay.a[:] = TRANSPARENT
    draw(lay)
    cel = Cel.__new__(Cel)
    cel.pix = [[None if c == TRANSPARENT else int(c) for c in row[x1:x2 + 1]]
               for row in lay.a[y1:y2 + 1]]
    cel.w, cel.h = x2 - x1 + 1, y2 - y1 + 1
    return cel


def small_ship():
    """The Rust in Peace at half size, flying to the right (2 cels)."""
    import fuzzbol
    cels = []
    for big in fuzzbol.view48()[0]:
        cel = Cel.__new__(Cel)
        cel.pix = [row[::2] for row in big.pix[::2]]
        cel.w, cel.h = len(cel.pix[0]), len(cel.pix)
        cels.append(cel)
    return cels


def spots():
    """Where logic 1 puts view 39's loops (bottom-left corners)."""
    cx, cy = PIDGE
    x0, y0 = rubber_spot()
    return {"stamp": (x0, y0 + len(rubber_sheared()) - 1),
            "lamp": (cx + LAMP[0], cy + LAMP[1] + 2),
            "jet": (cx + JET[0], cy + JET[1] + 4),
            "eyes": (cx + EYES[0], cy + EYES[3])}


def view_title():
    """View 39: 0 the rubber stamp, 1 PIDGE's antenna light (on, dim), 2
    her thruster (2 cels), 3 her eyes shut, 4 the little Rust in Peace."""
    cx, cy = PIDGE
    lamp = [_cel(lambda l, k=k: _lamp(l, cx, cy, k), cx + LAMP[0], cy + LAMP[1],
                 cx + LAMP[0] + 2, cy + LAMP[1] + 2) for k in (0, 1)]
    jet = [_cel(lambda l, k=k: _jet(l, cx, cy, k), cx + JET[0], cy + JET[1],
                cx + JET[0] + 6, cy + JET[1] + 4) for k in (0, 1)]
    eyes = [_cel(lambda l: _eyes(l, cx, cy, True), cx + EYES[0], cy + EYES[1],
                 cx + EYES[2], cy + EYES[3])]
    return build_view([[rubber_cel()], lamp, jet, eyes, small_ship()], "Title")
