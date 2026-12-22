"""Part 3, the ship and the hangar.

PIC 30: in space, only stars (while Plum thinks of a plan).
PIC 130: the same with the hot yellow scrap planet and its two suns
        coming into view. The Finders Keepers (view 70) flies across.
PIC 31: the central hall of the Finders Keepers, cut away like the other
        ship rooms but in the ship's own orange and blue, standing in the
        dark hangar: Grabbz's empty cages, a rack for the space suit, the
        hatch to the ramp on the right.
PIC 63: close-up of the patched ship in the hangar, ramp down (boarding).
PIC 132: the same with the ship patched up (after Plum got the parts).
PIC 32: the abandoned hangar: corrugated walls, roof trusses, a big door
        at the back (north), a door on the left (west), open at the front
        (south). The ship stands on the right with its ramp down.
VIEW 79: the white space suit hanging on its rack (1 cel).
"""

import random

from agi import *
from jungle import dith
from room23_parking import SHIP_MAP, ship_rows, stamp, CLOSE_SCALE, CLOSE_X, CLOSE_TOP
from scrap import desert_sky, sand

SHIP_X, SHIP_BASE, SHIP_SC = 76, 132, 1.1     # the ship in the hangar
SUIT_RACK = (104, 110)                          # where the suit hangs (bottom-left)
NEW_HALL = True         # (v0.30) pic31 as hall31_mock(), the author's drawing


def stars(v, seed, n=70, area=(0, 0, 159, 167)):
    rnd = random.Random(seed)
    for _ in range(n):
        v.px(rnd.randint(area[0], area[2]), rnd.randint(area[1], area[3]),
             rnd.choice((WHITE, WHITE, LGREY, DGREY, LCYAN)))


def pic30(planet=True):
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, 3030)
    if not planet:
        return p
    # the scrap planet: yellow, banded, a little scorched
    cx, cy, r = 118, 120, 34
    for y in range(cy - round(r * 1.6), 168):
        for x in range(cx - r, cx + r + 1):
            d = ((x - cx) / r) ** 2 + ((y - cy) / (r * 1.6)) ** 2
            if d <= 1:
                band_ = (y // 6) % 3
                c = YELLOW if band_ != 1 else BROWN
                if d > 0.8:
                    c = BROWN if dith(x, y, (d - 0.8) * 4) else c
                v.px(x, y, c)
    for sx, sy, sr in ((30, 24, 6), (52, 40, 3)):
        v.ellipse(sx, sy, sr + 2, round((sr + 2) * 1.6), YELLOW)
        v.ellipse(sx, sy, sr, round(sr * 1.6), WHITE)
    return p


def hangar_backdrop(v, floor_y):
    """The hangar round the ship: roof trusses, a corrugated wall with a
    rusty stripe or two, the big door at the back glowing with the desert
    heat, the tiled floor."""
    v.rect(0, 0, 159, 167, DGREY)
    for x in range(0, 160, 20):
        v.line(x, 0, x + 10, 12, BLACK)
        v.line(x + 20, 0, x + 10, 12, BLACK)
    v.hline(0, 159, 12, BLACK)
    for x in range(0, 160, 3):
        v.vline(x, 13, floor_y - 1, BLACK if x % 6 == 0 else DGREY)
        if x % 6 == 3:
            v.vline(x, 13, floor_y - 1, LGREY)
    for x in range(8, 160, 31):
        v.vline(x, 26, 50, BROWN)
    v.hline(0, 159, floor_y - 1, BLACK)
    v.rect(0, floor_y, 159, 167, LGREY)
    for y in range(floor_y + 4, 168, 6):
        v.hline(0, 159, y, DGREY)
    for x in range(-80, 240, 20):
        v.line(80 + (x - 80) // 3, floor_y, x, 167, DGREY)


def hall31_draft():
    """(Draft, after the author's own mock-up.) Close up on the Finders
    Keepers in the hangar: the ship is so big she runs off both sides of
    the screen. Drawn after her sprite (room23_parking.ship_rows): an
    orange hull with a yellow highlight on top, the broad blue stripe low
    on her side, a red edge underneath, round blue-ringed portholes; the
    swept-back blue fins at the back (left); the glass canopy on top
    towards the nose (right). In the middle of the hull one section is cut away and shows
    the hall. Hangar wall behind, landing legs down to the floor."""
    p = Picture()
    v, pr = p.vis, p.pri
    floor_y = 150
    # the hangar: a wall of grey panels between black posts, the floor
    v.rect(0, 0, 159, floor_y - 1, DGREY)
    for x in range(2, 160, 9):
        v.vline(x, 0, floor_y - 1, BLACK)
        v.vline(x + 1, 0, floor_y - 1, BLACK)
        v.vline(x + 2, 0, floor_y - 1, LGREY if x % 2 else DGREY)
    for x in (55, 99, 145):
        v.vline(x, 34, 44, BROWN)
    v.hline(0, 159, floor_y - 1, BLACK)
    v.rect(0, floor_y, 159, 167, LGREY)
    for y in range(floor_y + 4, 168, 5):
        v.hline(0, 159, y, DGREY)
    for x in range(-80, 240, 16):
        v.line(80 + (x - 80) // 3, floor_y, x, 167, DGREY)
    top, bot = 44, 126                  # the hull, top and bottom
    cy = (top + bot) // 2
    # landing legs, behind the hull: thin grey struts with black feet
    for x0, x1 in ((34, 24), (126, 138)):
        for k, c in ((0, BLACK), (1, LGREY), (2, DGREY), (3, BLACK)):
            v.line(x0 + k, bot - 4, x1 + k, floor_y + 5, c)
        v.rect(x1 - 4, floor_y + 4, x1 + 7, floor_y + 7, BLACK)
    # the swept-back blue fins at the back (left), above and below the
    # hull: the leading edge slants back to the tip, light blue along it
    for sgn, edge, tip in ((-1, top, -2), (1, bot, 170)):
        lead = [(46, edge), (6, tip)]
        v.poly([(0, edge), (46, edge), (6, tip), (0, tip)], BLUE)
        v.line(*lead[0], *lead[1], BLACK)
        v.line(44, edge - sgn, 4, tip - sgn, LBLUE)
        v.line(42, edge - sgn, 2, tip - sgn, LBLUE)
        v.line(14, edge, 0, edge + sgn * 30, BLACK)    # the trailing edge
    # the cockpit canopy on top towards the nose: a light glass dome,
    # darker cyan at its back and its foot, a white glint
    cx_, cyc, rx, ry = 150, top - 2, 46, 22
    for y in range(cyc - ry - 1, top + 1):
        for x in range(cx_ - rx - 1, 160):
            if ((x - cx_) / (rx + 1)) ** 2 + ((y - cyc) / (ry + 1)) ** 2 <= 1:
                v.px(x, y, BLACK)
    for y in range(cyc - ry, top):
        for x in range(cx_ - rx, 160):
            if ((x - cx_) / rx) ** 2 + ((y - cyc) / ry) ** 2 <= 1:
                back = x < cx_ - rx + 12 or y > top - 6
                v.px(x, y, CYAN if back else LCYAN)
    v.ellipse(cx_ - 26, cyc - 12, 4, 2, WHITE)
    v.ellipse(cx_ - 21, cyc - 15, 2, 1, WHITE)
    # the hull: orange, a yellow highlight along the top, the broad blue
    # stripe low on her side, a red edge underneath
    v.rect(0, top, 159, bot, BROWN)
    v.rect(0, top + 1, 159, top + 4, YELLOW)
    stripe = (cy + 10, cy + 23)
    v.rect(0, stripe[0], 159, stripe[1], BLUE)
    v.rect(0, stripe[0], 159, stripe[0] + 3, LBLUE)
    v.rect(0, bot - 6, 159, bot, RED)
    v.hline(0, 159, top, BLACK)
    v.hline(0, 159, bot, BLACK)
    # a few plate seams and rivets, a little rust
    for x in (22, 118):
        v.vline(x, top + 5, stripe[0] - 1, BLACK)
        v.vline(x, stripe[1] + 1, bot - 7, BLACK)
    for x in range(3, 160, 7):
        v.px(x, top + 7, BLACK)
        v.px(x, bot - 9, BLACK)
    for x, y, n in ((28, 62, 6), (132, 84, 5), (12, 114, 4)):
        v.vline(x, y, y + n, RED)
        v.px(x + 1, y, RED)
    # round portholes in a row above the middle: a blue ring, cyan glass
    for px_ in (8, 108, 140):
        py_ = cy - 10
        v.ellipse(px_, py_, 7, 7, BLACK)
        v.ellipse(px_, py_, 6, 6, BLUE)
        v.ellipse(px_, py_, 4, 4, BLACK)
        v.ellipse(px_, py_, 3, 3, CYAN)
        v.ellipse(px_ + 1, py_ + 1, 1, 1, LCYAN)
        v.px(px_ - 2, py_ - 2, WHITE)
    # the cut-away: the hall
    x1, y1, x2, y2 = 36, top + 12, 96, bot - 6
    v.rect(x1 - 3, y1 - 3, x2 + 3, y2 + 3, BLACK)
    v.rect(x1 - 2, y1 - 2, x2 + 2, y1 - 2, YELLOW)
    v.rect(x1 - 2, y1 - 2, x1 - 2, y2 + 2, YELLOW)
    v.hline(x1 - 2, x2 + 2, y2 + 2, YELLOW)
    v.vline(x2 + 2, y1 - 2, y2 + 2, YELLOW)
    ceil, wall_b = y1, y2 - 16
    v.rect(x1, ceil, x2, ceil + 3, BLUE)
    v.hline(x1, x2, ceil + 1, LBLUE)
    v.hline(x1, x2, ceil + 3, BLACK)
    v.rect(x1, ceil + 4, x2, wall_b - 1, LBLUE)
    v.hline(x1, x2, ceil + 4, LCYAN)
    v.rect(x1, wall_b - 6, x2, wall_b - 1, BLUE)
    v.hline(x1, x2, wall_b - 6, BLACK)
    v.rect(x1, wall_b, x2, y2, DGREY)
    v.hline(x1, x2, wall_b, BLACK)
    for y in range(wall_b + 5, y2, 5):
        v.hline(x1, x2, y, BLACK)
    for x in range(x1 + 9, x2, 13):
        v.vline(x, wall_b + 1, y2, BLACK)
    # inside: Grabbz's empty cages, the cockpit door, the suit rack, the
    # hatch in the floor down to the ramp
    for cx in (43, 55):
        v.rect(cx - 5, ceil + 14, cx + 5, wall_b - 1, BLACK)
        for x in range(cx - 4, cx + 5, 2):
            v.vline(x, ceil + 15, wall_b - 2, LGREY)
        v.frame(cx - 5, ceil + 14, cx + 5, wall_b - 1, LGREY)
    v.rect(39, wall_b - 4, 47, wall_b - 2, BROWN)
    v.rect(64, ceil + 8, 77, wall_b, BLUE)
    v.frame(64, ceil + 8, 77, wall_b, BLACK)
    v.vline(70, ceil + 9, ceil + 12, BLACK)
    v.rect(81, ceil + 8, 94, wall_b - 1, BLACK)
    v.rect(82, ceil + 9, 93, wall_b - 2, DGREY)
    v.hline(82, 93, ceil + 9, LGREY)
    v.hline(88, 93, ceil + 14, YELLOW)
    v.rect(82, y2 - 5, 92, y2, BLACK)
    v.rect(83, y2 - 4, 91, y2, YELLOW)
    for x in range(83, 92, 2):
        v.px(x, y2 - 4, BLACK)
    # priorities: the hall's floor in bands, its walls block
    for y in range(wall_b, 168):
        pr.hline(0, 159, y, band(y))
    pr.hline(x1, x2, wall_b + 3, 0)
    pr.hline(x1, x2, y2 + 1, 0)
    pr.vline(x1, wall_b, y2, 0)
    pr.vline(x2, wall_b, y2, 0)
    return p


def hall31_mock():
    """The hall exactly as the author drew it (art/ref/
    hall31_mock.png, turned into the 16 colours pixel by pixel and kept as
    art/hall31.txt, one hex digit per pixel): a close-up of the Finders
    Keepers in the hangar with one window cut into her hull."""
    import os
    p = Picture()
    v, pr = p.vis, p.pri
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hall31.txt")
    rows = open(path).read().split()
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            v.px(x, y, int(c, 16))
    # the hall's floor inside the window (x 39..78, y 105..121) in bands,
    # the window's edges block
    for y in range(100, 168):
        pr.hline(0, 159, y, band(y))
    pr.hline(38, 79, 104, 0)
    pr.hline(38, 79, 122, 0)
    pr.vline(38, 104, 122, 0)
    pr.vline(79, 104, 122, 0)
    return p


def pic31():
    if NEW_HALL:
        return hall31_mock()
    p = Picture()
    v, pr = p.vis, p.pri
    # the dark hangar behind the cut-away ship
    v.rect(0, 0, 159, 167, DGREY)
    for x in range(0, 160, 16):
        v.vline(x, 0, 167, BLACK)
    for y in (10, 30):
        v.hline(0, 159, y, BLACK)
    # the hull of the cut-away tube
    x0, x1, top, bot = 8, 151, 34, 146
    v.rect(x0, top, x1, bot, BROWN)
    v.frame(x0, top, x1, bot, BLACK)
    v.rect(x0 + 4, top + 4, x1 - 4, bot - 4, BLUE)
    v.hline(x0 + 4, x1 - 4, top + 4, LBLUE)
    for x in range(x0 + 14, x1 - 6, 18):
        v.vline(x, top + 5, 112, LBLUE)
    # the floor
    v.rect(x0 + 4, 112, x1 - 4, bot - 4, DGREY)
    for y in range(116, bot - 4, 6):
        v.hline(x0 + 4, x1 - 4, y, BLACK)
    for x in range(x0 + 10, x1 - 4, 14):
        v.vline(x, 112, bot - 5, BLACK)
    v.hline(x0 + 4, x1 - 4, 112, LGREY)
    # Grabbz's empty cages on the left
    for cx in (22, 44):
        v.rect(cx - 8, 70, cx + 8, 111, BLACK)
        for x in range(cx - 7, cx + 8, 3):
            v.vline(x, 71, 110, LGREY)
        v.frame(cx - 8, 70, cx + 8, 111, LGREY)
        v.hline(cx - 9, cx + 9, 69, DGREY)
    v.rect(16, 104, 26, 110, BROWN)            # straw in a cage
    # the cockpit door at the back, a hatch window
    v.rect(64, 56, 84, 111, DGREY)
    v.frame(64, 56, 84, 111, BLACK)
    v.ellipse(74, 68, 5, 4, LCYAN)
    v.vline(74, 64, 72, WHITE)
    v.rect(86, 80, 90, 86, LRED)
    # the suit rack (the suit itself is view 79)
    rx, rb = SUIT_RACK
    v.rect(rx - 2, rb - 50, rx + 18, rb - 48, LGREY)
    v.frame(rx - 2, rb - 50, rx + 18, rb - 48, BLACK)
    v.vline(rx + 8, rb - 48, rb - 44, BLACK)
    v.rect(rx - 4, rb - 52, rx + 20, rb + 2, BLACK)
    v.rect(rx - 3, rb - 51, rx + 19, rb + 1, LBLUE)
    v.rect(rx - 2, rb - 50, rx + 18, rb, BLUE)
    v.hline(rx - 2, rx + 18, rb - 50, LGREY)
    v.vline(rx + 8, rb - 49, rb - 45, BLACK)
    text_y = rb + 4
    # the hatch to the ramp, on the right
    v.rect(x1 - 18, 70, x1 - 4, 111, BLACK)
    v.rect(x1 - 16, 72, x1 - 4, 111, YELLOW)
    v.rect(x1 - 15, 74, x1 - 4, 111, WHITE)
    for y in range(112, bot - 4):
        v.hline(x1 - 18, x1 - 4, y, LGREY if y % 3 else DGREY)
    # priorities: the floor in bands, walls block
    for y in range(112, 168):
        pr.hline(0, 159, y, band(y))
    pr.hline(x0 + 4, x1 - 4, 117, 0)          # the back wall
    pr.hline(x0 + 4, x1 - 4, bot - 4, 0)       # the front of the floor
    pr.vline(x0 + 5, 112, bot - 4, 0)
    return p


def patch_rows(rows, sc):
    """The Finders Keepers after Plum's work: three grey hull plates bolted
    over the orange, and a dented grey nose cone instead of the blue one."""
    g = [list(r) for r in rows]
    h, w = len(g), len(g[0])
    plates = ((14, 4, 26, 13), (28, 9, 40, 20), (40, 3, 50, 12))   # in sc=1 units
    for k, (x0, y0, x1, y1) in enumerate(plates):
        for j in range(round(y0 * sc), round(y1 * sc) + 1):
            for i in range(round((x0 + 8) * sc), round((x1 + 8) * sc) + 1):
                if 0 <= j < h and 0 <= i < w and g[j][i] in "syOB":
                    edge = j in (round(y0 * sc), round(y1 * sc)) or \
                        i in (round((x0 + 8) * sc), round((x1 + 8) * sc))
                    if k == 1:
                        g[j][i] = "g" if edge else "o"
                    else:
                        g[j][i] = "d" if edge else "g"
    for j in range(h):
        for i in range(w):
            if i > round((55 + 8) * sc) and g[j][i] in "bB":
                g[j][i] = "g" if (i + j) % 5 else "d"
    return ["".join(r) for r in g]


def pic32(patched=False):
    p = Picture()
    v, pr = p.vis, p.pri
    v.rect(0, 0, 159, 167, DGREY)
    # roof trusses
    for x in range(0, 160, 20):
        v.line(x, 0, x + 10, 14, BLACK)
        v.line(x + 20, 0, x + 10, 14, BLACK)
    v.hline(0, 159, 14, BLACK)
    v.hline(0, 159, 0, BLACK)
    # corrugated back wall
    for x in range(0, 160, 3):
        v.vline(x, 15, 96, BLACK if x % 6 == 0 else DGREY)
    for x in range(8, 160, 23):
        v.vline(x, 30, 60, BROWN)
    # the big door at the back, open on the desert (north)
    v.rect(22, 36, 62, 96, BLACK)
    sky = Picture()
    desert_sky(sky.vis, suns=((90, 30, 4),), horizon=80)
    sand(sky, 3232, horizon=80)
    v.a[38:97, 24:61] = sky.vis.a[38:97, 24:61]
    v.vline(23, 36, 96, YELLOW)
    v.vline(61, 36, 96, YELLOW)
    # the floor
    v.rect(0, 97, 159, 167, LGREY)
    v.hline(0, 159, 97, BLACK)
    for y in (106, 118, 134, 156):
        v.hline(0, 159, y, DGREY)
    for x in range(-60, 230, 22):
        v.line(80 + (x - 80) // 3, 97, x, 167, DGREY)
    rnd = random.Random(32)
    for _ in range(6):
        v.ellipse(rnd.randint(10, 150), rnd.randint(110, 160), rnd.randint(3, 7), 1, DGREY)
    for y in range(97, 168):
        pr.hline(0, 159, y, band(y))
    # the ship, its old hull plates lying beside it
    rows = ship_rows(SHIP_SC, hatch=True)
    if patched:
        rows = patch_rows(rows, SHIP_SC)
    stamp(v, SHIP_X, SHIP_BASE, rows, SHIP_MAP)
    top = SHIP_BASE - len(rows) + 1
    for y in range(top, SHIP_BASE + 1):
        for x in range(SHIP_X, SHIP_X + len(rows[0])):
            if 0 <= x < 160 and rows[y - top][x - SHIP_X] != ".":
                pr.a[y, x] = band(SHIP_BASE)
    pr.hline(SHIP_X + 18, min(159, SHIP_X + len(rows[0]) - 8), SHIP_BASE, 0)
    # the ramp down from the hatch
    hx = SHIP_X + round((8 + 34) * SHIP_SC)
    hy = top + round((16 + 8) * SHIP_SC)
    for y in range(hy, SHIP_BASE + 8):
        hw = 2 + (y - hy) // 4
        v.hline(hx - hw, hx + hw, y, LGREY if y % 2 else WHITE)
        v.px(hx - hw, y, BLACK)
        v.px(hx + hw, y, BLACK)
    # old plates stacked on the floor
    for k, (x, y) in enumerate(((20, 150), (28, 146), (36, 152))):
        v.poly([(x, y), (x + 4, y - 4), (x + 22, y - 4), (x + 18, y)], BROWN if k % 2 else LGREY)
        v.line(x, y, x + 4, y - 4, BLACK)
        v.line(x + 18, y, x + 22, y - 4, BLACK)
        v.hline(x, x + 18, y, BLACK)
    pr.hline(20, 58, 152, 0)
    # the back wall and the edges
    pr.hline(0, 159, 99, 0)
    for x in range(22, 63):
        pr.px(x, 99, band(99))
    pr.vline(21, 96, 99, 0)
    pr.vline(63, 96, 99, 0)
    return p


def pic63():
    """Close-up in the hangar: the patched-up Finders Keepers, hatch open,
    the boarding ramp coming down towards us (like room 28 in the city)."""
    p = Picture()
    v, pr = p.vis, p.pri
    v.rect(0, 0, 159, 99, DGREY)
    for x in range(0, 160, 3):
        v.vline(x, 12, 99, BLACK if x % 6 == 0 else DGREY)
    for x in range(0, 160, 20):
        v.line(x, 0, x + 10, 10, BLACK)
        v.line(x + 20, 0, x + 10, 10, BLACK)
    v.hline(0, 159, 10, BLACK)
    for x in range(7, 160, 29):
        v.vline(x, 30, 64, BROWN)
    v.rect(0, 100, 159, 167, LGREY)
    v.hline(0, 159, 100, BLACK)
    for x in range(-80, 260, 24):
        v.line(80 + (x - 80) // 4, 100, x, 167, DGREY)
    for y in (108, 122, 142):
        v.hline(0, 159, y, DGREY)
    for y in range(96, 168):
        pr.hline(0, 159, y, band(y))
    v.ellipse(80, 128, 78, 8, DGREY)
    fk = patch_rows(ship_rows(CLOSE_SCALE, legs=True, hatch=True), CLOSE_SCALE)
    stamp(v, CLOSE_X, CLOSE_TOP + len(fk) - 1, fk, SHIP_MAP)
    hx = CLOSE_X + round((8 + 34) * CLOSE_SCALE)
    hy = CLOSE_TOP + round((16 + 6) * CLOSE_SCALE)
    v.rect(hx - 9, hy, hx + 9, hy + 6, BLACK)
    v.rect(hx - 7, hy + 1, hx + 7, hy + 6, YELLOW)
    v.rect(hx - 5, hy + 2, hx + 5, hy + 6, WHITE)
    top_y, foot_y = hy + 7, 146
    for y in range(top_y, foot_y + 1):
        t = (y - top_y) / (foot_y - top_y)
        hw = round(8 + 10 * t)
        v.hline(hx - hw, hx + hw, y, WHITE if (y - top_y) % 4 else DGREY)
        v.px(hx - hw, y, BLACK)
        v.px(hx + hw, y, BLACK)
        pr.hline(hx - hw, hx + hw, y, band(y))
    v.hline(hx - 18, hx + 18, foot_y + 1, BLACK)
    v.line(hx - 9, top_y, hx - 19, foot_y - 6, BLACK)
    v.line(hx + 9, top_y, hx + 19, foot_y - 6, BLACK)
    for y in range(0, 168):
        for x in range(160):
            if y < 118 and v.a[y, x] not in (DGREY, BLACK, LGREY) and y > CLOSE_TOP:
                pr.a[y, x] = max(pr.a[y, x], band(130))
    pr.hline(0, 159, 120, 0)
    pr.hline(hx - 12, hx + 12, 120, band(120))
    pr.vline(hx - 13, 120, 131, 0)
    pr.vline(hx + 13, 120, 131, 0)
    return p


def view79():
    """The space suit on its rack."""
    rows = [
        "...kkkkk...",
        "..kWWWWWk..",
        ".kWBBBBBWk.",
        ".kWBbbbBWk.",
        ".kWWBBBWWk.",
        "..kWWWWWk..",
        ".kkLLLLLkk.",
        "kWWWWWWWWWk",
        "kWkWLLLWkWk",
        "kWkWWWWWkWk",
        "kWkWWWWWkWk",
        "kDkWWDWWkDk",
        "kDkWWWWWkDk",
        ".k.WWWWW.k.",
        "...WWkWW...",
        "...WWkWW...",
        "...WWkWW...",
        "...LLkLL...",
        "...LLkLL...",
        "...kk.kk...",
    ]
    return [[Cel(rows, {"k": BLACK, "W": WHITE, "L": LGREY, "D": DGREY, "B": LCYAN,
                        "b": BLUE})]]


def build(out_dir, preview_dir=None):
    for n, fn in ((30, lambda: pic30(False)), (130, pic30), (31, pic31), (32, pic32),
                  (132, lambda: pic32(True)), (63, pic63)):
        p = fn()
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    loops = view79()
    open(f"{out_dir}/view/79.agiview", "wb").write(build_view(loops))
