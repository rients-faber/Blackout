"""GGW 2, draft: inside THE LAST DROP, the little shop on the fuel stop.

Pic 7 (second version, the author's idea): the shop is a small metal pod
with a glass dome, cut away at the front like the ship rooms of GGW 1, so
we look in from space; behind it on the left the station's deck with the
fuel pump and the docked Finders Keepers. Inside, a tiny diner: cyan
walls with a red stripe, a chequered floor, a shelf of Glurpo Cola, a
HELP WANTED sign (the money puzzle), a counter with a till and a mug of
green-steaming coffee, a big old chrome espresso machine (Stanley, a
barista, will have opinions), a round table with two stools (where
everything falls into place), the door to the deck on the left. The
owner, Old Murgle, stands behind the counter: tall and thin, a very long
neck, sleepy eyes, a hairnet. (draw_v1 is the first, closed-room version.)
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

FLOOR = 104          # the back wall meets the floor

MURGLE = {"k": BLACK, "g": GREEN, "G": LGREEN, "w": WHITE, "e": YELLOW,
          "n": LGREY, "a": WHITE, "r": RED, "b": BROWN}

# Old Murgle from the hips up (the counter hides the rest): a little head
# with big sleepy eyes on a very long neck, a hairnet, a white apron
MURGLE_TOP = [
    "...nnnnn...",
    "..nnknknn..",
    "..kGGGGGk..",
    ".kGGGGGGGk.",
    ".kGwwGwwGk.",
    ".kGkkGkkGk.",
    ".kGGGGGGGk.",
    "..kGGkGGk..",
    "..kGrrrGk..",
    "...kGGGk...",
    "....kGk....",
    "....kGk....",
    "....kGk....",
    "....kGk....",
    "....kGk....",
    "....kGk....",
    "....kGk....",
    "....kGk....",
    "....kGk....",
    "....kGk....",
    "....kGk....",
    "...kkGkk...",
    "..kaaaaak..",
    ".kGaaaaaGk.",
    "kGkaaaaaakGk",
    "kGkaaaaaakGk",
    "kGkaaaaaakGk",
    "kGkaabbaakGk",
    "kGkaaaaaakGk",
    "kGkaaaaaakGk",
    "kGkaaaaaakGk",
]

COUNTER_TOP, COUNTER_BOT = 92, 112


def draw_v1(v):
    rnd = random.Random(8)
    # walls
    v.rect(0, 0, 159, FLOOR, CYAN)
    v.rect(0, 0, 159, 5, DGREY)
    v.hline(0, 159, 6, BLACK)
    v.rect(0, 60, 159, 63, RED)                      # the diner stripe
    v.hline(0, 159, 59, BLACK)
    v.hline(0, 159, 64, BLACK)
    v.rect(0, 64, 159, FLOOR, LCYAN)
    v.hline(0, 159, FLOOR, BLACK)
    # chequered floor
    for y in range(FLOOR + 1, 168):
        row = (y - FLOOR - 1) // 6
        for x in range(160):
            v.px(x, y, WHITE if ((x // 10) + row) % 2 else LGREY)
    # the door to the deck, left
    v.rect(4, 58, 24, FLOOR, BLACK)
    v.rect(6, 60, 22, FLOOR, LGREY)
    v.rect(9, 63, 19, 82, LCYAN)
    v.px(20, 86, YELLOW)
    # the round window: space and the docked ship
    cx, cy, ry = 52, 34, 20
    rx = ry * 11 // 20
    v.ellipse(cx, cy, rx + 2, ry + 2, LGREY)
    v.ellipse(cx, cy, rx, ry, BLACK)
    for _ in range(10):
        x, y = cx + rnd.randint(-rx + 2, rx - 2), cy + rnd.randint(-ry + 3, ry - 3)
        v.px(x, y, WHITE)
    v.rect(cx - rx + 1, cy + 4, cx + rx - 1, cy + 8, BROWN)   # her orange hull
    v.hline(cx - rx + 1, cx + rx - 1, cy + 7, BLUE)
    v.rect(cx - 2, cy + 1, cx + 3, cy + 3, LCYAN)              # her canopy
    v.px(cx + 6, cy + 5, LRED)                                 # a blinking light!
    # shelf of Glurpo Cola
    v.rect(70, 22, 98, 24, BROWN)
    v.rect(70, 40, 98, 42, BROWN)
    for x in range(72, 97, 4):
        v.rect(x, 15, x + 2, 21, RED)
        v.px(x + 1, 17, WHITE)
        v.rect(x, 33, x + 2, 39, (YELLOW, LGREEN, LMAGENTA)[x % 3])
    # HELP WANTED
    v.rect(102, 12, 134, 30, BLACK)
    v.rect(103, 13, 133, 29, WHITE)
    text(v, 106, 15, "HELP", RED)
    text(v, 106, 22, "WANTED", RED)
    # the espresso machine on the back counter, right: big, chrome, old
    mx = 126
    v.rect(mx - 4, 86, 159, 90, BROWN)                # the back counter
    v.rect(mx, 58, mx + 28, 85, BLACK)
    v.rect(mx + 1, 59, mx + 27, 84, LGREY)
    v.hline(mx + 1, mx + 27, 59, WHITE)
    v.ellipse(mx + 14, 56, 5, 4, LGREY)               # the dome
    v.px(mx + 14, 51, YELLOW)
    for gx in (mx + 6, mx + 21):                       # two group heads
        v.rect(gx - 2, 76, gx + 2, 80, DGREY)
        v.rect(gx - 1, 81, gx + 1, 82, BLACK)
    v.ellipse(mx + 14, 67, 2, 3, WHITE)                # pressure gauge
    v.px(mx + 14, 66, RED)
    v.line(mx + 27, 70, mx + 31, 76, DGREY)             # the steam wand
    # the counter, at Stanley's hip height
    v.rect(60, COUNTER_TOP, 159, COUNTER_TOP + 2, BROWN)
    v.hline(60, 159, COUNTER_TOP, YELLOW)
    v.rect(60, COUNTER_TOP + 3, 159, COUNTER_BOT, RED)
    v.hline(60, 159, COUNTER_TOP + 3, BLACK)
    for x in range(66, 160, 10):
        v.vline(x, COUNTER_TOP + 5, COUNTER_BOT - 2, LRED)
    v.hline(60, 159, COUNTER_BOT, BLACK)
    v.vline(60, COUNTER_TOP, COUNTER_BOT, BLACK)
    v.rect(70, 83, 84, 91, DGREY)                      # the till
    v.rect(72, 85, 82, 88, LGREEN)
    text(v, 73, 85, "00", BLACK)
    v.rect(90, 87, 94, 91, WHITE)                      # a mug of his coffee
    v.hline(91, 93, 87, BLACK)
    for y in (84, 82):
        v.px(92, y, LGREEN)                            # ...it steams green
    # the little round table and two stools
    tx, ty = 32, 128
    v.ellipse(tx, ty, 12, 3, BROWN)
    v.ellipse(tx, ty - 1, 12, 2, YELLOW)
    v.rect(tx - 1, ty + 3, tx + 1, ty + 18, DGREY)
    v.ellipse(tx, ty + 19, 6, 1, DGREY)
    for sx in (tx - 20, tx + 20):
        v.ellipse(sx, ty + 6, 5, 2, RED)
        v.rect(sx - 1, ty + 8, sx, ty + 22, DGREY)


# --- second version: the cut-away pod in space -------------------------------

PX1, PX2 = 56, 152            # the cut-away interior, left and right
WALL_TOP, FLOOR2, FRONT = 46, 112, 138
COUNTER2 = 104                # counter top
MURGLE_X = 118


def background(v):
    from room23_parking import SHIP_MAP, ship_rows, stamp
    from part3_ship import patch_rows
    rnd = random.Random(9)
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(80):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, DGREY)))
    cx, cy, ry = 22, 14, 9                           # a little ringed planet
    v.ellipse(cx, cy, ry * 11 // 20, ry, MAGENTA)
    v.hline(cx - 4, cx + 4, cy - 3, LMAGENTA)
    v.hline(cx - 4, cx + 4, cy + 3, LMAGENTA)
    for i in range(-12, 13):
        if abs(i) > 4:
            v.px(cx + i, cy + 1 - i // 6, LGREY)
    # the docked Finders Keepers, patched
    rows = patch_rows(ship_rows(1.3, legs=False), 1.3)
    stamp(v, -14, 70, rows, SHIP_MAP)
    # the deck she is docked at
    v.rect(0, 74, 70, 150, DGREY)
    v.hline(0, 70, 74, LGREY)
    for y in (90, 110, 132):
        v.hline(0, 70, y, BLACK)
    for x in range(-30, 90, 18):
        v.line(30 + (x - 30) * 6 // 10, 75, x, 150, BLACK)
    v.rect(0, 151, 70, 155, YELLOW)
    for x in range(-6, 72, 8):
        v.poly([(x, 155), (x + 4, 151), (x + 7, 151), (x + 3, 155)], BLACK)
    v.hline(0, 70, 156, BLACK)
    for x in (12, 44):
        v.rect(x - 1, 157, x + 1, 167, DGREY)
        v.px(x, 165, LRED)
    # the pump and its hose to the ship
    v.rect(25, 46, 35, 82, BLACK)
    v.rect(26, 47, 34, 81, RED)
    v.vline(26, 47, 81, LRED)
    v.rect(28, 51, 32, 56, BLACK)
    text(v, 28, 52, "0", LGREEN)
    for a, b in (((25, 64), (16, 70)), ((16, 70), (10, 62))):
        v.line(*a, *b, LGREY)
    v.rect(8, 60, 11, 62, YELLOW)


def pod(v):
    """The shop: a metal pod with a glass dome, its front cut away."""
    cx = (PX1 + PX2) // 2
    # glass dome on top, the neon sign on a mast
    v.ellipse(cx, WALL_TOP, (PX2 - PX1) // 2 + 4, 20, BLACK)
    v.ellipse(cx, WALL_TOP, (PX2 - PX1) // 2 + 3, 19, LCYAN)
    v.ellipse(cx, WALL_TOP, (PX2 - PX1) // 2, 17, CYAN)
    v.line(cx - 34, WALL_TOP - 8, cx - 22, WALL_TOP - 14, WHITE)
    v.line(cx - 36, WALL_TOP - 5, cx - 34, WALL_TOP - 7, WHITE)
    v.rect(cx - 1, 8, cx + 1, WALL_TOP - 16, DGREY)
    v.rect(cx - 20, 0, cx + 20, 12, BLACK)
    v.frame(cx - 20, 0, cx + 20, 12, LMAGENTA)
    text(v, cx - 17, 4, "LAST DROP", LCYAN)
    # the hull body around the cut-away
    v.rect(PX1 - 5, WALL_TOP - 1, PX2 + 5, FRONT + 10, LGREY)
    v.ellipse(cx, FRONT + 10, (PX2 - PX1) // 2 + 5, 9, LGREY)   # rounded belly
    v.ellipse(cx, FRONT + 11, (PX2 - PX1) // 2 + 2, 7, DGREY)
    v.hline(PX1 - 5, PX2 + 5, WALL_TOP - 1, WHITE)
    for x in range(PX1 - 3, PX2 + 4, 6):
        v.px(x, FRONT + 6, BLACK)
    for x in (cx - 30, cx, cx + 30):                 # lights under the belly
        v.px(x, FRONT + 18, LRED)
    v.frame(PX1 - 5, WALL_TOP - 1, PX2 + 5, FRONT + 9, BLACK)
    # the cut edge: a thick hull section round the room
    v.rect(PX1 - 2, WALL_TOP, PX2 + 2, FRONT + 2, DGREY)
    v.frame(PX1 - 3, WALL_TOP - 1, PX2 + 3, FRONT + 3, BLACK)


def interior(v):
    x1, x2 = PX1, PX2
    v.rect(x1, WALL_TOP, x2, FLOOR2, CYAN)
    v.rect(x1, WALL_TOP, x2, WALL_TOP + 3, DGREY)
    v.rect(x1, 84, x2, 86, RED)
    v.hline(x1, x2, 83, BLACK)
    v.hline(x1, x2, 87, BLACK)
    v.rect(x1, 88, x2, FLOOR2, LCYAN)
    v.hline(x1, x2, FLOOR2, BLACK)
    for y in range(FLOOR2 + 1, FRONT + 1):           # chequered floor
        row = (y - FLOOR2 - 1) // 5
        for x in range(x1, x2 + 1):
            v.px(x, y, WHITE if ((x // 8) + row) % 2 else LGREY)
    # the door to the deck, left
    v.rect(x1 + 2, 70, x1 + 16, FLOOR2, BLACK)
    v.rect(x1 + 3, 71, x1 + 15, FLOOR2, LGREY)
    v.rect(x1 + 5, 74, x1 + 13, 88, LCYAN)
    v.px(x1 + 13, 94, YELLOW)
    # Glurpo Cola shelf and HELP WANTED
    v.rect(x1 + 22, 62, x1 + 42, 63, BROWN)
    v.rect(x1 + 22, 76, x1 + 42, 77, BROWN)
    for x in range(x1 + 23, x1 + 41, 4):
        v.rect(x, 56, x + 2, 61, RED)
        v.px(x + 1, 58, WHITE)
        v.rect(x, 70, x + 2, 75, (YELLOW, LGREEN, LMAGENTA)[x % 3])
    v.rect(x1 + 46, 52, x1 + 76, 66, BLACK)
    v.rect(x1 + 47, 53, x1 + 75, 65, WHITE)
    text(v, x1 + 54, 54, "HELP", RED)
    text(v, x1 + 49, 60, "WANTED", RED)
    # espresso machine on the back counter
    mx = x2 - 24
    v.rect(mx - 3, 97, x2, 100, BROWN)
    v.rect(mx, 74, mx + 22, 96, BLACK)
    v.rect(mx + 1, 75, mx + 21, 95, LGREY)
    v.hline(mx + 1, mx + 21, 75, WHITE)
    v.ellipse(mx + 11, 72, 4, 3, LGREY)
    v.px(mx + 11, 68, YELLOW)
    for gx in (mx + 5, mx + 17):
        v.rect(gx - 2, 88, gx + 2, 91, DGREY)
        v.rect(gx - 1, 92, gx + 1, 93, BLACK)
    v.ellipse(mx + 11, 81, 2, 2, WHITE)
    v.px(mx + 11, 80, RED)
    # the counter, at Stanley's hip height
    cx1 = x1 + 38
    v.rect(cx1, COUNTER2, x2, COUNTER2 + 2, BROWN)
    v.hline(cx1, x2, COUNTER2, YELLOW)
    v.rect(cx1, COUNTER2 + 3, x2, 124, RED)
    v.hline(cx1, x2, COUNTER2 + 3, BLACK)
    for x in range(cx1 + 5, x2, 9):
        v.vline(x, COUNTER2 + 5, 122, LRED)
    v.hline(cx1, x2, 124, BLACK)
    v.vline(cx1, COUNTER2, 124, BLACK)
    tl = cx1 + 4 if not REPAIR_THINGS else x2 - 16    # the till
    v.rect(tl, 96, tl + 12, 103, DGREY)
    v.rect(tl + 2, 98, tl + 10, 100, LGREEN)
    v.rect(cx1 + 22, 99, cx1 + 25, 103, WHITE)       # his green coffee
    v.px(cx1 + 23, 96, LGREEN)
    v.px(cx1 + 24, 94, LGREEN)
    if REPAIR_THINGS:
        repair_things(v, x1, x2)
    # the round table and two stools
    tx, ty = x1 + 16, 124
    v.ellipse(tx, ty, 9, 2, BROWN)
    v.ellipse(tx, ty - 1, 9, 1, YELLOW)
    v.rect(tx - 1, ty + 2, tx, ty + 12, DGREY)
    v.ellipse(tx, ty + 13, 4, 1, DGREY)
    for sx in (tx - 13, tx + 13):
        v.ellipse(sx, ty + 5, 3, 1, RED)
        v.rect(sx, ty + 6, sx, ty + 14, DGREY)


REPAIR_THINGS = True    # (draft for the author) fuse box, fridge, sink, bin, lamps


def repair_things(v, x1, x2):
    """What the repair puzzle needs: a fuse box by the door, a fridge and a
    sink piled with dishes behind the counter, a bin with an empty can, two
    lamps hanging from the ceiling (they flicker: a view in the game)."""
    # fuse box under the shelf, a lightning sign on it
    v.rect(x1 + 22, 86, x1 + 32, 100, BLACK)
    v.rect(x1 + 23, 87, x1 + 31, 99, LGREY)
    v.line(x1 + 28, 89, x1 + 26, 93, YELLOW)
    v.line(x1 + 26, 93, x1 + 28, 93, YELLOW)
    v.line(x1 + 28, 93, x1 + 26, 97, YELLOW)
    # the fridge behind the counter, glass door, a pickle jar inside
    fx1, fx2 = x1 + 44, x1 + 58
    v.rect(fx1, 68, fx2, 103, BLACK)
    v.rect(fx1 + 1, 69, fx2 - 1, 103, WHITE)
    v.rect(fx1 + 3, 71, fx2 - 3, 100, LCYAN)
    for y in (79, 88):
        v.hline(fx1 + 3, fx2 - 3, y, LGREY)
    v.rect(fx1 + 5, 82, fx1 + 7, 87, GREEN)          # the pickle jar
    v.rect(fx1 + 9, 74, fx1 + 10, 78, RED)            # a can of Glurpo
    v.rect(fx1 + 4, 91, fx1 + 9, 95, YELLOW)          # cheese, probably
    v.vline(fx2 - 2, 76, 96, DGREY)                   # the handle
    v.px(fx2 + 1, 104, LCYAN)                         # a puddle: it leaks
    v.hline(fx2, fx2 + 3, 104, LCYAN)
    # the sink at the left end of the counter, a heap of dirty dishes
    sx1 = x1 + 40
    v.rect(sx1, 100, sx1 + 11, 103, LGREY)
    v.hline(sx1, sx1 + 11, 100, WHITE)
    v.vline(sx1 + 10, 92, 99, LGREY)                  # the tap
    v.hline(sx1 + 8, sx1 + 10, 92, LGREY)
    for i, (dx, dy, w) in enumerate(((1, 98, 7), (2, 96, 6), (0, 94, 7), (2, 92, 5), (1, 90, 6))):
        v.hline(sx1 + dx, sx1 + dx + w, dy, WHITE)
        v.hline(sx1 + dx, sx1 + dx + w, dy + 1, LGREY)
        v.px(sx1 + dx + 2 + i % 3, dy, BROWN)         # crusts
    # a bin by the counter with an empty can on top
    v.rect(x1 + 31, 114, x1 + 36, 124, BLACK)
    v.rect(x1 + 32, 115, x1 + 35, 123, DGREY)
    v.rect(x1 + 33, 112, x1 + 34, 114, RED)
    # two lamps hanging from the ceiling
    for lx in (x1 + 10, x1 + 84):
        v.vline(lx, WALL_TOP + 4, WALL_TOP + 8, BLACK)
        v.poly([(lx - 4, WALL_TOP + 12), (lx - 2, WALL_TOP + 9), (lx + 2, WALL_TOP + 9),
                (lx + 4, WALL_TOP + 12)], DGREY)
        v.hline(lx - 3, lx + 3, WALL_TOP + 13, YELLOW)


def draw(v):
    background(v)
    pod(v)
    interior(v)


def build(out_dir, preview_dir=None, num=8):
    pic = Picture()
    draw(pic.vis)
    for y in range(FLOOR2, 168):
        pic.pri.hline(0, 159, y, band(y))
    # Stanley walks on the floor inside the pod (y 116..138); the counter,
    # the table and the bin are solid
    pri = pic.pri
    pri.hline(PX1, PX2, 115, 0)                       # the back wall
    pri.hline(PX1, PX2, FRONT + 1, 0)                 # the cut edge in front
    pri.vline(PX1, 115, FRONT + 1, 0)
    pri.vline(PX2, 115, FRONT + 1, 0)
    pri.rect(PX1 + 37, 115, PX2, 125, 0)              # the counter's footprint
    pri.rect(PX1 + 12, 122, PX1 + 20, 125, 0)         # the table's foot
    pri.rect(PX1 + 31, 121, PX1 + 36, 124, 0)         # the bin
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    pic.save(f"{out_dir}/pic/{num}.agipic")
    if preview_dir:
        img = Layer(0)
        img.a[:] = pic.vis.a
        img.sprite(MURGLE_X, COUNTER2 + 2 - len(MURGLE_TOP), MURGLE_TOP, MURGLE)
        import stanley
        img.sprite(96, FRONT - 30, stanley.FRONT, stanley.UNIFORM)
        render(img.a, 4).save(f"{preview_dir}/shop.png")


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
