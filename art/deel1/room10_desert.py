"""PIC 10: the desert edge, right of the arrival field (row 5, col 3 on the
author's map). The trail comes in from the left, through the last of the
jungle, and runs out into moonlit sand dunes on the right. Under the sand
live the Sand Chompers. Bones and holes in the sand give a hint. A
Meltmelon vine grows beside the trail.

VIEW 63: the Sand Chompers, thousands of tiny armoured ants.
  0 a little swarm of ants (2 cels, legs going)
  1 Stanley covered in ants, being eaten from the top down (4 cels)
  2 what's left: a little pile of bones
"""

import math
import random

from agi import *
from jungle import *
from stanley import FRONT_LEGS, FRONT_TOP, UNIFORM

SAND_X = 98           # where the jungle ends and the sand begins (at y 140)
TRAILS = [([(-4, 140), (30, 137), (60, 141), (96, 139)], 28, 26)]


def sand_edge(y):
    return round(SAND_X + 8 * math.sin(y / 7) - (y - 140) * 0.3)


def sand_mask(edge=sand_edge):
    m = np.zeros((H, W), dtype=bool)
    for y in range(HORIZON, 168):
        m[y, max(0, edge(y)):] = True
    return m


def dunes(p, x0=70):
    """Dunes on the horizon at the right, under the moon."""
    v, pr = p.vis, p.pri
    for x in range(x0, 160):
        t = HORIZON - 6 - round(6 * math.sin((x - x0) / 14) + 3 * math.sin(x / 5)) - \
            round(max(0, x - 100) * 0.12)
        for y in range(t, HORIZON + 1):
            lit = (x + y) % 2 == 0 and y - t < 3
            v.px(x, y, YELLOW if lit else (BROWN if dith(x, y, 0.5) else YELLOW))
        v.px(x, t, WHITE if x % 4 == 0 else YELLOW)
        pr.vline(x, t, HORIZON - 1, WALL_PRI)


def sand(p, mask, edge=sand_edge, bones=(128, 134),
         holes=((120, 128), (142, 146), (132, 110), (150, 120), (116, 158))):
    v = p.vis
    rnd = random.Random(1010)
    ys, xs = np.nonzero(mask)
    for y, x in zip(ys, xs):
        t = (y - HORIZON) / 72
        v.a[y, x] = YELLOW if dith(x, y, 0.45 + 0.4 * t) else BROWN
    # ripples in the sand
    for _ in range(40):
        y = rnd.randint(HORIZON + 2, 164)
        x = rnd.randint(min(150, edge(y) + 4), 156)
        v.hline(x, x + rnd.randint(3, 7), y, BROWN)
        v.hline(x + 1, x + rnd.randint(2, 5), y - 1, WHITE)
    # holes: something lives down there
    for x, y in holes:
        v.ellipse(x, y, 3, 1, BLACK)
        v.hline(x - 3, x + 3, y - 2, BROWN)
    # bones: a skull and a ribcage
    sk = [".www.", "wkwkw", "wwwww", ".w.w."]
    for j, r in enumerate(sk):
        for i, ch in enumerate(r):
            if ch != ".":
                v.px(bones[0] + i, bones[1] + j, WHITE if ch == "w" else BLACK)
    bx, by = bones
    for i in range(5):
        v.vline(bx + 8 + i * 2, by + 3, by + 6, WHITE)
    v.hline(bx + 7, bx + 17, by + 2, WHITE)
    v.hline(bx + 18, bx + 22, by + 5, LGREY)
    # the jungle's last fringe along the edge of the sand
    for y in range(HORIZON, 168, 2):
        e = edge(y)
        frond(v, e, y, 1, 4, rnd.choice((GREEN, CYAN, BLACK)))


def meltmelon_vine(p, x0, y0):
    """A creeping vine with big striped green Meltmelons."""
    v, pr = p.vis, p.pri
    prev = (x0 - 18, y0)
    for i in range(36):
        x = x0 - 18 + i
        y = y0 - round(2 * math.sin(i / 4))
        v.line(*prev, x, y, LGREEN)
        if i % 5 == 0:
            frond(v, x, y - 1, 1 if i % 2 else -1, 4, GREEN, LGREEN)
        prev = (x, y)
    for cx, cy in ((x0 - 10, y0 - 3), (x0 + 4, y0 - 4), (x0 + 13, y0 - 1)):
        v.ellipse(cx, cy, 4, 3, GREEN)
        for k in (-2, 0, 2):
            v.vline(cx + k, cy - 2, cy + 2, LGREEN)
        v.px(cx - 2, cy - 2, WHITE)
        v.hline(cx - 3, cx + 3, cy + 3, BLACK)
    pr.rect(x0 - 20, y0 - 8, x0 + 20, y0 + 1, band(y0))


def build_pic():
    p = Picture()
    sm = sand_mask()
    walk = walk_mask(TRAILS) | sm
    sky(p.vis, moon=(124, 20, 18), seed=1001)
    fog(p.vis, glows=())
    back_trees(p, ((20, 62, 8), (54, 70, 6)))
    jungle_wall(p, openings=(), seed=101)
    dunes(p)
    ground(p, walk & ~sm, seed=1011)
    sand(p, sm)
    plants(p, walk, np.zeros((H, W), dtype=bool), count=30, seed=1012)
    blocks(p, walk)
    meltmelon_vine(p, 52, 124)
    glow_mushrooms(p, ((12, 160, 3), (26, 163, 2), (72, 158, 3), (84, 124, 2), (8, 124, 3)))
    tree_mushroom(p, 30, 24, 22, 122, 5)
    vines(p, ((44, 34, 1), (60, 20, -1), (78, 26, 1)), seed=100)
    ferns(p, ((14, 167, (100, 75, 50), 0.8, "orange"),))
    frame(p.vis, seed=109)
    return p


# ---------------------------------------------------------------------------
# VIEW 63: the Sand Chompers, thousands of tiny armoured ants
# ---------------------------------------------------------------------------

ANT_MAP = {"k": BLACK, "r": RED}

SWARM = [
    [
        "..k..k.k....",
        ".kkkrkkkk.k.",
        "kkrkkkkrkkkk",
        "kkkkrkkkkrkk",
        ".kkkkkkrkkk.",
        "k..k.kk..k.k",
    ],
    [
        ".k..k...k.k.",
        "kkkkkrkkkk..",
        "kkkrkkkkrkkk",
        "krkkkkrkkkkk",
        "kkkkrkkkkk.k",
        ".k.k..k.k...",
    ],
]

BONES = [
    "...www.....",
    "..wkwkw....",
    "..wwwww....",
    "...w.w.....",
    ".wwwwwww...",
    ".w.w.w.w...",
    ".wwwwwww.ww",
    "w...w...ww.",
]


def covered(phase, eaten=0):
    """Stanley with ants crawling all over him; eaten > 0 takes rows away
    from the top."""
    rows = [list(r) for r in FRONT_TOP + FRONT_LEGS["stand"]]
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch == ".":
                continue
            if y < eaten:
                r[x] = "." if (x + y + phase) % 3 else "k"
            elif (x * 3 + y * 5 + phase) % 4 < 2:
                r[x] = "K" if (x + y) % 3 else "R"
    return ["".join(r) for r in rows]


def view63():
    cmap = dict(UNIFORM, K=BLACK, R=RED)
    swarm = [Cel(r, ANT_MAP) for r in SWARM]
    cover = [Cel(covered(0), cmap), Cel(covered(1), cmap), Cel(covered(0, 10), cmap),
             Cel(covered(1, 20), cmap)]
    bones = [Cel(BONES, {"w": WHITE, "k": BLACK})]
    return [swarm, pad_cels(cover), pad_cels(bones)]


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/10.agipic")
    loops = view63()
    open(f"{out_dir}/view/63.agiview", "wb").write(build_view(loops))
    if preview_dir:
        p.preview(f"{preview_dir}/pic10.png", scale=2)
        preview_cels([c for l in loops for c in l], f"{preview_dir}/views_chomper.png", scale=4)
