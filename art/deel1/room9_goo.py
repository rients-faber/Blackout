"""PIC 9: the goo field, left of the arrival field (row 5, col 1 on the
author's map). The trail comes in from the right and ends at the shore of a
lake of glowing purple goo, where the Slurpent lives. A Puffplum bush grows
beside the trail.

VIEW 62: the Slurpent.
  0 lurking: two yellow eyes peeking out of the goo (blinking)
  1 striking: it shoots up out of the goo and bites (facing right)
  2 a Dozeberry flying through the air
  3 asleep, coiled up on the shore, snoring
"""

import math
import random

from agi import *
from jungle import *

TRAILS = [([(140, 94), (142, 108), (136, 124), (112, 138), (72, 139)], 22, 28)]   # from the back to the goo


def goo_edge(y):
    """x of the goo's shore at row y."""
    return round(50 + 6 * math.sin(y / 9) + (y - HORIZON) * 0.15)


def goo_mask(edge=goo_edge):
    m = np.zeros((H, W), dtype=bool)
    for y in range(HORIZON - 1, 168):
        m[y, :edge(y)] = True
    return m


def goo(p, mask, edge=goo_edge):
    """Glowing purple goo with ripples, bubbles and a black shore line."""
    v, pr = p.vis, p.pri
    rnd = random.Random(909)
    ys, xs = np.nonzero(mask)
    for y, x in zip(ys, xs):
        v.a[y, x] = LMAGENTA if dith(x, y, 0.6 + 0.4 * (y - HORIZON) / 72) else MAGENTA
    for _ in range(60):
        y = rnd.randint(HORIZON + 1, 165)
        x = rnd.randint(0, max(1, edge(y) - 6))
        v.hline(x, x + rnd.randint(2, 5), y, rnd.choice((MAGENTA, WHITE, MAGENTA)))
    for x, y, r in ((12, 150, 2), (30, 118, 1), (40, 156, 2), (20, 132, 1), (8, 108, 1)):
        v.ellipse(x, y, r, max(1, r - 1), WHITE)
        v.ellipse(x, y, max(0, r - 1), 0, LMAGENTA)
    for y in range(HORIZON - 1, 168):
        e = edge(y)
        v.hline(e, e + 1, y, BLACK)
        v.px(e - 1, y, WHITE if y % 3 == 0 else LMAGENTA)


def puffplum_bush(p, cx, base):
    """A dark bush full of fat pink Puffplums."""
    v, pr = p.vis, p.pri
    rnd = random.Random(cx)
    for k in range(5):
        v.ellipse(cx - 8 + k * 4, base - 6 - (k % 2) * 3, 5, 5, GREEN if k % 2 else BLUE)
    for _ in range(40):
        a, d = rnd.random() * 6.28, rnd.random()
        x, y = cx + round(12 * d * math.cos(a)), base - 7 + round(6 * d * math.sin(a))
        frond(v, x, y, rnd.choice((-1, 1)), 3, rnd.choice((GREEN, LGREEN, BLACK)))
    for x, y in ((cx - 8, base - 9), (cx - 1, base - 12), (cx + 6, base - 8), (cx + 1, base - 4),
                 (cx - 5, base - 3), (cx + 10, base - 13)):
        v.ellipse(x, y, 2, 2, LMAGENTA)
        v.hline(x - 1, x, y + 2, MAGENTA)
        v.px(x - 1, y - 1, WHITE)
        v.px(x, y - 3, GREEN)
    pr.rect(cx - 14, base - 16, cx + 14, base, band(base))


def build_pic():
    p = Picture()
    walk = walk_mask(TRAILS)
    gm = goo_mask()
    walk &= ~gm
    sky(p.vis, moon=(98, 22, 16), seed=909)
    fog(p.vis, glows=(26, 140))
    back_trees(p, ((70, 60, 8), (120, 66, 6), (154, 58, 7)))
    jungle_wall(p, openings=(140,), seed=91)
    ground(p, walk, seed=99)
    goo(p, gm)
    plants(p, walk, gm, count=40, seed=919)
    blocks(p, walk)
    puffplum_bush(p, 104, 154)
    glow_mushrooms(p, ((86, 162, 3), (126, 162, 2), (152, 158, 4), (86, 124, 2),
                       (118, 118, 3)))
    tree_mushroom(p, 104, 28, 22, 122, 5)
    vines(p, ((20, 36, 1), (40, 20, -1), (70, 30, 1), (136, 40, -1), (150, 18, 1)), seed=90)
    ferns(p, ((140, 167, (80, 105, 130), 0.8, "teal"),))
    frame(p.vis, seed=99)
    return p


# ---------------------------------------------------------------------------
# VIEW 62: the Slurpent
# ---------------------------------------------------------------------------

SNAKE_MAP = {"k": BLACK, "g": GREEN, "G": LGREEN, "y": YELLOW, "r": RED, "w": WHITE,
             "p": LMAGENTA, "m": MAGENTA, "b": BLUE, "B": LBLUE}

LURK = [
    [
        ".kyk...kyk.",
        "pmgmp.pmgmp",
        "..ppppppp..",
    ],
    [
        ".kkk...kkk.",
        "pmgmp.pmgmp",
        "..ppppppp..",
    ],
]


def grid(w, h):
    return [["."] * w for _ in range(h)]


def put(g, x, y, ch):
    if 0 <= y < len(g) and 0 <= x < len(g[0]):
        g[y][x] = ch


def snake_cel(head_x, head_y, mouth, w=34, h=34, base_x=4):
    """The Slurpent rising out of the goo: a thick neck curving up from the
    bottom left to its head (facing right) at (head_x, head_y)."""
    g = grid(w, h)
    # the neck: a quadratic curve, three pixels thick, outlined
    p0, p2 = (base_x, h - 1), (head_x - 2, head_y + 3)
    p1 = (base_x - 2, (h - 1 + head_y) // 2)
    pts = []
    for i in range(41):
        t = i / 40
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        pts.append((round(x), round(y)))
    for x, y in pts:
        for dx in (-2, -1, 0, 1, 2):
            put(g, x + dx, y, "k")
    for x, y in pts:
        for dx in (-1, 0, 1):
            put(g, x + dx, y, "g")
        put(g, x + 1, y, "y" if y % 3 == 0 else "g")
        put(g, x - 1, y, "G")
    # the head
    hx, hy = head_x, head_y
    top = [
        "..kkkkkk...",
        ".kGGGgggk..",
        "kGgkygggggk",
        "kggggggggggk",
    ]
    for j, row in enumerate(top):
        for i, ch in enumerate(row):
            if ch != ".":
                put(g, hx - 3 + i, hy - 2 + j, ch)
    if mouth == "open":
        jaw = [
            "kgrrrrrrrwk",
            "kgrrrrrrr.w",
            "kgrrrrrrw..",
            "kgrrrrrrk..",
            "kgggggggggk",
            ".kkkkkkkkk.",
        ]
    else:
        jaw = [
            "kgggggggggk",
            "kwkwkwkwkk.",
            ".kggggggk..",
            "..kkkkkk...",
        ]
    for j, row in enumerate(jaw):
        for i, ch in enumerate(row):
            if ch != ".":
                put(g, hx - 3 + i, hy + 2 + j, ch)
    # goo splashing round its foot
    for x in range(0, 10):
        put(g, x, h - 1, "p" if x % 3 else "m")
    return Cel(["".join(r) for r in g], SNAKE_MAP)


def scaled(cel, f=1.5):
    """Nearest-neighbour enlargement of a cel."""
    w, h = round(cel.w * f), round(cel.h * f)
    c = Cel.__new__(Cel)
    c.w, c.h = w, h
    c.pix = [[cel.pix[min(cel.h - 1, int(y / f))][min(cel.w - 1, int(x / f))]
              for x in range(w)] for y in range(h)]
    return c


def strike_cels():
    return [scaled(c) for c in [
        snake_cel(8, 28, "shut"),
        snake_cel(10, 16, "shut"),
        snake_cel(12, 6, "open"),
        snake_cel(22, 14, "open"),
        snake_cel(24, 18, "shut"),
    ]]


BERRY = [[".kk.", "kBbk", "kbbk", ".kk."]]

ASLEEP = [
    [
        "..............w...",
        "...........w......",
        "..kkkkkk..........",
        ".kGGGgggk.........",
        "kGgkkgggggk.......",
        "kgggggggggk.......",
        ".kgggggggkkkkkk...",
        "..kgkkkkgggGGGgk..",
        ".kgGGGGggyggygggk.",
        "kggygggyggggyggggk",
        "kgggggggggggggggk.",
        ".kkkkkkkkkkkkkkk..",
    ],
    [
        "...........w......",
        "..............w...",
        "..kkkkkk..........",
        ".kGGGgggk.........",
        "kGgkkgggggk.......",
        "kgggggggggk.......",
        ".kgggggggkkkkkk...",
        "..kgkkkkgggGGGgk..",
        ".kgGGGGggyggygggk.",
        "kggygggyggggyggggk",
        "kgggggggggggggggk.",
        ".kkkkkkkkkkkkkkk..",
    ],
]


def view62():
    return [[Cel(r, SNAKE_MAP) for r in LURK],
            pad_cels(strike_cels(), right=False),
            [Cel(r, SNAKE_MAP) for r in BERRY],
            [Cel(r, SNAKE_MAP) for r in ASLEEP]]


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/9.agipic")
    loops = view62()
    open(f"{out_dir}/view/62.agiview", "wb").write(build_view(loops))
    if preview_dir:
        p.preview(f"{preview_dir}/pic9.png", scale=2)
        preview_cels([c for l in loops for c in l], f"{preview_dir}/views_slurpent.png", scale=4)
