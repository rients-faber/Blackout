"""GGW 2 intro, drafts: Rients's block of flats at night, and a zoom on his
window (the author's idea: a small room seen from outside).

Pic 2: the block of flats. A teal four-storey block with cream ledges
under a big moon; a few windows lit, his on the third floor with him at
the desk; a lawn on the right (where the black ship will land), a path,
a street lamp, a bench, a bicycle; behind it a sleepy town: a church tower
and a windmill.

Pic 3: the zoom. His window fills the screen: teal wall, cream ledges, an
iron railing with a flower box in front; inside a small lamp-lit room:
the door at the back (the hunter comes in there), a bookshelf, the GGW
poster, the desk with the 1989 computer, a mug, a lamp, crumpled paper,
the bin. Rients sits at the desk in profile (rients.SIT_BIG).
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
import rients                                        # noqa: E402

WALL, LEDGE, LEDGE_LINE = CYAN, WHITE, LGREY


def night_sky(v, rnd, bottom):
    v.rect(0, 0, 159, bottom, BLUE)
    for _ in range(40):
        v.px(rnd.randint(0, 159), rnd.randint(0, bottom - 30), WHITE)


def paper_ball(v, x, y, big=False):
    rows = ([".kkk.", "kWWpk", "kWpWk", "kpWWk", ".kkk."] if big else
            [".kk.", "kWpk", "kpWk", ".kk."])
    v.sprite(x, y, rows, {"k": BLACK, "W": WHITE, "p": LGREY})


# --- pic 2: the block of flats ---------------------------------------------

def town(v, ground):
    """A sleepy town on the horizon: roofs, a church tower, a windmill."""
    c = BLACK
    x = 0
    rnd = random.Random(5)
    while x < 160:                                   # gabled roofs
        w = rnd.randint(8, 14)
        h = rnd.randint(8, 14)
        v.rect(x, ground - h, x + w, ground, c)
        v.poly([(x, ground - h), (x + w // 2, ground - h - 5), (x + w, ground - h)], c)
        x += w + 1
    v.rect(10, ground - 40, 18, ground, c)           # church tower and spire
    v.poly([(10, ground - 40), (14, ground - 58), (18, ground - 40)], c)
    v.vline(14, ground - 63, ground - 58, c)
    v.hline(12, 16, ground - 61, c)
    v.rect(13, ground - 34, 15, ground - 31, YELLOW)  # the clock
    mx, my = 140, ground - 22                         # windmill
    v.poly([(mx - 5, ground), (mx - 3, my), (mx + 3, my), (mx + 5, ground)], c)
    v.poly([(mx - 4, my), (mx, my - 5), (mx + 4, my)], c)
    for dx, dy in ((-12, -10), (12, 10), (-10, 12), (10, -12)):
        v.line(mx, my - 2, mx + dx, my - 2 + dy, c)
        v.line(mx + 1, my - 2, mx + dx + 1, my - 2 + dy, c)
    v.px(mx, ground - 8, YELLOW)


def flat_window(v, x, y, lit, w=9, h=11):
    v.rect(x - 1, y - 1, x + w + 1, y + h + 1, LEDGE)
    if lit:
        v.rect(x, y, x + w, y + h, YELLOW)
        v.rect(x, y, x + 1, y + h, BROWN)            # the inner jamb in shade
        v.rect(x, y, x + w, y + 2, LCYAN)            # a blind, half down
        v.hline(x, x + w, y + 1, LGREY)
    else:
        v.rect(x, y, x + w, y + h, BLUE)
        v.rect(x, y, x + w, y + 4, LGREY)            # blinds down
        v.hline(x, x + w, y + 2, DGREY)
    v.hline(x - 2, x + w + 2, y + h + 2, LEDGE_LINE)


def building(v, rnd, rients_home=True):
    x1, x2, top, bottom = 34, 104, 34, 140
    v.rect(x1 + 4, top - 10, x1 + 8, top, DGREY)      # roof: a chimney box,
    v.vline(x2 - 10, top - 18, top, LGREY)            # a tv aerial
    v.hline(x2 - 15, x2 - 5, top - 15, LGREY)
    v.hline(x2 - 13, x2 - 7, top - 12, LGREY)
    v.rect(x1, top, x2, bottom, WALL)
    v.rect(x1, top, x1 + 3, bottom, DGREY)           # shaded side
    floors = [top, top + 26, top + 52, top + 78, bottom]
    for fy in floors[:-1]:                           # cream ledges
        v.rect(x1 - 2, fy, x2 + 2, fy + 3, LEDGE)
        v.hline(x1 - 2, x2 + 2, fy + 3, LEDGE_LINE)
    v.rect(x1 - 2, top - 2, x2 + 2, top + 1, LEDGE)
    lit = set()          # v0.23: everybody is asleep, only his light is on
    for fi in range(4):
        fy = floors[fi] + 8
        for wi, wx in enumerate((x1 + 10, x1 + 30, x1 + 50)):
            if fi == 3 and wi == 1:
                continue                             # the front door
            flat_window(v, wx, fy, (fi, wi) in lit)
    # his window: second floor from the top, the middle one, bigger
    hx, hy = x1 + 28, floors[1] + 6
    v.rect(hx - 1, hy - 1, hx + 13, hy + 14, LEDGE)
    v.rect(hx, hy, hx + 12, hy + 13, YELLOW)
    v.rect(hx, hy, hx + 1, hy + 13, BROWN)
    if rients_home:
      v.sprite(hx + 3, hy + 3, ["..cccc.", ".CCCCCC", ".bss...", ".bbbb..",
                               "..WWW.k", "..WWWkk", "..ttt.k", "...t..."],
             {"c": BROWN, "C": DGREY, "s": LRED, "b": LGREY, "W": WHITE,
              "t": BROWN, "k": BLACK})               # tiny Rients at the desk
    v.rect(hx + 9, hy + 9, hx + 12, hy + 10, BROWN)  # the desk
    for x in range(hx - 1, hx + 14, 2):              # little iron railing
        v.vline(x, hy + 10, hy + 15, BLACK)
    v.hline(hx - 2, hx + 14, hy + 10, BLACK)
    v.hline(hx - 2, hx + 14, hy + 15, BLACK)
    v.rect(hx + 2, hy + 9, hx + 7, hy + 10, RED)     # the flower box
    v.px(hx + 3, hy + 8, LGREEN)
    v.px(hx + 6, hy + 8, LGREEN)
    # the front door with a lamp over it
    dx, dy = x1 + 30, floors[3] + 8
    v.rect(dx - 1, dy - 1, dx + 11, bottom, LEDGE)
    v.rect(dx, dy, dx + 10, bottom, BROWN)
    for yy in range(dy + 2, bottom - 2, 3):
        v.hline(dx + 2, dx + 8, yy, YELLOW)
    v.px(dx + 9, dy + 16, YELLOW)
    v.rect(dx + 4, dy - 5, dx + 6, dy - 3, YELLOW)
    return x1, x2, bottom


def draw_outside(v, rients_home=True):
    rnd = random.Random(3)
    ground = 128
    night_sky(v, rnd, ground)
    v.ellipse(130, 22, 9, 7, YELLOW)                 # the moon
    v.ellipse(131, 22, 8, 6, WHITE)
    v.px(128, 20, LGREY)
    v.px(133, 24, LGREY)
    town(v, ground)
    v.rect(0, ground, 159, 167, GREEN)               # lawn
    for _ in range(60):
        v.px(rnd.randint(0, 159), rnd.randint(ground + 1, 155), LGREEN)
    x1, x2, bottom = building(v, rnd, rients_home)
    v.rect(0, 156, 159, 167, DGREY)                  # the street
    v.hline(0, 159, 156, LGREY)
    v.poly([(x1 + 30, bottom), (x1 + 40, bottom), (x1 + 44, 156), (x1 + 26, 156)], LGREY)
    for x in range(0, x1 - 2, 7):                    # a low hedge
        v.ellipse(x + 3, bottom - 2, 4, 3, BLACK)
        v.ellipse(x + 3, bottom - 2, 3, 2, GREEN)
    v.rect(126, 120, 127, 156, BLACK)                # street lamp
    v.rect(124, 117, 129, 120, BLACK)
    v.rect(125, 118, 128, 119, YELLOW)
    v.rect(136, 146, 154, 147, BROWN)                # bench
    v.rect(136, 141, 154, 142, BROWN)
    for x in (137, 153):
        v.vline(x, 141, 151, BLACK)
    bx, by = 12, 150                                 # a bicycle, Dutch style
    for cx in (bx, bx + 12):
        v.ellipse(cx, by, 4, 3, BLACK)
        v.ellipse(cx, by, 3, 2, GREEN)
    v.line(bx, by, bx + 6, by - 4, RED)
    v.line(bx + 6, by - 4, bx + 12, by, RED)
    v.line(bx + 4, by - 5, bx + 9, by - 5, RED)
    v.line(bx + 12, by, bx + 11, by - 7, RED)
    v.hline(bx + 9, bx + 12, by - 7, BLACK)


# --- Vex Malloc's ship landing on the lawn (an animated object later) ----

def vex_ship(v, x, y, landed, flicker=0):
    """The black arrowhead seen from the side, nose to the left, small (the
    flat's scale); (x, y) is the bottom of its belly at the nose end.
    Not landed: legs tucked in, landing lights shining down onto the lawn.
    Landed: on its legs, the hatch open, a red glow inside."""
    def P(dx, dy):
        return (x + dx, y - round(dy * 1.5))
    v.poly([P(0, 5), P(14, 10), P(34, 11), P(40, 7), P(40, 0), P(12, 0)], DGREY)
    v.poly([P(0, 5), P(12, 0), P(40, 0), P(40, 3), P(10, 3)], BLACK)
    v.line(*P(0, 5), *P(14, 10), LGREY)
    v.line(*P(14, 10), *P(34, 11), LGREY)
    v.poly([P(16, 10), P(20, 14), P(28, 14), P(30, 11)], BLUE)
    v.line(*P(20, 14), *P(28, 14), LCYAN)              # the canopy
    v.poly([P(30, 11), P(38, 19), P(41, 19), P(40, 7)], BLACK)
    v.line(*P(38, 19), *P(41, 19), DGREY)              # the tail fin
    v.line(*P(41, 19), *P(40, 7), DGREY)
    v.px(*P(0, 5), LRED)
    v.px(*P(41, 19), LRED)
    v.rect(x + 41, y - 9, x + 42, y - 3, RED)          # engine
    if landed:
        for lx in (x + 8, x + 34):                      # landing legs
            v.line(lx, y + 1, lx - 2, y + 6, LGREY)
            v.hline(lx - 4, lx, y + 6, LGREY)
        v.rect(x + 20, y - 10, x + 25, y - 1, LRED)    # the open hatch
        v.rect(x + 21, y - 9, x + 24, y - 1, RED)
        v.line(x + 20, y, x + 15, y + 6, LGREY)        # the ramp
        v.line(x + 25, y, x + 20, y + 6, LGREY)
        v.line(x + 15, y + 6, x + 20, y + 6, LGREY)
    else:
        for lx in (x + 8, x + 32):                      # landing lights
            for i in range(1, 22):
                for dx in range(-i // 3, i // 3 + 1):
                    if (lx + dx + y + i + flicker) % 2 == 0 and (flicker < 2 or i < 16):
                        v.px(lx + dx, y + i, YELLOW)


# --- pic 3: zoom on his window ---------------------------------------------

def draw_window(v, chair_back=True, door_open=False, empty=False, chair_right=False):
    rnd = random.Random(4)
    v.rect(0, 0, 159, 167, WALL)                     # the facade
    v.rect(0, 0, 159, 7, LEDGE)                      # ledges above and below
    v.hline(0, 159, 5, LEDGE_LINE)
    v.hline(0, 159, 7, LEDGE_LINE)
    v.rect(0, 150, 159, 158, LEDGE)
    v.hline(0, 159, 152, LEDGE_LINE)
    v.hline(0, 159, 158, LEDGE_LINE)
    for x, y in ((8, 140), (16, 143), (140, 22), (148, 25), (132, 141)):
        v.rect(x, y, x + 5, y + 1, BLUE)              # a few loose bricks
    wx1, wy1, wx2, wy2 = 18, 18, 142, 136             # the window opening
    v.rect(wx1 - 3, wy1 - 3, wx2 + 3, wy2 + 3, LEDGE)
    v.hline(wx1 - 3, wx2 + 3, wy2 + 3, LEDGE_LINE)
    # inside: the lamp-lit room
    floor = 120
    v.rect(wx1, wy1, wx2, floor, YELLOW)              # back wall
    v.rect(wx1, wy1, wx1 + 5, wy2, BROWN)             # side wall in shade
    v.rect(wx1, floor + 1, wx2, wy2, BROWN)           # floor boards
    for y in range(floor + 4, wy2, 4):
        v.hline(wx1, wx2, y, BLACK)
    v.hline(wx1, wx2, floor, BLACK)
    v.rect(wx1, floor - 3, wx2, floor - 1, WHITE)     # skirting
    # the door (the hunter comes in here)
    v.rect(30, 56, 56, floor - 1, BLACK)
    v.rect(32, 58, 54, floor - 1, BROWN)
    v.frame(35, 62, 51, 84, BLACK)
    v.frame(35, 89, 51, floor - 4, BLACK)
    v.rect(51, 88, 52, 89, YELLOW)
    if door_open:      # a dark hall behind, the door swung against the wall
        v.rect(32, 58, 54, floor - 1, BLACK)
        v.rect(33, 59, 53, floor - 1, DGREY)
        v.rect(33, 59, 53, 64, BLACK)
        v.poly([(54, 56), (62, 50), (62, floor + 4), (54, floor - 1)], BROWN)
        v.line(54, 56, 62, 50, BLACK)
        v.line(62, 50, 62, floor + 4, BLACK)
        v.line(62, floor + 4, 54, floor - 1, BLACK)
        v.px(60, 88, YELLOW)
    # the GGW poster
    v.rect(62, 30, 80, 66, BLACK)
    for _ in range(8):
        v.px(rnd.randint(63, 79), rnd.randint(31, 48), WHITE)
    text(v, 65, 32, "GGW", YELLOW)
    from stanley import FRONT, UNIFORM
    v.sprite(66, 39, FRONT[:24], UNIFORM)
    v.rect(63, 64, 79, 65, MAGENTA)
    # a bookshelf on the right
    v.rect(122, 36, 140, floor - 1, BLACK)
    v.rect(123, 37, 139, floor - 1, BROWN)
    for sy in (37, 58, 79, 100):
        x = 125
        while x < 138:
            h = rnd.randint(12, 17)
            v.rect(x, sy + 19 - h, x + 1, sy + 19,
                   rnd.choice((RED, BLUE, GREEN, CYAN, MAGENTA, LRED)))
            x += 3
        v.hline(123, 139, sy + 20, BLACK)
    # the desk, his chair, the computer
    dtop = 96
    v.rect(92, dtop, 120, dtop + 3, BROWN)            # desk top
    v.frame(92, dtop, 120, dtop + 3, BLACK)
    v.rect(114, dtop + 4, 118, floor + 6, BROWN)      # drawer block
    v.frame(114, dtop + 4, 118, floor + 6, BLACK)
    v.rect(94, dtop + 4, 95, floor + 6, BLACK)        # a leg
    v.rect(100, 74, 118, 95, BLACK)                   # the monitor, side-on
    v.rect(101, 75, 117, 94, LGREY)
    v.rect(99, 77, 101, 92, BLUE)                     # its screen glows left
    v.vline(98, 78, 91, LCYAN)
    v.rect(104, 92, 114, 95, DGREY)
    v.rect(93, 94, 99, 95, BLACK)                    # keyboard
    v.rect(116, 89, 119, 95, BLACK)                   # mug
    v.rect(117, 90, 118, 95, WHITE)
    v.line(108, 74, 112, 62, BLACK)                   # desk lamp
    v.poly([(102, 60), (112, 60), (110, 65), (104, 65)], DGREY)
    v.hline(104, 110, 65, WHITE)
    for x, y in ((112, 92), (119, 83)):
        paper_ball(v, x, y)
    # the chair: a tall back right behind him, a seat, a foot
    if empty:          # knocked over in the struggle, his cap on the floor
        v.poly([(72, floor - 1), (98, floor - 6), (99, floor - 2), (73, floor + 3)], BLACK)
        v.poly([(73, floor), (97, floor - 5), (98, floor - 3), (74, floor + 2)], DGREY)
        v.line(74, floor, 97, floor - 5, LGREY)                 # the chair back
        v.rect(96, floor - 18, 100, floor - 5, BLACK)          # its seat, on end
        v.rect(97, floor - 17, 99, floor - 6, DGREY)
        v.line(86, floor - 1, 90, floor + 9, BLACK)            # the foot
        v.sprite(93, 90, ["..kkkkkk..", ".kcccccck.", "kcccccccck", "kCCCCCCCCCk",
                           ".kkkkkkkkkk"],
                 {"c": BROWN, "C": DGREY, "k": BLACK})          # his cap, left behind
    else:
        if chair_back:
            v.rect(77, 74, 80, 105, BLACK)
            v.rect(78, 75, 79, 104, DGREY)
        if chair_right:      # spun round: the back now on his right
            v.rect(94, 74, 97, 105, BLACK)
            v.rect(95, 75, 96, 104, DGREY)
        v.rect(77, 103, 96, 105, BLACK)
        v.vline(87, 106, floor + 4, BLACK)
        v.hline(79, 95, floor + 5, BLACK)
    # the bin and paper on the floor
    v.rect(22, 104, 30, floor + 6, BLACK)
    v.rect(23, 105, 29, floor + 5, DGREY)
    for x, y in ((21, 100), (25, 98), (58, floor + 4), (88, floor + 7),
                 (102, floor + 2)):
        paper_ball(v, x, y, big=(x % 2 == 1))
    # curtains, in front of the window edges
    for cx in (wx1, wx2 - 9):
        v.rect(cx, wy1, cx + 9, wy2, RED)
        for x in range(cx + 1, cx + 9, 3):
            v.vline(x, wy1, wy2, LRED)
        v.frame(cx, wy1, cx + 9, wy2, BLACK)
    # the iron railing and the flower box in front of it all
    ry1, ry2 = 112, 140
    v.rect(wx1 - 6, ry1, wx2 + 6, ry1 + 1, BLACK)
    v.rect(wx1 - 6, ry2 - 1, wx2 + 6, ry2, BLACK)
    for x in range(wx1 - 6, wx2 + 7, 6):
        v.vline(x, ry1, ry2, BLACK)
    v.hline(wx1 - 6, wx2 + 6, ry2 - 8, BLACK)         # a middle rail
    v.rect(108, 104, 132, 111, RED)                   # flower box
    v.frame(108, 104, 132, 111, BLACK)
    for x in range(110, 131, 4):                      # trailing plant
        v.ellipse(x, 102, 2, 2, GREEN)
        v.px(x, 101, LGREEN)
        v.vline(x + 1, 111, 111 + (x * 7) % 9, GREEN)
        v.px(x + 1, 112 + (x * 7) % 9, LGREEN)


def vex_big(v, x, bottom, stride=0):
    """Vex Malloc at the scale of the zoomed room (about 60 rows tall),
    striding in from the left, one gloved hand reaching out."""
    t = bottom - 60
    v.poly([(x + 6, t + 13), (x + 14, t + 13), (x + 13, t + 46), (x, t + 50),
            (x + 2, t + 30)], BLACK)                       # the long coat
    v.line(x + 2, t + 30, x, t + 50, DGREY)
    v.line(x + 6, t + 14, x + 2, t + 30, DGREY)
    v.rect(x + 7, t + 13, x + 15, t + 32, BLACK)           # chest armour
    v.line(x + 13, t + 15, x + 13, t + 30, DGREY)
    v.hline(x + 6, x + 15, t + 30, LGREY)                  # belt
    v.px(x + 12, t + 30, YELLOW)
    legs = ((x + 5, True), (x + 15, False)) if not stride else ((x + 8, True), (x + 12, False))
    for (fx, back) in legs:                                # striding legs
        hip = x + 10
        v.line(hip, t + 44, fx, t + 56, BLACK)
        v.line(hip + 1, t + 44, fx + 1, t + 56, BLACK)
        v.line(hip + 2, t + 44, fx + 2, t + 56, DGREY if not back else BLACK)
        v.rect(fx - 1, t + 56, fx + 4, t + 59, BLACK)
        v.hline(fx - 1, fx + 4, t + 56, DGREY)
    v.rect(x + 8, t + 32, x + 13, t + 44, BLACK)           # hips
    v.rect(x + 9, t + 11, x + 12, t + 13, BLACK)           # neck
    v.ellipse(x + 10, t + 6, 4, 6, BLACK)                  # helmet
    v.ellipse(x + 10, t + 6, 3, 5, DGREY)
    v.hline(x + 8, x + 10, t + 1, LGREY)
    v.rect(x + 12, t + 4, x + 15, t + 9, BLACK)            # face plate
    v.rect(x + 12, t + 5, x + 15, t + 6, LRED)             # visor
    v.line(x + 14, t + 15, x + 22, t + 22, BLACK)          # reaching arm
    v.line(x + 14, t + 16, x + 22, t + 23, BLACK)
    v.line(x + 13, t + 17, x + 21, t + 24, DGREY)
    v.rect(x + 22, t + 21, x + 25, t + 24, DGREY)          # glove
    v.px(x + 25, t + 21, BLACK)
    v.px(x + 25, t + 24, BLACK)


SCREEN_FONT = {
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    ">": ["10000", "01000", "00100", "00010", "00100", "01000", "10000"],
}


def big_text(v, x, y, s, c):
    from title import FONT
    for ch in s:
        g = SCREEN_FONT.get(ch) or FONT[ch]
        for j, row in enumerate(g):
            for i, bit in enumerate(row):
                if bit == "1":
                    v.px(x + i, y + j, c)
        x += len(g[0]) + 1
    return x


def draw_screen(v):
    """Pic 5: the empty room's last shot, the computer screen up close:
    GALAXY GONE WRONG 2, CHAPTER 1, and the cursor blinking alone."""
    v.rect(0, 0, 159, 167, BROWN)                          # the desk behind
    v.rect(10, 6, 149, 150, BLACK)                         # the beige monitor
    v.rect(12, 8, 147, 148, LGREY)
    v.hline(12, 147, 8, WHITE)
    v.rect(22, 18, 137, 128, BLACK)
    v.rect(25, 21, 134, 125, BLUE)
    big_text(v, 32, 30, "GALAXY GONE", WHITE)
    big_text(v, 32, 42, "WRONG 2", WHITE)
    big_text(v, 32, 60, "CHAPTER 1", LCYAN)
    x = big_text(v, 32, 78, "> ", WHITE)
    v.rect(x, 78, x + 4, 84, WHITE)                        # the cursor (blinks)
    v.rect(118, 136, 140, 140, DGREY)                      # the switch, a led
    v.rect(26, 136, 28, 138, LGREEN)
    v.rect(0, 151, 159, 167, DGREY)                        # keyboard edge
    for x in range(4, 156, 8):
        v.rect(x, 154, x + 6, 160, LGREY)
        v.hline(x, x + 6, 160, BLACK)


def front_priority(pic, keep):
    """Give priority 15 to the pixels of keep (x, y) -> bool."""
    a = pic.vis.a
    for y in range(168):
        for x in range(160):
            if keep(x, y, a[y, x]):
                pic.pri.px(x, y, 15)


def railing(x, y, c):
    """The railing and flower box in front of the window (pics 5, 15, 25)."""
    if 112 <= y <= 140 and c in (BLACK, RED, GREEN, LGREEN):
        return True
    return 100 <= y < 112 and 108 <= x <= 132 and c in (RED, GREEN, LGREEN, BLACK)


def lamp_bench(x, y, c):
    """The street lamp and the bench in front of the landed ship (pic 4)."""
    if c not in (BROWN, BLACK, YELLOW):
        return False
    return (124 <= x <= 129 and 117 <= y < 121) or (126 <= x <= 127 and 117 <= y <= 156) or \
        (136 <= x <= 154 and 141 <= y <= 151)


GAME_PICS = (
    (4, draw_outside, {}, lamp_bench),
    (14, draw_outside, dict(rients_home=False), lamp_bench),
    (5, draw_window, {}, railing),
    (15, draw_window, dict(chair_back=False, door_open=True, chair_right=True), railing),
    (125, draw_window, dict(chair_back=False, door_open=True, empty=True), railing),
    (6, draw_screen, {}, None),
)


def build(out_dir, preview_dir=None):
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    for num, fn, kw, front in GAME_PICS:
        pic = Picture()
        fn(pic.vis, **kw)
        if front:
            front_priority(pic, front)
        pic.save(f"{out_dir}/pic/{num}.agipic")
    for num, fn in ((2, draw_outside), (3, draw_window), (5, draw_screen)):
        pic = Picture()
        fn(pic.vis)
        if preview_dir:
            img = Layer(0)
            img.a[:] = pic.vis.a
            if num == 3:      # Rients at his desk, behind the railing
                img.sprite(76, 76, rients.SIT_BIG, rients.CMAP)
                again = Picture()
                draw_window(again.vis)
                rail = again.vis.a
                for y in range(104, 141):           # railing and box in front
                    for x in range(160):
                        if rail[y, x] in (BLACK, RED, GREEN, LGREEN) and y >= 112 or (y < 112 and 108 <= x <= 132 and rail[y, x] in (RED, GREEN, LGREEN, BLACK) and y >= 100):
                            img.a[y, x] = rail[y, x]
            render(img.a, 4).save(f"{preview_dir}/flat{num}.png")
            if num == 3:      # the abduction: Vex comes in; then the empty room
                for k in (1, 2):
                    p3 = Picture()
                    draw_window(p3.vis, chair_back=False, door_open=True, empty=(k == 2))
                    img = Layer(0)
                    img.a[:] = p3.vis.a
                    if k == 1:
                        sc = rients.SIT_BIG_SCARED
                        img.sprite(74, 76 + len(rients.SIT_BIG) - len(sc), sc, rients.CMAP)
                        img.rect(94, 74, 97, 105, BLACK)         # chair back, turned
                        img.rect(95, 75, 96, 104, DGREY)
                        vex_big(img, 46, 120)
                    rail = p3.vis.a
                    for y in range(100, 141):
                        for x in range(160):
                            if y >= 112 and rail[y, x] in (BLACK, RED, GREEN, LGREEN):
                                img.a[y, x] = rail[y, x]
                            elif 100 <= y < 112 and 108 <= x <= 132 and rail[y, x] in (RED, GREEN, LGREEN, BLACK):
                                img.a[y, x] = rail[y, x]
                    render(img.a, 4).save(f"{preview_dir}/abduct{k}.png")
            if num == 2:      # the landing, two moments
                for k, (y, landed) in enumerate(((108, False), (131, True)), 1):
                    img = Layer(0)
                    img.a[:] = pic.vis.a
                    vex_ship(img, 112, y, landed)
                    if landed:   # the lamp and the bench stay in front
                        a = pic.vis.a
                        for yy in range(117, 156):
                            for xx in range(124, 155):
                                front = ((124 <= xx <= 129 and yy < 121) or
                                         (126 <= xx <= 127) or yy >= 141)
                                if front and a[yy, xx] in (BROWN, BLACK, YELLOW):
                                    img.a[yy, xx] = a[yy, xx]
                    render(img.a, 4).save(f"{preview_dir}/landing{k}.png")


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
