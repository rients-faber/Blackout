"""PIC 8: the field just south of the crash site (row 4, col 3 on the
author's new map), the first jungle screen after the landing.

The look follows the author's reference pictures: a night jungle in lilac
fog under a huge pale moon, giant tree-mushrooms whose undersides glow
turquoise, small glowing pink mushrooms with white spots, purple moss, a
turquoise stream, teal and orange leaves, dark twisted vines hanging from
the top and black jagged edges.

The trails follow the author's map: one trail comes in from the left (the
crossing, room 11) to a T; from there one trail leads to the back, north to
the crash site (room 7), and one down to the front, south (room 14).
Everything else is undergrowth too thick to walk through. The stream
crosses the trail on stepping stones.

Above the jungle wall at the back (north, where the ship hangs in the
trees) there is a gap where, a little later, the smoke and the fireball of
Stanley's exploding ship come up.

VIEW 61: the ship blowing up, seen from afar.
  0 thin smoke rising, 1 the explosion, 2 a piece of hull tumbling through
  the air, 3 the piece smouldering on the ground, 4 thick smoke afterwards.
"""

import math
import random

from agi import *
from jungle import *

SMOKE_X = 104         # where the smoke and the fireball come up
T_JUNCTION = (80, 138)

TRAILS = [
    ([(-4, 142), (24, 138), (52, 140), T_JUNCTION], 30, 30),  # from the left
    ([T_JUNCTION, (84, 122), (78, 108), (80, 94)], 26, 22),  # north, to the crash site
    ([T_JUNCTION, (80, 152), (76, 170)], 26, 26),            # south
]


def stream_path():
    """The stream: from the back left down to the front, under the trail."""
    pts = []
    for y in range(HORIZON - 2, 168):
        t = (y - HORIZON) / (167 - HORIZON)
        pts.append((y, 46 - 18 * t + 4 * math.sin(y / 9), 2 + 7 * t))
    return pts


def build_pic():
    p = Picture()
    walk = walk_mask(TRAILS)
    path = stream_path()
    wet = path_mask(path) & ~walk
    sky(p.vis, moon=(118, 26, 22))
    fog(p.vis, glows=(80,))
    back_trees(p, ((34, 56, 9), (64, 66, 6), (126, 60, 8), (100, 72, 5), (8, 70, 5)))
    jungle_wall(p, openings=(80,), dips=(SMOKE_X,))
    ground(p, walk)
    water(p.vis, path)
    centre = {y: x for y, x, w in path}
    stepping_stones(p.vis, [(round(centre[sy]) + dx, sy) for sy, dx in
                            ((130, -3), (135, 3), (140, -3), (145, 3), (150, -2))])
    plants(p, walk, wet)
    blocks(p, walk)
    glow_mushrooms(p, ((8, 160, 4), (17, 164, 3), (112, 157, 3), (122, 161, 5),
                       (133, 155, 2), (148, 162, 4), (60, 158, 3), (64, 124, 2),
                       (100, 123, 3), (150, 124, 3), (10, 126, 2), (106, 160, 2)))
    # two giant tree-mushrooms framing the screen, behind the trail
    tree_mushroom(p, 14, 20, 26, 124, 6)
    tree_mushroom(p, 148, 30, 20, 120, 5)
    vines(p, ((34, 40, 1), (44, 22, -1), (62, 14, 1), (92, 30, -1), (106, 12, 1),
              (126, 46, -1), (138, 26, 1)))
    ferns(p, ((24, 167, (100, 75, 50, 125), 0.8, "teal"),
              (136, 167, (80, 105, 130), 0.8, "orange")))
    frame(p.vis)
    return p


# ---------------------------------------------------------------------------
# VIEW 61: the explosion
# ---------------------------------------------------------------------------

def thin_smoke(phase):
    """A thin column of smoke, 9x22, the puffs drifting up and to the side."""
    w, h = 9, 22
    g = [["."] * w for _ in range(h)]
    for y in range(h):
        t = (h - 1 - y) / (h - 1)            # 0 at the bottom, 1 at the top
        cx = 4 + round(2 * t * math.sin((y + phase * 3) / 3))
        r = round(0.5 + 1.8 * t)
        for x in range(cx - r, cx + r + 1):
            if 0 <= x < w:
                g[y][x] = "D" if (x - cx + y + phase) % 4 == 0 else "d"
    return ["".join(r) for r in g]


SMOKE_THIN = [thin_smoke(i) for i in range(3)]


def puff(g, cx, cy, r, rings):
    """A round puff (round on screen: AGI pixels are twice as wide as tall).
    rings = [(radius fraction, char), ...] from outside in."""
    for y in range(len(g)):
        for x in range(len(g[0])):
            d = math.hypot((x - cx) / r, (y - cy) / (r * 1.7))
            for f, ch in rings:
                if d <= f:
                    g[y][x] = ch


FIRE = [(1.0, "R"), (0.75, "O"), (0.5, "Y"), (0.25, "W")]
COOL = [(1.0, "R"), (0.7, "O"), (0.35, "Y")]
SMOKE = [(1.0, "k"), (0.75, "d"), (0.3, "D")]
EMBER = [(1.0, "k"), (0.7, "d"), (0.3, "R")]


def explosion_cels():
    """The fireball comes up over the jungle and rolls into a mushroom
    cloud of black smoke. All cels are 27x44, anchored bottom-centre."""
    W_, H_ = 27, 44
    cx = W_ // 2
    rnd = random.Random(61)
    # (puffs [(dx, dy from the bottom, radius)], rings, sparks, stem rings)
    stages = [
        ([(0, 4, 3)], FIRE, 0, None),
        ([(0, 8, 5), (-3, 4, 3), (3, 4, 3)], FIRE, 6, None),
        ([(0, 16, 7), (-6, 10, 5), (6, 10, 5), (0, 6, 4)], FIRE, 10, None),
        ([(0, 26, 8), (-7, 22, 6), (7, 22, 6), (0, 10, 3), (0, 4, 3)], COOL, 8, FIRE),
        ([(0, 30, 8), (-8, 27, 6), (8, 27, 6), (-4, 34, 5), (4, 34, 5)], EMBER, 3, COOL),
        ([(0, 33, 8), (-9, 30, 6), (9, 30, 6), (-4, 38, 5), (5, 37, 5)], SMOKE, 0, SMOKE),
    ]
    cels = []
    for puffs, rings, sparks, stem in stages:
        g = [["."] * W_ for _ in range(H_)]
        if stem:
            for y in range(H_ - 26, H_):
                w = 2 + (H_ - y) // 12
                for x in range(cx - w, cx + w + 1):
                    g[y][x] = stem[min(len(stem) - 1, 1 + (x - cx) % 2)][1]
        for dx, dy, r in puffs:
            puff(g, cx + dx, H_ - 1 - dy, r, rings[:1])
        for dx, dy, r in puffs:
            puff(g, cx + dx, H_ - 1 - dy, r * 0.8, rings[1:2])
        for dx, dy, r in puffs:
            puff(g, cx + dx, H_ - 1 - dy, r * 0.8, [(f, ch) for f, ch in rings[2:]])
        for _ in range(sparks):
            x, y = rnd.randrange(W_), rnd.randrange(H_ // 3, H_)
            if g[y][x] == ".":
                g[y][x] = "Y"
        cels.append(Cel(["".join(r) for r in g], EXPL_MAP))
    return cels


def thick_smoke(phase):
    """A fat column of black smoke, 15x36, glowing red at its foot."""
    w, h = 15, 36
    g = [["."] * w for _ in range(h)]
    for y in range(h):
        t = (h - 1 - y) / (h - 1)
        cx = 7 + round(2.5 * t * math.sin((y + phase * 4) / 4))
        r = round(1 + 5 * t)
        for x in range(cx - r, cx + r + 1):
            if 0 <= x < w:
                edge = abs(x - cx) == r
                g[y][x] = "k" if edge or (x * 3 + y + phase * 2) % 5 == 0 else "d"
    for x in range(5, 10):
        g[h - 1][x] = "O" if (x + phase) % 2 else "R"
    return ["".join(r) for r in g]


SMOKE_THICK = [thick_smoke(i) for i in range(3)]

DEBRIS = [
    [
        "..kk...",
        ".kgWk..",
        "kgWWgk.",
        ".kgggRk",
        "..kgRk.",
        "...kk..",
    ],
    [
        "..kkk..",
        ".kgggk.",
        ".kWgRk.",
        ".kWgRk.",
        ".kgggk.",
        "..kkk..",
    ],
    [
        "..kk...",
        ".kRgk..",
        "kRgggk.",
        ".kgWWgk",
        "..kWgk.",
        "...kk..",
    ],
    [
        ".......",
        "kkkkkk.",
        "kgWWRgk",
        "kggggRk",
        "kkkkkk.",
        ".......",
    ],
]

# the piece of hull smouldering on the ground, a flame flickering on it
WRECK = [
    [
        "....d.....",
        "...d......",
        "...dd.....",
        "....Y.....",
        "...YOY....",
        ".kkkROkk..",
        "kgWWWggRk.",
        "kgggggRRkk",
        ".kkkkkkkk.",
    ],
    [
        "...d......",
        "....d.....",
        "....d.....",
        "...Y......",
        "...OYR....",
        ".kkROOkk..",
        "kgWWWggRk.",
        "kgggggRRkk",
        ".kkkkkkkk.",
    ],
]

EXPL_MAP = {"d": DGREY, "D": LGREY, "k": BLACK, "R": RED, "O": LRED, "Y": YELLOW,
            "W": WHITE, "g": LGREY}


def view61():
    smoke = [Cel(r, EXPL_MAP) for r in SMOKE_THIN]
    boom = explosion_cels()
    debris = [Cel(r, EXPL_MAP) for r in DEBRIS]
    wreck = [Cel(r, EXPL_MAP) for r in WRECK]
    thick = [Cel(r, EXPL_MAP) for r in SMOKE_THICK]
    return [smoke, boom, debris, wreck, thick]


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/8.agipic")
    loops = view61()
    open(f"{out_dir}/view/61.agiview", "wb").write(build_view(loops))
    if preview_dir:
        p.preview(f"{preview_dir}/pic8.png", scale=2)
        preview_cels([c for l in loops for c in l], f"{preview_dir}/views_arrival.png", scale=4)
