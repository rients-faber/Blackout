"""GGW 3, round 38 (v0.36 draft): the postal ship's deck screens (pics 6,
7, 9) polished, after the author's first references (white corridor,
yellow railing, cyan ceiling slots, hazard-striped doors with an orange
band, orange bumpers). decks.py calls these hooks when ON; walkways,
door zones, objects and priorities stay exactly as they are."""

import math
import random

from agi import *                                    # noqa: F401,F403

ON = True           # v0.36: approved ("Dekken goed")


def dress_deck(v, d):
    """After decks.deck(): cyan ceiling slots, a yellow handrail, an orange
    bumper over the skirting, the floor in one colour."""
    import decks
    wt, ft, fb = decks.wall_top(d), decks.floor_top(d), decks.floor_bot(d)
    for x in range(6, 160, 26):                      # the ceiling slots
        v.rect(x, d + 2, x + 11, d + 3, LCYAN)
        v.hline(x + 1, x + 10, d + 2, WHITE)
        v.hline(x, x + 11, d + 4, DGREY)
    v.hline(0, 159, wt, LGREY)                       # the wall's top edge, shaded
    v.hline(0, 159, ft - 15, YELLOW)                 # the handrail
    v.hline(0, 159, ft - 14, BROWN)
    for x in range(10, 160, 20):
        v.rect(x, ft - 13, x + 1, ft - 12, DGREY)    # its brackets
    v.rect(0, ft - 7, 159, ft - 6, BROWN)            # the bumper
    v.hline(0, 159, ft - 7, YELLOW)
    v.rect(0, ft + 1, 159, fb, DGREY)                # the floor: one colour (author)


def dress_hull(v):
    """After decks.hull(): plate seams and amber running lights."""
    for x in range(0, 160, 32):
        v.vline(x, 78, 81, BLACK)
        v.vline(x + 16, 85, 89, BLACK)
    for x in range(4, 160, 8):
        v.px(x, 88, YELLOW if (x // 8) % 3 == 0 else BLACK)
    for y1, y2 in ((8, 11), (150, 153)):
        for x in range(12, 160, 24):
            v.vline(x, y1 + 1, y2 - 1, BLACK)
        for x in range(0, 160, 24):
            v.px(x, (y1 + y2) // 2, BROWN)


# --------------------------------------------------------------- windows

def _stars(v, x1, y1, x2, y2, seed, n=9):
    r = random.Random(seed)
    for _ in range(n):
        v.px(r.randrange(x1, x2 + 1), r.randrange(y1, y2 + 1), r.choice((WHITE, LGREY, LBLUE, DGREY)))


def _clip(v, x1, y1, x2, y2, fn):
    """Draw fn(layer) and copy only what falls inside the glass."""
    lay = Layer(255)
    fn(lay)
    m = lay.a != 255
    m[:y1, :] = False
    m[y2 + 1:, :] = False
    m[:, :x1] = False
    m[:, x2 + 1:] = False
    v.a[m] = lay.a[m]


def scene_rip(l, x1, y1, x2, y2):
    """The Rust in Peace, docked further along under airlock 3: her rusty
    nose and canopy poke into the window from the left."""
    cy = (y1 + y2) // 2 + 3
    hull = [(x1 - 4, cy - 6), (x1 + 14, cy - 7), (x1 + 26, cy - 3), (x1 + 30, cy), (x1 + 26, cy + 3),
            (x1 + 10, cy + 6), (x1 - 4, cy + 6)]
    l.poly([(x + 1, y + (1 if y > cy else -1)) for x, y in hull], BLACK)
    l.poly(hull, BROWN)
    l.poly([(x1 - 4, cy + 1), (x1 + 29, cy + 1), (x1 + 26, cy + 3), (x1 + 10, cy + 6), (x1 - 4, cy + 6)], DGREY)
    l.ellipse(x1 + 12, cy - 6, 6, 3, BLACK)             # the canopy
    l.ellipse(x1 + 12, cy - 6, 5, 2, LCYAN)
    l.hline(x1 + 9, x1 + 13, cy - 7, WHITE)
    for x in (x1 + 2, x1 + 18):                         # rust patches
        l.px(x, cy - 2, RED)
        l.px(x + 1, cy - 3, RED)
    l.px(x1 + 30, cy, LRED)                             # her nose light
    l.vline(x1 + 6, y1 - 2, cy - 7, LGREY)              # the docking tube, up
    l.vline(x1 + 7, y1 - 2, cy - 7, DGREY)


def scene_planet(l, x1, y1, x2, y2, big=False):
    """A ringed gas giant, cut by the window frame: flat bands, a dark
    limb, a thin ring in front."""
    cx = x2 - (4 if big else 6)
    cy = y2 - (2 if big else 6)
    rx, ry = (16, 24) if big else (8, 12)
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            dx, dy = (x - cx) / float(rx), (y - cy) / float(ry)
            dd = dx * dx + dy * dy
            if dd > 1:
                continue
            c = YELLOW
            if ((y - cy + ry) // (4 if big else 3)) % 3 == 1:
                c = BROWN
            if dx + 0.3 * dy > 0.55:                        # the limb in shadow
                c = BROWN if c == YELLOW else RED
            l.px(x, y, c)
    for x in range(cx - rx * 2, cx + rx * 2 + 1):       # the ring
        y = cy + int((x - cx) * 0.25)
        dx = (x - cx) / float(rx)
        if abs(dx) > 0.95 or y > cy:
            l.px(x, y, LGREY)
            l.px(x, y + 1, DGREY)


def scene_nebula(l, x1, y1, x2, y2, seed):
    """A soft nebula: a magenta band with a blue core, stars through it."""
    r = random.Random(seed)
    for x in range(x1, x2 + 1):
        c = (y1 + y2) // 2 + int(4 * math.sin(x * 0.18 + seed))
        h = 3 + int(2 * math.sin(x * 0.31 + seed))
        l.vline(x, c - h - 2, c + h + 2, MAGENTA)
        l.vline(x, c - h + 1, c + h - 1, BLUE)
    for _ in range(5):
        l.px(r.randrange(x1, x2 + 1), r.randrange(y1, y2 + 1), WHITE)


def scene_star(l, x1, y1, x2, y2):
    """A bright star with a glint cross."""
    cx, cy = x1 + (x2 - x1) * 2 // 3, y1 + (y2 - y1) // 3
    l.hline(cx - 3, cx + 3, cy, LBLUE)
    l.vline(cx, cy - 2, cy + 2, LBLUE)
    l.px(cx, cy, WHITE)
    l.px(cx - 1, cy, WHITE)
    l.px(cx + 1, cy, WHITE)


SCENES = {(6, 1): "rip", (6, 2): "star", (7, 1): "planet", (7, 2): "nebula",
          (9, 1): "bigplanet", (9, 2): "nebula2"}
CURRENT = [None]       # the room being drawn (set by decks.stern/middle/bow)


def window(v, x1, x2, d, rnd):
    """Replaces decks.window(): a thicker frame, a scene, a glint."""
    import decks
    wt, ft = decks.wall_top(d), decks.floor_top(d)
    y1, y2 = wt + 6, ft - 10
    v.rect(x1 - 2, y1 - 2, x2 + 2, y2 + 2, BLACK)
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, LGREY)
    v.hline(x1 - 1, x2 + 1, y2 + 1, DGREY)
    v.rect(x1, y1, x2, y2, BLACK)
    gx1, gy1, gx2, gy2 = x1 + 1, y1 + 1, x2 - 1, y2 - 1
    key = SCENES.get((CURRENT[0], 1 if d == decks.DECK1 else 2), "star")
    _stars(v, gx1, gy1, gx2, gy2, x1 * 7 + d)
    fn = {"rip": lambda l: scene_rip(l, gx1, gy1, gx2, gy2),
          "star": lambda l: scene_star(l, gx1, gy1, gx2, gy2),
          "planet": lambda l: scene_planet(l, gx1, gy1, gx2, gy2),
          "bigplanet": lambda l: scene_planet(l, gx1, gy1, gx2, gy2, big=True),
          "nebula": lambda l: scene_nebula(l, gx1, gy1, gx2, gy2, 1),
          "nebula2": lambda l: scene_nebula(l, gx1, gy1, gx2, gy2, 4)}[key]
    _clip(v, gx1, gy1, gx2, gy2, fn)
    v.line(gx1 + 1, gy1 + 4, gx1 + 4, gy1 + 1, LCYAN)   # a glint on the glass
    v.line(gx1 + 1, gy1 + 7, gx1 + 7, gy1 + 1, DGREY)
    for k in range(3):                                   # chamfered corners
        v.px(x1 + k, y1 + (2 - k), LGREY)
        v.px(x2 - k, y1 + (2 - k), LGREY)


# --------------------------------------------------------------- doors

def door_leaves(v, x1, d, c1):
    """Replaces the X'd leaves of decks.mail_door(): two sliding leaves with
    a slit window, a band in the door's colour, hazard stripes at the
    foot."""
    import decks
    wt, ft = decks.wall_top(d), decks.floor_top(d)
    for xx, w in ((x1, 9), (x1 + 11, 9)):
        v.rect(xx, wt + 6, xx + w, ft - 1, LGREY)
        v.vline(xx + 1, wt + 7, ft - 2, WHITE)
        v.frame(xx, wt + 6, xx + w, ft - 1, DGREY)
        v.rect(xx + 3, wt + 9, xx + w - 3, wt + 16, BLACK)       # slit window
        v.vline(xx + 4, wt + 10, wt + 12, LCYAN)
        v.rect(xx + 1, ft - 22, xx + w - 1, ft - 19, c1)         # the band
        v.hline(xx + 1, xx + w - 1, ft - 22, BLACK)
        v.hline(xx + 1, xx + w - 1, ft - 19, BLACK)
        for y in range(ft - 6, ft - 1):                          # hazard foot
            for x in range(xx + 1, xx + w):
                v.px(x, y, YELLOW if ((x + y) // 2) % 2 else BLACK)
    v.vline(x1 + 10, wt + 6, ft - 1, BLACK)
    v.px(x1 + 8, ft - 12, LGREEN)                                # the lock lamp


# --------------------------------------------------------------- extras

def employee(v, x, y):
    """EMPLOYEE OF THE MONTH: a framed postbot with a gold rosette (the
    employee in question lies flat on the floor below)."""
    v.rect(x, y, x + 13, y + 19, BLACK)
    v.rect(x + 1, y + 1, x + 12, y + 18, BROWN)
    v.rect(x + 2, y + 2, x + 11, y + 13, LCYAN)
    v.ellipse(x + 6, y + 8, 4, 5, BLUE)
    v.rect(x + 4, y + 6, x + 5, y + 8, WHITE)
    v.rect(x + 7, y + 7, x + 8, y + 8, WHITE)
    v.px(x + 5, y + 8, BLACK)
    v.px(x + 8, y + 8, BLACK)
    v.ellipse(x + 6, y + 16, 2, 2, YELLOW)                       # the rosette
    v.px(x + 5, y + 18, LRED)
    v.px(x + 7, y + 18, LRED)


def clock(v, cx, cy):
    """A wall clock that stopped weeks ago."""
    v.ellipse(cx, cy, 5, 7, BLACK)
    v.ellipse(cx, cy, 4, 6, WHITE)
    for dx, dy in ((0, -5), (4, 0), (0, 5), (-4, 0)):
        v.px(cx + dx, cy + dy, DGREY)
    v.vline(cx, cy - 4, cy, BLACK)
    v.line(cx, cy, cx + 2, cy + 2, BLACK)
    v.px(cx, cy, LRED)


def arrow_sign(v, x, y, label, left=True):
    import decks
    from postship import text
    w = decks.text_w(label) + 8
    v.rect(x, y, x + w, y + 6, BLACK)
    text(v, x + (6 if left else 2), y + 1, label, LGREY)
    ax = x + 2 if left else x + w - 2
    s = 1 if left else -1
    v.px(ax, y + 3, YELLOW)
    v.vline(ax + s, y + 2, y + 4, YELLOW)
    v.vline(ax + 2 * s, y + 1, y + 5, YELLOW)


def extras(room, v):
    import decks
    if room == 7:
        employee(v, 58, decks.wall_top(decks.DECK1) + 7)
    elif room == 9:
        clock(v, 97, decks.wall_top(decks.DECK1) + 14)
        arrow_sign(v, 14, decks.wall_top(decks.DECK1) + 18, "AFT")
