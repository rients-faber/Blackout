"""PIC 19: the second (and last) city street, between the market and the
spaceport: a little corner shop in the vibe of the author's Quiki Mart
reference (red brick, a white sign board, a big lit window, a lamp post),
the dark alley on the left (room 26, a mugger), the avenue to the parking
lot (room 23) at the back, the market (room 18) off to the right.

(Streets 15, 20, 21, 22 and the alleys 25 and 27 were taken out when the
author made the city smaller.)
"""

import math
import random

from agi import *
from city import *
import city
from jungle import dith

NEW_ALLEY = True        # (v0.30) alley_mouth() instead of
                        # city.alley_entrance()

# the gaps for exits: (x0, x1)
BACK_20 = (96, 120)
BACK_22, FRONT_22 = (68, 92), (68, 92)


def crossing(p, gap):
    """(Kept for the market.) A way on towards the viewer: nothing to draw
    any more, the front planters simply leave a gap."""
    return


BACK_19 = (110, 132)    # the avenue to the parking lot


def corner_shop(p, x0, x1, top):
    """GLURPO MART: red brick, a white sign board with round logos, an
    awning, a big lit window with shelves, a teal door."""
    v = p.vis
    v.rect(x0, top, x1, HORIZON, RED)
    for y in range(top + 2, HORIZON, 3):
        v.hline(x0, x1, y, LRED if (y // 3) % 2 else RED)
        off = 0 if (y // 3) % 2 else 3
        for x in range(x0 + off, x1, 6):
            v.px(x, y - 1, LRED)
    v.frame(x0, top, x1, HORIZON, BLACK)
    # the sign board and its two round logos
    v.rect(x0 + 2, top + 4, x1 - 2, top + 14, BLACK)
    v.rect(x0 + 3, top + 5, x1 - 3, top + 13, WHITE)
    w = len("GLURPO MART") * 4 - 1
    text(v, (x0 + x1) // 2 - w // 2, top + 7, "GLURPO MART", RED)
    for lx in (x0 + 7, x1 - 7):
        v.ellipse(lx, top + 9, 4, 6, BLACK)
        v.ellipse(lx, top + 9, 3, 5, WHITE)
        v.hline(lx - 3, lx + 3, top + 8, BLUE)
        v.hline(lx - 2, lx + 2, top + 11, RED)
    # the awning
    v.rect(x0 + 1, top + 16, x1 - 1, top + 18, BROWN)
    v.hline(x0 + 1, x1 - 1, top + 16, YELLOW)
    v.hline(x0 + 1, x1 - 1, top + 19, BLACK)
    # the door and the big window
    v.rect(x0 + 3, top + 21, x0 + 12, HORIZON, BLACK)
    v.rect(x0 + 4, top + 22, x0 + 11, HORIZON, CYAN)
    v.px(x0 + 10, top + 33, BLACK)
    wx0, wx1 = x0 + 15, x1 - 3
    v.rect(wx0, top + 21, wx1, HORIZON - 8, BLACK)
    v.rect(wx0 + 1, top + 22, wx1 - 1, HORIZON - 9, LCYAN)
    for y in range(top + 27, HORIZON - 9, 6):
        v.hline(wx0 + 1, wx1 - 1, y, BLUE)
        for x in range(wx0 + 3, wx1 - 2, 4):
            v.rect(x, y - 3, x + 1, y - 1, (LGREEN, LRED, YELLOW, WHITE)[(x + y) % 4])
    for k in range(3):
        v.line(wx0 + 6 + k * 16, HORIZON - 12, wx0 + 14 + k * 16, top + 24, WHITE)
    v.rect(x0 + 1, HORIZON - 7, x1 - 1, HORIZON, BROWN)
    v.hline(x0 + 1, x1 - 1, HORIZON - 7, YELLOW)


def alley_mouth(p, x1=33):
    """(Draft.) The dark alley on the left: a narrow gap between a blue
    brick building and the side of the Glurpo Mart, both standing on the
    street like the Mart itself (same height, same foot line). Their side
    walls run back to a fence; a fire escape, a green dumpster, bin bags,
    a dim lamp over a side door. The promenade carries on into it."""
    v, pr = p.vis, p.pri
    rnd = random.Random(1940)
    h = HORIZON
    lx, ltop = 9, 50                 # near corner of the building on the left
    rx, rtop = x1, 56                # near corner of the Mart (its top)
    fl, fr, ftop, ffoot = 15, 26, 72, 92  # the far end of the alley
    # the building on the left: its front, as tall as the Mart
    v.rect(0, ltop, lx - 1, h, BLUE)
    for y in range(ltop + 2, h, 3):
        v.hline(0, lx - 1, y, LBLUE if (y // 3) % 2 else BLUE)
    v.rect(0, ltop, lx - 1, ltop + 2, LGREY)
    v.hline(0, lx - 1, ltop, BLACK)
    v.rect(1, ltop + 10, 6, ltop + 20, BLACK)
    v.rect(2, ltop + 11, 5, ltop + 19, YELLOW)
    v.rect(1, ltop + 28, 6, h, BLACK)
    v.rect(2, ltop + 29, 6, h, DGREY)
    v.vline(lx - 1, ltop, h, BLACK)
    # the fence at the far end, the city above it
    v.rect(fl, ftop + 6, fr, ffoot, BROWN)
    for x in range(fl, fr + 1, 2):
        v.vline(x, ftop + 6, ffoot, BLACK)
    v.hline(fl, fr, ftop + 9, BLACK)
    v.hline(fl, fr, ffoot - 4, BLACK)
    # the side walls, darker the further in
    v.poly([(lx, ltop), (fl, ftop), (fl, ffoot), (lx, h)], DGREY)
    v.poly([(rx, rtop), (fr, ftop), (fr, ffoot), (rx, h)], RED)
    for k in range(1, 9):
        f = k / 9
        v.line(lx, round(ltop + (h - ltop) * f), fl, round(ftop + (ffoot - ftop) * f), BLACK)
        v.line(rx, round(rtop + (h - rtop) * f), fr, round(ftop + (ffoot - ftop) * f), BROWN)
    for y in range(ltop, h + 1):
        for x in range(lx, rx + 1):
            if v.a[y, x] in (DGREY, RED) and dith(x, y, 0.35 if fl - 1 <= x <= fr + 1 else 0.1):
                v.px(x, y, BLACK)
    v.line(lx, ltop, fl, ftop, LGREY)
    v.line(rx, rtop, fr, ftop, LRED)
    # the floor: wet dark stones running back to the fence
    v.poly([(fl, ffoot), (fr, ffoot), (rx, h), (lx, h)], DGREY)
    for y in range(ffoot + 3, h, 3):
        v.hline(fl - 2, fr + 2, y, BLACK)
    v.ellipse(18, 100, 3, 1, BLUE)
    # a fire escape on the left wall
    for k in range(2):
        y0 = 60 + k * 16
        v.line(lx, y0, lx + 4, y0 + 4, LGREY)
        v.line(lx, y0 - 3, lx + 4, y0 + 1, LGREY)
        v.line(lx + 1, y0 + 1, lx + 4, y0 + 13, LGREY)
    # a lamp over a side door in the Mart's wall, glowing green
    v.rect(28, 78, 30, 92, BLACK)
    v.px(29, 76, LGREEN)
    v.px(30, 76, LGREEN)
    # a green dumpster and bin bags
    v.rect(18, 91, 24, 96, GREEN)
    v.hline(17, 25, 90, BLACK)
    v.hline(18, 24, 91, LGREEN)
    v.frame(18, 90, 24, 96, BLACK)
    for bx, by, r in ((13, 101, 2), (28, 102, 2), (11, 103, 1)):
        v.ellipse(bx, by, r + 1, r, BLACK)
        v.px(bx - 1, by - 1, DGREY)
    for _ in range(8):
        v.px(rnd.randint(11, 30), rnd.randint(95, 103), rnd.choice((WHITE, LRED, YELLOW)))
    # the corner of the Mart
    v.vline(rx, rtop, h, BLACK)
    for y in range(h - 16, h + 1):
        for x in range(lx, rx + 1):
            pr.a[y, x] = band(max(y, h - 16))


def pic19():
    p = Picture()
    night_sky(p.vis, moon=(26, 18, 12), seed=1919)
    far_towers(p, seed=1920)
    corner_shop(p, 34, 106, 56)
    building(p, 133, 159, 62, BLUE, style="glass")
    promenade(p, calm=True)
    if NEW_ALLEY:
        alley_mouth(p)
    else:
        alley_entrance(p, "left", width=30, glow=LGREEN)
    avenue(p, *BACK_19, label="PARKING", bend=-1)
    kerb(p, 31, BACK_19[0] - 2)
    hedge(p, BACK_19[1] + 2, 159, HORIZON - 6, 1931)
    lamp(p, 76, 152)
    tree_tub(p, 148, 167, seed=1935, size=1.0, pri=15)
    walls(p, left=False, right=False)
    open_back(p, *BACK_19)
    frame(p.vis)
    return p


def build(out_dir, preview_dir=None):
    p = pic19()
    p.save(f"{out_dir}/pic/19.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic19.png", scale=2)
