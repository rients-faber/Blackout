"""PIC 13: the far side of the goo (row 4, col 0 on the author's map). The
row 4 trail comes in from the right and ends at the shore of the same lake
of glowing purple goo as room 9 (the Slurpent swims between the two). A
Gulpfruit tree grows by the trail.
"""

import math

from agi import *
from jungle import *
from room9_goo import goo, goo_mask
from room11_crossing import gulpfruit_tree

TRAILS = [([(164, 134), (130, 130), (104, 134), (80, 131)], 28, 26)]


def edge(y):
    """The shore: goo on the left, bulging out further in the middle."""
    return round(58 + 10 * math.sin((y - HORIZON) / 22) + 4 * math.sin(y / 5))


def build_pic():
    p = Picture()
    gm = goo_mask(edge)
    walk = walk_mask(TRAILS) & ~gm
    sky(p.vis, moon=(108, 16, 12), seed=1313)
    fog(p.vis, glows=(30,))
    back_trees(p, ((60, 64, 7), (96, 58, 8), (140, 66, 6)))
    jungle_wall(p, openings=(), seed=131)
    ground(p, walk, seed=1314)
    goo(p, gm, edge)
    plants(p, walk, gm, count=36, seed=1315)
    blocks(p, walk)
    gulpfruit_tree(p, 120, 120)
    glow_mushrooms(p, ((100, 160, 3), (114, 164, 2), (150, 160, 4), (96, 120, 2)))
    tree_mushroom(p, 148, 22, 20, 118, 5)
    vines(p, ((16, 28, 1), (36, 40, -1), (62, 22, 1), (90, 30, -1)), seed=130)
    ferns(p, ((132, 167, (80, 105, 130), 0.8, "green"),))
    frame(p.vis, seed=139)
    return p


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/13.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic13.png", scale=2)
