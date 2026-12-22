"""Views for the things lying about on the scrap planet (part 3).

VIEW 72: hull plates on the sand, for scanning (logic 80).
  0 big plate, 1 medium plate leaning on its edge, 2 small square plate,
  3 thick plate, 4 thin bent sheet, 5 rusty plate
VIEW 75: nose cones. 0 a battle cruiser's (huge), 1 a freighter's (the
  right one), 2 a toy rocket's (tiny)
VIEW 76: small things. 0 wire cutters, 1 a droid battery, 2 a droid wheel,
  3 a droid arm, 4 a maintenance form, 5 the lift override key
VIEW 77: the guard's laser. 0 the bolt (2 cels), 1 Stanley zapped: a flash,
  then a smoking heap of suit (3 cels)
VIEW 78: Stanley sinking into the hot sand (6 cels, end on a few bubbles)
"""

from agi import *
from droid import G, arm as droid_arm, wheel as droid_wheel, CMAP as DROID
from stanley_suit import suit_frame, HELMET_FRONT, front_extras, FRONT_FRAMES

PLATE = {"k": BLACK, "g": LGREY, "w": WHITE, "d": DGREY, "o": BROWN, "y": YELLOW,
         "r": RED, "R": LRED, "c": LCYAN, "C": CYAN, "b": BLUE, "B": LBLUE, "s": YELLOW}


def plate(w, h, lean=0, thick=1, fill="g", rust=0):
    g = G(w + abs(lean) + 2, h + thick + 1)
    x0 = max(0, -lean)
    for y in range(h):
        t = y / max(1, h - 1)
        xa = round(x0 + lean * (1 - t))
        g.rect(xa, y, xa + w - 1, y, fill)
        g.px(xa, y, "k")
        g.px(xa + w - 1, y, "k")
    g.rect(x0, h, x0 + w - 1, h + thick - 1, "d")
    g.rect(round(x0 + lean), 0, round(x0 + lean) + w - 1, 0, "k")
    g.rect(x0, h + thick - 1, x0 + w - 1, h + thick - 1, "k")
    for k in range(2, w - 2, 4):
        g.px(round(x0 + lean * 0.5) + k, max(1, h // 2), "d")
    for k in range(rust):
        g.px(x0 + 2 + (k * 5) % max(1, w - 4), 1 + (k * 3) % max(1, h - 2), "o")
    return g.rows()


def view72():
    return [[Cel(plate(26, 7, lean=3, thick=2), PLATE)],
            [Cel(plate(14, 12, lean=0, thick=2, fill="w"), PLATE)],
            [Cel(plate(9, 6, lean=2, thick=1), PLATE)],
            [Cel(plate(16, 8, lean=2, thick=4), PLATE)],
            [Cel(plate(20, 6, lean=-3, thick=1, fill="w"), PLATE)],
            [Cel(plate(17, 8, lean=2, thick=2, rust=6), PLATE)]]


def nose(w, h, body="g", tip="R"):
    g = G(w + 2, h + 2)
    cy = h // 2
    for x in range(w):
        t = x / max(1, w - 1)
        hh = round(cy * (1 - t ** 1.6))
        g.rect(x, cy - hh, x, cy + hh, body)
        g.px(x, cy - hh, "k")
        g.px(x, cy + hh, "k")
    g.rect(0, 0, 0, h - 1, "k")
    for x in range(w - max(2, w // 6), w + 1):
        if g.a[cy][min(x, w - 1)] != ".":
            g.px(x, cy, tip)
    g.rect(w // 3, cy - 1, w // 3 + max(1, w // 8), cy, "c")
    for y in range(1, h - 1, 3):
        g.px(2, y, "d")
    return g.rows()


def view75():
    return [[Cel(nose(36, 17, "g", "R"), PLATE)],
            [Cel(nose(20, 11, "w", "b"), PLATE)],
            [Cel(nose(7, 5, "R", "y"), PLATE)]]


def cutters():
    return [".k.....k.",
            "kgk...kgk",
            ".kgk.kgk.",
            "..kgkgk..",
            "...kdk...",
            "..kRkRk..",
            ".kRk.kRk.",
            "kRk...kRk",
            "kk.....kk"]


def battery():
    g = G(9, 8)
    g.box(0, 1, 8, 7, "d")
    g.rect(1, 2, 7, 3, "o")
    g.rect(2, 5, 6, 5, "C")
    g.px(2, 0, "k")
    g.px(6, 0, "k")
    return g.rows()


def wheel_item():
    g = G(10, 10)
    droid_wheel(g, 4, 4, 0, side=True)
    return g.rows()


def arm_item():
    g = G(8, 12)
    droid_arm(g, 3, 0, 1)
    return g.rows()


def form():
    g = G(10, 8)
    g.box(0, 0, 9, 7, "c")
    for y in (2, 4, 6):
        g.rect(2, y, 7, y, "d")
    g.px(7, 1, "R")
    return g.rows()


def key():
    return ["..kkk.....",
            ".kyyyk....",
            "kyk.kykkkk",
            ".kyyykyyyk",
            "..kkk.kk.k"]


SMALL = dict(PLATE, **{"C": LCYAN, "e": LCYAN})


def view76():
    return [[Cel(cutters(), PLATE)],
            [Cel(battery(), DROID)],
            [Cel(wheel_item(), DROID)],
            [Cel(arm_item(), DROID)],
            [Cel(form(), dict(PLATE, c=WHITE))],
            [Cel(key(), PLATE)]]


def view77():
    bolt = [Cel(["RRRyyy"], PLATE), Cel(["yyyRRR"], PLATE)]
    flash = Cel(["....yyy....", "..yywwwyy..", ".ywwwwwwwy.", "ywwwwwwwwwy",
                 ".ywwwwwwwy.", "..yywwwyy..", "....yyy...."], PLATE)
    heap = Cel(["....d......",
                "...d.d.....",
                "....d..d...",
                "..kkkkk....",
                ".kwwwwwk...",
                ".kwbbbwk...",
                "kkwwwwwkkk.",
                "kdgdgdgdgdk",
                ".kkkkkkkkk."], PLATE)
    heap2 = Cel(["...d.......",
                 "....d.d....",
                 "...d.......",
                 "..kkkkk....",
                 ".kwwwwwk...",
                 ".kwbbbwk...",
                 "kkwwwwwkkk.",
                 "kdgdgdgdgdk",
                 ".kkkkkkkkk."], PLATE)
    return [bolt, [flash, heap, heap2]]


def view78():
    """Stanley in his suit sinking: the front cel with fewer and fewer rows,
    a ring of sand round what's left of him."""
    base = suit_frame(FRONT_FRAMES[1], HELMET_FRONT, front_extras)
    cels = []
    h = len(base)
    for k in (0, 6, 12, 18, 24, h):
        rows = base[:max(0, h - k)]
        w = len(base[0])
        sandline = "R" + "y" * (w - 2) + "R"
        out = rows + [sandline]
        if k == h:
            out = ["..R..R..", ".y.yy.y.", "yyyyyyyy"]
        cels.append(Cel(out, dict(PLATE, **{"W": WHITE, "L": LGREY, "D": DGREY,
                                              "B": LCYAN, "h": BROWN, "s": LRED,
                                              "r": RED, "o": BLACK, "G": DGREY})))
    return [cels]


def build(out_dir, preview_dir=None):
    out = []
    for num, fn in ((72, view72), (75, view75), (76, view76), (77, view77), (78, view78)):
        loops = fn()
        open(f"{out_dir}/view/{num}.agiview", "wb").write(build_view(loops))
        out += [c for l in loops for c in l]
    if preview_dir:
        preview_cels(out, f"{preview_dir}/views_scrap.png", scale=5)
