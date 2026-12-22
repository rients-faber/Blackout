"""Blackout chapter 0: the city from outside. city() = the city at night from
the air (pic 201), street() = Mitchell's building across the street (pic 2),
facade() = the window of 3A (pic 102), below() = the street from his window
(pics 205 morning, 5 afternoon, 105 evening). lit=False draws the same
picture with the power gone: the film gets its dark versions from that.
"""
import random
import numpy as np
from agi import *          # noqa: F401,F403
from kit import text
from ch0_home import box

CAR = ["      KKKKKKKK      ",
       "     KwwwwKwwwK     ",
       "    KwwwwwKwwwwK    ",
       " KKKBBBBBBBBBBBBKKK ",
       "KtBBBBBBBBBBBBBBBBhK",
       "KBBBBBBBBBBBBBBBBBBK",
       "KKKooKKKKKKKKKKooKKK",
       "   oo          oo   "]
VAN = ["  KKKKKKKKKKKKKKK   ",
       " KBBBBBBBBBBBKwwwK  ",
       " KBBBBBBBBBBBKwwwwK ",
       " KBBBBBBBBBBBBBBBBBK",
       " KBBBBBBBBBBBBBBBBBK",
       "KtBBBBBBBBBBBBBBBBhK",
       "KBBBBBBBBBBBBBBBBBBK",
       "KKKooKKKKKKKKKKooKKK",
       "   oo          oo   "]


def car(v, x, y, body, left=False, rows=CAR, glass=LCYAN, lights=False, dark=False):
    """A car seen from the side; (x, y) its bottom-left. lights: head and
    tail lamps on."""
    cmap = {"K": BLACK, "B": body, "w": glass, "o": DGREY,
            "h": (WHITE if lights else LGREY), "t": (LRED if lights else RED)}
    if dark:
        cmap.update({"B": BLACK if body != DGREY else DGREY, "w": BLUE, "o": BLACK,
                     "K": DGREY})
        if lights:
            cmap.update({"h": WHITE, "t": LRED})
    rr = [r[::-1] for r in rows] if left else rows
    v.sprite(x, y - len(rows) + 1, rr, cmap)


def car2(v, x, y, w, body, left=False, van=False, lights=False, door=False):
    """A car of any size from the side: (x, y) bottom-left, w long."""
    lay = Layer(255)
    h = round(w * 0.20)                       # the body's height
    r = max(1, round(w * 0.075))              # the wheels
    top = y - r - h
    roof = top - round(w * (0.2 if van else 0.16))
    lay.rect(0, top, w - 1, y - r, BLACK)
    lay.rect(1, top + 1, w - 2, y - r - 1, body)
    if van:
        lay.rect(0, roof, w - round(w * 0.2), top, BLACK)
        lay.rect(1, roof + 1, w - round(w * 0.2) - 1, top + 1, body)
        gx1, gx2 = w - round(w * 0.36), w - round(w * 0.2) - 2
        lay.rect(gx1, roof + 2, gx2, top - 1, LCYAN)
    else:
        a, b = round(w * 0.2), round(w * 0.72)
        lay.poly([(a + 3, roof), (b - 3, roof), (b + 2, top), (a - 1, top)], BLACK)
        lay.poly([(a + 4, roof + 1), (b - 4, roof + 1), (b, top - 1), (a + 1, top - 1)], LCYAN)
        lay.vline((a + b) // 2, roof, top, BLACK)
    lay.hline(1, w - 2, top + 1, WHITE if body not in (WHITE, YELLOW) else LGREY)
    lay.rect(w - 2, top + 2, w - 1, top + 3, WHITE if lights else LGREY)   # head lamp
    lay.rect(0, top + 2, 1, top + 3, LRED if lights else RED)
    for cx in (round(w * 0.2), round(w * 0.8)):
        lay.ellipse(cx, y - r, r + 1, r + 1, BLACK)
        if r > 1:
            lay.ellipse(cx, y - r, r - 1, r - 1, LGREY)
    if door:                                  # a door left open
        dx = round(w * 0.45)
        lay.poly([(dx, top), (dx + 2, top), (dx + 5, y - r + 2), (dx + 3, y - r + 2)], BLACK)
    a = lay.a[:, :w]
    if left:
        a = a[:, ::-1]
    m = a != 255
    for yy, xx in zip(*np.nonzero(m)):
        v.px(x + int(xx), int(yy), int(a[yy, xx]))


# ====================================================== 201: the city from the air
VP = (70, 34)                      # the vanishing point: the avenue runs to it
AV_BOTTOM = 58                     # the avenue's middle on the bottom row
ROWS = [40, 45, 51, 59, 70, 85, 105, 132, 170]


def av_x(y):
    return VP[0] + (AV_BOTTOM - VP[0]) * (y - VP[1]) / (167 - VP[1])


def av_w(y):
    return 0.6 + (y - VP[1]) * 0.085


def river_x(y):
    """The river's left bank on row y."""
    return 112 + (y - VP[1]) * 0.16


def river_w(y):
    return 5 + (y - VP[1]) * 0.26


BRIDGE_Y = 74


def city(lit=True):
    p = Picture()
    v = p.vis
    rnd = random.Random(11)
    v.rect(0, 0, 159, 167, BLACK)
    v.rect(0, 0, 159, VP[1], BLUE)
    if lit:
        pass
    else:
        for _ in range(60):
            v.px(rnd.randrange(160), rnd.randrange(0, VP[1] - 1), rnd.choice((WHITE, LGREY, LCYAN)))
    # hills on the far side, the country beyond
    for x in range(160):
        h = 2 + round(2 * (1 + __import__("math").sin(x / 17.0)) + (x % 23 == 0))
        v.vline(x, VP[1] - h, VP[1], BLACK)
    # the river and its far bank
    for y in range(VP[1] + 1, 168):
        x1 = round(river_x(y))
        v.hline(x1, round(x1 + river_w(y)), y, BLUE)
    if lit:
        for _ in range(26):
            y = rnd.randrange(VP[1] + 2, 150)
            x = round(river_x(y) + river_w(y)) + rnd.randrange(2, 30)
            v.px(x, y, rnd.choice((BROWN, BROWN, YELLOW)))
    # the avenue
    for y in range(VP[1] + 1, 168):
        cx, w = av_x(y), av_w(y)
        v.hline(round(cx - w), round(cx + w), y, DGREY if lit else BLACK)
    if lit:
        y = VP[1] + 2.0
        while y < 168:
            cx, w = av_x(y), av_w(y)
            v.px(round(cx - w), round(y), YELLOW)
            v.px(round(cx + w), round(y), YELLOW)
            if y > 60:
                v.px(round(cx - w) - 1, round(y), BROWN)
                v.px(round(cx + w) + 1, round(y), BROWN)
            y += 1.5 + (y - VP[1]) * 0.09
    # rows of blocks, far to near
    for i, base in enumerate(ROWS):
        f = (base - VP[1]) / 100.0
        # the cross street behind this row
        if lit and i:
            for x in range(0, round(river_x(base)) - 1, 2 + i // 3):
                if abs(x - av_x(base)) > av_w(base):
                    v.px(x, ROWS[i - 1] + 1, BROWN if (x // 2) % 3 else YELLOW)
        x = rnd.randrange(-4, 0)
        lim = round(river_x(base)) - 2
        while x < lim:
            w = max(2, round((3 + f * 22) * rnd.uniform(0.6, 1.3)))
            h = max(2, round((3 + f * 40) * rnd.uniform(0.5, 1.5)))
            down = 34 < x < 100 and 1 < i < 6          # downtown: the towers
            if down and rnd.random() < 0.6:
                h = round(h * rnd.uniform(1.6, 2.6))
            h = min(h, base - 6)
            x2 = min(x + w, lim)
            cx, aw = av_x(base), av_w(base) + 1
            if x <= cx + aw and x2 >= cx - aw:          # the avenue cuts the row
                if cx - aw - x > x2 - (cx + aw):
                    x2 = round(cx - aw) - 1
                else:
                    x = round(cx + aw) + 1
            if x2 - x >= 1:
                block(v, rnd, x, base - h, x2, base, lit, i, down and h > 30)
            x = x2 + 1 + (rnd.random() < 0.3)
    bridge(v, lit)
    p.pri.rect(0, 0, 159, 167, 4)
    return p


def block(v, rnd, x1, y1, x2, y2, lit, i, tower):
    v.rect(x1, y1, x2, y2, BLACK)
    v.hline(x1, x2, y1, DGREY)                     # the roof's edge catches the sky
    if x2 - x1 > 3:
        v.vline(x2, y1, y2, DGREY)
    if tower:
        mid = (x1 + x2) // 2
        v.vline(mid, y1 - 6, y1, DGREY)
    step_x = 2 if i < 4 else 3
    step_y = 2 if i < 3 else 3 if i < 5 else 4
    ww = 1 if i < 5 else 2
    wh = 1 if i < 4 else 2
    floor_on = rnd.random()
    for yy in range(y1 + 2, y2 - wh, step_y):
        dark_floor = rnd.random() < 0.18
        for xx in range(x1 + 1, x2 - ww + (0 if x2 - x1 > 3 else 1), step_x):
            if lit and not dark_floor and rnd.random() < 0.35 + 0.4 * floor_on:
                c = rnd.choice((YELLOW, YELLOW, YELLOW, BROWN, BROWN, WHITE, LCYAN))
                v.rect(xx, yy, xx + ww - 1, yy + wh - 1, c)


BEACONS = [(49, 0), (0, 0)]        # filled in by city(): the towers' red lamps


def bridge(v, lit):
    y = BRIDGE_Y
    x1 = round(river_x(y)) - 3
    x2 = round(river_x(y) + river_w(y)) + 4
    for tx_ in (x1 + 5, x2 - 6):
        v.vline(tx_, y - 9, y + 1, DGREY)
        v.vline(tx_ + 1, y - 9, y + 1, BLACK)
    a, b = x1 + 5, x2 - 6
    for x in range(a, b + 1):                      # the main cable
        t = (x - a) / (b - a)
        v.px(x, y - 9 + round(7 * 4 * t * (1 - t)), DGREY)
    v.line(x1, y - 1, a, y - 9, DGREY)
    v.line(b, y - 9, x2, y - 1, DGREY)
    v.hline(x1, x2, y, DGREY)
    v.hline(x1, x2, y + 1, BLACK)
    if lit:
        for x in range(x1 + 1, x2, 2):
            v.px(x, y - 1, YELLOW)
        v.px(a, y - 10, LRED)
        v.px(b, y - 10, LRED)


# ================================================= 2: the street, his building
B_X1, B_X2 = 34, 126               # Mitchell's building
B_TOP = 36
FLOOR_H = 22
GROUND = 150                       # the sidewalk's back row
COLS = [38, 53, 68, 83, 98, 113]   # the window columns (left x; 10 wide)
WIN_3A = (COLS[2], 84)             # 3A's kitchen window (x, top y): 10 x 13
LAMP = (24, 98)                    # the street lamp's head
TLIGHT = (136, 118)                # the traffic light's lamp (object)


def street_window(v, x, y, state, rnd):
    """A sash window 10 x 13. state: 'off', 'on', 'tv', 'dim', 'blind'."""
    v.rect(x - 1, y - 2, x + 10, y - 1, LGREY)                     # the lintel
    v.rect(x - 1, y + 13, x + 10, y + 14, LGREY)                   # the sill
    v.hline(x - 1, x + 10, y + 15, BLACK)
    v.rect(x, y, x + 9, y + 12, BLACK)
    glass = {"off": BLUE, "on": YELLOW, "tv": LCYAN, "dim": BROWN, "blind": YELLOW}[state]
    v.rect(x + 1, y + 1, x + 8, y + 11, glass)
    if state == "off":
        v.line(x + 2, y + 5, x + 5, y + 2, BLACK)
    if state == "on":
        k = rnd.randrange(3)
        if k == 0:
            v.rect(x + 1, y + 1, x + 3, y + 11, WHITE)             # a curtain
        elif k == 1:
            v.rect(x + 6, y + 6, x + 7, y + 11, BROWN)             # somebody's lamp, a plant
            v.px(x + 6, y + 5, GREEN)
    if state == "blind":
        for yy in range(y + 2, y + 11, 2):
            v.hline(x + 1, x + 8, yy, BROWN)
    if state == "tv":
        v.rect(x + 1, y + 7, x + 8, y + 11, BLUE)
    v.hline(x + 1, x + 8, y + 6, BLACK)                            # the sash
    v.vline(x + 4, y + 1, y + 11, BLACK) if state != "blind" else None


def side_block(v, rnd, x1, x2, top, wall, lit, step=13):
    v.rect(x1, top, x2, GROUND, wall)
    v.rect(x1, top, x2, top + 1, BLACK)
    v.vline(x1, top, GROUND, BLACK)
    v.vline(x2, top, GROUND, BLACK)
    for yy in range(top + 6, GROUND - 26, step):
        for xx in range(x1 + 3, x2 - 6, 9):
            on = lit and rnd.random() < 0.5
            v.rect(xx, yy, xx + 5, yy + 7, BLACK)
            v.rect(xx + 1, yy + 1, xx + 4, yy + 6,
                   rnd.choice((YELLOW, YELLOW, BROWN, LCYAN)) if on else BLUE)


def street(lit=True, car_at=None):
    p = Picture()
    v = p.vis
    rnd = random.Random(5)
    v.rect(0, 0, 159, 167, BLUE)
    if not lit:
        for _ in range(45):
            v.px(rnd.randrange(160), rnd.randrange(0, 60), rnd.choice((WHITE, LGREY, LCYAN)))
    # far towers between the roofs
    for x, w, top in ((6, 9, 6), (118, 8, 14), (130, 12, 4), (146, 8, 18), (20, 8, 12)):
        v.rect(x, top, x + w, 60, BLACK)
        if lit:
            for yy in range(top + 2, 58, 3):
                for xx in range(x + 1, x + w, 2):
                    if rnd.random() < 0.45:
                        v.px(xx, yy, rnd.choice((YELLOW, BROWN)))
    side_block(v, rnd, -2, 31, 20, DGREY, lit)
    side_block(v, rnd, 129, 161, 46, BROWN, lit, 15)
    # a water tank on the right-hand roof
    v.rect(140, 34, 150, 43, BLACK)
    v.rect(141, 35, 149, 42, DGREY)
    v.line(141, 34, 145, 30, BLACK)
    v.line(149, 34, 145, 30, BLACK)
    v.vline(142, 43, 46, BLACK)
    v.vline(148, 43, 46, BLACK)
    # ---- Mitchell's building: brick, five floors
    v.rect(B_X1, B_TOP - 4, B_X2, GROUND, BLACK)
    v.rect(B_X1 + 1, B_TOP, B_X2 - 1, GROUND, RED)
    v.rect(B_X1 + 1, B_TOP - 3, B_X2 - 1, B_TOP - 1, LGREY)        # the cornice
    v.hline(B_X1 + 1, B_X2 - 1, B_TOP, BLACK)
    for fl in range(1, 5):                                         # string courses
        v.hline(B_X1 + 1, B_X2 - 1, B_TOP + fl * FLOOR_H, BROWN)
    states = {}
    for fl in range(4):                                            # floors 5 .. 2
        y = B_TOP + fl * FLOOR_H + 4
        for ci, x in enumerate(COLS):
            st = "off"
            if lit:
                st = rnd.choice(("on", "on", "off", "off", "tv", "dim", "blind", "off"))
            if (x, y) == WIN_3A:
                st = "on" if lit else "off"
            if fl == 2 and ci in (4, 5):                           # 3B: Eli is up too
                st = "dim" if lit and ci == 4 else "off"
            states[(fl, ci)] = st
            street_window(v, x, y, st, rnd)
    assert B_TOP + 2 * FLOOR_H + 4 == WIN_3A[1]
    if lit:                                                        # 3A: a man at the counter
        x, y = WIN_3A
        v.rect(x + 1, y + 1, x + 8, y + 11, YELLOW)
        v.rect(x + 5, y + 4, x + 6, y + 5, BLACK)
        v.rect(x + 4, y + 6, x + 7, y + 11, BLACK)
        v.hline(x + 1, x + 8, y + 6, BLACK)
    # the fire escape, over the fourth column
    fx1, fx2 = COLS[3] - 3, COLS[3] + 13
    for fl in range(4):
        y = B_TOP + fl * FLOOR_H + 19
        v.hline(fx1, fx2, y, BLACK)
        v.hline(fx1, fx2, y - 6, BLACK)
        for xx in range(fx1, fx2 + 1, 3):
            v.vline(xx, y - 6, y, BLACK)
        if fl < 3:
            v.line(fx1 + 1, y, fx2 - 1, y + FLOOR_H - 6, BLACK)
    v.vline(fx1 + 4, B_TOP + 3 * FLOOR_H + 19, GROUND - 12, BLACK)     # the drop ladder
    v.vline(fx1 + 7, B_TOP + 3 * FLOOR_H + 19, GROUND - 12, BLACK)
    # ---- the ground floor: a laundromat, the front door, a shutter
    gy = B_TOP + 4 * FLOOR_H
    v.rect(B_X1 + 1, gy, B_X2 - 1, GROUND, DGREY)
    v.hline(B_X1 + 1, B_X2 - 1, gy, BLACK)
    box(v, 38, gy + 3, 78, gy + 10, BLACK)                         # the sign
    text(v, 45, gy + 4, "LAUNDRY", LCYAN if lit else DGREY)
    box(v, 38, gy + 12, 78, GROUND - 1, LCYAN if lit else BLACK)   # the shop window
    if lit:
        v.rect(39, gy + 13, 77, gy + 15, WHITE)
    for xx in range(42, 74, 9):                                    # the machines
        v.rect(xx, gy + 17, xx + 6, GROUND - 2, WHITE if lit else DGREY)
        v.rect(xx + 1, gy + 19, xx + 5, gy + 23, BLACK)
        v.rect(xx + 2, gy + 20, xx + 4, gy + 22, LBLUE if lit else BLUE)
    box(v, 84, gy + 8, 96, GROUND, BROWN)                          # the front door
    v.rect(86, gy + 10, 94, gy + 17, YELLOW if lit else BLUE)
    v.vline(90, gy + 9, GROUND - 1, BLACK)
    text(v, 85, gy + 2, "214", WHITE)
    v.rect(82, GROUND, 98, GROUND + 1, LGREY)                      # its step
    box(v, 102, gy + 6, 123, GROUND, LGREY)                        # a roller shutter
    for yy in range(gy + 8, GROUND, 2):
        v.hline(103, 122, yy, DGREY)
    # ---- the sidewalk and the road
    v.rect(0, GROUND + 1, 159, GROUND + 6, LGREY)
    v.hline(0, 159, GROUND + 7, BLACK)
    v.rect(0, GROUND + 8, 159, 167, DGREY)
    for xx in range(4, 160, 22):
        v.hline(xx, xx + 9, 164, WHITE)
    for xx in range(14, 160, 26):
        v.px(xx, GROUND + 1, DGREY)
        v.px(xx, GROUND + 3, DGREY)
    # the street lamp
    lx, ly = LAMP
    v.vline(lx - 8, ly, GROUND + 3, BLACK)
    v.vline(lx - 7, ly + 2, GROUND + 3, DGREY)
    v.hline(lx - 8, lx + 1, ly - 1, BLACK)
    v.rect(lx - 2, ly, lx + 2, ly + 1, BLACK)
    v.hline(lx - 1, lx + 1, ly + 2, YELLOW if lit else DGREY)
    # the traffic light on the corner
    tx_, ty_ = TLIGHT
    v.vline(tx_ + 1, ty_, GROUND + 3, BLACK)
    box(v, tx_ - 1, ty_ - 13, tx_ + 3, ty_, BLACK)
    for k in range(3):
        v.rect(tx_, ty_ - 12 + k * 4, tx_ + 2, ty_ - 10 + k * 4, DGREY)
    # a hydrant, bins
    v.rect(104, GROUND - 1, 106, GROUND + 3, LRED)
    v.px(105, GROUND - 2, LRED)
    v.hline(103, 107, GROUND + 1, RED)
    box(v, 8, GROUND - 6, 13, GROUND + 3, DGREY)
    v.hline(7, 14, GROUND - 7, BLACK)
    # parked cars
    car2(v, 40, GROUND + 12, 40, LBLUE)
    car2(v, 100, GROUND + 12, 44, WHITE, left=True, van=True)
    if lit:
        # the lamp's pool of light on the sidewalk
        for y in range(GROUND + 1, GROUND + 7):
            for x in range(lx - 10, lx + 12):
                if v.a[y, x] == LGREY and abs(x - lx) < 11 - (y - GROUND):
                    v.a[y, x] = WHITE
    else:
        from ch0_home import tone, NIGHT
        keep = v.a == BLUE
        tone(v, NIGHT, keep=keep)
    return p


# ======================================================= 102: the window of 3A
FW = (44, 30, 115, 126)            # the window's opening


def bricks(v, x1, y1, x2, y2, c=BROWN):
    """Brickwork hinted at: staggered short joints, not a grid."""
    for j, yy in enumerate(range(y1 + 3, y2, 5)):
        for xx in range(x1 + (j % 2) * 6 + (j * 5) % 4, x2 - 2, 12):
            v.hline(xx, xx + 3 + (j % 3), yy, c)


def figure_at_counter(l, x, y):
    """Mitchell at the counter, back-lit: a dark shape with messy hair."""
    rows = ["     xx x     ",
            "   xxxxxxx    ",
            "  xxxxxxxxx   ",
            "  xxxxxxxxxx  ",
            "  xxxxxxxxx   ",
            "  xxxxxxxxx   ",
            "   xxxxxxxx   ",
            "   xxxxxxx    ",
            "    xxxxx     ",
            "    xxxxx     ",
            "  xxxxxxxxx   ",
            " xxxxxxxxxxx  ",
            "xxxxxxxxxxxxx ",
            "xxxxxxxxxxxxx ",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx",
            "xxxxxxxxxxxxxx"]
    l.sprite(x, y - len(rows) + 1, rows, {"x": BLACK})
    l.rect(x + 3, y - 13, x + 10, y, MAGENTA)              # the purple T-shirt, just
    l.vline(x + 2, y - 12, y, BLACK)
    l.vline(x + 11, y - 12, y, BLACK)
    l.px(x + 3, y - 20, BROWN)                             # light on his hair
    l.px(x + 5, y - 24, BROWN)


def facade(lit=True, man=True):
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, RED)
    bricks(v, 0, 0, 159, 167)
    v.hline(0, 159, 12, BROWN)                             # string courses
    v.hline(0, 159, 13, BLACK)
    v.hline(0, 159, 150, BROWN)
    v.hline(0, 159, 151, BLACK)
    x1, y1, x2, y2 = FW
    # stone round the opening
    v.rect(x1 - 5, y1 - 9, x2 + 5, y1 - 1, BLACK)
    v.rect(x1 - 4, y1 - 8, x2 + 4, y1 - 2, LGREY)
    v.hline(x1 - 4, x2 + 4, y1 - 8, WHITE)
    for xx in range(x1 + 4, x2, 12):
        v.vline(xx, y1 - 7, y1 - 2, DGREY)
    v.rect(x1 - 7, y2 + 1, x2 + 7, y2 + 7, BLACK)
    v.rect(x1 - 6, y2 + 2, x2 + 6, y2 + 5, LGREY)
    v.hline(x1 - 6, x2 + 6, y2 + 2, WHITE)
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    v.rect(x1, y1, x2, y2, WHITE)                          # the frame
    gx1, gy1, gx2, gy2 = x1 + 3, y1 + 3, x2 - 3, y2 - 3
    mid = (gy1 + gy2) // 2
    if lit:
        v.rect(gx1, gy1, gx2, gy2, CYAN)                   # the kitchen's far wall
        v.rect(gx1, gy1, gx2, gy1 + 8, WHITE)              # its ceiling
        v.hline(gx1, gx2, gy1 + 9, BLACK)
        # the wall cupboard and the lit strip under it, the hood
        box(v, gx1 + 30, gy1 + 16, gx2 - 8, gy1 + 44, WHITE)
        v.vline(gx1 + 43, gy1 + 17, gy1 + 43, BLACK)
        v.rect(gx1 + 30, gy1 + 45, gx2 - 8, gy1 + 46, YELLOW)
        v.rect(gx1 + 28, gy1 + 47, gx2, gy1 + 60, WHITE)   # tiles in the light
        for xx in range(gx1 + 33, gx2, 8):
            v.vline(xx, gy1 + 47, gy1 + 60, LGREY)
        v.rect(gx1 + 26, gy1 + 47, gx1 + 27, gy1 + 60, YELLOW)
        # the top of the fridge at the left
        box(v, gx1 - 1, gy1 + 34, gx1 + 12, gy2, WHITE)
        v.vline(gx1 + 11, gy1 + 35, gy2, LGREY)
        v.rect(gx1 + 3, gy1 + 29, gx1 + 8, gy1 + 33, BROWN)        # a cereal box on it
        v.rect(gx1 + 3, gy1 + 29, gx1 + 8, gy1 + 30, YELLOW)
        # the counter, the coffee machine with its red light, steam
        v.rect(gx1 + 13, gy2 - 6, gx2, gy2, LGREY)
        v.hline(gx1 + 13, gx2, gy2 - 7, BLACK)
        box(v, gx2 - 18, gy2 - 26, gx2 - 7, gy2 - 7, DGREY)
        v.rect(gx2 - 16, gy2 - 16, gx2 - 10, gy2 - 8, BROWN)
        v.rect(gx2 - 16, gy2 - 18, gx2 - 10, gy2 - 17, LGREY)
        v.px(gx2 - 9, gy2 - 21, LRED)
        if man:
            figure_at_counter(v, gx1 + 22, gy2)
        # a curtain pushed aside
        v.rect(gx1, gy1, gx1 + 4, gy2, LGREY)
        v.vline(gx1 + 2, gy1, gy2, WHITE)
        v.vline(gx1 + 5, gy1, gy2, BLACK)
    else:
        v.rect(gx1, gy1, gx2, gy2, BLACK)
        v.rect(gx1, gy1, gx2, gy1 + 30, BLUE)              # the sky in the glass
        for sx, sy in ((gx1 + 9, gy1 + 6), (gx1 + 30, gy1 + 12), (gx1 + 48, gy1 + 5),
                       (gx1 + 55, gy1 + 20), (gx1 + 20, gy1 + 22)):
            v.px(sx, sy, LGREY)
        v.line(gx1 + 6, gy2 - 8, gx1 + 26, gy1 + 36, DGREY)
        v.rect(gx1, gy1, gx1 + 4, gy2, DGREY)
        v.vline(gx1 + 5, gy1, gy2, BLACK)
    v.frame(gx1 - 1, gy1 - 1, gx2 + 1, gy2 + 1, BLACK)
    v.rect(gx1 - 1, mid - 1, gx2 + 1, mid + 1, BLACK)      # the sash bar
    v.hline(gx1, gx2, mid, WHITE)
    # the neighbours' window at the left edge: 3B, a small dog on the sill
    box(v, -1, y1 - 1, 17, y2 + 1, WHITE)
    v.rect(0, y1 + 3, 14, y2 - 3, BROWN if lit else BLACK)
    v.frame(-1, y1 + 2, 15, y2 - 2, BLACK)
    v.rect(-1, mid - 1, 15, mid + 1, BLACK)
    v.hline(0, 14, mid, WHITE)
    v.rect(-1, y2 + 1, 23, y2 + 7, BLACK)
    v.rect(0, y2 + 2, 22, y2 + 5, LGREY)
    if lit:
        dog = ["  x  x ", "  xxxx ", " xxxxx ", "  xxxx ", "  xxx  ", " xxxxx ", " xxxxx ",
               "xxxxxx ", "xxxxxxx"]
        v.sprite(4, y2 - 3 - len(dog) + 1, dog, {"x": BLACK})
        v.hline(6, 9, y2 - 8, RED)                         # a red bandana
    # the fire escape at the right
    fx = 128
    for yy in (y2 + 12, y2 - 22):
        v.rect(fx, yy, 159, yy + 1, BLACK)
    for xx in range(fx, 160, 5):
        v.vline(xx, y2 - 22, y2 + 12, BLACK)
    v.line(fx + 4, y2 + 12, 159, 168, BLACK)
    v.line(fx + 4, y2 - 22, 159, y1 - 30, BLACK)
    # a drain pipe
    v.rect(27, 0, 29, 167, BLACK)
    v.vline(28, 0, 167, DGREY)
    for yy in (20, 90, 160):
        v.rect(26, yy, 30, yy + 1, BLACK)
    if not lit:
        from ch0_home import tone, NIGHT
        joints = v.a == BROWN
        tone(v, NIGHT, keep=(v.a == BLUE))
        v.a[v.a == RED] = BLACK
        v.a[joints] = DGREY
    return p


# ================================================= 5: the street from his window
PANE = (7, 6, 152, 148)            # what the frame leaves open
FAR_WALK = 106                     # the far sidewalk's top row
ROAD = (112, 142)
FIRE = (121, 43)                   # the fire behind the roofs (object, bottom-left)
SMOKE = (118, 30)
PERSON = ["  h  ", " hhh ", " ccc ", "ccccc", "ccccc", " ccc ", " l l ", " l l ", " l l "]


def person(v, x, y, coat, hair=BROWN):
    v.sprite(x, y - 8, PERSON, {"h": hair, "c": coat, "l": BLACK})


def below(mode="noon"):
    """mode: 'morning' (the lights are dead, traffic creeps), 'noon'
    (gridlock, people out of their cars), 'eve' (abandoned cars, smoke and
    a glow: the print shop a block away is burning)."""
    p = Picture()
    v = p.vis
    eve = mode == "eve"
    x1, y1, x2, y2 = PANE
    v.rect(0, 0, 159, 167, LCYAN)
    for cx, cy, w in ((40, 14, 16), (52, 17, 10), (132, 11, 12)):      # clouds
        if not eve:
            v.ellipse(cx, cy, w, 3, WHITE)
    # the blocks across the street
    def bl(a, b, top, wall, n, glass=BLUE):
        v.rect(a, top, b, 84, wall)
        v.rect(a, top, b, top + 1, BLACK)
        v.vline(a, top, 84, BLACK)
        v.vline(b, top, 84, BLACK)
        w = (b - a - 4) // n
        for yy in range(top + 6, 78, 13):
            for k in range(n):
                xx = a + 4 + k * w
                v.rect(xx, yy, xx + w - 4, yy + 8, BLACK)
                v.rect(xx + 1, yy + 1, xx + w - 5, yy + 7, glass)
                v.hline(xx - 1, xx + w - 3, yy + 9, WHITE if wall != LGREY else DGREY)
    # far roofs behind the low block
    v.rect(118, 30, 134, 60, DGREY)
    v.rect(138, 36, 152, 60, LGREY)
    v.rect(118, 30, 134, 30, BLACK)
    v.rect(138, 36, 152, 36, BLACK)
    for yy in range(34, 56, 5):
        for xx in range(120, 133, 4):
            v.px(xx, yy, BLACK)
    bl(x1, 62, 28, LGREY, 5)
    bl(63, 112, 16, RED, 4)
    bl(113, x2, 58, BROWN, 3)
    v.rect(70, 8, 78, 15, BLACK)                                       # a roof tank
    v.rect(71, 9, 77, 14, DGREY)
    # the shops
    v.rect(x1, 84, x2, FAR_WALK - 1, DGREY)
    v.hline(x1, x2, 84, BLACK)
    for a, b, name, aw in ((10, 58, "DINER", RED), (67, 108, "BOOKS", GREEN),
                           (116, 150, "GROCER", BLUE)):
        box(v, a, 86, b, 92, WHITE)
        text(v, (a + b) // 2 - len(name) * 2, 87, name, aw)
        box(v, a, 94, b, FAR_WALK - 1, LCYAN if not eve else BLACK)
        for xx in range(a, b, 4):                                      # the awning
            v.rect(xx, 93, xx + 1, 95, aw)
            v.rect(xx + 2, 93, xx + 3, 95, WHITE)
        v.hline(a, b, 96, BLACK)
        v.rect((a + b) // 2 - 3, 97, (a + b) // 2 + 3, FAR_WALK - 1, BLACK)   # the door
        v.rect((a + b) // 2 - 2, 98, (a + b) // 2 + 2, FAR_WALK - 1, BROWN)
    if eve:                                                            # a window put in
        v.poly([(72, 104), (75, 98), (79, 101), (82, 97), (85, 103), (88, 99), (90, 104)],
               BLACK)
    # sidewalks and the road
    v.rect(x1, FAR_WALK, x2, ROAD[0] - 2, LGREY)
    v.hline(x1, x2, ROAD[0] - 1, BLACK)
    v.rect(x1, ROAD[0], x2, ROAD[1], DGREY)
    v.hline(x1, x2, ROAD[1] + 1, BLACK)
    v.rect(x1, ROAD[1] + 2, x2, y2, LGREY)
    for xx in range(x1 + 2, 112, 14):
        v.hline(xx, xx + 6, 127, YELLOW)
    for xx in range(118, 146, 6):                                      # the crossing
        v.rect(xx, ROAD[0] + 2, xx + 2, ROAD[1] - 2, WHITE)
    # the dead traffic light, a lamp post, a mail box
    v.vline(113, 78, FAR_WALK + 2, BLACK)
    box(v, 111, 70, 115, 83, BLACK)
    for k in range(3):
        v.rect(112, 71 + k * 4, 114, 73 + k * 4, DGREY)
    v.vline(60, 66, FAR_WALK + 2, BLACK)
    v.hline(60, 66, 66, BLACK)
    v.rect(64, 67, 67, 68, LGREY)
    box(v, 100, FAR_WALK - 6, 105, FAR_WALK + 2, LBLUE)
    # the traffic
    far, near = ROAD[0] + 11, ROAD[1] - 2
    if mode == "morning":
        car2(v, 14, far, 28, RED, left=True)
        car2(v, 76, far, 28, WHITE, left=True)
        car2(v, 30, near, 30, LBLUE)
        car2(v, 92, near, 32, YELLOW, van=True)
        person(v, 122, FAR_WALK + 3, GREEN)
        person(v, 22, FAR_WALK + 3, RED, YELLOW)
    else:
        d = eve
        car2(v, 8, far, 28, RED, left=True, door=d)
        car2(v, 38, far, 26, LGREEN, left=True)
        car2(v, 66, far, 30, WHITE, left=True, van=True, door=d)
        car2(v, 100, far - 3, 28, LBLUE, left=True)
        car2(v, 9, near, 30, YELLOW, van=True)
        car2(v, 42, near, 28, LGREY, door=d)
        car2(v, 72, near, 28, LMAGENTA)
        car2(v, 104, near + 1, 30, BROWN, door=d)
        car2(v, 126, far + 6, 26, GREEN, left=True)                    # across the crossing
        if not eve:
            for px_, py_, c, h in ((34, near - 9, WHITE, BLACK), (64, near - 10, RED, YELLOW),
                                   (98, far + 3, LBLUE, BROWN), (124, FAR_WALK + 3, GREEN, BLACK),
                                   (132, FAR_WALK + 3, YELLOW, BROWN), (18, FAR_WALK + 2, LGREY, BROWN),
                                   (50, FAR_WALK + 3, RED, BLACK), (88, FAR_WALK + 2, WHITE, YELLOW),
                                   (140, near - 12, MAGENTA, BLACK), (4 + x1, near + 5, LBLUE, BROWN)):
                person(v, px_, py_, c, h)
        else:
            # a shopping cart on its side, things dropped
            v.rect(52, FAR_WALK + 1, 57, FAR_WALK + 3, BLACK)
            v.rect(53, FAR_WALK + 1, 56, FAR_WALK + 2, LGREY)
            v.px(58, FAR_WALK + 3, BLACK)
            v.px(90, FAR_WALK + 3, WHITE)
            v.px(94, FAR_WALK + 2, YELLOW)
            person(v, 136, FAR_WALK + 2, DGREY, BLACK)                 # somebody running
    if eve:
        from ch0_home import tone, DUSK
        tone(v, DUSK)
        sky = (v.a == CYAN)
        sky[84:, :] = False
        v.a[sky] = BLUE
        # the glow of the fire behind the roofs, a block away
        for y in range(y1, 84):
            for x in range(x1, x2 + 1):
                if sky[y, x]:
                    d = ((x - 134) / 40.0) ** 2 + ((y - 60) / 36.0) ** 2
                    if d < 0.35:
                        v.a[y, x] = LRED
                    elif d < 0.6 or (d < 0.72 and (x + y) % 2):
                        v.a[y, x] = RED
                    elif d < 1.0 or (d < 1.15 and (x + y) % 2):
                        v.a[y, x] = MAGENTA
    # the window frame round it all, the sill
    v.rect(0, 0, 159, y1 - 1, WHITE)
    v.rect(0, 0, x1 - 1, 167, WHITE)
    v.rect(x2 + 1, 0, 159, 167, WHITE)
    v.rect(0, y2 + 1, 159, 167, WHITE)
    v.frame(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    v.frame(x1 - 3, y1 - 3, x2 + 3, y2 + 3, LGREY)
    v.rect(0, y2 + 6, 159, y2 + 7, LGREY)
    v.hline(0, 159, y2 + 8, BLACK)
    v.rect(0, y2 + 9, 159, 167, LGREY)
    # a cactus that needs nothing from anybody, on the sill
    box(v, 22, y2 - 2, 31, y2 + 6, RED)
    v.hline(21, 32, y2 - 3, BLACK)
    v.rect(25, y2 - 15, 28, y2 - 4, GREEN)
    v.frame(24, y2 - 16, 29, y2 - 3, BLACK)
    v.rect(30, y2 - 11, 32, y2 - 9, GREEN)
    v.px(26, y2 - 12, LGREEN)
    v.px(27, y2 - 8, LGREEN)
    if eve:
        from ch0_home import DUSK
        for y in list(range(0, y1 - 1)) + list(range(y2 + 2, 168)):
            for x in range(160):
                v.a[y, x] = DUSK.get(v.a[y, x], v.a[y, x])
        for y in range(y1 - 1, y2 + 2):
            for x in list(range(0, x1 - 1)) + list(range(x2 + 2, 160)):
                v.a[y, x] = DUSK.get(v.a[y, x], v.a[y, x])
    return p
