"""Round 38 polish of the postal ship's rooms in the dark: the airlock (5),
the mail rooms (8, 10, 11) and the control room (12).

Called from decks.py behind ON (off until the author approves). Only the
visual layer changes: the priority and control layers stay those of v0.33.
- floors in one colour (the author on the decks: no stripes), a shadow
  under the back wall and the ceiling lights mirrored in the polish;
- light falling from the ceiling lights on the back wall;
- the pigeonholes filled with real post: standing letters, parcels, each
  room its own (Blistervale's postcards, Ploxx's red final warnings,
  Gibbonia empty: already delivered, a DELIVERED stamp on the wall).
"""
import random

from agi import *                                   # noqa: F401,F403
from postship import text

ON = True


def dith(x, y, f):
    m = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))
    return m[y % 4][x % 4] < f * 16


BY1, BY2 = 28, 122                  # the back wall's top and bottom


def floor(v, col, shade, bx1, bx2, lights=(), glint=WHITE):
    """The floor in one colour: a shadow strip under the back wall and the
    ceiling lights mirrored as short streaks that open up towards us."""
    for y in range(BY2 + 1, 168):
        for x in range(160):
            if v.a[y, x] != col:
                continue
            d = y - BY2
            if d <= 2 or (d <= 5 and dith(x, y, (6 - d) / 5.0)):
                v.a[y, x] = shade
    for lx in lights:                               # reflections
        for y in range(BY2 + 14, BY2 + 30):
            t = (y - BY2) / 40.0
            fx = round(80 + (lx - 80) * (1.0 + t * 0.9))
            half = 0 if y < BY2 + 18 or y > BY2 + 26 else 1
            for x in range(fx - half, fx + half + 1):
                if 0 <= x < 160 and v.a[y, x] == col:
                    v.a[y, x] = glint


def cones(v, wall, lit, xs, y1=BY1 + 1, h=22):
    """Soft light from each ceiling light down the back wall: only the
    wall's own colour is lit, so signs and portholes stay as they are."""
    for cx in xs:
        for y in range(y1, y1 + h):
            t = (y - y1) / float(h)
            half = 5 + t * 7
            for x in range(round(cx - half), round(cx + half) + 1):
                if not (0 <= x < 160) or v.a[y, x] != wall:
                    continue
                edge = abs(x - cx) / half
                f = (1.0 - t) * 1.3 - edge * 0.6
                if f > 0.5 or (f > 0.32 and dith(x, y, (f - 0.32) / 0.18)):
                    v.a[y, x] = lit


def holes(v, room, rnd, ox1, bx2):
    """Refill the pigeonholes in the side walls (same boxes as before)."""
    full = 0.0 if room == 11 else 0.85
    for side in (0, 1):
        for row in range(6):
            for col in range(3):
                x = ox1 + 3 + col * 6 if side == 0 else bx2 + 3 + col * 6
                sh = (2 - col) * 2 if side == 0 else col * 2
                y = 34 + row * 13 - sh
                v.rect(x, y, x + 4, y + 9, BLACK)
                v.rect(x + 1, y + 1, x + 3, y + 8, DGREY if room == 11 else BLACK)
                v.hline(x, x + 4, y + 9, LCYAN)          # the shelf's lit lip
                if room == 11:
                    continue
                r = rnd.random()
                if r > full:
                    continue
                if r < full * 0.25:                      # a parcel
                    v.rect(x + 1, y + 5, x + 3, y + 8, BROWN)
                    v.vline(x + 2, y + 5, y + 8, YELLOW)
                    continue
                n = 2 + rnd.randrange(2)                 # standing letters
                for k in range(n):
                    lx = x + 1 + k
                    top = y + 3 + rnd.randrange(2)
                    c = WHITE
                    if room == 10 and rnd.random() < 0.45:
                        c = LRED                         # FINAL WARNING
                    if room == 8 and rnd.random() < 0.4:
                        c = rnd.choice((YELLOW, LGREEN, LMAGENTA))   # postcards
                    v.vline(lx, top, y + 8, c)
                    if c == WHITE:
                        v.px(lx, top, rnd.choice((LRED, LBLUE, YELLOW)))   # a stamp


def stamp(v, x, y, s, c):
    """A rubber stamp on the wall: a frame and the word, slightly crooked."""
    from decks import text_w
    w = text_w(s)
    for i in range(w + 3):
        v.px(x + i, y + (i * 2) // (w + 3), c)
        v.px(x + i, y + 8 + (i * 2) // (w + 3), c)
    v.vline(x, y, y + 8, c)
    v.vline(x + w + 2, y + 1, y + 10, c)
    text(v, x + 2, y + 2, s, c)


def mail(v, room, ox1, bx1, bx2):
    """The mail rooms (8, 10, 11)."""
    rnd = random.Random(3900 + room)
    cones(v, CYAN, LCYAN, (58, 78, 98))
    holes(v, room, rnd, ox1, bx2)
    floor(v, LCYAN, CYAN, bx1, bx2)
    if room == 11:
        stamp(v, 43, 76, "DONE", LGREEN)


def box_floor(v, floor_col, shade, bx1, bx2, lights):
    floor(v, floor_col, shade, bx1, bx2)


def air(v):
    """Room 5: light from the yellow ceiling lamps on the white wall
    (a pale grey where it falls off is too dirty: only the floor)."""
    pass


def ctl(v):
    """Room 12: the red emergency light falls on the teal back wall."""
    cones(v, CYAN, LCYAN, (52, 72, 92, 112), h=14)


# ------------------------------------------------------------ room 5 extras
HATCH5 = (29, 103)                  # v0.39: the outer hatch, lower down


def _side_seam(v, x_front, x_back, y0, col, on):
    """A horizontal seam on a side wall, running to the vanishing point."""
    k = 40.0 / 62.0
    y1 = 75 + (y0 - 75) * k
    n = abs(x_back - x_front)
    for i in range(n + 1):
        x = x_front + (i if x_back > x_front else -i)
        y = round(y0 + (y1 - y0) * i / n)
        if v.a[y, x] == on:
            v.a[y, x] = col


def air(v):
    """Room 5 before its furniture: plate seams on the grey side walls and
    a few panel seams on the white back wall (only on the bare wall)."""
    for y0 in (46, 120):
        _side_seam(v, 19, 39, y0, DGREY, LGREY)
        _side_seam(v, 140, 120, y0, DGREY, LGREY)
    for x in (62, 98):
        for y in range(70, BY2 - 5):
            if v.a[y, x] == WHITE:
                v.a[y, x] = LGREY


def air_hatch(v):
    """The round outer hatch in the left wall, down at the floor: a thick
    grey frame with bolts (lit from the right), a hazard ring, the docking
    tube running away in rings to the Rust in Peace's lit hatch, a green
    DOCKED lamp above it and hazard paint on the floor beneath."""
    import gps
    cx, cy = HATCH5
    v.ellipse(cx, cy, 10, 26, BLACK)
    v.ellipse(cx, cy, 9, 25, DGREY)
    for y in range(cy - 25, cy + 26):                  # the lit side of the frame
        for x in range(cx, cx + 10):
            if v.a[y, x] == DGREY and ((x - cx) / 9.0) ** 2 + ((y - cy) / 25.0) ** 2 > 0.62:
                v.a[y, x] = WHITE
    import math
    for k in range(10):                                # bolts
        a = k * math.pi / 5 + 0.3
        bx = round(cx + 8 * math.cos(a))
        by = round(cy + 23 * math.sin(a))
        v.px(bx, by, BLACK if bx >= cx else LGREY)
    v.ellipse(cx, cy, 7, 20, BLACK)
    gps.hazard_ellipse(v, cx, cy, 6, 19)
    v.ellipse(cx, cy, 5, 15, BLACK)
    v.ellipse(cx, cy, 4, 14, DGREY)
    for i, (rx, ry) in enumerate(((4, 12), (3, 10), (3, 8), (2, 6), (2, 4), (1, 2))):
        v.ellipse(cx + 1 + i // 2, cy, rx, ry, BROWN if i % 2 == 0 else DGREY)
    v.rect(cx + 3, cy - 1, cx + 4, cy, WHITE)          # the Rust in Peace's light
    v.ellipse(cx + 1, cy - 33, 2, 3, BLACK)            # DOCKED lamp
    v.ellipse(cx + 1, cy - 33, 1, 2, LGREEN)
    for x in range(19, 40):                            # hazard paint on the floor
        base = 140 - (x - 18) * 18 / 22.0
        for y in range(round(base) + 1, round(base) + 4):
            if v.a[y, x] == LGREY:
                v.a[y, x] = YELLOW if ((x * 2 + y) // 4) % 2 else BLACK
