"""PIC 11: a jungle crossing (row 4, col 2 on the author's map). The row 4
trail crosses the screen from left (room 12) to right (room 8, by the crash
site); from the middle a trail leads to the back, towards the city (room
16). A Gulpfruit tree grows on the left, a Dozeberry bush on the right.
"""

import math
import random

from agi import *
from jungle import *

CROSS = (80, 132)
TRAILS = [
    ([(-4, 134), (30, 130), CROSS, (116, 134), (164, 130)], 28, 28),   # left - right
    ([CROSS, (76, 112), (80, 94)], 28, 22),                          # to the back
]
GULP_TREE = (30, 118)        # foot of the Gulpfruit tree
DOZE_BUSH = (112, 120)       # foot of the Dozeberry bush


def gulpfruit_tree(p, x0, base):
    """A small, bent palm-like tree with big hanging yellow Gulpfruits."""
    v, pr = p.vis, p.pri
    pri = band(base)
    top = (x0 + 6, base - 46)
    for i in range(47):
        t = i / 46
        x = round(x0 + 6 * t ** 2)
        y = base - i
        v.hline(x - 1, x + 1, y, BROWN)
        v.px(x - 1, y, BLACK)
        if i % 3 == 0:
            v.px(x, y, BLACK)
        pr.hline(x - 1, x + 1, y, pri)
    for ang in (160, 130, 100, 70, 40, 15, 190):
        a = math.radians(ang)
        n = 20
        prev = top
        for i in range(1, n):
            x = round(top[0] + math.cos(a) * i)
            y = round(top[1] - math.sin(a) * i * 0.6 + (i / n) ** 2 * 7)
            v.line(*prev, x, y, BLACK)
            for d in (-1, 1):
                v.line(x, y, x + d, y + 2, GREEN if i % 2 else LGREEN)
                pr.line(x, y, x + d, y + 2, pri)
            pr.line(*prev, x, y, pri)
            prev = (x, y)
    for fx, fy in ((top[0] - 5, top[1] + 4), (top[0] + 1, top[1] + 6), (top[0] + 7, top[1] + 4),
                   (top[0] - 2, top[1] + 11), (top[0] + 4, top[1] + 12)):
        v.ellipse(fx, fy + 1, 2, 3, BLACK)
        v.ellipse(fx, fy + 1, 1, 2, YELLOW)
        v.px(fx - 1, fy, WHITE)
        v.px(fx, fy - 3, BROWN)
        pr.rect(fx - 2, fy - 3, fx + 2, fy + 4, pri)


def dozeberry_bush(p, cx, base):
    """A round, green bush hung with fat blue Dozeberries."""
    v, pr = p.vis, p.pri
    rnd = random.Random(cx + 1)
    for k in range(4):
        v.ellipse(cx - 7 + k * 5, base - 9 - (k % 2) * 3, 6, 7, GREEN)
    for _ in range(40):
        a, d = rnd.random() * 6.28, rnd.random()
        x, y = cx + round(12 * d * math.cos(a)), base - 10 + round(7 * d * math.sin(a))
        frond(v, x, y, rnd.choice((-1, 1)), 3, rnd.choice((LGREEN, BLACK, GREEN)))
    for x, y in ((cx - 8, base - 13), (cx - 1, base - 17), (cx + 6, base - 12), (cx + 1, base - 7),
                 (cx - 6, base - 5), (cx + 11, base - 15), (cx + 9, base - 5)):
        v.ellipse(x, y, 2, 2, BLACK)
        v.ellipse(x, y, 1, 1, LBLUE)
        v.px(x - 1, y - 1, WHITE)
    pr.rect(cx - 14, base - 20, cx + 14, base, band(base))


def build_pic():
    p = Picture()
    walk = walk_mask(TRAILS)
    path = [(y, 132 + 14 * (y - HORIZON) / 72 + 3 * math.sin(y / 8), 1.5 + 4 * (y - HORIZON) / 72)
            for y in range(HORIZON - 2, 168)]
    wet = path_mask(path) & ~walk
    sky(p.vis, moon=(40, 18, 15), seed=1111)
    fog(p.vis, glows=(80,))
    back_trees(p, ((24, 64, 7), (54, 58, 9), (112, 60, 8), (146, 70, 6)))
    jungle_wall(p, openings=(80,), seed=111)
    ground(p, walk, seed=1112)
    water(p.vis, path)
    centre = {y: x for y, x, w in path}
    stepping_stones(p.vis, [(round(centre[sy]) + dx, sy) for sy, dx in
                            ((126, -2), (131, 2), (136, -2), (141, 2))])
    plants(p, walk, wet, count=44, seed=1113)
    blocks(p, walk)
    gulpfruit_tree(p, *GULP_TREE)
    dozeberry_bush(p, *DOZE_BUSH)
    glow_mushrooms(p, ((10, 160, 3), (22, 165, 2), (110, 158, 4), (124, 163, 2),
                       (150, 160, 3), (58, 160, 2), (56, 118, 2), (126, 116, 3)))
    tree_mushroom(p, 150, 26, 18, 116, 4)
    vines(p, ((16, 26, 1), (60, 34, -1), (96, 18, 1), (118, 30, -1)), seed=110)
    ferns(p, ((44, 167, (100, 75, 125), 0.7, "green"),
              (122, 167, (80, 105, 60), 0.7, "teal")))
    frame(p.vis, seed=119)
    return p


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/11.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic11.png", scale=2)
