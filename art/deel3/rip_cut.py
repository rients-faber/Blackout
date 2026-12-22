"""GGW 3 v0.33: the Rust in Peace in cross-section (author, on fields 2 and
16: "a cross-section of her, so that you see her point and her shell";
no name needed). Her shape is GGW 2's rip_full (art/deel2/ploxx_rooms.py):
the long pointed nose, the canopy dome, the white rear with two engine
pods on her back and three nozzles in the stern. Here it is scaled up and
cut open: the near wall is gone above the floor, so we look into the cabin;
the shell (skin) runs round it, below the floor we see her plating.

nose_pic()   pic 2 (rooms 2 and 14): her front, MIRRORED so she points
             right, the way she flies on pic 3; Plum in the cockpit under
             the dome, Binny and Stanley (ego) in the cabin behind.
stern_pic()  pic 16: her stern, as rip_full (nose off to the left, the
             COCKPIT door): the corridor, the BROOM CLOSET, engines right.

Space round her has priority 4 (film objects show only there), the ship 15.
"""

import random

import numpy as np

from agi import *

# her outline in rip_full's own coordinates
HULL = [(24, 124), (58, 104), (78, 94), (118, 86), (134, 90), (134, 122), (40, 130)]
DOME = [(52, 108), (56, 98), (66, 90), (76, 88), (80, 98), (74, 106), (60, 110)]
WHITE_PART = [(78, 94), (118, 86), (134, 90), (134, 112), (90, 116)]
PODS = [(104, 76, 117, 85), (118, 80, 131, 89)]
NOZZLES = (96, 104, 112)


class Frame:
    """rip_full coordinates -> screen: X = ox + sx * k * x, Y = oy + k * y."""

    def __init__(self, k, ox, oy, mirror):
        self.k, self.ox, self.oy, self.s = k, ox, oy, (-1 if mirror else 1)

    def __call__(self, x, y):
        return round(self.ox + self.s * self.k * x), round(self.oy + self.k * y)

    def pts(self, pts):
        return [self(x, y) for x, y in pts]

    def inv_x(self, X):
        return (X - self.ox) / (self.s * self.k)


def mask_of(pts):
    m = Layer(0)
    m.poly(pts, 1)
    return m.a == 1


def erode(m, n):
    out = m.copy()
    for _ in range(n):
        e = out.copy()
        e[1:, :] &= out[:-1, :]
        e[:-1, :] &= out[1:, :]
        e[:, 1:] &= out[:, :-1]
        e[:, :-1] &= out[:, 1:]
        out = e
    return out


def outline(v, m, c=BLACK):
    edge = m & ~erode(m, 1)
    v.a[edge] = c


def stars(v, rnd, n, mask=None):
    for _ in range(n):
        x, y = rnd.randrange(160), rnd.randrange(168)
        if mask is None or not mask[y, x]:
            v.px(x, y, rnd.choice((DGREY, DGREY, DGREY, LGREY, LGREY, WHITE, LCYAN)))


def rust(v, rnd, mask, n, y_from=0, y_to=167):
    """Rust streaks running down over light plating."""
    ys, xs = np.nonzero(mask)
    for _ in range(n):
        i = rnd.randrange(len(xs))
        x, y = xs[i], ys[i]
        if not y_from <= y <= y_to:
            continue
        for k in range(rnd.randint(3, 9)):
            if y + k < 168 and v.a[y + k, x] in (LGREY, WHITE):
                v.px(x, y + k, BROWN if k < 6 else RED)


def shell(v, F, rnd):
    """Her shell, as seen from outside: grey nose, white rear, dark
    underside, rust, the canopy dome. Returns (hull mask, dome mask)."""
    hull = mask_of(F.pts(HULL))
    dome = mask_of(F.pts(DOME))
    whitep = mask_of(F.pts(WHITE_PART))
    under = mask_of(F.pts([(24, 124), (134, 112), (134, 122), (40, 130)]))
    v.a[hull] = LGREY
    v.a[whitep & hull] = WHITE
    v.a[under & hull] = DGREY
    rust(v, rnd, hull & ~under, 70)
    v.a[dome] = DGREY
    outline(v, hull)
    outline(v, dome)
    return hull, dome


def section_band(v, inner, outer):
    """The cut edge of the shell between two masks: light grey with a dark
    hatch, outlined."""
    band = outer & ~inner
    ys, xs = np.nonzero(band)
    for y, x in zip(ys, xs):
        v.px(x, y, DGREY if (x + y) % 3 == 0 else LGREY)
    outline(v, outer)
    edge = inner & ~erode(inner, 1)
    v.a[edge & outer] = BLACK


def panels(v, m, x0, rnd, step=18):
    """Blue wall panels behind the cut, inside mask m."""
    v.a[m] = BLUE
    ys, xs = np.nonzero(m)
    for y, x in zip(ys, xs):
        if (x - x0) % step == 0:
            v.px(x, y, BLACK)
        elif (x - x0) % step == 1:
            v.px(x, y, LBLUE)
        elif (y % 26) == 0:
            v.px(x, y, BLACK)
        elif (y % 26) == 1:
            v.px(x, y, LBLUE)
        elif (y % 26) == 6 and (x % 6) == 3:
            v.px(x, y, CYAN)


def floor(v, x1, x2, y, m=None):
    for x in range(x1, x2 + 1):
        if m is not None and not m[y, x]:
            continue
        v.rect(x, y, x, y + 5, DGREY)
        v.px(x, y, BLACK)
        v.px(x, y + 1, LGREY)
        if x % 4 == 2:
            v.rect(x, y + 2, x, y + 4, BLACK)
        v.px(x, y + 5, BLACK)


def pri_ship(p, ship):
    p.pri.a[:] = 4
    p.pri.a[ship] = 15


# ---------------------------------------------------------------------------
# pic 2: the nose

NOSE = Frame(2.0, 205, -126, mirror=True)
FLOOR = 112


def nose_pic(crew="plum", outside=None):
    """outside(domein) -> a Layer painted through the canopy (pic 115)."""
    import droid
    import plum
    rnd = random.Random(2033)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    hull, dome = shell(v, NOSE, rnd)
    ship = hull | dome
    stars(v, rnd, 150, ship)
    # the inside: the hull 3 px in, the dome 2 px in, above the floor
    rows = np.arange(168)[:, None]
    inside = (erode(hull, 3) | (erode(dome, 2) & (rows < FLOOR))) & (rows < FLOOR)
    inside &= erode(ship, 2)
    domein = erode(dome, 2) & ~erode(hull, 3)            # the canopy's own space
    # the cut: the shell band round the inside, down to the floor
    section_band(v, inside, ship & (rows < FLOOR + 1))
    panels(v, inside & ~domein, 0, rnd)
    # through the far side of the canopy: space, glints
    v.a[domein] = BLACK
    ys, xs = np.nonzero(domein)
    if outside is not None:
        lay = outside(domein)
        v.a[domein] = lay.a[domein]
    else:
        for y, x in zip(ys, xs):
            if (x * 7 + y * 13) % 37 == 0:
                v.px(x, y, rnd.choice((WHITE, LGREY, DGREY)))
            if (x - y) % 19 in (0, 1) and (x + y) % 3:
                v.px(x, y, CYAN)
    for (a, b) in ((NOSE(60, 106), NOSE(68, 92)), (NOSE(66, 106), NOSE(74, 92))):
        v.line(*a, *b, LCYAN)
    # the canopy's frame: a strut in the middle
    sx, _ = NOSE(67, 90)
    for y in range(168):
        if domein[y, sx]:
            v.px(sx, y, DGREY)
            v.px(sx + 1, y, BLACK)
    # the ceiling strip with lights where the cabin roof is flat
    for x in range(0, 46):
        top = next((y for y in range(168) if inside[y, x]), None)
        if top is None:
            continue
        v.rect(x, top, x, top + 3, DGREY)
        v.px(x, top + 4, BLACK)
        if x % 14 in range(2, 8):
            v.px(x, top + 1, WHITE)
            v.px(x, top + 2, LCYAN)
        v.px(x, top + 6, LGREY)              # a pipe
        v.px(x, top + 7, WHITE if x % 9 else LGREY)
        v.px(x, top + 8, BLACK)
    floor(v, 0, 159, FLOOR, inside | (np.roll(inside, 1, axis=0)))
    # below the floor: her plating seen from outside
    below = hull & (rows > FLOOR + 5)
    ys, xs = np.nonzero(below)
    for y, x in zip(ys, xs):
        if x % 23 == 0:
            v.px(x, y, BLACK)
    # the radio on the back wall (view 2's lamp at RADIO_LAMP)
    rx1, ry1 = 6, 66
    v.rect(rx1 - 1, ry1 - 1, rx1 + 24, ry1 + 20, BLACK)
    v.rect(rx1, ry1, rx1 + 23, ry1 + 19, LGREY)
    v.hline(rx1, rx1 + 23, ry1, WHITE)
    v.rect(rx1 + 2, ry1 + 2, rx1 + 9, ry1 + 9, DGREY)
    for y in range(ry1 + 3, ry1 + 9, 2):
        v.hline(rx1 + 3, rx1 + 8, y, BLACK)
    v.rect(rx1 + 12, ry1 + 2, rx1 + 21, ry1 + 5, BLACK)
    for x in range(rx1 + 13, rx1 + 21, 2):
        v.px(x, ry1 + 4, GREEN)
    v.vline(rx1 + 16, ry1 + 3, ry1 + 4, LRED)
    v.rect(rx1 + 12, ry1 + 8, rx1 + 14, ry1 + 10, BLACK)
    v.rect(rx1 + 18, ry1 + 9, rx1 + 20, ry1 + 11, RED)        # the lamp
    v.rect(rx1 + 2, ry1 + 13, rx1 + 21, ry1 + 16, DGREY)
    v.line(rx1 + 4, ry1 + 20, rx1 + 2, ry1 + 26, BLACK)        # mic lead
    v.rect(rx1, ry1 + 26, rx1 + 4, ry1 + 29, BLACK)
    # a porthole and a hanging cable
    v.ellipse(44, 74, 5, 8, BLACK)
    v.ellipse(44, 74, 4, 7, LGREY)
    v.ellipse(44, 74, 3, 5, BLACK)
    v.px(43, 71, LCYAN)
    v.px(45, 76, WHITE)
    for i in range(12):
        v.px(34 + (i // 3) % 2, 64 + i, RED if i < 11 else YELLOW)
    # the cockpit: dashboard under the slope, the pilot's seat (Plum)
    dash = [(104, 98), (112, 92), (124, 96), (132, 104), (132, FLOOR - 1), (104, FLOOR - 1)]
    v.poly(dash, BLACK)
    v.poly([(105, 99), (112, 93), (123, 97), (131, 105), (131, FLOOR - 2), (105, FLOOR - 2)],
           DGREY)
    for x, y, c in ((110, 96, LRED), (113, 95, YELLOW), (116, 95, LGREEN), (119, 96, LRED),
                    (122, 98, LGREEN), (125, 100, YELLOW)):
        v.px(x, y, c)
    v.rect(112, 100, 120, 105, BLACK)                          # the scanner
    v.hline(113, 119, 103, GREEN)
    v.rect(107, 107, 129, 108, BLACK)
    for x in range(108, 129, 2):
        v.px(x, 107, LGREY)
    v.vline(106, 94, 102, BLACK)                               # the yoke
    v.rect(103, 92, 108, 93, BLACK)
    v.px(106, 93, LRED)
    # the seat
    v.rect(84, 84, 87, 106, BLACK)
    v.rect(85, 85, 86, 105, BROWN)
    v.rect(84, 102, 99, 106, BLACK)
    v.rect(85, 103, 98, 105, BROWN)
    v.hline(85, 98, 103, LRED)
    v.rect(90, 107, 92, FLOOR, BLACK)
    # Plum in it (the seat hides his legs)
    side = plum.SIDE_FRAMES[0]
    lay = Layer(255)
    lay.sprite(0, 0, side, plum.CMAP)
    h = len(side)
    top = 102 - h + 6
    for y in range(h):
        for x in range(lay.a.shape[1]):
            c = lay.a[y, x]
            if c != 255 and top + y < 102:
                v.px(86 + x, top + y, c)
    # Binny in the cabin
    binny = droid.front()
    v.sprite(BINNY_X, FLOOR + 5 - len(binny) + 1, binny, droid.CMAP)
    # the bulkhead behind the seat: a frame, open
    for y in range(168):
        if inside[y, 76]:
            v.px(76, y, BLACK)
            v.px(77, y, DGREY)
            v.px(78, y, BLACK)
    pri_ship(p, ship)
    return p


RADIO_LAMP = (24, 77)      # view 2, bottom-left
BINNY_X = 26


# ---------------------------------------------------------------------------
# pic 16: the stern

STERN = Frame(3.4, -306, -266, mirror=False)
S_FLOOR, S_WY2, S_WX2 = 112, 128, 148


def stern_pic(game=False):
    import bruise
    rnd = random.Random(1616)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    hull, dome = shell(v, STERN, rnd)
    ship = hull.copy()
    roof = Layer(255)
    for x1, y1, x2, y2 in PODS:                           # the engine pods
        (X1, Y1), (X2, Y2) = STERN(x1, y1), STERN(x2, y2)
        for l in (v, roof):
            l.rect(X1, Y1, X2, Y2, BLACK)
        v.rect(X1 + 1, Y1 + 1, X2 - 1, Y2 - 1, DGREY)
        v.hline(X1 + 1, X2 - 1, Y1 + 1, LGREY)
        for x in range(X1 + 5, X2, 5):
            v.vline(x, Y1 + 2, Y2 - 2, BLACK)
        for l in (v, roof):
            l.ellipse(X1, (Y1 + Y2) // 2, 4, (Y2 - Y1) // 2, BLACK)
        v.ellipse(X1, (Y1 + Y2) // 2, 3, (Y2 - Y1) // 2 - 1, BROWN)
    for y in NOZZLES:                                     # the nozzles
        (X1, Y1), (X2, Y2) = STERN(134, y), STERN(139, y + 5)
        for l in (v, roof):
            l.rect(X1, Y1, X2, Y2, BLACK)
        v.rect(X1, Y1 + 1, X2 - 1, Y2 - 1, DGREY)
        v.hline(X1, X2 - 1, Y1 + 1, LGREY)
        v.rect(X2 - 2, Y1 + 3, X2, Y2 - 3, RED)
        v.vline(X2, Y1 + 5, Y2 - 5, LRED)
    ship |= roof.a != 255
    stars(v, rnd, 120, ship)
    rows = np.arange(168)[:, None]
    inside = erode(hull, 4) & (rows < S_FLOOR) & (np.arange(160)[None, :] <= S_WX2)
    section_band(v, inside, hull & (rows < S_WY2 + 2))
    panels(v, inside, 4, rnd, step=20)
    for x in range(160):                                  # ceiling strip and pipe
        top = next((y for y in range(168) if inside[y, x]), None)
        if top is None:
            continue
        v.rect(x, top, x, top + 4, DGREY)
        v.px(x, top + 5, BLACK)
        if x % 18 in range(2, 10):
            v.px(x, top + 1, WHITE)
            v.px(x, top + 2, LCYAN)
        v.px(x, top + 7, WHITE)
        v.px(x, top + 8, LGREY)
        v.px(x, top + 9, BLACK)
    # the grating (the walkway, as before: y 112..128)
    v.rect(0, S_FLOOR, S_WX2, S_WY2, DGREY)
    v.hline(0, S_WX2, S_FLOOR, BLACK)
    v.hline(0, S_WX2, S_FLOOR + 1, LGREY)
    for y in range(S_FLOOR + 4, S_WY2, 4):
        v.hline(0, S_WX2, y, BLACK)
    for x in range(2, S_WX2, 6):
        v.vline(x, S_FLOOR + 2, S_WY2, BLACK)
    v.hline(0, S_WX2, S_WY2 + 1, BLACK)
    v.vline(S_WX2 + 1, 30, S_WY2, BLACK)
    # below the cut: her plating
    ys, xs = np.nonzero(hull & (rows > S_WY2 + 1))
    for y, x in zip(ys, xs):
        if x % 23 == 0 and v.a[y, x] != BLACK:
            v.px(x, y, DGREY)
    v.rect(56, S_WY2 + 6, 76, S_WY2 + 11, BLACK)                  # a vent
    for x in range(57, 76, 2):
        v.vline(x, S_WY2 + 7, S_WY2 + 10, DGREY)
    WX1 = 12
    # left: the door to the cockpit (open)
    v.rect(WX1, 64, WX1 + 14, S_FLOOR, BLACK)
    v.rect(WX1 + 1, 65, WX1 + 13, S_FLOOR, DGREY)
    v.rect(WX1 + 3, 67, WX1 + 11, 78, BLUE)
    v.frame(WX1 + 3, 67, WX1 + 11, 78, BLACK)
    bruise.text(v, WX1 + 1, 58, "COCKPIT", WHITE)
    # the extinguisher's bracket (the extinguisher itself is a view)
    v.rect(35, 78, 45, 80, LGREY)
    v.frame(35, 78, 45, 80, BLACK)
    v.rect(35, 94, 45, 95, BLACK)
    bruise.text(v, 30, 101, "FIRE", LRED)
    if not game:
        bruise.ext_draw(v, 37, 73)
    for x in (90, 93):                                              # pipes
        v.rect(x, 52, x + 1, S_FLOOR - 1, LGREY)
        v.vline(x + 1, 52, S_FLOOR - 1, DGREY)
    v.rect(88, 84, 95, 87, BLACK)
    v.rect(89, 85, 94, 86, LRED)
    # right: the BROOM CLOSET door, hand-painted over ESCAPE POD
    dx1, dx2 = 104, 140
    v.rect(dx1 - 2, 56, dx2 + 2, S_FLOOR, BLACK)
    v.rect(dx1, 58, dx2, S_FLOOR, LGREY)
    v.hline(dx1, dx2, 58, WHITE)
    for y in range(60, S_FLOOR, 2):
        for x in (dx1, dx2):
            v.px(x, y, YELLOW if (y // 2) % 2 else BLACK)
    v.rect(dx1 + 3, 63, dx2 - 3, 69, WHITE)
    bruise.text(v, dx1 + 4, 64, "ESCAPE", DGREY)
    v.rect(dx1 + 2, 72, dx2 - 2, 78, BROWN)
    bruise.text(v, dx1 + 3, 73, "BROOM", WHITE)
    v.ellipse(dx2 - 5, 90, 2, 2, BLACK)
    v.px(dx2 - 6, 89, WHITE)
    v.rect(dx1 + 7, 98, dx2 - 7, 100, BLACK)
    # holes in the hull, tentacles through them
    v.ellipse(66, 46, 6, 4, BLACK)
    v.ellipse(146, 70, 3, 5, BLACK)
    if not game:
        bruise.tentacle(v, bruise.TENT1[0], 5, 1)
        bruise.tentacle(v, bruise.TENT2[0], 4, 1)
    # glurbs on the hull outside
    g = Layer(255)
    bruise.big_glurb(g, 34, 22, 0.8, 1.6, seed=7)
    bruise.big_glurb(g, 116, 156, 0.8, 1.6, seed=8)
    v.a[g.a != 255] = g.a[g.a != 255]
    pri_ship(p, ship | (g.a != 255))
    p.pri.a[inside] = 4
    p.pri.a[S_FLOOR:S_WY2 + 1, 0:S_WX2 + 1] = 4
    if game:
        p.pri.hline(0, S_WX2, S_FLOOR + 1, 0)
        p.pri.hline(0, S_WX2, S_WY2, 0)
        p.pri.vline(0, S_FLOOR + 1, S_WY2, 0)
        p.pri.vline(S_WX2, S_FLOOR + 1, S_WY2, 0)
    return p


if __name__ == "__main__":
    import sys
    import gib3kit
    gib3kit.preview({2: nose_pic(), 16: stern_pic()}, sys.argv[1], [2, 16], cols=2, scale=3)
