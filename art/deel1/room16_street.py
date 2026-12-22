"""PIC 16: the first city street, where the jungle trail comes out at the
front. Kept calm, in the vibe of the author's references (Molto Lira and
Quiki Mart): one big café with a blue arched awning between lush planters,
the avenue to the market (room 18) at the back on the right.
"""

from agi import *
from city import *

GAP = (118, 142)        # the avenue to the market at the back
TRAIL = (68, 90)        # the jungle trail down at the front


def brick_wall(v, x0, x1, top, bottom, c, mortar):
    v.rect(x0, top, x1, bottom, c)
    for y in range(top + 2, bottom, 3):
        v.hline(x0, x1, y, mortar)
        off = 0 if (y // 3) % 2 else 3
        for x in range(x0 + off, x1, 6):
            v.vline(x, y - 2, y - 1, mortar)
    v.frame(x0, top, x1, bottom, BLACK)


def cafe(p):
    """The Café Nebula: a cyan brick front, an arched blue awning over the
    lit doorway, the name in pink neon on the awning."""
    v = p.vis
    brick_wall(v, 14, 108, 46, HORIZON, CYAN, LCYAN)
    v.hline(14, 108, 46, LCYAN)
    for wx in (20, 36, 82, 98):
        v.rect(wx, 54, wx + 6, 66, BLACK)
        v.rect(wx + 1, 55, wx + 5, 65, YELLOW)
        v.vline(wx + 3, 55, 65, BROWN)
    # the arched awning over the door
    cx = 61
    v.rect(46, 72, 76, HORIZON, BLACK)
    v.rect(50, 80, 72, HORIZON, BROWN)
    v.rect(53, 83, 69, HORIZON, YELLOW)
    v.vline(61, 83, HORIZON, BROWN)
    v.ellipse(cx, 70, 20, 12, BLUE)
    v.rect(41, 70, 81, 76, BLUE)
    v.ellipse(cx, 70, 20, 12, BLUE)
    for x in range(41, 82):
        d = abs(x - cx) / 20
        y = round(70 - 12 * max(0.0, 1 - d * d) ** 0.5)
        v.px(x, y, BLACK)
        v.px(x, y + 1, LBLUE)
    v.hline(41, 81, 77, BLACK)
    v.vline(41, 70, 77, BLACK)
    v.vline(81, 70, 77, BLACK)
    for x in (43, 79):
        v.rect(x, 78, x + 1, HORIZON, BLUE)
    text(v, cx - 7, 61, "CAFE", WHITE)
    text(v, cx - 11, 68, "NEBULA", LMAGENTA)


def build_pic():
    p = Picture()
    night_sky(p.vis, moon=(146, 14, 10), seed=1600)
    far_towers(p, seed=1601)
    building(p, 0, 13, 60, BLUE, style="plain")
    cafe(p)
    building(p, 109, 117, 66, DGREY, style="plain")
    building(p, 143, 159, 58, BLUE, style="glass")
    promenade(p, calm=True)
    avenue(p, *GAP, label="MARKET")
    # lush planters along the back, either side of the café door
    hedge(p, 0, 40, HORIZON - 8, 1611)
    hedge(p, 82, 116, HORIZON - 8, 1612)
    kerb(p, 41, 81)
    hedge(p, 144, 159, HORIZON - 4, 1613)
    lamp(p, 104, 150)
    front_planters(p, gaps=[(0, 159)], trail=TRAIL, seed=1619)
    tree_tub(p, 10, 167, seed=1615, size=1.0, pri=15)
    tree_tub(p, 148, 167, seed=1616, size=1.0, pri=15)
    walls(p, left=True, right=True)
    open_back(p, *GAP)
    open_front(p, *TRAIL)
    frame(p.vis)
    return p


def build(out_dir, preview_dir=None):
    p = build_pic()
    p.save(f"{out_dir}/pic/16.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic16.png", scale=2)
