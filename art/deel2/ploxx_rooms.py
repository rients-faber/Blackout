"""GGW 2: the rooms and figures of Ploxx (first playable version).

Pictures:
 18  Ploxx from space (the approved planet; the flight there)
 19  GORP'S SWAP & CHOP: a scrap yard in a red canyon on the edge of the
     city; Gorp's shed, the smelter, the crane, the RUST IN PEACE (right)
 20  a market street of Ploxx (blue sky, clay towers, stalls)
 21  the plaza with the XNORBAR (the drafted street)
 22  inside the XNORBAR: the counter, the barman, Vex on a stool, the
     empty stool beside him, a big pot plant
Views:
 17  the stranger (Plum on Binny's neck in the long coat; the author's
     drawing): 0 right, 1 left, 2 front, 3 back (2 cels, wheel turning),
     4 wobbling (2 cels)
 18  Gorp (0 standing, blinking)
 19  Vex Malloc on his stool, facing left: 0 sitting/drinking, 1 asleep
 20  the barman, polishing a glass (2 cels)
 21  a glass of Supernova Sour: 0 full, 1 empty
 22  the Finders Keepers, landed (no lights)
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402
from city import text                                # noqa: E402
import ploxx                                         # noqa: E402
from ploxx import (cloud, round_tower, sky_sphere, lamp_post, wheel_droid,  # noqa: E402
                   walker, stall)


def rubbish(v, x, y):
    """A small heap of rubbish on the street (bugs crawl over it)."""
    v.ellipse(x, y, 7, 3, BROWN)
    v.ellipse(x - 1, y - 1, 5, 2, DGREY)
    v.rect(x - 4, y - 3, x - 2, y - 2, LGREY)
    v.rect(x + 2, y - 2, x + 4, y - 1, LRED)
    v.px(x, y - 3, YELLOW)


def sky_lanes(v, hor):
    """The sky highway: two rows of little lights the ships fly along."""
    for y in (45, 50):
        for x in range(0, 160, 5):
            if v.a[y, x] in (BLUE, LBLUE, LCYAN):
                v.px(x, y, LCYAN if v.a[y, x] != LCYAN else WHITE)


def sky_behind(pic, below=60):
    """Buildings in the sky region get a higher priority than the ships
    on the sky highway (priority 4), so the ships pass behind them."""
    a = pic.vis.a
    for y in range(below):
        for x in range(160):
            if a[y, x] not in (BLUE, LBLUE, LCYAN, WHITE, LGREY):
                pic.pri.px(x, y, 6)


def blue_sky(v, hor):
    bands = ((0, 24, BLUE, BLUE), (25, 40, BLUE, LBLUE), (41, hor - 22, LBLUE, LBLUE),
             (hor - 21, hor, LBLUE, LCYAN))
    for y1, y2, c1, c2 in bands:
        for y in range(y1, y2 + 1):
            for x in range(160):
                v.px(x, y, c1 if (x + y) % 2 == 0 else c2)


def red_ground(v, top, seed=3):
    for y in range(top, 168):
        for x in range(160):
            v.px(x, y, LRED if (x * 5 + y * 3) % 17 else BROWN)


# --- 19: Gorp's yard -------------------------------------------------------------

RIP = (112, 156, 104, 136)          # the Rust in Peace: x1, x2, top, foot


def rust_in_peace(v):
    x1, x2, top, foot = RIP
    cx = (x1 + x2) // 2
    v.ellipse(cx, top + 16, 23, 15, BLACK)                  # a fat old tub
    v.ellipse(cx, top + 16, 22, 14, BROWN)
    v.ellipse(cx - 4, top + 11, 14, 7, LRED)
    for x, y, w, h in ((x1 + 6, top + 18, 6, 4), (cx + 6, top + 6, 5, 3),
                       (cx + 10, top + 20, 7, 5)):
        v.rect(x, y, x + w, y + h, DGREY)                   # patches
        v.frame(x, y, x + w, y + h, BLACK)
    for x, y in ((x1 + 9, top + 19), (cx + 12, top + 22)):
        v.px(x, y, LGREY)                                   # rivets
    v.ellipse(cx + 2, top + 12, 3, 4, BLACK)                # porthole
    v.ellipse(cx + 2, top + 12, 2, 3, LCYAN)
    v.poly([(x2 - 3, top + 4), (x2 + 2, top - 6), (x2 + 3, top + 10)], DGREY)   # a bent fin
    v.rect(x1 + 2, top + 2, x1 + 5, top + 8, DGREY)         # crooked exhaust
    v.px(x1 + 3, top + 1, BLACK)
    for x in (x1 + 8, x2 - 8):                              # landing legs
        v.line(x, foot - 6, x - 2, foot, BLACK)
        v.hline(x - 4, x, foot, BLACK)
    # the hatch, open, on the left side
    v.rect(x1 + 2, top + 20, x1 + 8, foot - 6, BLACK)
    v.rect(x1 + 3, top + 21, x1 + 7, foot - 7, DGREY)


def draw_yard(v):
    rnd = random.Random(19)
    hor = 92
    blue_sky(v, hor)
    sky_sphere(v, 112, 26, 14)
    for x, y, sz in ((40, 30, 9), (140, 48, 8), (80, 50, 6)):
        cloud(v, x, y, sz)
    for _ in range(12):                                     # the city far off
        x = rnd.randint(36, 124)
        w = rnd.randint(3, 6)
        top = rnd.randint(66, 82)
        v.rect(x, top, x + w, hor, LCYAN)
        v.ellipse(x + w // 2, top, w // 2 + 1, 2, LCYAN)
    red_ground(v, hor)
    # the canyon walls left and right, layered red rock
    v.poly([(0, 0), (22, 0), (30, 40), (26, 70), (36, 100), (30, 120), (0, 124)], BROWN)
    v.poly([(0, 0), (16, 0), (22, 40), (18, 70), (26, 100), (20, 118), (0, 120)], LRED)
    v.poly([(159, 10), (140, 20), (132, 50), (138, 80), (128, 100), (159, 100)], BROWN)
    v.poly([(159, 24), (148, 30), (142, 56), (146, 80), (138, 96), (159, 96)], LRED)
    for y in range(8, 120, 9):
        v.hline(0, 14 + (y * 7) % 9, y, BROWN)
        v.hline(148 - (y * 5) % 7, 159, y + 4, BROWN)
    # Gorp's shed: corrugated metal, the sign on its roof
    sx1, sx2, stop, sfoot = 50, 96, 70, 108
    v.rect(sx1, stop, sx2, sfoot, LGREY)
    for x in range(sx1 + 2, sx2, 3):
        v.vline(x, stop, sfoot, DGREY)
    v.poly([(sx1 - 3, stop), (sx1 + 6, stop - 8), (sx2 - 6, stop - 8), (sx2 + 3, stop)], DGREY)
    v.frame(sx1, stop, sx2, sfoot, BLACK)
    v.rect(66, 84, 80, sfoot, BLACK)                         # the big doorway
    v.rect(67, 85, 79, sfoot, DGREY)
    v.rect(54, 52, 92, 63, BLACK)                            # the sign
    text(v, 61, 53, "GORP'S", YELLOW)
    text(v, 56, 58, "SWAP&CHOP", LRED)
    v.vline(58, 63, 66, BLACK)
    v.vline(88, 63, 66, BLACK)
    for x, y in ((54, 82), (88, 82)):                        # little windows
        v.rect(x, y, x + 5, y + 4, BLACK)
        v.rect(x + 1, y + 1, x + 4, y + 3, YELLOW)
    # the smelter: a squat furnace with a glowing mouth and smoke
    v.rect(34, 88, 46, 108, DGREY)
    v.frame(34, 88, 46, 108, BLACK)
    v.ellipse(40, 101, 4, 4, BLACK)
    v.ellipse(40, 101, 3, 3, LRED)
    v.ellipse(40, 102, 2, 2, YELLOW)
    v.rect(37, 76, 41, 88, DGREY)
    v.frame(37, 76, 41, 88, BLACK)
    for i, (dx, dy) in enumerate(((0, -3), (2, -7), (-1, -11), (3, -15))):
        v.ellipse(39 + dx, 74 + dy, 2 + i // 2, 1 + i // 2, LGREY if i else WHITE)
    # the crane: a lattice arm from the shed roof over to the left, a claw
    for d in range(2):
        v.line(52, 62 + d, 28, 44 + d, BLACK)
        v.line(52, 54 + d, 28, 40 + d, BLACK)
    for i in range(0, 25, 4):
        v.line(52 - i, 62 - i * 18 // 24, 52 - i, 54 - i * 14 // 24, BLACK)
    v.vline(30, 44, 60, DGREY)
    v.poly([(26, 60), (34, 60), (36, 66), (32, 64), (30, 66), (28, 64), (24, 66)], DGREY)
    # junk heaps
    for cx, cy, rx, ry in ((62, 114, 8, 4),):
        v.ellipse(cx, cy, rx, ry, BROWN)
        for k in range(8):
            x = cx + rnd.randint(-rx + 2, rx - 2)
            y = cy + rnd.randint(-ry + 1, 2)
            v.rect(x, y, x + rnd.randint(1, 3), y + 1, rnd.choice((DGREY, LGREY, BLACK)))


TRANS = 16
FK_FOOT = 154          # the Finders Keepers' feet (big, only her tail in view)
RIP_FOOT = 140         # the Rust in Peace's feet
RAMP = (122, 134)      # the Rust in Peace's ramp, x range at its foot


def _layer():
    lay = Layer(0)
    lay.a = lay.a.astype("int16")
    lay.a[:] = TRANS
    return lay


def fk_tail(v):
    """The Finders Keepers, big: her nose is off the picture on the left,
    her tail with the twin engines points into the yard."""
    from room23_parking import SHIP_MAP, ship_rows, stamp
    from part3_ship import patch_rows
    rows = patch_rows(ship_rows(2.0, 0, legs=True), 2.0)
    rows = [r[::-1] for r in rows]
    w = len(rows[0])
    stamp(v, 54 - w, FK_FOOT, rows, SHIP_MAP)


def chopped(v):
    """What's left of the Finders Keepers: a neat heap of teaspoons."""
    v.ellipse(20, FK_FOOT - 4, 18, 6, DGREY)
    v.ellipse(18, FK_FOOT - 6, 14, 4, LGREY)
    for x in range(6, 34, 3):
        v.line(x, FK_FOOT - 8 + (x % 4), x + 2, FK_FOOT - 4, WHITE)
        v.px(x + 2, FK_FOOT - 4, LGREY)


def rust_in_peace(v):
    """The RUST IN PEACE: a big old wedge of a ship, flat and pointed, a
    domed canopy, a round porthole, engine pods on her back, rust all
    over; she runs off the picture on the right. Her ramp is down."""
    rnd = random.Random(55)
    tip, rim_r, top_r = (92, 116), (159, 104), (159, 66)
    v.poly([tip, (104, 94), (124, 76), top_r, rim_r], LGREY)       # the top
    v.poly([(132, 72), top_r, rim_r, (122, 108)], WHITE)
    for _ in range(40):                                             # rust streaks
        x = rnd.randint(98, 158)
        y0 = rnd.randint(74, 100)
        c = rnd.choice((BROWN, BROWN, LRED))
        for k in range(rnd.randint(3, 12)):
            if v.a[y0 + k, x] in (LGREY, WHITE):
                v.px(x, y0 + k, c)
    v.line(92, 116, 104, 94, BLACK)
    v.line(104, 94, 124, 76, BLACK)
    v.line(124, 76, 159, 66, BLACK)
    v.poly([tip, rim_r, (159, 124), (104, 126)], DGREY)              # the dark underside
    v.line(92, 116, 159, 104, BLACK)
    v.line(92, 116, 104, 126, BLACK)
    v.line(104, 126, 159, 124, BLACK)
    for x in (110, 124, 140, 154):                                 # belly lights
        v.px(x, 117 - (x - 100) // 10, WHITE)
    # the big domed canopy at the front
    v.poly([(102, 98), (106, 86), (116, 76), (126, 74), (130, 86), (124, 96), (110, 100)], BLACK)
    v.poly([(104, 97), (108, 87), (117, 77), (125, 76), (128, 86), (123, 95), (110, 98)], DGREY)
    v.vline(117, 78, 96, BLACK)
    v.line(108, 90, 115, 80, LCYAN)
    v.line(110, 94, 116, 86, LCYAN)
    v.line(119, 82, 124, 78, LCYAN)
    # the round porthole, the engine pods, an antenna
    v.ellipse(138, 86, 5, 7, BLACK)
    v.ellipse(138, 86, 4, 6, LGREY)
    v.ellipse(138, 86, 2, 3, DGREY)
    for x1, y1 in ((142, 58), (150, 64)):
        v.rect(x1, y1, x1 + 14, y1 + 10, DGREY)
        v.frame(x1, y1, x1 + 14, y1 + 10, BLACK)
        for x in range(x1 + 3, x1 + 14, 3):
            v.vline(x, y1 + 1, y1 + 9, BLACK)
        v.ellipse(x1, y1 + 5, 2, 5, BLACK)
        v.ellipse(x1, y1 + 5, 1, 4, BROWN)
    v.vline(132, 56, 72, BLACK)
    v.hline(128, 136, 62, BLACK)
    # landing legs and the ramp, down
    for x in (110, 150):
        v.line(x, 125, x - 3, RIP_FOOT, BLACK)
        v.line(x + 1, 125, x - 2, RIP_FOOT, DGREY)
        v.hline(x - 6, x, RIP_FOOT, BLACK)
    v.poly([(RAMP[0] + 2, 125), (RAMP[1] - 2, 125), (RAMP[1], RIP_FOOT + 2),
            (RAMP[0], RIP_FOOT + 2)], LGREY)
    for y in range(127, RIP_FOOT + 2, 3):
        v.hline(RAMP[0] + 1, RAMP[1] - 1, y, DGREY)
    v.rect(RAMP[0] + 2, 121, RAMP[1] - 2, 124, YELLOW)              # light inside


def yard_pic(fk=True):
    pic = Picture()
    draw_yard(pic.vis)
    v, pr = pic.vis, pic.pri
    for y in range(168):
        pr.hline(0, 159, y, band(y))
    for draw, foot in (((fk_tail if fk else chopped), FK_FOOT), (rust_in_peace, RIP_FOOT)):
        lay = _layer()
        draw(lay)
        for y in range(168):
            for x in range(160):
                if lay.a[y, x] != TRANS:
                    v.px(x, y, int(lay.a[y, x]))
                    pr.px(x, y, band(foot))
    for cx, cy, rx, ry in ((70, 166, 9, 4), (150, 166, 9, 4)):    # junk in front
        v.ellipse(cx, cy, rx, ry, DGREY)
        v.ellipse(cx - 1, cy - 1, rx - 3, ry - 2, LGREY)
        v.hline(cx - rx + 2, cx + rx - 2, cy - 2, BLACK)
        for y in range(cy - ry, 168):
            for x in range(cx - rx, cx + rx + 1):
                if v.a[y, x] in (DGREY, LGREY, BLACK):
                    pr.px(x, y, 15)
    # where you can walk: y 112 and down, not into the ships
    pr.hline(0, 159, 111, 0)
    if fk:      # v0.23: her tail is solid (Stanley walked through it):
        # in every column she covers, from the back line down to her
        # lowest pixel (v0.24: only there; x 0..64 cut Gorp off)
        lay = _layer()
        fk_tail(lay)
        for x in range(160):
            ys = [y for y in range(112, 168) if lay.a[y, x] != TRANS]
            if ys:
                pr.vline(x, 112, min(FK_FOOT, max(ys) + 1), 0)
    else:
        pr.rect(2, FK_FOOT - 6, 40, FK_FOOT - 2, 0)
    pr.rect(102, RIP_FOOT - 3, RAMP[0] - 1, RIP_FOOT, 0)
    pr.rect(RAMP[1] + 1, RIP_FOOT - 3, 159, RIP_FOOT, 0)
    pr.hline(RAMP[0], RAMP[1], RIP_FOOT - 4, 0)
    pr.rect(64, 164, 76, 167, 0)
    pr.rect(144, 164, 159, 167, 0)
    return pic


# --- 20: a market street -----------------------------------------------------

def draw_market(v):
    rnd = random.Random(20)
    hor = 98
    blue_sky(v, hor)
    sky_sphere(v, 40, 30, 12)
    for x, y, sz in ((96, 40, 12), (130, 26, 8), (66, 64, 7)):
        cloud(v, x, y, sz)
    for x, y in ((120, 14), (24, 60)):
        v.ellipse(x, y, 5, 1, DGREY)
        v.px(x - 5, y, LRED)
    for _ in range(14):
        x = rnd.randint(20, 140)
        w = rnd.randint(3, 7)
        top = rnd.randint(70, 88)
        v.rect(x, top, x + w, hor, LCYAN)
        if rnd.random() < 0.6:
            v.ellipse(x + w // 2, top, w // 2 + 1, 2, LCYAN)
    red_ground(v, hor)
    v.rect(0, 126, 159, 167, LGREY)                          # the paved street
    for _ in range(26):
        x, y = rnd.randint(0, 155), rnd.randint(128, 166)
        v.hline(x, x + rnd.randint(2, 5), y, WHITE if rnd.random() < 0.5 else BROWN)
    # buildings along the back: towers with domes, clay houses
    round_tower(v, 2, 22, 34, 124, BROWN, LRED)
    v.ellipse(12, 34, 12, 12, BLACK)
    v.ellipse(12, 34, 11, 11, LGREY)
    v.ellipse(10, 31, 6, 6, WHITE)
    v.rect(0, 34, 26, 36, DGREY)
    for x1, x2, top, c, sh in ((26, 52, 84, LRED, BROWN), (54, 72, 92, BROWN, LRED),
                               (100, 126, 80, LRED, BROWN)):
        v.rect(x1, top, x2, 124, c)
        v.rect(x2 - 6, top, x2, 124, sh)
        v.frame(x1, top, x2, 124, BLACK)
        v.ellipse((x1 + x2) // 2, top, (x2 - x1) // 2, 6, c)
        for x in range(x1 + 4, x2 - 6, 7):
            v.ellipse(x + 1, top + 10, 1, 3, BLACK)
            v.vline(x + 1, top + 9, top + 11, YELLOW)
    round_tower(v, 128, 158, 20, 124, LRED, BROWN)
    v.ellipse(143, 20, 16, 12, BLACK)
    v.ellipse(143, 20, 15, 11, LGREY)
    v.ellipse(140, 17, 8, 6, WHITE)
    v.rect(126, 20, 160, 22, DGREY)
    # the stalls along the street, a sign pointing to the bar
    stall(v, 30, 46, 106, 124, CYAN)
    stall(v, 76, 94, 104, 124, LRED)
    stall(v, 104, 120, 106, 124, CYAN)
    v.rect(56, 108, 72, 114, BLACK)
    text(v, 57, 109, "XNOR>", LMAGENTA)
    v.vline(64, 115, 124, DGREY)
    # cables
    for (x1, y1, x2, y2, sag) in ((22, 50, 128, 44, 16), (22, 64, 128, 60, 10)):
        n = x2 - x1
        for i in range(n + 1):
            t = i / n
            v.px(x1 + i, round(y1 + (y2 - y1) * t + sag * 4 * t * (1 - t)), BLACK)
    for x, foot, c, k in ((52, 126, DGREY, 2), (98, 126, BROWN, 0), (124, 127, DGREY, 1)):
        walker(v, x, foot, c, k)
    wheel_droid(v, 88, 127)
    lamp_post(v, 26, 160, 34)
    lamp_post(v, 136, 160, 34)
    rubbish(v, 112, 152)
    sky_lanes(v, hor)


def market_pic():
    pic = Picture()
    draw_market(pic.vis)
    pr = pic.pri
    for y in range(168):
        pr.hline(0, 159, y, band(y))
    sky_behind(pic)
    for x in (25, 26, 27, 135, 136, 137):                     # lamp posts in front
        for y in range(126, 162):
            if pic.vis.a[y, x] in (DGREY, LGREY, YELLOW, BLACK):
                pr.px(x, y, 15)
    pr.hline(0, 159, 129, 0)                                  # back of the street
    pr.rect(25, 159, 28, 161, 0)
    pr.rect(135, 159, 138, 161, 0)
    return pic


# --- 21: the plaza with the XNORBAR ----------------------------------------------

DOOR21 = (128, 138)


def plaza_pic():
    pic = Picture()
    ploxx.draw_street(pic.vis)
    rubbish(pic.vis, 76, 160)
    sky_lanes(pic.vis, 100)
    pr = pic.pri
    for y in range(168):
        pr.hline(0, 159, y, band(y))
    sky_behind(pic)
    a = pic.vis.a
    for y in range(140, 168):                                 # lamp post and crates in front
        for x in range(160):
            if a[y, x] in (DGREY, BLACK, YELLOW, LGREY) and (x < 20 or 44 < x < 54 or x > 138):
                if not (a[y, x] == LGREY and (x > 20 and x < 44)):
                    pass
    pr.hline(0, DOOR21[0] - 1, 141, 0)                        # the front of the plaza
    pr.hline(DOOR21[1] + 1, 159, 141, 0)
    pr.vline(DOOR21[0] - 1, 136, 141, 0)
    pr.vline(DOOR21[1] + 1, 136, 141, 0)
    pr.rect(47, 149, 50, 151, 0)                              # lamp post foot
    return pic


# --- 22: inside the XNORBAR ----------------------------------------------------

COUNTER = 120          # the front of the counter
STOOL_X = (84, 104)    # our stool, Vex's stool


def draw_bar(v):
    rnd = random.Random(22)
    v.rect(0, 0, 159, 167, DGREY)
    v.rect(0, 0, 159, 66, MAGENTA)                            # the wall, round windows
    for y in range(4, 66, 6):
        v.hline(0, 159, y, BLACK) if y % 12 == 4 else None
    for cx in (20, 140):
        v.ellipse(cx, 30, 9, 14, BLACK)
        v.ellipse(cx, 30, 8, 13, LBLUE)
        v.ellipse(cx - 2, 26, 3, 5, WHITE)
        v.hline(cx - 8, cx + 8, 30, BLACK)
    # shelves of glowing bottles behind the bar
    for sy in (24, 40, 56):
        v.rect(36, sy, 124, sy + 2, BROWN)
        v.hline(36, 124, sy + 3, BLACK)
        for x in range(38, 122, 4):
            c = rnd.choice((LGREEN, LMAGENTA, LCYAN, YELLOW, LRED))
            h = rnd.randint(5, 9)
            v.rect(x, sy - h, x + 1, sy - 1, c)
            v.px(x, sy - h - 1, BLACK)
    # the black-hole logo and the name over the shelves
    v.ellipse(80, 10, 8, 4, BLACK)
    v.ellipse(80, 10, 7, 3, LMAGENTA)
    v.ellipse(80, 10, 4, 2, YELLOW)
    v.ellipse(80, 10, 2, 1, BLACK)
    text(v, 92, 8, "XNORBAR", YELLOW)
    # the back wall below the shelves, the floor
    v.rect(0, 66, 159, 100, MAGENTA)
    for x in range(0, 160, 8):
        v.vline(x, 66, 100, BLACK) if x % 16 == 0 else None
    for y in range(100, 168):
        for x in range(160):
            v.px(x, y, BLACK if ((x // 8) + (y // 6)) % 2 else DGREY)
    # the counter: a long curved bar, lit underneath
    v.rect(16, 96, 144, 100, LGREY)                           # the top
    v.hline(16, 144, 96, WHITE)
    v.rect(18, 101, 142, COUNTER, BROWN)
    for x in range(22, 142, 10):
        v.vline(x, 102, COUNTER - 1, BLACK)
    v.hline(18, 142, COUNTER, LMAGENTA)
    v.frame(16, 96, 144, COUNTER, BLACK)
    # stools in front of it
    for x in (44, 64) + STOOL_X + (124,):
        v.rect(x - 4, COUNTER + 6, x + 4, COUNTER + 7, LRED)
        v.hline(x - 4, x + 4, COUNTER + 8, BLACK)
        v.vline(x, COUNTER + 9, COUNTER + 16, LGREY)
        v.hline(x - 3, x + 3, COUNTER + 17, LGREY)
    # the big pot plant next to our stool
    v.rect(70, COUNTER + 6, 76, COUNTER + 16, BROWN)
    v.frame(70, COUNTER + 6, 76, COUNTER + 16, BLACK)
    for dx, dy, c in ((-4, -4, GREEN), (4, -6, GREEN), (0, -10, LGREEN), (-6, -10, GREEN),
                      (6, -12, LGREEN), (2, -15, GREEN)):
        v.ellipse(73 + dx, COUNTER + 6 + dy, 3, 2, c)
    # a booth on the left, a jukebox on the right
    v.rect(0, 106, 14, 150, LRED)
    v.rect(0, 106, 14, 110, BROWN)
    v.frame(0, 106, 14, 150, BLACK)
    v.rect(146, 104, 159, 140, BLACK)
    v.ellipse(152, 110, 6, 6, YELLOW)
    v.rect(148, 112, 158, 138, LMAGENTA)
    for y in range(116, 136, 4):
        v.hline(149, 157, y, BLACK)
    # the door, bottom left
    v.rect(0, 150, 12, 167, BLACK)


def bar_pic():
    pic = Picture()
    draw_bar(pic.vis)
    pr = pic.pri
    for y in range(168):
        pr.hline(0, 159, y, band(y))
    pr.rect(16, 96, 144, COUNTER, band(COUNTER))             # the counter
    pr.hline(16, 144, COUNTER + 2, 0)                         # can't walk into it
    pr.hline(0, 15, COUNTER + 20, 0)
    pr.vline(15, COUNTER + 2, COUNTER + 20, 0)
    pr.hline(145, 159, COUNTER + 20, 0)
    pr.vline(145, COUNTER + 2, COUNTER + 20, 0)
    pr.rect(69, COUNTER + 14, 77, COUNTER + 16, 0)            # the plant pot
    pr.rect(144, 138, 159, 141, 0)                            # jukebox foot
    pr.rect(0, 146, 14, 150, 0)                               # booth
    return pic


# --- views ---------------------------------------------------------------------

def layer_cel(draw, w, h):
    from views import layer_cel as lc
    return lc(draw, w, h)


def _stranger_side(base, hand_fwd=False):
    """The stranger seen from the side, facing right: the hood in profile
    with Plum's face and snout poking out, one sleeve with a pink hand,
    Binny's eyes peeping out of a slit at the front."""
    rows = list(base)
    head = {
        4:  ".066660000006 0.".replace(" ", ""),
        5:  ".0666055555060.",
        6:  ".066605dddddd0.",
        7:  ".066605dd0ddd0.",
        8:  ".066605dd0ddd0.",
        9:  ".066601dddddd0.",
        10: ".066601ddd0000.",
        11: ".0666000dddd0..",
        12: ".0666600000060.",
    }
    for r, t in head.items():
        rows[r] = t
    for r in range(14, 37):                   # a plain coat, seen from the side
        rows[r] = ".0" + "6" * 11 + "0."
    for r in range(16, 25):                   # the sleeve
        rows[r] = rows[r][:5] + "0" + rows[r][6:8] + "0" + rows[r][9:]
    hx = 9 if hand_fwd else 6
    for r in (25, 26):
        rows[r] = rows[r][:hx] + "dd" + rows[r][hx + 2:]
    for r in (21, 22):                        # Binny peeps out at the front
        rows[r] = rows[r][:10] + "0bb0."
    rows[27] = ".0000000000000."[:11] + "e000"[:2] + "0."
    rows[37] = ".0000000000000."
    return rows


def _turn(rows):
    return [r.replace("7", "x").replace("6", "7").replace("x", "6") if i >= 38 else r
            for i, r in enumerate(rows)]


def _bob(rows):
    return rows[:1] + rows[:26] + rows[27:]


def _stranger_drawings():
    """The author's own drawings of the stranger seen from the side (facing
    left and right) and from the back (art/stranger_sides.txt), padded to
    the width of the front view so he doesn't jump when he turns."""
    sec, cur = {}, None
    for line in open(os.path.join(HERE, "stranger_sides.txt")).read().split():
        if line in ("left", "right", "back"):
            cur = line
            sec[cur] = []
        else:
            sec[cur].append(line)
    for k, rows in sec.items():
        pad = (15 - len(rows[0])) // 2
        sec[k] = ["." * pad + r + "." * (15 - pad - len(r)) for r in rows]
    return sec


def view17():
    from disguise import stranger, STRANGER_CMAP
    C = STRANGER_CMAP
    d = _stranger_drawings()
    front = stranger()

    def loop(rows):
        return [Cel(rows, C), Cel(_bob(_turn(rows)), C)]
    wob1 = [(" " + r[:-1]) if i < 28 else r for i, r in enumerate(front)]
    wob2 = [(r[1:] + ".") if i < 28 else r for i, r in enumerate(front)]
    wob = [Cel(w, C) for w in (wob1, wob2)]
    return [loop(d["right"]), loop(d["left"]), loop(front), loop(d["back"])]


def view37():
    """The stranger wobbling (Plum has had a drink too many): a view of its
    own, because a view with more than four loops doesn't turn by itself."""
    from disguise import stranger, STRANGER_CMAP
    front = stranger()
    wob1 = [(" " + r[:-1]) if i < 28 else r for i, r in enumerate(front)]
    wob2 = [(r[1:] + ".") if i < 28 else r for i, r in enumerate(front)]
    return [[Cel(w, STRANGER_CMAP) for w in (wob1, wob2)]]


def view18():
    cels = []
    for blink in (0, 1):
        def d(v, ox, oy, blink=blink):
            v.ellipse(8, 18, 7, 8, BLACK)
            v.ellipse(8, 18, 6, 7, GREEN)
            v.rect(4, 14, 12, 24, BROWN)                      # leather apron
            v.hline(4, 12, 14, BLACK)
            v.px(8, 18, YELLOW)
            v.ellipse(8, 7, 6, 6, BLACK)
            v.ellipse(8, 7, 5, 5, LGREEN)
            v.hline(3, 13, 3, LGREY)                          # goggles up
            v.px(6, 3, LCYAN)
            v.px(10, 3, LCYAN)
            for ex in (5, 8, 11):                             # three eyes
                if blink:
                    v.px(ex, 6, BLACK)
                else:
                    v.px(ex, 6, WHITE)
                    v.px(ex, 7, BLACK)
            v.hline(6, 10, 10, BLACK)
            v.line(2, 14, 0, 21, GREEN)                       # arms
            v.line(14, 14, 15, 19, GREEN)
            v.rect(14, 19, 15, 24, LGREY)                     # a big wrench
            v.rect(13, 23, 16, 24, LGREY)
            v.rect(4, 25, 6, 26, BLACK)
            v.rect(10, 25, 12, 26, BLACK)
        cels.append(layer_cel(d, 17, 27))
    return [cels]


def _vex(v, drinking=False, asleep=False):
    """Vex Malloc on a bar stool, facing left: black armour with grey
    edges, a black cape, a helmet with a red visor."""
    if asleep:          # slumped over the counter, head on his arm
        v.rect(14, 14, 20, 30, BLACK)                         # cape
        v.rect(6, 14, 17, 28, DGREY)
        v.frame(6, 14, 17, 28, BLACK)
        v.vline(7, 15, 27, LGREY)
        v.rect(1, 12, 9, 14, DGREY)                           # arm on the bar
        v.ellipse(5, 9, 5, 5, BLACK)                          # helmet on it
        v.hline(1, 6, 10, LRED)
        v.px(9, 6, LGREY)
    else:
        v.rect(14, 10, 20, 30, BLACK)                         # cape
        v.rect(6, 11, 17, 28, DGREY)                          # armour
        v.frame(6, 11, 17, 28, BLACK)
        v.vline(7, 12, 27, LGREY)
        v.hline(7, 16, 12, LGREY)
        v.hline(6, 17, 21, BLACK)                             # belt
        v.rect(10, 21, 11, 22, LRED)
        v.ellipse(11, 5, 5, 6, BLACK)                         # helmet
        v.px(13, 1, LGREY)
        v.px(14, 2, LGREY)
        v.hline(6, 12, 5, LRED)                               # visor
        v.hline(6, 11, 6, LRED)
        if drinking:
            v.line(7, 15, 4, 8, DGREY)
            v.line(8, 15, 5, 8, DGREY)
            v.rect(2, 5, 4, 9, LMAGENTA)
        else:
            v.line(7, 15, 1, 18, DGREY)
            v.line(7, 16, 1, 19, DGREY)
            v.rect(0, 18, 1, 19, BLACK)
    v.rect(3, 28, 14, 31, DGREY)                              # thighs on the stool
    v.hline(3, 14, 28, LGREY)
    v.rect(3, 32, 6, 37, DGREY)                               # shins
    v.rect(2, 38, 7, 39, BLACK)                               # boots


def view19():
    sit = [layer_cel(lambda v, ox, oy: _vex(v), 22, 40),
           layer_cel(lambda v, ox, oy: _vex(v, drinking=True), 22, 40)]
    sleep = [layer_cel(lambda v, ox, oy: _vex(v, asleep=True), 22, 40)]
    return [sit, sleep]


def view20():
    cels = []
    for k in (0, 1):
        def d(v, ox, oy, k=k):
            for ex, ey in ((4, 2), (8, 1), (12, 2)):          # eye stalks
                v.line(8, 10, ex, ey + 1, LCYAN)
                v.ellipse(ex, ey, 1, 1, WHITE)
                v.px(ex + (k and 1 or 0), ey, BLACK)
            v.ellipse(8, 14, 5, 5, BLACK)
            v.ellipse(8, 14, 4, 4, LCYAN)
            v.hline(6, 10, 15, BLACK)
            v.rect(3, 18, 13, 30, WHITE)                      # his apron
            v.frame(3, 18, 13, 30, BLACK)
            gx = 2 if k == 0 else 12
            v.rect(gx, 20, gx + 2, 24, LMAGENTA)               # glass and cloth
            v.rect(gx - 1, 22, gx, 25, LGREY)
        cels.append(layer_cel(d, 16, 31))
    return [cels]


def view21():
    full = layer_cel(lambda v, ox, oy: (v.rect(0, 0, 2, 4, LMAGENTA), v.hline(0, 2, 0, WHITE),
                                        v.px(1, 5, LGREY)), 3, 6)
    empty = layer_cel(lambda v, ox, oy: (v.rect(0, 0, 2, 4, LGREY), v.rect(1, 1, 1, 3, DGREY),
                                         v.px(1, 5, LGREY)), 3, 6)
    return [[full], [empty]]


def view22():
    from room23_parking import SHIP_MAP, ship_rows, stamp
    from part3_ship import patch_rows
    rows = patch_rows(ship_rows(0.6, 0, legs=True), 0.6)
    h = len(rows)
    return [[layer_cel(lambda v, ox, oy: stamp(v, 0, h - 1, rows, SHIP_MAP), len(rows[0]), h)]]


# --- 23: the spaceport, bay 42 ---------------------------------------------------

VEX_FOOT = 130
CAP = (58, 116)          # the fuel cap on Vex's ship (view 34)


def vex_arrowhead(v):
    """Vex Malloc's ship: a big black arrowhead pointing left, a red slit
    of a cockpit, swept fins, landing legs."""
    v.poly([(4, 112), (60, 92), (76, 100), (76, 122), (60, 124)], BLACK)   # body
    v.poly([(8, 112), (58, 96), (60, 102), (12, 113)], DGREY)              # top edge lit
    v.poly([(60, 92), (70, 80), (76, 82), (72, 100)], BLACK)               # tail fin
    v.line(61, 92, 70, 81, DGREY)
    v.poly([(52, 120), (70, 128), (76, 122)], BLACK)                       # lower fin
    v.line(22, 106, 44, 100, LRED)                                         # the red slit
    v.line(22, 107, 44, 101, LRED)
    v.rect(76, 104, 80, 118, DGREY)                                        # engine
    v.rect(80, 106, 81, 116, LRED)
    for x in (24, 54):                                                     # legs
        v.line(x, 118, x - 2, VEX_FOOT, BLACK)
        v.hline(x - 5, x, VEX_FOOT, BLACK)
    v.rect(30, 114, 38, 118, DGREY)                                        # "42" on her side
    v.px(32, 115, LRED)


def draw_spaceport(v, bay=42):
    rnd = random.Random(23)
    hor = 92
    blue_sky(v, hor)
    for x, y, sz in ((30, 30, 9), (110, 22, 11), (150, 50, 7)):
        cloud(v, x, y, sz)
    for _ in range(16):                                    # the city around the port
        x = rnd.randint(0, 154)
        w = rnd.randint(4, 8)
        top = rnd.randint(56, 82)
        v.rect(x, top, x + w, hor, LCYAN)
        if rnd.random() < 0.5:
            v.ellipse(x + w // 2, top, w // 2 + 1, 2, LCYAN)
    # the control tower
    v.rect(86, 44, 92, hor, LGREY)
    v.frame(86, 44, 92, hor, BLACK)
    v.ellipse(89, 42, 8, 5, BLACK)
    v.ellipse(89, 42, 7, 4, LCYAN)
    v.hline(81, 97, 42, DGREY)
    v.vline(89, 30, 37, BLACK)
    v.px(89, 29, LRED)
    sky_lanes(v, hor)
    # the landing apron: concrete with yellow lines
    v.rect(0, hor, 159, 167, LGREY)
    for y in range(hor + 4, 168, 9):
        v.hline(0, 159, y, WHITE)
    for x1, x2, y in ((10, 70, 136), (96, 156, 134)):
        v.hline(x1, x2, y, YELLOW)
    v.rect(30, 144, 46, 152, YELLOW)                        # the bay number
    text(v, 33, 146, str(bay), BLACK)
    v.rect(118, 144, 134, 152, YELLOW)
    text(v, 121, 146, str(bay + 1), BLACK)
    # the sign on a post
    v.rect(96, 98, 120, 106, DGREY)
    v.frame(96, 98, 120, 106, BLACK)
    text(v, 98, 100, "BAY" + str(bay), YELLOW)
    v.vline(108, 107, 118, BLACK)
    for _ in range(24):                                     # oil stains
        x, y = rnd.randint(0, 155), rnd.randint(hor + 2, 166)
        v.hline(x, x + rnd.randint(1, 4), y, DGREY)


def spaceport_pic():
    pic = Picture()
    draw_spaceport(pic.vis)
    v, pr = pic.vis, pic.pri
    for y in range(168):
        pr.hline(0, 159, y, band(y))
    sky_behind(pic)
    lay = _layer()
    vex_arrowhead(lay)
    for y in range(168):
        for x in range(160):
            if lay.a[y, x] != TRANS:
                v.px(x, y, int(lay.a[y, x]))
                pr.px(x, y, band(VEX_FOOT))
    pr.hline(0, 159, 131, 0)                                # the back of the apron
    pr.rect(2, VEX_FOOT - 2, 60, VEX_FOOT + 1, 0)           # the ship's feet
    return pic


RIP44_FOOT = 140
RAMP44 = (84, 96)


def rip_full(v):
    """The RUST IN PEACE seen whole, parked on bay 44: a big rusty wedge with
    a domed canopy, a porthole, engine pods on her back, glowing nozzles at
    the stern and her ramp down."""
    rnd = random.Random(44)
    tip = (24, 124)
    top = [tip, (58, 104), (78, 94), (118, 86), (134, 90), (134, 112)]
    v.poly(top, LGREY)
    v.poly([(78, 94), (118, 86), (134, 90), (134, 112), (90, 116)], WHITE)
    for _ in range(46):
        x = rnd.randint(30, 132)
        y0 = rnd.randint(88, 112)
        c = rnd.choice((BROWN, BROWN, LRED))
        for k in range(rnd.randint(3, 10)):
            if 0 <= y0 + k < 168 and v.a[y0 + k, x] in (LGREY, WHITE):
                v.px(x, y0 + k, c)
    for a_, b_ in zip(top, top[1:]):
        v.line(a_[0], a_[1], b_[0], b_[1], BLACK)
    v.line(24, 124, 134, 112, BLACK)                          # the rim
    v.poly([(24, 124), (134, 112), (134, 122), (40, 130)], DGREY)   # underside
    v.line(40, 130, 134, 122, BLACK)
    v.line(24, 124, 40, 130, BLACK)
    for x in (52, 76, 100, 122):
        v.px(x, 124 - (x - 40) // 12, WHITE)
    # canopy dome, porthole, engine pods, antenna, stern nozzles
    v.poly([(52, 108), (56, 98), (66, 90), (76, 88), (80, 98), (74, 106), (60, 110)], BLACK)
    v.poly([(54, 107), (58, 99), (67, 91), (75, 90), (78, 98), (73, 105), (60, 108)], DGREY)
    v.vline(67, 92, 106, BLACK)
    v.line(58, 102, 64, 94, LCYAN)
    v.line(61, 105, 66, 98, LCYAN)
    v.ellipse(96, 100, 4, 6, BLACK)
    v.ellipse(96, 100, 3, 5, LGREY)
    v.ellipse(96, 100, 1, 2, DGREY)
    for x1, y1 in ((104, 76), (118, 80)):
        v.rect(x1, y1, x1 + 13, y1 + 9, DGREY)
        v.frame(x1, y1, x1 + 13, y1 + 9, BLACK)
        for x in range(x1 + 3, x1 + 13, 3):
            v.vline(x, y1 + 1, y1 + 8, BLACK)
        v.ellipse(x1, y1 + 4, 2, 4, BLACK)
        v.ellipse(x1, y1 + 4, 1, 3, BROWN)
    v.vline(90, 80, 94, BLACK)
    v.hline(86, 94, 84, BLACK)
    for y in (96, 104, 112):
        v.rect(134, y, 139, y + 5, DGREY)
        v.frame(134, y, 139, y + 5, BLACK)
        v.rect(139, y + 1, 140, y + 4, LRED)
    # legs and the ramp, down
    for x in (48, 124):
        v.line(x, 128, x - 3, RIP44_FOOT, BLACK)
        v.line(x + 1, 128, x - 2, RIP44_FOOT, DGREY)
        v.hline(x - 6, x, RIP44_FOOT, BLACK)
    v.poly([(RAMP44[0] + 2, 126), (RAMP44[1] - 2, 126), (RAMP44[1], RIP44_FOOT + 2),
            (RAMP44[0], RIP44_FOOT + 2)], LGREY)
    for y in range(128, RIP44_FOOT + 2, 3):
        v.hline(RAMP44[0] + 1, RAMP44[1] - 1, y, DGREY)
    v.rect(RAMP44[0] + 2, 122, RAMP44[1] - 2, 125, YELLOW)


def bay44_pic():
    pic = Picture()
    draw_spaceport(pic.vis, 44)
    v, pr = pic.vis, pic.pri
    for y in range(168):
        pr.hline(0, 159, y, band(y))
    sky_behind(pic)
    lay = _layer()
    rip_full(lay)
    for y in range(168):
        for x in range(160):
            if lay.a[y, x] != TRANS:
                v.px(x, y, int(lay.a[y, x]))
                pr.px(x, y, band(RIP44_FOOT))
    pr.hline(0, 159, 131, 0)
    pr.rect(20, RIP44_FOOT - 4, RAMP44[0] - 1, RIP44_FOOT, 0)
    pr.rect(RAMP44[1] + 1, RIP44_FOOT - 4, 142, RIP44_FOOT, 0)
    return pic


def view34():
    """The fuel cap on Vex's ship: 0 shut, 1 open (a dark hole)."""
    shut = layer_cel(lambda v, ox, oy: (v.ellipse(2, 2, 2, 2, LGREY), v.px(2, 2, BLACK)), 5, 5)
    opened = layer_cel(lambda v, ox, oy: (v.ellipse(2, 2, 2, 2, BLACK),
                                          v.px(4, 0, LGREY), v.px(4, 1, LGREY)), 5, 5)
    return [[shut], [opened]]


def view35():
    """The tourist bus GAWKER TOURS: 0 parked (2 cels, lights), 1 lifting off."""
    def bus(v, k, flames):
        v.ellipse(28, 16, 28, 16, BLACK)
        v.ellipse(28, 16, 27, 15, WHITE)
        v.rect(2, 16, 54, 26, LCYAN)
        v.hline(2, 54, 16, MAGENTA)
        v.hline(2, 54, 17, MAGENTA)
        for x in range(12, 50, 6):                         # windows with tourists
            v.rect(x, 7, x + 3, 12, LBLUE)
            v.px(x + 1, 9, (YELLOW, LGREEN, LMAGENTA)[(x // 6) % 3])
            v.px(x + 2, 9, (YELLOW, LGREEN, LMAGENTA)[(x // 6) % 3])
        text(v, 8, 20, "GAWKER TOURS", BLUE)
        v.rect(3, 8, 8, 26, DGREY)                          # door, open
        v.rect(4, 9, 7, 26, BLACK)
        v.rect(3, 27, 53, 29, DGREY)
        v.px(2 + 51 * k, 14, LRED)
        if flames:
            for x in (10, 28, 46):
                v.rect(x - 1, 30, x + 1, 33 + k * 2, YELLOW)
                v.px(x, 34 + k * 2, LRED)
    parked = [layer_cel(lambda v, ox, oy, k=k: bus(v, k, False), 57, 37) for k in (0, 1)]
    lift = [layer_cel(lambda v, ox, oy, k=k: bus(v, k, True), 57, 37) for k in (0, 1)]
    return [parked, lift]


def view36():
    """Tourists with cameras, walking (three kinds, two cels each)."""
    loops = []
    for skin, shirt in ((LGREEN, MAGENTA), (YELLOW, LCYAN), (LMAGENTA, YELLOW)):
        cels = []
        for k in (0, 1):
            def d(v, ox, oy, k=k, skin=skin, shirt=shirt):
                v.ellipse(4, 3, 3, 3, skin)                 # head
                v.px(5, 2, BLACK)
                v.px(6, 2, BLACK)
                v.vline(2, 0, 1, skin)                      # a feeler
                v.rect(1, 7, 7, 15, shirt)                  # holiday shirt
                for y in (9, 12):
                    v.px(3, y, WHITE)
                    v.px(6, y + 1, WHITE)
                v.rect(6, 9, 9, 11, BLACK)                  # camera
                v.px(9, 10, LCYAN)
                v.rect(2, 16, 3, 21 - k, DGREY)
                v.rect(5, 16, 6, 20 + k, DGREY)
            cels.append(layer_cel(d, 10, 22))
        loops.append(cels)
    return loops


# --- life on Ploxx (views 23-33) ---------------------------------------------

def _both(draw, w, h, n=2):
    """A loop facing right and its mirror facing left, n cels each."""
    right = [layer_cel(lambda v, ox, oy, k=k: draw(v, k), w, h) for k in range(n)]
    return [right, [c.mirrored() for c in right]]


def view23():
    """Little ships on the sky highway: three kinds, facing left / right."""
    def ship(v, k):
        if k == 0:
            v.hline(1, 6, 1, DGREY)
            v.hline(0, 7, 2, DGREY)
            v.px(1, 1, LCYAN)
            v.px(7, 2, LRED)
        elif k == 1:
            v.rect(1, 0, 4, 2, LGREY)
            v.hline(0, 6, 2, DGREY)
            v.px(6, 2, YELLOW)
        else:
            v.hline(0, 9, 1, DGREY)
            v.hline(2, 7, 0, DGREY)
            v.hline(1, 8, 2, BLACK)
            v.px(9, 1, LMAGENTA)
    return _both(ship, 10, 3, 3)


def view24():
    """A dark alien in a hooded robe, red eyes glowing, walking."""
    def d(v, k):
        v.poly([(1, 21), (3, 4), (6, 4), (8, 21)], BLACK)
        v.ellipse(5, 4, 3, 4, BLACK)
        v.px(6, 4, LRED)
        v.px(7, 4, LRED)
        v.hline(3, 8, 10, DGREY)
        if k:
            v.rect(2, 21, 3, 22, DGREY)
            v.rect(6, 21, 7, 22, DGREY)
        else:
            v.rect(3, 21, 6, 22, DGREY)
    return _both(d, 10, 23)


def view25():
    """A Ploxx rat: grey, long pink tail, scurrying."""
    def d(v, k):
        v.ellipse(4, 2, 3, 1, DGREY)
        v.px(7, 1, DGREY)
        v.px(8, 2, DGREY)
        v.px(8, 1, LRED)
        v.line(0, 2, 2, 2, LMAGENTA)
        v.px(0, 1 + k, LMAGENTA)
        v.px(3 + k, 3, BLACK)
        v.px(6 - k, 3, BLACK)
    return _both(d, 9, 4)


def view26():
    """Little bugs crawling over a heap of rubbish (3 cels)."""
    spots = (((1, 1), (5, 0), (8, 2)), ((2, 0), (6, 1), (8, 1)), ((3, 1), (6, 2), (7, 0)))
    cels = []
    for k in range(3):
        def d(v, ox, oy, k=k):
            for x, y in spots[k]:
                v.px(x, y, BLACK)
                v.px(x + 1, y, BLACK)
        cels.append(layer_cel(d, 10, 3))
    return [cels]


def view27():
    """A big hairy beast of burden with tusks, a rider in a turban."""
    def d(v, k):
        v.ellipse(16, 14, 13, 8, BLACK)
        v.ellipse(16, 14, 12, 7, BROWN)
        v.ellipse(14, 11, 8, 3, LRED)
        v.ellipse(29, 16, 5, 4, BROWN)                     # head
        v.px(31, 15, BLACK)
        v.line(32, 18, 35, 16, WHITE)                      # tusks
        v.line(31, 19, 34, 18, WHITE)
        for x, f in ((6, 0), (11, 1), (20, 0), (25, 1)):  # legs
            lx = x + (2 if (f + k) % 2 else 0)
            v.rect(lx, 20, lx + 2, 28, BROWN)
            v.rect(lx, 28, lx + 3, 29, BLACK)
        v.rect(14, 0, 18, 6, DGREY)                        # the rider
        v.ellipse(16, 0, 3, 2, YELLOW)
        v.px(18, 1, BLACK)
    return _both(d, 37, 30)


def _patron(draw, w, h):
    return [[layer_cel(lambda v, ox, oy, k=k: draw(v, k), w, h) for k in range(2)]]


def view28():
    """Long-neck: a yellow fellow with a neck like a lamp post."""
    def d(v, k):
        v.ellipse(6, 26, 5, 6, MAGENTA)                    # body in a coat
        v.rect(2, 30, 10, 33, MAGENTA)
        v.rect(5, 4, 6, 22, YELLOW)                        # the neck
        v.ellipse(6 + k, 2, 3, 2, YELLOW)
        v.px(7 + k, 1, BLACK)
        v.rect(3, 34, 4, 38, DGREY)
        v.rect(8, 34, 9, 38, DGREY)
    return _patron(d, 13, 39)


def view29():
    """Snail-head: a big shell on his head, eyes on stalks."""
    def d(v, k):
        v.rect(2, 12, 11, 24, DGREY)
        v.frame(2, 12, 11, 24, BLACK)
        v.ellipse(7, 7, 5, 5, BLACK)
        v.ellipse(7, 7, 4, 4, MAGENTA)
        v.ellipse(7, 7, 2, 2, LMAGENTA)
        v.px(7, 7, MAGENTA)
        v.rect(1, 9, 4, 12, LGREEN)                        # slimy face
        v.line(2, 9, 0 - k, 3, LGREEN)
        v.line(3, 9, 2 - k, 2, LGREEN)
        v.px(0 - k + 1, 2, WHITE)
        v.px(2 - k + 1, 1, WHITE)
        v.rect(3, 25, 4, 29, DGREY)
        v.rect(9, 25, 10, 29, DGREY)
    return _patron(d, 13, 30)


def view30():
    """A lizard in a leather vest; his tongue flicks."""
    def d(v, k):
        v.rect(3, 10, 11, 23, GREEN)
        v.rect(4, 11, 10, 20, BROWN)                       # vest
        v.ellipse(6, 6, 5, 4, GREEN)
        v.rect(0, 6, 4, 8, GREEN)                          # snout
        v.px(4, 4, YELLOW)
        v.px(5, 4, BLACK)
        for x in range(4, 10, 2):
            v.px(x, 2, LGREEN)                             # spikes
        if k:
            v.line(0, 7, -3, 8, LRED) if False else v.hline(0, 1, 9, LRED)
        v.rect(4, 24, 5, 28, GREEN)
        v.rect(9, 24, 10, 28, GREEN)
        v.line(11, 22, 14, 27, GREEN)                      # tail
    return _patron(d, 15, 29)


def view31():
    """A hooded monk in a brown cloak with a humming glow-stick."""
    def d(v, k):
        v.poly([(2, 28), (4, 6), (10, 6), (12, 28)], BROWN)
        v.ellipse(7, 5, 4, 4, BROWN)
        v.ellipse(6, 6, 2, 2, BLACK)
        v.px(5, 6, WHITE)
        v.rect(5, 10, 9, 26, WHITE)                        # his robe under the cloak
        v.vline(1, 6, 20, LCYAN if k else LGREEN)          # the glow-stick
        v.vline(0, 8, 18, LCYAN if not k else LGREEN)
        v.rect(0, 20, 2, 22, LGREY)
    return _patron(d, 14, 29)


def view32():
    """Mama Skwee, the stall keeper: round, pink, six little arms."""
    def d(v, k):
        v.ellipse(7, 14, 7, 8, BLACK)
        v.ellipse(7, 14, 6, 7, LMAGENTA)
        v.ellipse(7, 4, 4, 4, BLACK)
        v.ellipse(7, 4, 3, 3, LMAGENTA)
        v.px(6, 3, BLACK)
        v.px(8, 3, BLACK)
        v.hline(6, 8, 6, LRED)
        v.ellipse(7, 0, 3, 1, YELLOW)                      # a little hat
        for i, y in enumerate((10, 14, 18)):
            dy = (1 if (i + k) % 2 else 0)
            v.line(1, y, -1 + 1, y - 2 + dy, LMAGENTA)
            v.line(13, y, 14, y - 2 + dy, LMAGENTA)
        v.rect(4, 22, 10, 23, BLACK)
    return _patron(d, 15, 24)


def _blip(v, ox, oy):
    """Blip, after the author's picture: a lime green blob with one big
    eye, a big grin, and three stalks with yellow balls on top."""
    for x, top in ((2, 1), (5, 0), (8, 1)):
        v.vline(x, top + 2, 5, GREEN)
        v.ellipse(x, top + 1, 1, 1, YELLOW)
    v.ellipse(5, 10, 5, 5, BLACK)
    v.ellipse(5, 10, 4, 4, LGREEN)
    v.ellipse(5, 9, 2, 2, WHITE)
    v.px(5, 9, BLACK)
    v.px(6, 9, BLACK)
    v.hline(3, 7, 12, BLACK)
    v.px(5, 13, LRED)
    v.px(2, 11, GREEN)
    v.px(8, 13, GREEN)


def view33():
    caged = layer_cel(lambda v, ox, oy: (_blip(v, ox, oy),
                                         [v.vline(x, 0, 15, LGREY) for x in (0, 3, 7, 10)],
                                         v.hline(0, 10, 0, LGREY), v.hline(0, 10, 15, LGREY)),
                      11, 16)
    free = layer_cel(_blip, 11, 16)
    return [[caged], [free]]


def build(out_dir, preview_dir=None):
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    os.makedirs(f"{out_dir}/view", exist_ok=True)
    space = Picture()
    ploxx.draw_space(space.vis)
    space.pri.rect(0, 0, 159, 167, 4)
    pics = {18: space, 19: yard_pic(), 119: yard_pic(False), 23: spaceport_pic(), 24: bay44_pic(), 20: market_pic(), 21: plaza_pic(), 22: bar_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", 3)
    views = {17: view17(), 18: view18(), 19: view19(), 20: view20(), 21: view21(),
             22: view22(), 23: view23(), 24: view24(), 25: view25(), 26: view26(),
             27: view27(), 28: view28(), 29: view29(), 30: view30(), 31: view31(),
             32: view32(), 33: view33(), 34: view34(), 35: view35(), 36: view36(),
             37: view37()}
    for n, loops in views.items():
        open(f"{out_dir}/view/{n}.agiview", "wb").write(build_view(loops))
    if preview_dir:
        cels = [c for n in (17, 18, 19, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33)
                for l in views[n] for c in l]
        preview_cels(cels, f"{preview_dir}/ploxx_views.png", scale=4)


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
