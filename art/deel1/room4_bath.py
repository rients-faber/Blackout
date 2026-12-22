"""PIC 4: the ship's grimy little bathroom, as a cutaway of the hull.

The hull runs on to both sides: left back to the sleeping cabin, right on to
the kitchen. Inside: toilet (with the half-used manual on a nail next to
it), sink and mirror, a small round window and a shower with a mouldy
curtain.

Views drawn on top (they can change or be taken):
30 toilet brush in its holder   31 toothpaste   32 mirror (grimy / clean)
33 last sheet of toilet paper   34 the manual on its nail
"""

import random

from agi import *
from cutaway import back_wall, doorway, hull, outline_rect, rust_drip, space

HULL_T, HULL_B = 50, 136
IN_L, IN_R = 28, 132
CEIL, WALL_B, FLOOR_F = 60, 112, 125

TOILET_X = 40
SINK_X = 72
SHOWER_X = 104
LADDER_X = 93


def tiles(v, x1, y1, x2, y2, base=LCYAN, grout=LGREY, size=6):
    v.rect(x1, y1, x2, y2, base)
    for y in range(y1, y2 + 1, size):
        v.hline(x1, x2, y, grout)
    for x in range(x1, x2 + 1, size):
        v.vline(x, y1, y2, grout)


def interior(p):
    v, pr = p.vis, p.pri
    back_wall(p, IN_L, IN_R, CEIL, WALL_B, FLOOR_F, seams=(), wainscot=12)
    # white tiles on the wall behind the toilet and sink
    v.rect(IN_L + 7, CEIL + 14, IN_R - 7, WALL_B - 13, WHITE)
    for y in range(CEIL + 14, WALL_B - 12, 6):
        v.hline(IN_L + 7, IN_R - 7, y, LGREY)
    for x in range(IN_L + 7, IN_R - 6, 6):
        v.vline(x, CEIL + 14, WALL_B - 13, LGREY)
    v.rect(IN_L + 6, CEIL + 13, IN_R - 6, CEIL + 13, BLACK)
    # black and white floor tiles
    for y in range(WALL_B + 1, FLOOR_F):
        for x in range(IN_L + 6, IN_R - 5):
            v.px(x, y, WHITE if ((x // 6) + ((y - WALL_B - 1) // 4)) % 2 else DGREY)
    v.hline(IN_L, IN_R, FLOOR_F, BLACK)
    doorway(p, IN_L, IN_L + 5, CEIL, FLOOR_F)
    v.vline(IN_L + 6, CEIL + 5, FLOOR_F, BLACK)
    v.rect(78, CEIL + 4, 82, CEIL + 5, BLACK)       # lamp mount
    pr.vline(IN_R - 1, WALL_B, FLOOR_F + 1, 0)      # the right-hand wall
    for x, y, n in ((36, 98, 5), (64, 99, 4), (101, 100, 6), (127, 99, 4)):
        rust_drip(v, x, y, n)
    # a little mould in the corners, kept tidy
    for x, y in ((35, 73), (36, 74), (34, 75), (124, 74), (125, 75), (123, 76)):
        v.px(x, y, GREEN)


def toilet(p):
    """A modern wall-hung toilet: lid up, a side panel with blue lights."""
    v = p.vis
    x = TOILET_X
    # the lid, standing up against the wall
    v.ellipse(x + 7, 87, 6, 8, BLACK)
    v.ellipse(x + 7, 87, 5, 7, LGREY)
    v.ellipse(x + 7, 87, 4, 5, WHITE)
    v.rect(x + 6, 79, x + 8, 80, BLACK)
    v.px(x + 7, 80, LBLUE)                       # a little sensor
    # side panel with the flush lights, and the air freshener on top
    outline_rect(v, x + 13, 88, x + 16, 106, LGREY)
    v.vline(x + 14, 89, 105, WHITE)
    for y in (96, 98, 100):
        v.px(x + 15, y, LCYAN if y != 96 else LBLUE)
    v.rect(x + 14, 84, x + 15, 87, LMAGENTA)
    v.px(x + 14, 83, WHITE)
    # seat ring and bowl opening
    v.ellipse(x + 7, 98, 8, 3, BLACK)
    v.ellipse(x + 7, 98, 7, 2, WHITE)
    v.ellipse(x + 7, 98, 4, 1, DGREY)
    v.px(x + 5, 98, BROWN)                       # unspeakable
    v.px(x + 9, 98, BROWN)
    # the bowl, tapering down to the wall mount
    v.poly([(x - 1, 101), (x + 15, 101), (x + 12, 107), (x + 2, 107)], BLACK)
    v.poly([(x, 101), (x + 14, 101), (x + 11, 106), (x + 3, 106)], WHITE)
    v.line(x + 12, 102, x + 11, 105, LGREY)
    v.hline(x + 2, x + 7, 103, LBLUE)            # light strip
    v.rect(x + 4, 108, x + 10, 109, BLACK)
    v.rect(x + 5, 108, x + 9, 108, LGREY)
    # the sign
    outline_rect(v, x - 1, 67, x + 15, 75, YELLOW)
    for i in range(x + 1, x + 14, 2):
        v.px(i, 70, BLACK)
        if i % 4:
            v.px(i, 73, BLACK)
    # the toilet roll holder: just a cardboard tube left
    v.rect(x + 18, 97, x + 26, 97, LGREY)
    v.rect(x + 20, 95, x + 24, 99, BROWN)
    v.vline(x + 22, 95, 99, YELLOW)
    # nail for the manual
    v.px(x + 22, 75, BLACK)
    v.px(x + 22, 76, DGREY)


def sink(p):
    """A sleek wall-hung basin with a blue light strip and a sensor tap."""
    v = p.vis
    x = SINK_X
    # round mirror frame (the glass itself is a view)
    v.ellipse(x + 9, 76, 9, 11, BLACK)
    v.ellipse(x + 9, 76, 8, 10, LGREY)
    v.ellipse(x + 9, 75, 7, 9, WHITE)
    v.ellipse(x + 9, 76, 7, 9, LGREY)
    # the tap comes out of the wall
    v.rect(x + 8, 89, x + 12, 90, BLACK)
    v.rect(x + 8, 91, x + 9, 93, BLACK)
    v.hline(x + 9, x + 11, 89, LGREY)
    v.px(x + 8, 91, LGREY)
    v.px(x + 11, 90, LBLUE)                      # sensor
    # basin
    v.poly([(x, 94), (x + 18, 94), (x + 16, 101), (x + 2, 101)], BLACK)
    v.poly([(x + 1, 95), (x + 17, 95), (x + 15, 100), (x + 3, 100)], WHITE)
    v.ellipse(x + 9, 95, 6, 0, LGREY)
    v.hline(x + 6, x + 12, 96, BROWN)            # the ring in the basin
    v.hline(x + 4, x + 14, 99, LBLUE)            # light strip
    v.line(x + 15, 96, x + 14, 99, LGREY)
    # wall bracket
    v.rect(x + 7, 102, x + 11, 104, BLACK)
    v.rect(x + 8, 102, x + 10, 103, DGREY)
    # toothbrush in a cup
    v.rect(x + 1, 90, x + 3, 93, LCYAN)
    v.vline(x + 2, 86, 89, LMAGENTA)
    v.px(x + 3, 86, WHITE)


def mats(p):
    """Two fluffy bath mats, one in front of the toilet and one at the sink."""
    v = p.vis
    for x1, x2 in ((TOILET_X - 1, TOILET_X + 15), (SINK_X + 1, SINK_X + 17)):
        v.rect(x1, 114, x2, 118, BLACK)
        v.rect(x1 + 1, 115, x2 - 1, 117, LBLUE)
        v.hline(x1 + 2, x2 - 2, 116, LCYAN)
        for x in range(x1, x2 + 1, 2):
            v.px(x, 119, WHITE)                  # fringe


def ladder(p):
    """Ladder up through a hatch in the ceiling, to the deck above."""
    v = p.vis
    x1, x2 = LADDER_X, LADDER_X + 8
    v.rect(x1 - 2, CEIL - 2, x2 + 2, CEIL + 5, BLACK)      # hatch in the ceiling
    v.hline(x1 - 2, x2 + 2, CEIL + 5, YELLOW)
    for x in (x1, x2):
        v.rect(x - 1, CEIL, x + 1, WALL_B, BLACK)
        v.vline(x, CEIL, WALL_B - 1, LGREY)
    for y in range(CEIL + 8, WALL_B - 2, 6):
        v.hline(x1 + 1, x2 - 1, y, BLACK)
        v.hline(x1 + 1, x2 - 1, y + 1, LGREY)
    v.rect(x1 + 1, WALL_B - 13, x2 - 1, WALL_B - 13, YELLOW)


def shower(p):
    v, pr = p.vis, p.pri
    x1, x2 = SHOWER_X, SHOWER_X + 20
    v.rect(x1 - 1, CEIL + 7, x2 + 1, WALL_B, BLACK)
    v.rect(x1, CEIL + 8, x2, WALL_B, LGREY)
    tiles(v, x1 + 2, CEIL + 10, x2 - 1, WALL_B - 2, LCYAN, BLUE, 5)
    v.rect(x1 + 1, WALL_B - 2, x2, WALL_B, DGREY)          # shower tray
    v.ellipse(x1 + 15, WALL_B - 1, 2, 0, BLACK)            # drain
    v.rect(x1 + 13, CEIL + 10, x1 + 14, CEIL + 16, LGREY)  # shower head
    v.rect(x1 + 11, CEIL + 16, x1 + 16, CEIL + 17, LGREY)
    v.hline(x1, x2, CEIL + 9, DGREY)                        # curtain rail
    # half-drawn curtain with folds and mould
    rnd = random.Random(7)
    for x in range(x1 + 1, x1 + 11):
        c = WHITE if x % 3 else LCYAN
        v.vline(x, CEIL + 10, WALL_B - 3 - (x % 2), c)
    for x, y in ((x1 + 2, WALL_B - 6), (x1 + 3, WALL_B - 5), (x1 + 5, WALL_B - 7),
                 (x1 + 8, WALL_B - 5), (x1 + 9, WALL_B - 6), (x1 + 4, WALL_B - 9)):
        v.px(x, y, GREEN)
    v.vline(x1 + 11, CEIL + 10, WALL_B - 3, BLACK)
    for x in range(x1 + 1, x1 + 11, 2):
        v.px(x, CEIL + 10, DGREY)
    # rubber duck
    v.rect(x1 + 14, WALL_B - 5, x1 + 17, WALL_B - 3, YELLOW)
    v.rect(x1 + 16, WALL_B - 7, x1 + 17, WALL_B - 6, YELLOW)
    v.px(x1 + 18, WALL_B - 6, BROWN)
    v.px(x1 + 17, WALL_B - 7, BLACK)


def floor_junk(p):
    v = p.vis
    # an old magazine on the floor, in front of the shower
    v.poly([(106, 118), (118, 118), (120, 122), (104, 122)], BLACK)
    v.poly([(107, 119), (117, 119), (118, 121), (106, 121)], LRED)
    v.hline(108, 115, 119, YELLOW)


def build(out_dir, preview_dir=None):
    p = Picture()
    space(p, 21)
    hull(p, HULL_T, HULL_B, (IN_L, CEIL, IN_R, FLOOR_F))
    interior(p)
    toilet(p)
    sink(p)
    ladder(p)
    shower(p)
    mats(p)
    floor_junk(p)
    p.save(f"{out_dir}/pic/4.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic4.png", scale=2)
    build_views(out_dir, preview_dir)


# ---------------------------------------------------------------------------
# Views
# ---------------------------------------------------------------------------

BRUSH = Cel([
    ".d.",
    ".d.",
    ".d.",
    ".d.",
    ".d.",
    "ggg",
    "gwg",
    "ggg",
    "LLL",
    "LLL",
    "LLL",
    "LLL",
], {"d": DGREY, "g": GREEN, "w": BROWN, "L": LBLUE})

TOOTHPASTE = Cel([
    "rWWWWW",
    "rWRWWW",
], {"r": RED, "W": WHITE, "R": RED})

PAPER_SHEET = Cel([
    "WWW",
    "WWW",
    "WWL",
    "WW.",
], {"W": WHITE, "L": LGREY})

MANUAL = Cel([
    "...k...",
    "kkkkkk.",
    "kYYYYOk",
    "kYYYYYk",
    "kYkkkYk",
    "kYYYYYk",
    "kYkkkYk",
    "kYYYYYk",
    "kYkkkYk",
    "kYYYYYk",
    "k.kk.kk",
], {"k": BLACK, "Y": YELLOW, "O": BROWN})


def mirror_cel(clean):
    """Round mirror glass, 13 x 17: light blue with diagonal reflections.
    Grimy: smeared with brown and grey. Clean: a lipstick message."""
    w, h = 13, 17
    rows = []
    for y in range(h):
        r = ""
        for x in range(w):
            if ((x - 6) / 6.5) ** 2 + ((y - 8) / 8.5) ** 2 > 1:
                r += "."
                continue
            stripe = (x + y) % 9 in (0, 1) or (x + y) % 9 == 5
            if not clean:
                # thick smears, a bit of glass showing through here and there
                import math
                smear = math.sin(x * 0.8 + 1.0) + math.sin(y * 0.55 + x * 0.35)
                if smear > 0.2:
                    r += "b"
                elif smear > -0.5:
                    r += "D"
                else:
                    r += "W" if stripe else "C"
            else:
                r += "W" if stripe else "C"
        rows.append(r)
    if clean:
        # a message scrawled in red lipstick
        for y, (a, b) in ((5, (3, 10)), (8, (2, 11)), (11, (3, 10))):
            rows[y] = rows[y][:a] + "".join("R" if (i % 3) else "C" for i in range(a, b)) + rows[y][b:]
    return Cel(rows, {"C": LCYAN, "W": WHITE, "b": BROWN, "D": DGREY, "R": RED})


def build_views(out_dir, preview_dir):
    views = {30: [BRUSH], 31: [TOOTHPASTE], 32: [mirror_cel(False), mirror_cel(True)],
             33: [PAPER_SHEET], 34: [MANUAL]}
    for num, cels in views.items():
        open(f"{out_dir}/view/{num}.agiview", "wb").write(build_view([cels]))
    if preview_dir:
        preview_cels([c for cs in views.values() for c in cs], f"{preview_dir}/views_bath.png", scale=6)
