"""PIC 5: kitchen and living room on the deck above the bathroom.

From left to right: the hatch with the ladder coming up from the bathroom,
the gravity control panel, a simple kitchen block with a fruit basket, an
American fridge, a window over the couch, and the doorway to the cockpit.
The table with its hanging lamp stands in front.

Views:
35 inflatable doll (floating / lying)   36 gravity button (off / on)
37 freezer open (with / without fish)   38 fridge open
39 cupboard open (jar)                  2  Stanley floating (ego in zero-G)
"""

from agi import *
from cutaway import back_wall, doorway, hull, outline_rect, rust_drip, space
from stanley import FRONT_TOP, UNIFORM

HULL_T, HULL_B = 50, 136
IN_L, IN_R = 22, 150
CEIL, WALL_B, FLOOR_F = 60, 106, 125

HATCH_X = 25
PANEL = (42, 66, 54, 80)
KITCHEN_X1, KITCHEN_X2 = 57, 92
FRIDGE_X1, FRIDGE_X2 = 94, 111
WINDOW = (116, 68, 138, 84)
COUCH_X1, COUCH_X2 = 113, 140
TABLE = (113, 124)


def hatch(p):
    """Open floor hatch with the top of the ladder from the bathroom."""
    v = p.vis
    x = HATCH_X
    v.rect(x, WALL_B + 1, x + 12, WALL_B + 7, BLACK)
    v.hline(x - 1, x + 13, WALL_B + 8, YELLOW)
    v.hline(x - 1, x + 13, WALL_B + 1, YELLOW)
    for lx in (x + 2, x + 10):
        v.rect(lx - 1, WALL_B - 8, lx + 1, WALL_B + 7, BLACK)
        v.vline(lx, WALL_B - 8, WALL_B + 7, LGREY)
    v.hline(x + 3, x + 9, WALL_B - 4, LGREY)
    v.hline(x + 3, x + 9, WALL_B + 2, LGREY)


def poster(p):
    """Faded travel poster: a desert sun and a lonely cactus."""
    v = p.vis
    x1, y1, x2, y2 = 26, 66, 38, 84
    outline_rect(v, x1 - 1, y1 - 1, x2 + 1, y2 + 1, LCYAN)
    v.ellipse(35, 70, 1, 2, YELLOW)
    v.rect(x1, 78, x2, y2, YELLOW)
    v.hline(x1, x2, 78, BROWN)
    v.rect(30, 71, 30, 80, GREEN)
    v.rect(28, 73, 28, 75, GREEN)
    v.rect(32, 72, 32, 74, GREEN)
    v.px(29, 75, GREEN)
    v.px(31, 74, GREEN)
    v.hline(x1 + 1, x2 - 1, y1 + 1, RED)


def panel(p):
    """Gravity control panel; the button itself is a view."""
    v = p.vis
    x1, y1, x2, y2 = PANEL
    outline_rect(v, x1, y1, x2, y2, LGREY)
    v.rect(x1 + 2, y1 + 2, x2 - 2, y1 + 4, BLACK)       # little label strip
    for x in range(x1 + 3, x2 - 2, 2):
        v.px(x, y1 + 3, LGREEN)
    v.ellipse((x1 + x2) // 2, y1 + 9, 3, 3, BLACK)      # button socket
    v.hline(x1 + 2, x2 - 2, y2 - 2, YELLOW)


def kitchen(p):
    v = p.vis
    x1, x2 = KITCHEN_X1, KITCHEN_X2
    # upper cupboards
    outline_rect(v, x1 + 1, 66, x2 - 1, 79, WHITE)
    v.vline((x1 + x2) // 2, 66, 79, BLACK)
    for hx in ((x1 + x2) // 2 - 3, (x1 + x2) // 2 + 2):
        v.rect(hx, 75, hx + 1, 76, DGREY)
    v.hline(x1 + 2, x2 - 2, 78, LGREY)
    # back splash tiles between cupboards and counter
    v.rect(x1, 80, x2, 87, LCYAN)
    for x in range(x1, x2 + 1, 5):
        v.vline(x, 80, 87, LBLUE)
    # counter top
    v.rect(x1 - 1, 88, x2 + 1, 91, BLACK)
    v.rect(x1, 89, x2, 90, LGREY)
    v.hline(x1, x2, 89, WHITE)
    # base cabinets: a column of three drawers and two doors
    outline_rect(v, x1, 91, x2, WALL_B, WHITE)
    for y in (96, 101):
        v.hline(x1, x1 + 11, y, BLACK)
    v.vline(x1 + 11, 91, WALL_B, BLACK)
    for y in (93, 98, 103):
        v.hline(x1 + 4, x1 + 7, y, DGREY)
    v.vline(x1 + 23, 91, WALL_B, BLACK)
    for hx in (x1 + 21, x1 + 25):
        v.rect(hx, 96, hx, 99, DGREY)
    v.rect(x1, WALL_B - 1, x2, WALL_B, DGREY)
    # a kettle and the fruit basket on the counter
    v.rect(x1 + 3, 83, x1 + 8, 87, BLACK)
    v.rect(x1 + 4, 84, x1 + 7, 87, LRED)
    v.px(x1 + 9, 85, BLACK)
    v.hline(x1 + 4, x1 + 7, 82, BLACK)
    basket_x = x2 - 12
    v.poly([(basket_x, 84), (basket_x + 10, 84), (basket_x + 9, 87), (basket_x + 1, 87)], BROWN)
    v.hline(basket_x, basket_x + 10, 84, YELLOW)
    for i, (bx, by) in enumerate(((basket_x + 2, 81), (basket_x + 4, 80), (basket_x + 6, 80),
                                  (basket_x + 8, 81))):
        v.rect(bx, by, bx + 1, by + 3, YELLOW)
        v.px(bx, by - 1, BROWN)
    v.px(basket_x + 5, 79, BROWN)


def fridge(p):
    """American side-by-side fridge: freezer left, fridge right."""
    v = p.vis
    x1, x2 = FRIDGE_X1, FRIDGE_X2
    mid = (x1 + x2) // 2
    outline_rect(v, x1, 63, x2, WALL_B, WHITE)
    v.vline(mid, 63, WALL_B, BLACK)
    v.vline(x2 - 1, 64, WALL_B - 1, LGREY)
    v.vline(mid - 1, 64, WALL_B - 1, LGREY)
    for hx in (mid - 3, mid + 2):                      # handles
        v.rect(hx, 76, hx, 90, DGREY)
    outline_rect(v, x1 + 2, 70, x1 + 6, 77, DGREY)     # ice dispenser
    v.rect(x1 + 3, 75, x1 + 5, 76, LCYAN)
    v.rect(x1, WALL_B - 2, x2, WALL_B, DGREY)
    # fridge magnets
    v.px(mid + 4, 70, RED)
    v.px(mid + 6, 72, YELLOW)
    v.px(mid + 3, 74, LGREEN)


def window(p):
    v = p.vis
    x1, y1, x2, y2 = WINDOW
    v.rect(x1 - 3, y1 - 3, x2 + 3, y2 + 3, BLACK)
    v.rect(x1 - 2, y1 - 2, x2 + 2, y2 + 2, LGREY)
    v.hline(x1 - 2, x2 + 2, y1 - 2, WHITE)
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    for x, y, c in ((120, 72, WHITE), (133, 70, LGREY), (126, 80, DGREY), (136, 79, WHITE)):
        v.px(x, y, c)
    # a sliver of the orange planet in the corner
    for y in range(y1, y2 + 1):
        for x in range(x1, x1 + 6):
            if ((x - x1 - 1) / 6) ** 2 + ((y - y2 - 4) / 8) ** 2 <= 1:
                v.px(x, y, GREEN if (x + y) % 5 else LMAGENTA)


def couch(p):
    v = p.vis
    x1, x2 = COUCH_X1, COUCH_X2
    outline_rect(v, x1, 90, x2, WALL_B, RED)             # backrest + seat block
    v.rect(x1 + 2, 92, x2 - 2, 97, LRED)
    v.hline(x1 + 1, x2 - 1, 98, BLACK)
    v.vline((x1 + x2) // 2, 98, WALL_B - 3, BLACK)
    v.rect(x1 - 2, 94, x1 + 1, WALL_B, BLACK)            # armrests
    v.rect(x1 - 1, 95, x1, WALL_B - 1, RED)
    v.rect(x2 - 1, 94, x2 + 2, WALL_B, BLACK)
    v.rect(x2, 95, x2 + 1, WALL_B - 1, RED)
    v.rect(x1 + 4, 93, x1 + 8, 96, YELLOW)               # a cushion
    v.px(x1 + 6, 94, BROWN)


def table(p):
    """Table in front, with a lamp hanging over it from the ceiling."""
    v, pr = p.vis, p.pri
    x, base = TABLE
    pri = band(base)
    parts = [
        (x - 1, base - 14, x + 21, base - 11, BLACK),
        (x, base - 13, x + 20, base - 12, BROWN),
        (x + 1, base - 10, x + 3, base, BLACK),
        (x + 2, base - 10, x + 2, base - 1, BROWN),
        (x + 17, base - 10, x + 19, base, BLACK),
        (x + 18, base - 10, x + 18, base - 1, BROWN),
    ]
    for x1, y1, x2, y2, c in parts:
        v.rect(x1, y1, x2, y2, c)
        pr.rect(x1, y1, x2, y2, pri)
    v.hline(x, x + 20, base - 13, YELLOW)
    # a plate and a mug on the table
    v.rect(x + 5, base - 15, x + 9, base - 15, WHITE)
    v.rect(x + 13, base - 17, x + 15, base - 15, LCYAN)
    pr.rect(x + 5, base - 17, x + 15, base - 15, pri)
    pr.rect(x, base - 6, x + 20, base, 0)          # footprint
    # hanging lamp
    cx = x + 10
    v.vline(cx, CEIL + 5, 84, BLACK)
    v.poly([(cx - 2, 85), (cx + 2, 85), (cx + 5, 90), (cx - 5, 90)], BLACK)
    v.poly([(cx - 1, 86), (cx + 1, 86), (cx + 4, 89), (cx - 4, 89)], YELLOW)
    v.hline(cx - 2, cx + 2, 91, WHITE)


def cables(p):
    v = p.vis
    import math
    for x0, x1, sag, c in ((24, 56, 5, LGREEN), (58, 92, 6, LMAGENTA)):
        for x in range(x0, x1 + 1):
            t = (x - x0) / (x1 - x0)
            v.px(x, round(CEIL + 4 + sag * math.sin(math.pi * t)), c)
    v.rect(78, CEIL + 4, 82, CEIL + 5, BLACK)       # alarm lamp mount


def build(out_dir, preview_dir=None):
    p = Picture()
    space(p, 31)
    hull(p, HULL_T, HULL_B, (IN_L, CEIL, IN_R, FLOOR_F))
    back_wall(p, IN_L, IN_R, CEIL, WALL_B, FLOOR_F, seams=(40, 112))
    doorway(p, 142, IN_R, CEIL, WALL_B + 6)
    v, pr = p.vis, p.pri
    v.vline(141, CEIL + 5, FLOOR_F, BLACK)
    v.vline(IN_L + 1, CEIL + 5, FLOOR_F, BLACK)
    pr.vline(IN_L + 1, CEIL, FLOOR_F + 1, 0)
    pr.vline(IN_R - 1, CEIL, FLOOR_F + 1, 0)
    for x, y, n in ((34, 96, 6), (55, 97, 5), (139, 96, 6)):
        rust_drip(v, x, y, n)
    # a little staircase of three treads up to the cockpit doorway
    for x0, top in ((135, 121), (140, 116), (145, 111)):
        v.rect(x0 - 1, top - 1, 149, FLOOR_F - 1, BLACK)
        v.rect(x0, top, 149, FLOOR_F - 1, DGREY)
        v.hline(x0, 149, top, YELLOW)
        v.hline(x0, 149, top + 1, LGREY)
    poster(p)
    cables(p)
    hatch(p)
    panel(p)
    kitchen(p)
    fridge(p)
    window(p)
    couch(p)
    table(p)
    p.save(f"{out_dir}/pic/5.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic5.png", scale=2)
    build_views(out_dir, preview_dir)


# ---------------------------------------------------------------------------
# Views
# ---------------------------------------------------------------------------

DOLL = [
    "...YYY...",
    "..YYYYY..",
    "..YsssY..",
    "..sksks..",
    "..sssss..",
    "...sRs...",
    "...sss...",
    "s..sss..s",
    "ss.rrr.ss",
    ".srrrrrs.",
    "..rrrrr..",
    "..rrrrr..",
    "..sssss..",
    "..ss.ss..",
    "..ss.ss..",
    ".ss...ss.",
    ".ss...ss.",
    "ss.....ss",
]

DOLL_LYING = [
    "............YYY.",
    "ss....ss..YYYYYY",
    "sssrrrrrssssksks",
    "sssrrrrrrsss.sRs",
    "ss....ss..s...s.",
]


def doll_cels():
    m = {"Y": YELLOW, "s": LMAGENTA, "k": BLACK, "R": RED, "r": RED}
    up = Cel(DOLL, m)
    tilt = Cel(DOLL[1:] + [DOLL[0].replace("Y", ".")], m)
    return [up, tilt, Cel(DOLL_LYING, m)]


def button_cels():
    return [Cel([".rr.", "rRRr", "rRRr", ".rr."], {"r": RED, "R": LRED}),
            Cel([".gg.", "gGGg", "gGGg", ".gg."], {"g": GREEN, "G": LGREEN})]


def freezer_cels():
    """The freezer door swung open: frosty shelves, and maybe the fish."""
    rows = []
    w, h = 9, 43
    for y in range(h):
        r = ""
        for x in range(w):
            if x in (0, w - 1) or y in (0, h - 1):
                r += "k"
            elif y in (12, 24, 34):
                r += "W"
            else:
                r += "C" if (x + y) % 5 else "W"
        rows.append(r)
    with_fish = [list(r) for r in rows]
    # goldfish frozen in an ice cube on the middle shelf
    cube = ["kkkkk", "kCOCk", "kOOOk", "kCOWk", "kkkkk"]
    for j, line in enumerate(cube):
        for i, ch in enumerate(line):
            with_fish[19 + j][2 + i] = ch
    m = {"k": BLACK, "W": WHITE, "C": LCYAN, "O": LRED}
    return [Cel(["".join(r) for r in with_fish], m), Cel(rows, m)]


def fridge_cel():
    """The fridge door open: three shelves of thirty-seven-year-old food."""
    rows = []
    w, h = 8, 43
    for y in range(h):
        r = ""
        for x in range(w):
            if x in (0, w - 1) or y in (0, h - 1):
                r += "k"
            elif y in (12, 24, 34):
                r += "L"
            else:
                r += "W"
        rows.append(r)
    grid = [list(r) for r in rows]
    for x, y, c in ((2, 8, "G"), (3, 8, "G"), (4, 9, "G"), (2, 9, "B"), (3, 10, "B"),
                    (5, 20, "Y"), (5, 21, "Y"), (2, 21, "G"), (3, 30, "B"), (4, 30, "G"),
                    (5, 31, "G"), (2, 39, "C"), (3, 39, "C"), (2, 38, "C")):
        grid[y][x] = c
    m = {"k": BLACK, "W": WHITE, "L": LGREY, "G": GREEN, "B": BROWN, "Y": YELLOW, "C": LCYAN}
    return Cel(["".join(r) for r in grid], m)


def cupboard_cel():
    """The left upper cupboard open, with the cookie jar inside."""
    rows = [
        "kkkkkkkkkkkkkkkkkk",
        "kDDDDDDDDDDDDDDDDk",
        "kDDDDDDDDDDDDDDDDk",
        "kDDDDDDkkkkkDDDDDk",
        "kDDDDDkCCCCCkDDDDk",
        "kDDDDkCrrrrrCkDDDk",
        "kDDDDkCCCCCCCkDDDk",
        "kDDDDkCCCCCCCkDDDk",
        "kDDDDkCCCCCCCkDDDk",
        "kDDDDDkkkkkkkDDDDk",
        "kLLLLLLLLLLLLLLLLk",
        "kDDLLDDDDDDDDLLDDk",
        "kDDLLDDDDDDDDLLDDk",
        "kkkkkkkkkkkkkkkkkk",
    ]
    return Cel(rows, {"k": BLACK, "D": DGREY, "C": LCYAN, "r": RED, "L": LGREY})


def float_cels():
    """Stanley floating in zero-G: arms up beside his head, legs dangling."""
    legs_a = [
        "...gg..gg..",
        "...gg..gg..",
        "..gg....gg.",
        "..gd....dg.",
        ".kk......kk",
        ".kk......kk",
    ]
    legs_b = [
        "...gg..gg..",
        "...gg...gg.",
        "...gg...gg.",
        "..gd.....dg",
        "..kk.....kk",
        "..kk......k",
    ]
    frames = []
    for legs, lift in ((legs_a, 0), (legs_b, 1)):
        rows = [list(r) for r in FRONT_TOP]
        # take the hanging sleeves and hands away...
        for r in rows[8:]:
            for i in (0, 1, 2, 8, 9, 10):
                if r[i] in "pPs":
                    r[i] = "."
        # ...and raise the arms up along the head
        for y in range(1 + lift, 10):
            rows[y][0], rows[y][1] = "P", "p"
            rows[y][10] = "p"
        rows[lift][0] = rows[lift][1] = "s"
        rows[lift][10] = "s"
        frames.append(Cel(["".join(r) for r in rows] + legs, UNIFORM))
    return frames


def build_views(out_dir, preview_dir):
    views = {35: [doll_cels()], 36: [button_cels()], 37: [freezer_cels()],
             38: [[fridge_cel()]], 39: [[cupboard_cel()]], 2: [float_cels()]}
    for num, loops in views.items():
        open(f"{out_dir}/view/{num}.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels([c for loops in views.values() for l in loops for c in l],
                     f"{preview_dir}/views_kitchen.png", scale=5)
