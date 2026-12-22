"""PIC 6: the cockpit, seen from the back looking forward.

The cockpit sits in the middle of the screen inside the ship's blue hull,
with space and stars all around it, in proportion with the other rooms.
Through the wide windscreen the jungle planet comes rushing closer, in
front of a blue starry nebula. Hatches line the left and right walls; three
of them hide a lever behind a keyhole. The red pilot's seat faces the
control panel, the dead alien lies on the floor, and near the seat lies a
little photo card. Stanley comes in at the bottom.

Views:
50 hatches opened (one loop per hatch; lever hatches have a 'pulled' cel)
51 junk spilled from the hatches (loop per hatch)
52 the photo of Stanley: 0 close up, 1 the little card on the floor
53 blinking panel lights                            54 Stanley in the seat
55 disco ball   56 planet in the windscreen (growing)   57 the open floor
"""

import math
import random

from agi import *
from cutaway import jungle_color, outline_rect, rust_drip

# the room in one-point perspective
FRONT_T, FRONT_B, FRONT_L, FRONT_R = 28, 120, 25, 135   # near frame of the room
BACK_T, BACK_B, BACK_L, BACK_R = 40, 79, 52, 108        # the windscreen wall
FLOOR_BACK = 86         # back edge of the floor (front of the console)
CX = 80                 # vanishing line

# hatches: name -> (wall, t1, t2, v1, v2); t is depth along the side wall
# (0 near, 1 far), v is height on the wall (0 top, 1 bottom)
HATCHES = {
    "big":    ("L", 0.10, 0.34, 0.18, 0.78),
    "small":  ("L", 0.42, 0.55, 0.20, 0.38),
    "long":   ("L", 0.42, 0.72, 0.55, 0.68),
    "tiny":   ("L", 0.62, 0.68, 0.24, 0.32),
    "round":  ("R", 0.38, 0.58, 0.16, 0.48),
    "square": ("R", 0.40, 0.56, 0.58, 0.80),
    "tall":   ("R", 0.64, 0.80, 0.12, 0.82),
}
ORDER = ["big", "small", "long", "tiny", "round", "square", "tall"]
LEVER_HATCHES = ("round", "square", "tall")
POSTER = ("R", 0.04, 0.30, 0.28, 0.56)
SEAT = (72, 103)            # left x, base y
ALIEN = (36, 113)           # left x, base y
SIDE_CONSOLE = (112, 104, 135, 120)

OUTER = [(29, 22), (131, 22), (142, 31), (142, 117), (131, 126), (29, 126), (17, 117), (17, 31)]
INNER = [(33, FRONT_T), (127, FRONT_T), (FRONT_R, 34), (FRONT_R, 114), (127, FRONT_B),
         (33, FRONT_B), (FRONT_L, 114), (FRONT_L, 34)]


def lerp(a, b, t):
    return a + (b - a) * t


def wall_point(wall, t, v):
    """A point on a side wall at depth t and height fraction v."""
    if wall == "L":
        x = lerp(FRONT_L, BACK_L, t)
    else:
        x = lerp(FRONT_R, BACK_R, t)
    top = lerp(FRONT_T, BACK_T, t)
    bottom = lerp(FRONT_B, FLOOR_BACK, t)
    return round(x), round(lerp(top, bottom, v))


def wall_quad(spec):
    wall, t1, t2, v1, v2 = spec
    return [wall_point(wall, t1, v1), wall_point(wall, t2, v1),
            wall_point(wall, t2, v2), wall_point(wall, t1, v2)]


def hatch_quad(name):
    return wall_quad(HATCHES[name])


def mask(pts):
    m = Layer(0)
    m.poly(pts, 1)
    return m.a == 1


def hull_frame(p):
    """Space and stars all around the ship's blue hull, which frames the
    cockpit like the cutaways of the other rooms. Drawn last."""
    v, pr = p.vis, p.pri
    outer, inner = mask(OUTER), mask(INNER)
    rnd = random.Random(61)
    space = ~outer
    v.a[space] = BLACK
    for _ in range(110):
        x, y = rnd.randrange(160), rnd.randrange(168)
        if space[y, x]:
            v.px(x, y, rnd.choice((WHITE, WHITE, LGREY, DGREY, LCYAN)))
    band = outer & ~inner
    v.a[band] = BLUE
    pr.a[band | space] = 15
    for (xa, ya), (xb, yb) in zip(OUTER, OUTER[1:] + OUTER[:1]):
        c = LCYAN if (ya + yb) / 2 < 74 and (xa + xb) / 2 < 136 else LBLUE
        v.line(xa, ya, xb, yb, c)
    for (xa, ya), (xb, yb) in zip(INNER, INNER[1:] + INNER[:1]):
        v.line(xa, ya, xb, yb, BLACK)
    for (xa, ya), (xb, yb) in zip(OUTER, INNER):
        v.line(xa, ya, xb, yb, LBLUE)
    for x, y in ((21, 56), (21, 92), (138, 56), (138, 92), (60, 25), (100, 25), (60, 123), (100, 123)):
        v.px(x, y, LBLUE)


def room(p):
    v, pr = p.vis, p.pri
    inner = [(FRONT_L, FRONT_T), (FRONT_R, FRONT_T), (FRONT_R, FRONT_B), (FRONT_L, FRONT_B)]
    v.poly(inner, BLACK)
    pr.poly(inner, 4)
    # ceiling: blue panels, a light strip down the middle, light blue beams
    v.poly([(FRONT_L, FRONT_T), (FRONT_R, FRONT_T), (BACK_R, BACK_T), (BACK_L, BACK_T)], BLUE)
    for t in (0.35, 0.7):
        y = round(lerp(FRONT_T, BACK_T, t))
        v.hline(round(lerp(FRONT_L, BACK_L, t)), round(lerp(FRONT_R, BACK_R, t)), y, LBLUE)
    v.poly([(72, FRONT_T), (88, FRONT_T), (84, BACK_T), (76, BACK_T)], LGREY)
    v.poly([(75, FRONT_T), (85, FRONT_T), (82, BACK_T), (78, BACK_T)], LCYAN)
    for x0 in (42, 58, 102, 118):
        v.line(x0, FRONT_T, round(lerp(CX, x0, 0.6)), BACK_T, BLACK)
    # side walls: light blue panels like the rest of the ship
    for wall, xf, xb in (("L", FRONT_L, BACK_L), ("R", FRONT_R, BACK_R)):
        quad = [(xf, FRONT_T), (xb, BACK_T), (xb, FLOOR_BACK), (xf, FRONT_B)]
        v.poly(quad, LBLUE)
        for k, vv in enumerate((0.04, 0.1)):
            for t in range(0, 101):
                x, y = wall_point(wall, t / 100, vv)
                v.px(x, y, LCYAN if k % 2 == 0 else BLUE)
        for t in (0.36, 0.62, 0.88):
            a, b = wall_point(wall, t, 0.15), wall_point(wall, t, 1)
            v.line(*a, *b, BLUE)
            d = 1 if wall == "L" else -1
            v.line(a[0] + d, a[1], b[0] + d, b[1], LCYAN)
        for t in range(0, 101):
            x, y = wall_point(wall, t / 100, 0.15)
            v.px(x, y, LCYAN)
        v.line(xf, FRONT_T, xb, BACK_T, BLACK)
        v.line(xb, BACK_T, xb, FLOOR_BACK, BLACK)
        v.line(xf, FRONT_B, xb, FLOOR_BACK, BLACK)
        for t in range(0, 101, 2):          # a dark skirting along the floor
            x, y = wall_point(wall, t / 100, 0.94)
            x2, y2 = wall_point(wall, t / 100, 1.0)
            v.vline(x, y, y2, BLUE)
    # back wall around the windscreen
    v.rect(BACK_L, BACK_T, BACK_R, BACK_B, BLUE)
    v.frame(BACK_L, BACK_T, BACK_R, BACK_B, BLACK)
    pr.rect(BACK_L, BACK_T, BACK_R, BACK_B - 8, 6)       # the planet stays inside the glass
    # floor: dark grey diamond plates with a blue runner up to the seat
    floor = [(BACK_L, FLOOR_BACK), (BACK_R, FLOOR_BACK), (FRONT_R, FRONT_B), (FRONT_L, FRONT_B)]
    v.poly(floor, DGREY)
    fm = mask(floor)
    back_w, front_w = BACK_R - BACK_L, FRONT_R - FRONT_L

    def plate(x, y):
        w = lerp(back_w, front_w, (y - FLOOR_BACK) / (FRONT_B - FLOOR_BACK))
        X = (x - CX) / w * 7
        Z = front_w / w * 4.2
        return math.floor((X + Z) / 1.4), math.floor((X - Z) / 1.4)
    for y in range(FLOOR_BACK + 1, FRONT_B):
        for x in range(FRONT_L, FRONT_R):
            if fm[y, x] and (plate(x, y) != plate(x + 1, y) or plate(x, y) != plate(x, y + 1)):
                v.px(x, y, BLACK)
    runner = [(77, FLOOR_BACK), (83, FLOOR_BACK), (92, FRONT_B), (68, FRONT_B)]
    v.poly(runner, BLUE)
    v.line(77, FLOOR_BACK, 68, FRONT_B, LBLUE)
    v.line(83, FLOOR_BACK, 92, FRONT_B, BLACK)
    for x, y, n in ((30, 52, 3), (130, 60, 3), (41, 45, 2), (113, 76, 2)):
        rust_drip(v, x, y, n)
    # ego stays on the floor
    pr.hline(BACK_L, BACK_R, FLOOR_BACK + 1, 0)
    pr.line(BACK_L, FLOOR_BACK, FRONT_L, FRONT_B, 0)
    pr.line(BACK_L + 1, FLOOR_BACK, FRONT_L + 1, FRONT_B, 0)
    pr.line(BACK_R, FLOOR_BACK, FRONT_R, FRONT_B, 0)
    pr.line(BACK_R - 1, FLOOR_BACK, FRONT_R - 1, FRONT_B, 0)


WIN_L, WIN_R = 55, 105
STRUTS = (68, 91)
PLANET_CX, PLANET_CY = 99, 56     # the planet shows in the right-hand pane


def window_top(x):
    return 43 + round(3 * ((x - CX) / 25) ** 2)


def window_bottom(x):
    return 70 - round(4 * ((x - CX) / 25) ** 2)


def windscreen(p):
    """A wide windscreen in three panes, bowed at the top, with grey struts;
    behind the glass a blue starry nebula. Two small side windows."""
    v, pr = p.vis, p.pri
    for x in range(WIN_L - 2, WIN_R + 3):
        v.vline(x, window_top(x) - 2, window_bottom(x) + 2, DGREY)
        v.px(x, window_top(x) - 2, BLACK)
        v.px(x, window_bottom(x) + 2, BLACK)
        v.px(x, window_top(x) - 1, LGREY)
    rnd = random.Random(8)
    for x in range(WIN_L, WIN_R + 1):
        for y in range(window_top(x), window_bottom(x) + 1):
            # a nebula band running down to the right, behind the planet
            d = (y - 30) - (x - WIN_L) * 0.55 + 4 * math.sin(x / 5) + 3 * math.sin(y / 3 + x / 7)
            c = BLACK
            if abs(d) < 9:
                c = BLUE
            if abs(d) < 3:
                c = LBLUE
            v.px(x, y, c)
        pr.vline(x, window_top(x), window_bottom(x), 4)
        v.px(x, window_bottom(x) + 1, LCYAN)                 # a glow along the sill
    for _ in range(34):
        x = rnd.randint(WIN_L + 1, WIN_R - 1)
        v.px(x, rnd.randint(window_top(x) + 1, window_bottom(x) - 1),
             rnd.choice((WHITE, WHITE, LGREY, LCYAN)))
    for sx in STRUTS:                                         # in front of the planet
        for x in (sx, sx + 1):
            v.vline(x, window_top(x) - 1, window_bottom(x) + 1, LGREY if x == sx else DGREY)
            pr.vline(x, window_top(x) - 2, window_bottom(x) + 2, 6)
    # small side windows near the back of the side walls
    for wall in ("L", "R"):
        quad = [wall_point(wall, 0.84, 0.16), wall_point(wall, 0.97, 0.18),
                wall_point(wall, 0.97, 0.5), wall_point(wall, 0.84, 0.52)]
        v.poly(quad, DGREY)
        inner = shrink(quad, 1)
        v.poly(inner, BLACK)
        cx = sum(q[0] for q in inner) // 4
        v.px(cx, (inner[0][1] + inner[3][1]) // 2, WHITE)


CONSOLE_TOP = BACK_B - 8
LIGHT_ROWS = (CONSOLE_TOP + 6, CONSOLE_TOP + 9, CONSOLE_TOP + 12)


def console(p):
    """The control panel under the windscreen, full of buttons."""
    v = p.vis
    y0 = CONSOLE_TOP
    v.poly([(BACK_L, y0), (BACK_R, y0), (BACK_R + 5, FLOOR_BACK), (BACK_L - 5, FLOOR_BACK)], BLACK)
    v.poly([(BACK_L + 1, y0 + 1), (BACK_R - 1, y0 + 1), (BACK_R + 3, FLOOR_BACK - 1),
            (BACK_L - 3, FLOOR_BACK - 1)], LGREY)
    v.hline(BACK_L + 1, BACK_R - 1, y0 + 1, WHITE)
    for x in (BACK_L - 2, BACK_R - 9):                # cyan button panels at the ends
        v.poly([(x + 2, y0 + 3), (x + 9, y0 + 3), (x + 10, FLOOR_BACK - 2), (x + 1, FLOOR_BACK - 2)], LCYAN)
        for y in range(y0 + 5, FLOOR_BACK - 2, 3):
            v.hline(x + 3, x + 8, y, BLACK)
    rnd = random.Random(4)
    for row, y in enumerate(LIGHT_ROWS):
        x = BACK_L + 9 - row
        while x < BACK_R - 9 + row:
            c = rnd.choice((RED, YELLOW, LGREEN, LCYAN, WHITE, LBLUE, DGREY, DGREY))
            v.rect(x, y, x + 1, y, c)
            x += rnd.randint(3, 5)
    outline_rect(v, 73, y0 + 1, 87, y0 + 4, BLACK)    # a little screen
    v.hline(74, 85, y0 + 2, LGREEN)
    v.hline(74, 79, y0 + 3, LGREEN)


def side_console(p):
    """A chunky blue console at the front right, with the big red button."""
    v, pr = p.vis, p.pri
    x1, y1, x2, y2 = SIDE_CONSOLE
    pri = band(y2)
    top = [(x1 + 4, y1), (x2, y1), (x2, y1 + 5), (x1, y1 + 5)]
    v.poly(top, LBLUE)
    v.line(x1 + 4, y1, x1, y1 + 5, LCYAN)
    v.rect(x1, y1 + 6, x2, y2, BLUE)
    v.line(x1, y1 + 5, x2, y1 + 5, BLACK)
    v.vline(x1, y1 + 5, y2, BLACK)
    outline_rect(v, x1 + 9, y1 + 1, x1 + 17, y1 + 4, BLACK, BLACK)
    v.rect(x1 + 10, y1 + 2, x1 + 16, y1 + 3, LGREY)
    v.rect(x1 + 12, y1 + 1, x1 + 14, y1 + 3, RED)            # the big red button
    v.px(x1 + 13, y1 + 1, LRED)
    v.hline(x1 + 2, x2 - 2, y1 + 8, LBLUE)
    pr.poly(top, pri)
    pr.rect(x1, y1 + 5, x2, y2, pri)
    pr.rect(x1, y2 - 4, x2, y2, 0)                           # solid


def hatches(p):
    v = p.vis
    for name in ORDER:
        quad = hatch_quad(name)
        if name == "round":
            xs = [q[0] for q in quad]
            ys = [q[1] for q in quad]
            cx, cy = (min(xs) + max(xs)) // 2, (min(ys) + max(ys)) // 2
            rx, ry = (max(xs) - min(xs)) // 2, (max(ys) - min(ys)) // 2
            v.ellipse(cx, cy, rx + 1, ry + 1, BLACK)
            v.ellipse(cx, cy, rx, ry, LGREY)
            v.ellipse(cx, cy, max(1, rx - 1), max(1, ry - 2), WHITE)
            v.ellipse(cx, cy, max(1, rx - 1), max(1, ry - 3), LGREY)
        else:
            v.poly(quad, BLACK)
            inner = shrink(quad, 1)
            v.poly(inner, LGREY)
            v.line(*inner[0], *inner[1], WHITE)
            v.line(*inner[0], *inner[3], WHITE)
        cx = sum(q[0] for q in quad) // 4
        cy = sum(q[1] for q in quad) // 4
        if name in LEVER_HATCHES:
            v.rect(cx, cy, cx, cy + 1, BLACK)     # keyhole
            v.px(cx - 1, cy, YELLOW)
            v.px(cx + 1, cy, YELLOW)
        elif name != "tiny":
            v.px(cx, cy, DGREY)
    # 'DO NOT OPEN' under the tiny hatch
    q = hatch_quad("tiny")
    x0, y0 = q[3]
    v.rect(x0, y0 + 2, x0 + 3, y0 + 3, RED)
    v.px(x0 + 1, y0 + 2, WHITE)


def shrink(quad, d):
    cx = sum(q[0] for q in quad) / 4
    cy = sum(q[1] for q in quad) / 4
    out = []
    for x, y in quad:
        out.append((round(x + (d if cx > x else -d)), round(y + (d if cy > y else -d))))
    return out


def wanted_poster(p):
    """The WANTED poster on the right wall, in perspective. Up close it's
    view 52."""
    v = p.vis
    quad = wall_quad(POSTER)
    v.poly(quad, BLACK)
    inner = shrink(quad, 1)
    v.poly(inner, YELLOW)
    (xa, ya), (xb, yb) = inner[0], inner[1]
    # 'WANTED' across the top, Stanley's face, the reward
    for i in range(0, xa - xb + 1):
        x = xa - i
        y = round(ya + (yb - ya) * i / max(1, xa - xb)) + 2
        if i % 2 == 0:
            v.vline(x, y, y + 1, BLACK)
    fx = (xa + xb) // 2 - 2
    fy = (ya + yb) // 2 + 6
    v.rect(fx, fy, fx + 4, fy + 1, BROWN)
    v.rect(fx, fy + 2, fx + 4, fy + 5, LRED)
    v.px(fx + 1, fy + 3, BLACK)
    v.px(fx + 3, fy + 3, BLACK)
    v.hline(fx + 1, fx + 3, fy + 5, RED)
    v.hline(fx - 1, fx + 5, fy + 8, LGREEN)


def seat(p):
    """The red pilot's seat from behind, facing the panel."""
    v, pr = p.vis, p.pri
    x, base = SEAT
    pri = band(base)

    def part(x1, y1, x2, y2, c):
        v.rect(x1, y1, x2, y2, c)
        pr.rect(x1, y1, x2, y2, pri)

    part(x + 4, base - 22, x + 12, base - 19, BLACK)        # headrest
    part(x + 5, base - 21, x + 11, base - 20, LRED)
    part(x + 6, base - 19, x + 10, base - 18, BLACK)
    part(x + 1, base - 18, x + 15, base - 7, BLACK)         # seat back
    part(x + 2, base - 17, x + 14, base - 8, LRED)
    v.vline(x + 2, base - 17, base - 8, WHITE)
    v.vline(x + 14, base - 17, base - 8, RED)
    for y in range(base - 15, base - 8, 3):
        v.hline(x + 4, x + 12, y, RED)                    # stitching
    part(x - 2, base - 9, x + 1, base - 7, BLACK)           # armrests
    part(x + 15, base - 9, x + 18, base - 7, BLACK)
    v.hline(x - 1, x, base - 8, LRED)
    v.hline(x + 16, x + 17, base - 8, LRED)
    part(x + 6, base - 6, x + 10, base - 2, BLACK)          # pedestal
    v.vline(x + 8, base - 6, base - 3, RED)
    part(x + 2, base - 1, x + 14, base, BLACK)
    pr.rect(x, base - 3, x + 16, base, 0)                   # footprint
    # and no squeezing in between the seat and the panel: from behind it
    # looks as if Stanley walks right through the seat
    pr.rect(x - 2, 88, x + 18, base - 3, 0)


def alien(p):
    """The dead alien lying on the floor at the front left."""
    v, pr = p.vis, p.pri
    x, base = ALIEN
    pri = band(base)
    rows = [
        "....................GGG..",
        ".kk.BBBBBBBBBBBBB..GGGGG.",
        "kkkkBBBYBBBBBBBBBBgGxGxGG",
        ".kk.BBBBBBBBBBBBBBgGGGGGG",
        "....BBBBBBBBBBBB...GGRG..",
        "......GG.....GG...GGGG...",
    ]
    cmap = {"G": LGREEN, "g": GREEN, "B": BROWN, "Y": YELLOW, "k": BLACK, "x": BLACK, "R": LRED}
    h = len(rows)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in cmap:
                v.px(x + i, base - h + 1 + j, cmap[ch])
                pr.px(x + i, base - h + 1 + j, pri)
    pr.rect(x + 2, base - 2, x + 24, base, 0)


DISCO_X, DISCO_TOP = 58, BACK_T + 2


def build(out_dir, preview_dir=None):
    p = Picture()
    room(p)
    windscreen(p)
    console(p)
    hatches(p)
    p.vis.rect(DISCO_X + 2, BACK_T - 1, DISCO_X + 4, BACK_T, BLACK)     # disco ball mount
    seat(p)
    alien(p)
    side_console(p)
    # the side console's priority wiped out part of the right wall's
    # barrier (Stanley walked through the wall): draw it again
    p.pri.line(BACK_R, FLOOR_BACK, FRONT_R, FRONT_B, 0)
    p.pri.line(BACK_R - 1, FLOOR_BACK, FRONT_R - 1, FRONT_B, 0)
    hull_frame(p)
    p.save(f"{out_dir}/pic/6.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic6.png", scale=2)
    build_views(out_dir, preview_dir)


# ---------------------------------------------------------------------------
# Views
# ---------------------------------------------------------------------------

def quad_cel(quad, fill_fn):
    """A cel covering a quad; fill_fn(x, y, edge) gives a colour letter."""
    xs = [q[0] for q in quad]
    ys = [q[1] for q in quad]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    layer = Layer(255)
    layer.poly(quad, 1)
    rows = []
    for y in range(y0, y1 + 1):
        r = ""
        for x in range(x0, x1 + 1):
            if layer.a[y, x] != 1:
                r += "."
                continue
            edge = any(not (0 <= x + dx < 160 and 0 <= y + dy < 168) or layer.a[y + dy, x + dx] != 1
                       for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            r += fill_fn(x - x0, y - y0, x1 - x0, y1 - y0, edge)
        rows.append(r)
    return rows, (x0, y1)


def open_hatch(name, pulled=False):
    quad = hatch_quad(name)

    def fill(x, y, w, h, edge):
        if edge:
            return "k"
        if name in LEVER_HATCHES:
            mx = w // 2
            if name == "tall":
                top, bottom = (h // 2 - 8, h // 2) if not pulled else (h // 2, h // 2 + 8)
            else:
                top, bottom = (2, h // 2) if not pulled else (h // 2, h - 2)
            knob = bottom if pulled else top
            if x in (mx, mx + 1) and y == knob:
                return "Y" if name == "square" else "R"
            if x == mx and top <= y <= bottom:
                return "G"
            if y == h - 2 and x % 2:
                return "W"            # the worn label
        return "D"

    rows, pos = quad_cel(quad, fill)
    return Cel(rows, {"k": BLACK, "D": DGREY, "G": LGREY, "R": RED, "Y": YELLOW, "W": WHITE}), pos


def tiny_inner():
    quad = hatch_quad("tiny")
    rows, pos = quad_cel(quad, lambda x, y, w, h, edge: "k" if edge else ("R" if y == h // 2 else "W"))
    return Cel(rows, {"k": BLACK, "W": WHITE, "R": RED}), pos


def junk(name):
    if name == "big":        # an avalanche of spare brooms
        rows = [
            "....h......h.....",
            "...h......h....h.",
            "..h.....h....hh..",
            ".h....hh....h....",
            "Yh..hh.....hY....",
            "YYhh......hYYY...",
            "YYYYYYhhhhYYYYYhh",
        ]
    elif name == "small":    # toilet paper, at last
        rows = [
            "..WWW.......",
            ".WWLWW..WWW.",
            ".WWWWW.WWLWW",
            "WWW..WWWWWWW",
            "WLWW.WWLWWWW",
            "WWWW.WWWWWW.",
        ]
    else:                    # spare parts
        rows = [
            "...gg.........R.",
            "..gkkg...YY..RRR",
            "..gkkg..YYYY....",
            "...gg.....dd..gg",
            "kkkk..LL.ddd.ggg",
        ]
    return Cel(rows, {"h": BROWN, "Y": YELLOW, "W": WHITE, "L": LGREY, "g": LGREY,
                      "k": BLACK, "R": RED, "d": DGREY})


def lights():
    """Blinking lights on the panel: three patterns."""
    pts = [(0, 0), (6, 0), (12, 0), (20, 0), (28, 0), (34, 0), (2, 3), (10, 3), (18, 3),
           (26, 3), (32, 3), (4, 6), (14, 6), (24, 6), (36, 6)]
    colors = [RED, YELLOW, LGREEN, LCYAN, WHITE, LBLUE]
    cels = []
    for k in range(3):
        grid = [["."] * 38 for _ in range(7)]
        for i, (x, y) in enumerate(pts):
            if (i + k) % 3:
                grid[y][x] = "abcdef"[(i + k) % 6]
        cels.append(Cel(["".join(r) for r in grid], dict(zip("abcdef", colors))))
    return cels


def seated_stanley():
    """Stanley in the pilot's seat seen from behind: his head above the
    headrest, shoulders and arms on both sides of the seat back. The belted
    cel adds the red straps over his shoulders. Bottom-left goes at
    (SEAT x - 3, SEAT base - 7)."""
    from stanley import UNIFORM
    rows = [
        "........hhhhhh........",
        ".......hhhhhhhh.......",
        "......hhhhhhhhhh......",
        "......hhhhhhhhhh......",
        "......shhhhhhhhs......",
        ".......hhhhhhhh.......",
        "........ssssss........",
        "......................",   # the headrest shows here
        "......................",
        "......................",
        "......................",
        ".ppp..............ppp.",
        "pPPp..............pPPp",
        "pPp................pPp",
        "pPp................pPp",
        "pPp................pPp",
        "pPp................pPp",
        "pPp................pPp",
        "pPp................pPp",
        "pPp................pPp",
        "pPp................pPp",
        ".ss................ss.",
        ".ss................ss.",
    ]
    belted = [list(r) for r in rows]
    for y in range(11, 14):
        for x in (3, 18):
            belted[y][x] = "R"
    cmap = dict(UNIFORM, R=RED)
    return [Cel(rows, UNIFORM), Cel(["".join(r) for r in belted], cmap)]


def disco_ball():
    rows = [
        "...k...",
        "...k...",
        "..WLW..",
        ".LWCWL.",
        "WCWLWCW",
        ".LWCWL.",
        "..WLW..",
    ]
    return [Cel(rows, {"k": BLACK, "W": WHITE, "L": LGREY, "C": LCYAN}),
            Cel(rows, {"k": BLACK, "W": LMAGENTA, "L": WHITE, "C": YELLOW}),
            Cel(rows, {"k": BLACK, "W": LCYAN, "L": LMAGENTA, "C": WHITE})]


def planet_cel(r):
    rx = max(1, round(r * 0.6))
    rows = []
    for y in range(-r, r + 1):
        row = []
        for x in range(-rx, rx + 1):
            d = (x / rx) ** 2 + (y / r) ** 2
            row.append(None if d > 1.0 else jungle_color(x / rx, y / r, x, y))
        rows.append(row)
    cel = Cel.__new__(Cel)
    cel.pix = rows
    cel.w, cel.h = 2 * rx + 1, 2 * r + 1
    return cel


PLANET_RADII = (3, 5, 7, 9, 12)


def floor_hole():
    """The cockpit floor swung open: a black hole full of stars."""
    rows = []
    for y in range(6):
        r = ""
        for x in range(18):
            if y == 0 or x in (0, 17):
                r += "Y"
            elif (x * 7 + y * 11) % 23 == 0:
                r += "W"
            else:
                r += "k"
        rows.append(r)
    return Cel(rows, {"k": BLACK, "W": WHITE, "Y": YELLOW})


GLYPHS = {
    "W": ["X.X", "X.X", "X.X", "XXX", "X.X"], "A": [".X.", "X.X", "XXX", "X.X", "X.X"],
    "N": ["XX.", "X.X", "X.X", "X.X", "X.X"], "T": ["XXX", ".X.", ".X.", ".X.", ".X."],
    "E": ["XXX", "X..", "XX.", "X..", "XXX"], "D": ["XX.", "X.X", "X.X", "X.X", "XX."],
    "O": ["XXX", "X.X", "X.X", "X.X", "XXX"], "R": ["XX.", "X.X", "XX.", "X.X", "X.X"],
    "G": ["XXX", "X..", "X.X", "X.X", "XXX"],
    "L": ["X..", "X..", "X..", "X..", "XXX"], "I": ["XXX", ".X.", ".X.", ".X.", "XXX"],
    "V": ["X.X", "X.X", "X.X", "X.X", ".X."], "B": ["XX.", "X.X", "XX.", "X.X", "XX."],
    "Z": ["XXX", "..X", ".X.", "X..", "XXX"], "0": ["XXX", "X.X", "X.X", "X.X", "XXX"],
    "1": [".X.", "XX.", ".X.", ".X.", "XXX"], " ": ["...", "...", "...", "...", "..."],
}


def photo_closeup():
    """The photo the bounty hunter carried: a snapshot of Stanley (from his
    sprite, twice the size) with a white border, and scribbled underneath:
    TARGET S DRIFT."""
    from stanley import FRONT_TOP
    W, H = 40, 44
    g = [["w"] * W for _ in range(H)]
    for x in range(W):
        g[0][x] = g[H - 1][x] = "k"
    for y in range(H):
        g[y][0] = g[y][W - 1] = "k"
    for y in range(3, 33):
        for x in range(3, W - 3):
            g[y][x] = "b" if y < 20 else "B"          # a blue background
    head = FRONT_TOP[:12]
    fx = (W - 22) // 2
    for j, row in enumerate(head):
        for k, ch in enumerate(row):
            if ch != ".":
                for dy in range(2):
                    for dx in range(2):
                        if 3 + j * 2 + dy < 33:
                            g[6 + j * 2 + dy][fx + k * 2 + dx] = ch

    def text(s, y):
        x0 = (W - (len(s) * 4 - 1)) // 2
        for i, ch in enumerate(s):
            for j, row in enumerate(GLYPHS[ch]):
                for k, c in enumerate(row):
                    if c == "X":
                        g[y + j][x0 + i * 4 + k] = "R"
    text("TARGET", 34)
    cmap = {"w": WHITE, "k": BLACK, "b": LBLUE, "B": BLUE, "R": RED, "h": BROWN,
            "s": LRED, "r": RED, "g": GREEN, "d": BLACK, "p": GREEN, "P": LGREEN,
            "W": WHITE}
    return Cel(["".join(r) for r in g], cmap)


def photo_on_floor():
    return Cel(["kwwwwk", "kwbbwk", "kkkkkk"], {"k": BLACK, "w": WHITE, "b": LBLUE})


def build_views(out_dir, preview_dir):
    positions = {}
    hatch_loops = []
    for name in ORDER:
        if name == "tiny":
            cel, pos = tiny_inner()
            cels = [cel]
        else:
            cel, pos = open_hatch(name)
            cels = [cel]
            if name in LEVER_HATCHES:
                cels.append(open_hatch(name, pulled=True)[0])
        positions[name] = pos
        hatch_loops.append(cels)
    junk_loops = [[junk(n)] for n in ("big", "small", "long")]
    views = {50: hatch_loops, 51: junk_loops, 52: [[photo_closeup()], [photo_on_floor()]], 53: [lights()], 54: [seated_stanley()],
             55: [disco_ball()], 56: [[planet_cel(r) for r in PLANET_RADII]],
             57: [[floor_hole()]]}
    for num, loops in views.items():
        open(f"{out_dir}/view/{num}.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels([c for loops in views.values() for l in loops for c in l],
                     f"{preview_dir}/views_cockpit.png", scale=4)
        with open(f"{preview_dir}/cockpit_positions.txt", "w") as f:
            for name in ORDER:
                f.write(f"{name} {positions[name][0]} {positions[name][1]}\n")
            for r in PLANET_RADII:
                rx = max(1, round(r * 0.6))
                f.write(f"planet r{r} {PLANET_CX - rx} {PLANET_CY + r}\n")
            f.write(f"lights {BACK_L + 9} {LIGHT_ROWS[-1]}\n")
            f.write(f"seatview {SEAT[0] - 3} {SEAT[1] - 7}\n")
