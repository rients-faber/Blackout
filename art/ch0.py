"""Blackout, chapter 0: the prologue film with the title, and day 1 in
apartment 3A (rooms 1-6).

Pics: 1 the Earth far off, 101 closer, 104 North America filling the frame,
201 the city from the air, 2 the street, 102 the window of 3A, 103 the
kitchen at 06:12 with the lamp on (all with the power ON: the film puts
their dark versions over them with add.to.pic, view 10); 202 the card DAY 1;
3 / 203 the apartment by day / towards evening, 4 / 204 the bedroom and
bathroom, 205 / 5 / 105 the street from the window in the morning / the
afternoon / the evening, 6 / 106 the apartment at night / at first light.
Views: 10 the dark versions (loop = picture, see DIFF; the Earth's loops
hold one cel per region of lights, ch0_earth.NREG), 11 the film's moving
bits (F_*), 12 the title's letters (loop = letter; cel 0 off, 1 dim, 2 on),
13 room 3's things (T3_*: cel + 2 towards evening), 14 room 4's (T4_*), 15
room 5 and 6 (fire, smoke).
Sounds: 20 a shot, 21 a siren, 22 a lamp's tick, 23 the power dying, 24 the
radio's emergency tone.
Drawing: art/ch0_earth.py, ch0_city.py, ch0_home.py. Spots: here and there.
"""
import os
import random
import numpy as np
from agi import *          # noqa: F401,F403
import kit
from kit import text, lay_cel, cel_of, paste
import ch0_earth as E
import ch0_city as C
import ch0_home as M
from ch0_home import (WALK, BOTTOM, FL, FRIDGE, SINK, TAP, KWIN, PHONE, TOASTER, COFFEE,  # noqa: F401
                      CUPB, DRAWER, STOVE, CLOCK, LWIN, COUCH, DESK, MOUSE, BOTTLE, CHAIR,
                      BED_DOOR, FRONT_DOOR, COUNTER_Y, TABLE, BED, RADIO, CLOSET, STUB,
                      BASIN, CABINET, TOILET, lwall_x, rwall_x)

# ------------------------------------------------------------ the film (room 1)
EARTHS = {1: dict(cx=80, cy=92, rx=20, part=0.3),          # pic: how the globe is drawn
          101: dict(cx=80, cy=84, rx=50, part=0.65),
          104: dict(cx=80, cy=95, rx=150, lat0=38, big=2)}
DIFF = {1: 0, 101: 1, 104: 2, 201: 3, 2: 4, 102: 5, 103: 6}     # pic -> loop of view 10
DIFF_AT = {}               # (loop, cel) -> (x, y) for add.to.pic; filled by build()
NREG = E.NREG
(F_HEAD, F_TAIL, F_BEACON, F_CAR, F_TRAFFIC, F_STEAM, F_TOAST, F_EGG, F_DRIP,
 F_SAT, F_WSTEAM) = range(11)                               # loops of view 11
LETTERS = "BLACKOUT"
LETTER_AT = [(5 + i * 19, 48) for i in range(8)]            # view 12: bottom-left spots
BEACON1, BEACON2 = (54, 5), (41, 9)                          # red lamps on two towers (201)
SAT = (6, 30, 150, 52)                                       # a satellite's path (pic 1)
KITCHEN_EGO = (56, 121)                                      # where Mitchell stands at 06:12
STEAM_AT = (COFFEE[0] + 1, COUNTER_Y - 14)
TOAST_AT = (TOASTER[0] + 1, COUNTER_Y - 7)
EGG_AT = (STOVE[0] + 2, COUNTER_Y - 3)
DRIP_AT = (COFFEE[0] + 3, COUNTER_Y - 6)
WSTEAM_AT = (C.FW[2] - 20, C.FW[3] - 30)
STREET_CAR_Y = 166
TRAFFIC_AT = (C.TLIGHT[0], C.TLIGHT[1] - 2)

# ------------------------------------------------------------- rooms 3-6
(T3_FRIDGE, T3_CUPB, T3_DRAWER, T3_WATER, T3_DRIP, T3_PHONE, T3_BOTTLE, T3_MOUSE,
 T3_GLOW) = range(9)                                         # loops of view 13
(T4_CLOSET, T4_CABINET, T4_RADIO) = range(3)                 # loops of view 14
(T5_FIRE, T5_SMOKE, T5_BLUE) = range(3)                      # loops of view 15
T3_AT = {}                 # loop -> (x, y), filled by build()
T4_AT = {}
T5_AT = {}
START3 = (56, 122)         # Mitchell at the start of day 1
FROM4 = (16, 128)          # coming back from the bedroom
FROM5 = (100, 118)         # stepping back from the window
START4 = (70, 158)         # coming into the bedroom
NIGHT_EGO = (128, 132)     # at the front door, the night of day 1 (room 6)
GLOW6 = None               # the fire's glow in the window, room 6 (filled by build())

FONT = {"B": "11110 10001 10001 11110 10001 10001 11110",
        "L": "10000 10000 10000 10000 10000 10000 11111",
        "A": "01110 10001 10001 11111 10001 10001 10001",
        "C": "01111 10000 10000 10000 10000 10000 01111",
        "K": "10001 10010 10100 11000 10100 10010 10001",
        "O": "01110 10001 10001 10001 10001 10001 01110",
        "U": "10001 10001 10001 10001 10001 10001 01110",
        "T": "11111 00100 00100 00100 00100 00100 00100",
        "D": "11110 10001 10001 10001 10001 10001 11110",
        "Y": "10001 10001 01010 00100 00100 00100 00100",
        "1": "00100 01100 00100 00100 00100 00100 01110",
        " ": "00000 00000 00000 00000 00000 00000 00000"}


def glyph(ch, cw=3, chh=4):
    """A letter as a boolean array (rows of 7 cells, cw x chh pixels each)."""
    rows = FONT[ch].split()
    a = np.zeros((7 * chh, 5 * cw), dtype=bool)
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c == "1":
                a[j * chh:(j + 1) * chh, i * cw:(i + 1) * cw] = True
    return a


def lamp_letter(ch, state):
    """A letter of the title as a lamp: 0 off (a dark shape), 1 dim, 2 on."""
    g = glyph(ch)
    h, w = g.shape
    big = np.zeros((h + 2, w + 2), dtype=bool)
    for dy in (0, 1, 2):
        for dx in (0, 1, 2):
            big[dy:dy + h, dx:dx + w] |= g
    inner = np.zeros_like(big)
    inner[1:-1, 1:-1] = g
    edge = big & ~inner
    core = np.zeros_like(big)                 # the tube's bright middle
    gg = inner.copy()
    core[1:-1, 1:-1] = gg[1:-1, 1:-1] & gg[:-2, 1:-1] & gg[2:, 1:-1] & gg[1:-1, :-2] & gg[1:-1, 2:]
    fill, rim, mid = {0: (BLACK, DGREY, BLACK), 1: (BROWN, DGREY, RED),
                      2: (YELLOW, BROWN, WHITE)}[state]
    c = Cel.__new__(Cel)
    c.w, c.h = w + 2, h + 2
    c.pix = [[(rim if edge[y, x] else (mid if core[y, x] else fill) if inner[y, x] else None)
              for x in range(w + 2)] for y in range(h + 2)]
    if state == 0:                            # a cel may not be wholly "transparent"
        pass
    return c


def big_text(v, x, y, s, c, cw=2, chh=3):
    for ch in s:
        g = glyph(ch, cw, chh)
        for yy, xx in zip(*np.nonzero(g)):
            v.px(x + int(xx), y + int(yy), c)
        x += 5 * cw + cw


def scaled_text(v, x, y, s, c, sx=2, sy=2):
    lay = Layer(255)
    text(lay, 0, 0, s, 1)
    for yy, xx in zip(*np.nonzero(lay.a == 1)):
        v.rect(x + int(xx) * sx, y + int(yy) * sy, x + int(xx) * sx + sx - 1,
               y + int(yy) * sy + sy - 1, c)


# ------------------------------------------------------------------ pictures
def earth_pic(n, off=()):
    p = Picture()
    p.vis.rect(0, 0, 159, 167, BLACK)
    kit.stars(p.vis, 3 + n, 110 if n == 1 else 70)
    E.earth(p.vis, off=off, **EARTHS[n])
    return p


def card_pic():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    big_text(v, 51, 52, "DAY 1", WHITE)
    v.hline(40, 119, 80, DGREY)
    scaled_text(v, 9, 88, "IT'LL BE BACK SOON", LGREY)
    return p


def diff_cel(lit, dark, mask=None):
    """The pixels where two layers differ, in the dark one's colours: a cel
    and the spot to add.to.pic it at. None if nothing differs."""
    m = lit.a != dark.a
    if mask is not None:
        m &= mask
    if not m.any():
        return None, (0, 0)
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())
    c = Cel.__new__(Cel)
    c.w, c.h = x1 - x0 + 1, y1 - y0 + 1
    c.pix = [[int(dark.a[y, x]) if m[y, x] else None for x in range(x0, x1 + 1)]
             for y in range(y0, y1 + 1)]
    return c, (x0, y1)


def blank_cel():
    c = Cel.__new__(Cel)
    c.w, c.h = 1, 1
    c.pix = [[None]]
    return c


def dusk(cels):
    return [M.tone_cel(c, M.DUSK) for c in cels]


def save(p, out_dir, preview_dir, n):
    p.save(f"{out_dir}/pic/{n}.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic{n}.png", 3)


def view10(out_dir, pics):
    loops = [[] for _ in DIFF]
    # the Earth: one cel per region of lights; the regions are told apart by
    # drawing the globe with that region alone switched off
    for n in (1, 101, 104):
        prev = pics[n].vis
        for r in range(NREG):       # cumulative: the regions always go out in order
            dark = earth_pic(n, off=tuple(range(r + 1))).vis
            c, at = diff_cel(prev, dark)
            prev = dark
            DIFF_AT[(DIFF[n], r)] = at if c else None
            loops[DIFF[n]].append(c or blank_cel())
    for n, dark in ((201, C.city(False)), (2, C.street(False)), (102, C.facade(False)),
                    (103, M.apartment("dark"))):
        c, at = diff_cel(pics[n].vis, dark.vis)
        DIFF_AT[(DIFF[n], 0)] = at
        loops[DIFF[n]].append(c)
    open(f"{out_dir}/view/10.agiview", "wb").write(build_view(loops))


def view11(out_dir):
    def px_cel(rows, cmap):
        return Cel(rows, cmap)
    cm = {"W": WHITE, "Y": YELLOW, "R": LRED, "r": RED, "G": LGREEN, "g": LGREY, "d": DGREY,
          "B": BROWN, "K": BLACK}
    loops = [None] * 11
    loops[F_HEAD] = [px_cel(["WYW"], cm)]
    loops[F_TAIL] = [px_cel(["R R"], cm)]
    loops[F_BEACON] = [px_cel(["R"], cm), px_cel(["r"], cm), px_cel(["K"], cm)]
    lay = Layer(255)
    C.car2(lay, 0, 20, 42, RED, left=True, lights=True)
    lay.hline(0, 0, 20 - 9, YELLOW)
    loops[F_CAR] = [lay_cel(lambda l: l.a.__setitem__(slice(None), lay.a), 42, 16, 0, 5)]
    loops[F_TRAFFIC] = [px_cel(["GGG", "GGG", "GGG"], cm), px_cel(["RRR", "RRR", "RRR"], cm)]
    loops[F_STEAM] = [px_cel(r, cm) for r in (
        ["  g  ", " g   ", "  g  ", "   g ", "  g  "],
        [" g   ", "  g  ", "   g ", "  g  ", " g   "],
        ["   g ", "  g  ", " g   ", "  g  ", "   g "])]
    loops[F_TOAST] = [px_cel(["RR RR"], cm), px_cel(["YY RR"], cm), px_cel(["RR YY"], cm)]
    loops[F_EGG] = [px_cel(r, cm) for r in (["g   ", "  g "], [" g  ", "   g"], ["  g ", "g   "])]
    loops[F_DRIP] = [px_cel(r, cm) for r in (["B", " ", " "], [" ", "B", " "], [" ", " ", "B"])]
    loops[F_SAT] = [px_cel(["gWg"], cm), px_cel(["dgd"], cm)]
    loops[F_WSTEAM] = [px_cel(r, cm) for r in (
        ["   g    ", "  g  g  ", "   g  g ", "  g  g  ", "   g g  ", "    g   "],
        ["  g  g  ", "   g  g ", "  g  g  ", "   g g  ", "  g   g ", "   g g  "],
        ["   g g  ", "  g   g ", "   g g  ", "  g  g  ", "   g  g ", "    gg  "])]
    open(f"{out_dir}/view/11.agiview", "wb").write(build_view(loops))


def view12(out_dir, preview_dir):
    loops = [[lamp_letter(ch, s) for s in (0, 1, 2)] for ch in LETTERS]
    open(f"{out_dir}/view/12.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels([l[2] for l in loops] + [loops[0][1], loops[0][0]],
                     f"{preview_dir}/view12.png", 3)


def things(draws):
    """Cels for the day and for dusk (cel + len), and their spot."""
    cels, at = cel_of(draws)
    return cels + dusk(cels), at


def view13(out_dir):
    loops = [None] * 9
    loops[T3_FRIDGE], T3_AT[T3_FRIDGE] = things([lambda l: M.fridge_open(l, True),
                                                 lambda l: M.fridge_open(l, False)])
    loops[T3_CUPB], T3_AT[T3_CUPB] = things([lambda l: M.cupboard_open(l, True),
                                             lambda l: M.cupboard_open(l, False)])
    loops[T3_DRAWER], T3_AT[T3_DRAWER] = things([lambda l: M.drawer_open(l, True),
                                                 lambda l: M.drawer_open(l, False)])
    tx_, ty_ = TAP

    def water(k, strong):
        def d(l):
            for y in range(ty_ + 3, COUNTER_Y):
                if strong or (y + k) % 2:
                    l.px(tx_ - 3, y, LCYAN if (y + k) % 3 else WHITE)
                if strong:
                    l.px(tx_ - 2, y, LBLUE if (y + k) % 2 else LCYAN)
        return d
    loops[T3_WATER], T3_AT[T3_WATER] = cel_of([water(0, True), water(1, True), water(2, True)])
    loops[T3_DRIP], T3_AT[T3_DRIP] = cel_of([water(0, False), water(1, False)])

    def phone(l):
        x, y = PHONE
        l.rect(x, y - 1, x + 3, y, BLACK)
        l.hline(x + 1, x + 2, y - 1, DGREY)

    def bottle(l):
        x, y = BOTTLE
        l.rect(x, y - 6, x + 2, y, BLACK)
        l.vline(x + 1, y - 5, y - 1, LCYAN)
        l.px(x + 1, y - 7, LBLUE)

    def mouse(l):
        x, y = MOUSE
        l.hline(x, x + 2, y, WHITE)
        l.px(x + 1, y - 1, LGREY)
    loops[T3_PHONE], T3_AT[T3_PHONE] = things([phone])
    loops[T3_BOTTLE], T3_AT[T3_BOTTLE] = things([bottle])
    loops[T3_MOUSE], T3_AT[T3_MOUSE] = things([mouse])
    # the fire's glow in the living room window at night (room 6)
    x1, y1, x2, y2 = LWIN
    top = y1 + 1 + (y2 - y1 - 2) // 4

    def glow(k):
        def d(l):
            rnd = random.Random(k)
            for x in range(x1 + 1, x2):
                if x == (x1 + x2) // 2:
                    continue
                h = rnd.randrange(2, 6)
                for y in range(top - h, top):
                    l.px(x, y, LRED if top - y < 2 + k % 2 else RED)
        return d
    global GLOW6
    loops[T3_GLOW], GLOW6 = cel_of([glow(0), glow(1), glow(2)])
    T3_AT[T3_GLOW] = GLOW6
    open(f"{out_dir}/view/13.agiview", "wb").write(build_view(loops))


def view14(out_dir):
    loops = [None] * 3
    combos = [(True, True), (False, True), (True, False), (False, False)]   # (pack, clothes)
    loops[T4_CLOSET], T4_AT[T4_CLOSET] = things(
        [(lambda l, a=a, b=b: M.closet_open(l, a, b)) for a, b in combos])
    loops[T4_CABINET], T4_AT[T4_CABINET] = things([lambda l: M.cabinet_open(l, True),
                                                   lambda l: M.cabinet_open(l, False)])
    loops[T4_RADIO], T4_AT[T4_RADIO] = things([M.radio])
    open(f"{out_dir}/view/14.agiview", "wb").write(build_view(loops))


def view15(out_dir):
    fx, fy = C.FIRE

    def fire(k):
        def d(l):
            rnd = random.Random(40 + k)
            for i in range(14):
                h = rnd.randrange(3, 10)
                x = fx + i
                for y in range(fy - h, fy + 1):
                    l.px(x, y, YELLOW if fy - y < h // 2 else LRED)
        return d

    def smoke(k):
        def d(l):
            sx, sy = C.SMOKE
            for j in range(22):
                y = sy - j
                cx = sx + 8 + round(j * 0.5) + ((j + k) % 3 - 1)
                w = 2 + j // 5
                l.hline(cx - w, cx + w, y, DGREY if (j + k) % 4 else BLACK)
        return d

    def blue(k):
        def d(l):
            l.rect(96, C.FAR_WALK - 14, 98, C.FAR_WALK - 13, LBLUE if k else LRED)
            l.rect(100, C.FAR_WALK - 14, 102, C.FAR_WALK - 13, LRED if k else LBLUE)
        return d
    loops = [None] * 3
    loops[T5_FIRE], T5_AT[T5_FIRE] = cel_of([fire(0), fire(1), fire(2)])
    loops[T5_SMOKE], T5_AT[T5_SMOKE] = cel_of([smoke(0), smoke(1), smoke(2)])
    loops[T5_BLUE], T5_AT[T5_BLUE] = cel_of([blue(0), blue(1)])
    open(f"{out_dir}/view/15.agiview", "wb").write(build_view(loops))


def sounds(out_dir):
    def w(n, voices):
        open(f"{out_dir}/sound/{n}.agisound", "wb").write(build_sound(voices))
    # 20 a shot next door: a crack, a thump
    w(20, [tone_voice([("C2", 1), ("R", 1)], 0, 6, vol=0),
           b"\xFF\xFF", b"\xFF\xFF",
           noise_voice([(3, 4 | 2, 0), (4, 4 | 3, 2), (6, 4 | 3, 6), (8, 4 | 3, 10), (2, 0, 15)])])
    # 21 a siren, far off
    wail = []
    for _ in range(4):
        wail += [("A4", 2), ("B4", 1), ("C5", 1), ("D5", 2), ("C5", 1), ("B4", 1)]
    w(21, [tone_voice(wail, 0, 8, vol=7, gap=0)])
    # 22 a lamp's tick
    w(22, [tone_voice([("C7", 1)], 0, 2, vol=5), b"\xFF\xFF", b"\xFF\xFF",
           noise_voice([(2, 4 | 1, 6), (1, 0, 15)])])
    # 23 the power dying: everything that hums, winding down
    notes = ["A3", "G3", "F3", "E3", "D3", "C3", "B2", "A2", "G2", "F2", "E2", "D2", "C2"]
    w(23, [tone_voice([(n, 1) for n in notes], 0, 5, vol=3, gap=0),
           tone_voice([(n, 1) for n in notes[2:]] + [("R", 2)], 1, 5, vol=6, gap=0)])
    # 24 the emergency tone on the radio
    beeps = [("A5", 2), ("R", 1)] * 3 + [("E5", 6), ("R", 2)]
    w(24, [tone_voice(beeps, 0, 7, vol=4), tone_voice([("R", 9), ("A4", 6), ("R", 2)], 1, 7, vol=6)])


def build(out_dir, preview_dir=None):
    old = f"{out_dir}/pic/2.agipic"
    if os.path.exists(old):
        os.remove(old)                         # kit.py's black placeholder
    pics = {1: earth_pic(1), 101: earth_pic(101), 104: earth_pic(104),
            201: C.city(True), 2: C.street(True), 102: C.facade(True),
            103: M.apartment("lit"), 202: card_pic(),
            3: M.apartment("day"), 203: M.apartment("eve"),
            4: M.bedroom("day"), 204: M.bedroom("eve"),
            205: C.below("morning"), 5: C.below("noon"), 105: C.below("eve"),
            6: M.apartment("night"), 106: M.apartment("dawn")}
    for n, p in pics.items():
        save(p, out_dir, preview_dir, n)
    view10(out_dir, pics)
    view11(out_dir)
    view12(out_dir, preview_dir)
    view13(out_dir)
    view14(out_dir)
    view15(out_dir)
    sounds(out_dir)


def spots():
    """Build the views in memory so that DIFF_AT, T3_AT... are filled (the
    logic generator calls this)."""
    import tempfile
    d = tempfile.mkdtemp()
    for sub_ in ("pic", "view", "sound"):
        os.makedirs(os.path.join(d, sub_))
    build(d)
    return d
