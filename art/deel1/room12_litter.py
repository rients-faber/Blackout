"""PIC 12: a jungle T-junction (row 4, col 1 on the author's map). The row
4 trail runs from left (the goo, room 13) to right (the crossing, room 11);
from the middle a trail leads down to the front, south to the other side
of the goo (room 9). A dark pool with lily pads lies in front, and on the
trail lies the first sign of intelligent life: an empty soda can.
"""

import math
import random

from agi import *
from jungle import *

T = (70, 132)
TRAILS = [
    ([(-4, 134), (30, 130), T, (110, 134), (164, 130)], 28, 28),    # left - right
    ([T, (72, 150), (68, 170)], 26, 28),                             # down to the front
]
CAN = (98, 136)


def pool(p):
    """A dark turquoise pool in front, with lily pads."""
    v, pr = p.vis, p.pri
    cx, cy, rx, ry = 126, 156, 25, 7
    v.ellipse(cx, cy, rx + 1, ry + 1, BLACK)
    v.ellipse(cx, cy, rx, ry, CYAN)
    for y in range(cy - ry + 1, cy + ry, 2):
        for x in range(cx - rx + 6, cx + rx - 6, 9):
            v.hline(x + (y % 4), x + (y % 4) + 3, y, LCYAN)
    for x, y in ((112, 154), (128, 158), (138, 152)):
        v.ellipse(x, y, 3, 1, GREEN)
        v.px(x - 1, y - 1, LGREEN)
    v.px(113, 153, LMAGENTA)


def soda_can(v, x, y):
    """A squashed, empty soda can lying on the trail."""
    rows = ["kRRWRk", "kRWWRRk", ".kkkkk."]
    cmap = {"k": BLACK, "R": LRED, "W": WHITE}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in cmap:
                v.px(x + i, y + j, cmap[ch])


def build_pic():
    p = Picture()
    walk = walk_mask(TRAILS)
    sky(p.vis, moon=(132, 20, 14), seed=1212)
    fog(p.vis, glows=())
    back_trees(p, ((24, 62, 8), (104, 58, 9), (140, 70, 6)))
    jungle_wall(p, openings=(), seed=121)
    ground(p, walk, seed=1213)
    pool(p)
    wet = np.zeros((H, W), dtype=bool)
    wet[147:165, 98:153] = True
    plants(p, walk, wet, count=40, seed=1214)
    blocks(p, walk)
    soda_can(p.vis, *CAN)
    glow_mushrooms(p, ((12, 160, 3), (24, 164, 2), (50, 158, 3), (40, 118, 2),
                       (98, 118, 3), (150, 120, 2)))
    tree_mushroom(p, 20, 18, 24, 118, 5)
    tree_mushroom(p, 128, 34, 14, 116, 3)
    vines(p, ((44, 30, 1), (58, 18, -1), (86, 36, 1), (100, 16, -1), (150, 26, 1)), seed=120)
    ferns(p, ((60, 167, (100, 75, 125), 0.7, "orange"),))
    frame(p.vis, seed=129)
    return p


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/12.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic12.png", scale=2)
