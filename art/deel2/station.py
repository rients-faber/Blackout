"""GGW 2, draft: the fuel stop in space, THE LAST DROP (fuel and coffee).

Pic 6: a flat metal platform floating among the stars, a ringed giant far
behind. The patched-up Finders Keepers lies docked alongside at the back
left, a gangway from her hatch to the deck and the fuel hose plugged in;
a tall fuel pump; on the right the little shop: a glass dome, a big lit
window with the counter and a coffee machine, a door, and a neon sign
with a steaming cup. The deck is where Stanley walks (y about 116..156);
its front edge has hazard stripes, struts and red lights hang below.
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402
from city import text                                # noqa: E402

DECK_BACK, DECK_FRONT = 112, 156     # the walkable deck between these rows


def backdrop(v):
    rnd = random.Random(6)
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(80):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, DGREY)))
    # a ringed giant, far away (round on screen: rx about 0.55 ry)
    cx, cy, ry = 36, 30, 16
    rx = ry * 11 // 20
    for i in range(-22, 23):                         # the ring, behind
        v.px(cx + i, cy + 2 - i // 8, DGREY)
    v.ellipse(cx, cy, rx, ry, MAGENTA)
    for y in (cy - 9, cy - 2, cy + 6):               # cloud bands
        v.ellipse(cx, y, rx - 1, 1, LMAGENTA)
    for y in range(cy - ry, cy + ry + 1):            # night side, right
        for x in range(cx, cx + rx + 1):
            if v.a[y, x] in (MAGENTA, LMAGENTA) and (x - cx) / rx > 0.5:
                v.px(x, y, BLUE)
    for i in range(-22, 23):                         # the ring, in front
        x, y = cx + i, cy + 2 - i // 8
        if abs(i) > rx or y > cy + 1:
            v.px(x, y, LGREY)


def deck(v):
    # the top of the deck, plates in perspective
    v.rect(0, DECK_BACK, 159, DECK_FRONT, DGREY)
    v.hline(0, 159, DECK_BACK, LGREY)
    for y in (120, 130, 142):
        v.hline(0, 159, y, BLACK)
    for x in range(-40, 200, 20):                    # seams fanning out
        v.line(80 + (x - 80) * 6 // 10, DECK_BACK + 1, x, DECK_FRONT, BLACK)
    for x, y in ((30, 125), (90, 136), (130, 148), (50, 150)):
        v.rect(x, y, x + 3, y + 1, LGREY)            # bolted hatches
    # the front edge: hazard stripes
    v.rect(0, DECK_FRONT + 1, 159, DECK_FRONT + 6, YELLOW)
    for x in range(-6, 160, 8):
        v.poly([(x, DECK_FRONT + 6), (x + 4, DECK_FRONT + 1), (x + 7, DECK_FRONT + 1),
                (x + 3, DECK_FRONT + 6)], BLACK)
    v.hline(0, 159, DECK_FRONT + 7, BLACK)
    # struts underneath, red lights
    for x in (20, 80, 140):
        v.rect(x - 2, DECK_FRONT + 8, x + 2, 167, DGREY)
        v.vline(x - 2, DECK_FRONT + 8, 167, LGREY)
        v.px(x, 165, LRED)


def ship(v):
    """The Finders Keepers docked at the back left (GGW 1, patched)."""
    from room23_parking import SHIP_MAP, ship_rows, stamp
    from part3_ship import patch_rows
    rows = patch_rows(ship_rows(1.6, legs=False), 1.6)
    stamp(v, -26, DECK_BACK - 4, rows, SHIP_MAP)
    # a gangway from her belly down to the deck
    v.poly([(30, DECK_BACK - 12), (40, DECK_BACK - 12), (46, DECK_BACK + 6), (26, DECK_BACK + 6)], LGREY)
    for y in range(DECK_BACK - 10, DECK_BACK + 6, 3):
        v.hline(29, 42, y, DGREY)
    v.line(30, DECK_BACK - 12, 26, DECK_BACK + 6, BLACK)
    v.line(40, DECK_BACK - 12, 46, DECK_BACK + 6, BLACK)


def pump(v):
    x1, x2, top = 84, 96, 70
    v.rect(x1 - 1, top - 1, x2 + 1, DECK_BACK + 8, BLACK)
    v.rect(x1, top, x2, DECK_BACK + 7, RED)
    v.vline(x1, top, DECK_BACK + 7, LRED)
    v.rect(x1 + 2, top + 4, x2 - 2, top + 12, BLACK)     # the counter display
    text(v, x1 + 3, top + 6, "00", LGREEN)
    v.rect(x1 + 2, top + 16, x2 - 2, top + 18, YELLOW)
    text(v, x1 + 1, top - 8, "FUEL", WHITE)
    # the hose, slung over to the ship's filler cap
    pts = [(x1 - 1, top + 22), (80, top + 32), (72, top + 34), (66, top + 26)]
    for a, b in zip(pts, pts[1:]):
        v.line(*a, *b, LGREY)
        v.line(a[0], a[1] + 1, b[0], b[1] + 1, DGREY)
    v.rect(64, top + 23, 67, top + 26, YELLOW)              # the filler cap


def shop(v):
    x1, x2, top, base = 104, 156, 70, 124
    # glass dome roof
    v.ellipse((x1 + x2) // 2, top, (x2 - x1) // 2, 14, LCYAN)
    v.ellipse((x1 + x2) // 2, top, (x2 - x1) // 2 - 2, 12, CYAN)
    v.rect(x1 - 2, top, x2 + 2, top + 16, BLACK)
    v.line(x1 + 8, top - 8, x1 + 16, top - 12, WHITE)
    # the walls
    v.rect(x1 - 1, top + 1, x2 + 1, base, BLACK)
    v.rect(x1, top + 2, x2, base - 1, LGREY)
    v.hline(x1, x2, top + 2, WHITE)
    # the rim sign
    v.rect(x1 + 2, top + 4, x2 - 2, top + 14, BLACK)
    text(v, x1 + 14, top + 7, "COFFEE", LMAGENTA)
    # big window: counter and coffee machine
    wx1, wx2, wy1, wy2 = x1 + 4, x1 + 30, top + 20, base - 12
    v.rect(wx1 - 1, wy1 - 1, wx2 + 1, wy2 + 1, BLACK)
    v.rect(wx1, wy1, wx2, wy2, YELLOW)
    v.rect(wx1, wy2 - 8, wx2, wy2, BROWN)                 # the counter
    v.hline(wx1, wx2, wy2 - 8, BLACK)
    v.rect(wx1 + 4, wy2 - 18, wx1 + 12, wy2 - 9, DGREY)  # coffee machine
    v.rect(wx1 + 5, wy2 - 17, wx1 + 11, wy2 - 15, LGREY)
    v.px(wx1 + 8, wy2 - 12, LRED)
    v.rect(wx1 + 7, wy2 - 11, wx1 + 9, wy2 - 9, WHITE)   # a cup
    for i, y in enumerate(range(wy2 - 22, wy2 - 18)):    # steam
        v.px(wx1 + 8 + (i % 2), y, WHITE)
    v.rect(wx1 + 18, wy2 - 14, wx1 + 24, wy2 - 9, LRED)  # a till
    v.rect(wx1 + 19, wy2 - 13, wx1 + 23, wy2 - 12, LGREEN)
    # the door
    dx1, dx2 = x2 - 16, x2 - 4
    v.rect(dx1 - 1, top + 18, dx2 + 1, base, BLACK)
    v.rect(dx1, top + 19, dx2, base - 1, CYAN)
    v.rect(dx1 + 2, top + 21, dx2 - 2, base - 12, LCYAN)
    v.px(dx1 + 2, base - 8, YELLOW)
    # the neon sign on a pole: a steaming cup and the name
    v.rect(x2 - 2, top - 30, x2, top - 2, DGREY)
    v.rect(x1 + 8, top - 40, x2 + 2, top - 22, BLACK)
    v.frame(x1 + 8, top - 40, x2 + 2, top - 22, LMAGENTA)
    text(v, x1 + 11, top - 37, "LAST", LCYAN)
    text(v, x1 + 11, top - 30, "DROP", LCYAN)
    cx = x1 + 38
    v.rect(cx, top - 33, cx + 8, top - 27, WHITE)        # the cup
    v.rect(cx + 9, top - 32, cx + 10, top - 29, WHITE)
    v.hline(cx - 1, cx + 9, top - 26, LMAGENTA)
    for i, y in enumerate(range(top - 38, top - 34)):
        v.px(cx + 3 + (i % 2), y, LGREY)
        v.px(cx + 6 - (i % 2), y, LGREY)


def draw(v):
    backdrop(v)
    ship(v)
    deck(v)
    pump(v)
    shop(v)


def build(out_dir, preview_dir=None, num=7):
    pic = Picture()
    draw(pic.vis)
    for y in range(DECK_BACK, 168):
        pic.pri.hline(0, 159, y, band(y))
    # Stanley walks on the deck between y 120 and 156 (control lines block)
    pic.pri.hline(0, 159, 118, 0)
    pic.pri.hline(0, 159, 158, 0)
    pic.pri.vline(1, 118, 158, 0)
    pic.pri.vline(158, 118, 158, 0)
    # the shop stands on the deck down to y 124: keep Stanley off its wall
    pic.pri.hline(102, 159, 126, 0)
    pic.pri.vline(102, 118, 126, 0)
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    pic.save(f"{out_dir}/pic/{num}.agipic")
    if preview_dir:
        img = Layer(0)
        img.a[:] = pic.vis.a
        import stanley
        import plum
        img.sprite(56, 140 - 30, stanley.FRONT, stanley.UNIFORM)
        img.sprite(40, 146 - len(plum.FRONT_FRAMES[1]) + 1, plum.FRONT_FRAMES[1], plum.CMAP)
        import droid
        binny = droid.front()
        img.sprite(74, 150 - len(binny) + 1, binny, droid.CMAP)
        render(img.a, 4).save(f"{preview_dir}/station.png")


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
