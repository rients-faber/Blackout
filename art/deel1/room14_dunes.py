"""PIC 14: a bend in the jungle trail (row 5, col 3 on the author's map),
south of the field by the crash site. The trail comes down from the back
(room 8) and bends away to the right, towards the desert (room 10). A
Puffplum bush grows in the bend.
"""

import math

from agi import *
from jungle import *
from room9_goo import puffplum_bush

BEND = (64, 136)
TRAILS = [
    ([(60, 94), (62, 106), (58, 120), BEND], 22, 28),                 # from the back
    ([BEND, (96, 140), (130, 136), (164, 138)], 28, 28),              # off to the right
]


def build_pic():
    p = Picture()
    walk = walk_mask(TRAILS)
    path = [(y, 18 + 10 * (y - HORIZON) / 72 + 3 * math.sin(y / 7), 1.5 + 3 * (y - HORIZON) / 72)
            for y in range(HORIZON - 2, 168)]
    wet = path_mask(path) & ~walk
    sky(p.vis, moon=(140, 22, 13), seed=1414)
    fog(p.vis, glows=(60,))
    back_trees(p, ((16, 64, 7), (110, 60, 6), (146, 70, 8)))
    jungle_wall(p, openings=(60,), seed=141)
    ground(p, walk, seed=1415)
    water(p.vis, path)
    plants(p, walk, wet, count=40, seed=1416)
    blocks(p, walk)
    puffplum_bush(p, 104, 124)
    glow_mushrooms(p, ((40, 160, 3), (54, 164, 2), (110, 160, 3), (138, 156, 2),
                       (84, 120, 2), (128, 122, 3)))
    tree_mushroom(p, 120, 30, 20, 118, 5)
    tree_mushroom(p, 30, 46, 12, 120, 3)
    vines(p, ((20, 26, 1), (44, 36, -1), (90, 18, 1), (150, 30, -1)), seed=140)
    ferns(p, ((40, 167, (100, 75, 125), 0.7, "teal"),
              (132, 167, (80, 105, 60), 0.7, "orange")))
    frame(p.vis, seed=149)
    return p


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/14.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic14.png", scale=2)
