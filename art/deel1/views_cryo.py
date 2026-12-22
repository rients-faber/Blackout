"""Views for the cryo room and its wake-up cutscene.

20 pod glass (frosted, sliding open)   21 broom (leaning, falling)
22 thaw button (off / lit)             23 planet in the porthole (growing)
24 red alarm lamp (off / on)           25 Stanley thawing and falling out
"""

import math

from agi import *
from stanley import FROZEN, FRONT, FRONT_TOP, PAJAMAS as CMAP, pajamafy

GLASS_W, GLASS_H = 15, 32


def glass(open_rows):
    """Frosted glass; the bottom `open_rows` rows have slid up out of view."""
    rows = []
    h = GLASS_H - open_rows
    for y in range(GLASS_H):
        if y >= h:
            rows.append("." * GLASS_W)
            continue
        r = ""
        for x in range(GLASS_W):
            if x in (0, GLASS_W - 1) or y in (0, h - 1):
                r += "g"
            elif y == h - 2 and open_rows:
                r += "d"
            elif (x * 7 + y * 3) % 29 == 0:
                r += "W"  # frost crystals
            elif (x + y) % 2 == 0 and (x < 3 or x > GLASS_W - 4 or y < 3):
                r += "C"  # frost thicker at the edges
            elif x == 3 and 6 < y < h - 6:
                r += "W"  # glint
            else:
                r += "."
        rows.append(r)
    return Cel(rows, {"g": LGREY, "d": DGREY, "W": WHITE, "C": LCYAN})


PJ_FRONT = pajamafy(FRONT)
EYES_SHUT = PJ_FRONT[:3] + ["..hrrsrrrh."] + PJ_FRONT[4:]
ICICLE = [list(r) for r in EYES_SHUT]
ICICLE[6][5] = "D"
ICICLE[7][5] = "D"
ICICLE = ["".join(r) for r in ICICLE]

# Lying face down on the floor after tumbling out, head to the right.
LYING = [
    "............................hhhh..",
    ".ss.......ggDgggggDggggpp..hhhhhhh",
    "ssggggDggggggDggggggggppPsshhhhhhh",
    "ssggDgggggggggggDggggPpPsshhhhhhh.",
    ".ss...ggggDgggggggggg....sss.hh...",
]

KNEEL = pajamafy(FRONT_TOP + [
    "..gggggg...",
    ".ggDggggg..",
    "gggggggggg.",
    "ggg..ggggk.",
    "kkk..ggggk.",
    ".....kkkk..",
])


def frozen_stanley():
    return [
        Cel(ICICLE, FROZEN),           # 0 frozen solid
        Cel(EYES_SHUT, CMAP),          # 1 thawed, still asleep
        Cel(PJ_FRONT, CMAP),           # 2 eyes open
        Cel(LYING, CMAP),              # 3 face down on the floor
        Cel(KNEEL, CMAP),              # 4 getting up
    ]


def broom(angle_deg, length=44):
    """Broom pivoting on its bristles, leaning `angle_deg` to the left.

    The cel is anchored bottom-right so the bristles stay put when the
    object's position (bottom-left) is adjusted for the cel width.
    """
    a = math.radians(angle_deg)
    pts = {}
    for i in range(length):
        x = -i * math.sin(a) * 0.6
        y = -i * math.cos(a)
        pts[(round(x), round(y))] = "h" if i > 8 else None
    # bristles
    for j in range(9):
        for k in range(-2, 3):
            if abs(k) <= 1 + j // 4:
                x = -j * math.sin(a) * 0.6 + k * math.cos(a)
                y = -j * math.cos(a) + k * math.sin(a) * 0.6
                pts[(round(x), round(y))] = "Y" if (j + k) % 3 else "b"
    pts = {k: v for k, v in pts.items() if v}
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, y0 = min(xs), min(ys)
    w, h = max(xs) - x0 + 1, max(ys) - y0 + 1
    grid = [["."] * w for _ in range(h)]
    for (x, y), ch in pts.items():
        grid[y - y0][x - x0] = ch
    return Cel(["".join(r) for r in grid], {"h": BROWN, "Y": YELLOW, "b": BROWN})


def planet_cel(r):
    """The jungle planet as seen through a window, radius r."""
    from cutaway import jungle_color
    rx = max(1, round(r * 0.6))
    rows = []
    for y in range(-r, r + 1):
        row = []
        for x in range(-rx, rx + 1):
            d = (x / rx) ** 2 + (y / r) ** 2 if rx and r else 0
            row.append(None if d > 1.0 else jungle_color(x / rx, y / r, x, y))
        rows.append(row)
    cel = Cel.__new__(Cel)
    cel.pix = rows
    cel.w, cel.h = 2 * rx + 1, 2 * r + 1
    return cel


def lamp_cels():
    off = Cel([".rrr.", "rrrrr"], {"r": RED})
    on = Cel(["Y.L.Y", ".LYL.", "LLLLL"], {"L": LRED, "Y": YELLOW})
    return [off, on]


# Clothes draped over the chair: 0 his uniform, 1 the pajamas he left behind.
DRAPED = [
    "....ggggggggggg....",
    "...gggWggggggggg...",
    "..pPgggggggggggPp..",
    "..pP...........Pp..",
    "..pP...........Pp..",
    "..pP...........Pp..",
    "..pP...........Pp..",
    "..ss...........ss..",
    "...................",
    "...................",
    "...................",
    "...................",
    "...................",
    "...................",
    "...gggggggggggggg..",
    "..ggdgggggggggdgg..",
]


def clothes_cels():
    from stanley import UNIFORM
    return [Cel(DRAPED, UNIFORM), Cel(pajamafy(DRAPED), CMAP)]


def build(out_dir, preview_dir=None):
    glass_cels = [glass(n) for n in (0, 5, 11, 18, 25, 31)]
    open(f"{out_dir}/view/20.agiview", "wb").write(build_view([glass_cels]))
    broom_cels = pad_cels([broom(a, 36) for a in (3, 8, 16)])
    open(f"{out_dir}/view/21.agiview", "wb").write(build_view([broom_cels]))
    button = [Cel(["rr", "rr", "rr"], {"r": RED}), Cel(["YY", "LL", "YY"], {"Y": YELLOW, "L": LRED})]
    open(f"{out_dir}/view/22.agiview", "wb").write(build_view([button]))
    planets = [planet_cel(r) for r in (2, 3, 5, 8, 11)]
    open(f"{out_dir}/view/23.agiview", "wb").write(build_view([planets]))
    open(f"{out_dir}/view/24.agiview", "wb").write(build_view([lamp_cels()]))
    open(f"{out_dir}/view/25.agiview", "wb").write(build_view([frozen_stanley()]))
    open(f"{out_dir}/view/27.agiview", "wb").write(build_view([clothes_cels()]))
    if preview_dir:
        preview_cels(glass_cels + frozen_stanley() + broom_cels + planets + lamp_cels() + clothes_cels(),
                     f"{preview_dir}/views_cryo.png", scale=4)
