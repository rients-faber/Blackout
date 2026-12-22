"""GGW 2: the moon Fuzzbol and Grabbz's GRABBARIUM (first playable version).

After the author's reference picture: a toxic green world under a huge
glowing moon, black rock spires, green fog, glowing pools. Grabbz's
"collection" is really a prison, dug into a mountain.

Pictures:
 25  Fuzzbol from space (the long journey)
 26  the landing place among the spires (the Rust in Peace, small)
 27  the gate of the Grabbarium (guards, laser fence; the supply road right)
 28  the supply yard: crates on hover carts float into a tunnel, a loader
 29  inside: the unloading bay (the crate, a door left, the cave door right)
 30  the keepers' locker room (locker 7, the vent above the lockers)
 31  the great cave: tiers of cages, Rients's cage, the lift to the control
     room high above; 131 the same with every cage open
 32  the keepers' office: the chief keeper asleep, Nibbles, the keycard hook
 33  the control room: two buttons far apart (the two-keeper rule)
Views:
 38  Plum walking (4 loops, so he turns by himself)
 39  Stanley in a keeper's uniform (4 loops)
 40  a Grabbarium guard (2 loops walking, 1 zapping)
 41  the loader robot (2 loops)
 42  a crate on a hover cart (0 shut, 1 open)
 44  the chief keeper asleep at his desk (snoring)
 45  Nibbles, the guard beast (0 awake, growling; 1 eating; 2 asleep)
 46  the keycard on its hook
 47  the control panel lights (0 off, 1 flashing)
 48  the Rust in Peace in flight, small (2 cels)
 49  Rients walking (4 loops)
 50  freed aliens running (4 kinds, 2 loops each: right, left)
"""

import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402
from city import text                                # noqa: E402
from flight import stars                             # noqa: E402

TRANS = 16


def _layer():
    lay = Layer(0)
    lay.a = lay.a.astype("int16")
    lay.a[:] = TRANS
    return lay


def stamp_layer(pic, lay, pri):
    """Copy a layer's drawn pixels into a picture with one priority."""
    for y in range(168):
        for x in range(160):
            if lay.a[y, x] != TRANS:
                pic.vis.px(x, y, int(lay.a[y, x]))
                if pri is not None:
                    pic.pri.px(x, y, pri)


def banded(pic):
    for y in range(168):
        pic.pri.hline(0, 159, y, band(y))


# --- the Fuzzbol outdoors -------------------------------------------------------

def green_sky(v, hor, rnd, moon=(110, 30, 16)):
    for y in range(0, hor + 1):
        for x in range(160):
            if y < 18:
                c = BLACK if (x + y) % 3 else GREEN
            elif y < 40:
                c = GREEN if (x + y) % 2 else BLACK
            elif y < hor - 16:
                c = GREEN
            else:
                c = GREEN if (x + y) % 2 else LGREEN
            v.px(x, y, c)
    mx, my, r = moon
    for k, c in ((r + 6, LGREEN), (r + 3, YELLOW)):           # the glow
        for y in range(my - k, my + k + 1):
            for x in range(mx - k, mx + k + 1):
                if ((x - mx) / 0.55) ** 2 + (y - my) ** 2 < k * k and (x + y) % 2 == 0:
                    if 0 <= x < 160 and 0 <= y < 168:
                        v.px(x, y, c)
    v.ellipse(mx, my, round(r * 0.55), r, YELLOW)
    v.ellipse(mx - 2, my - 3, round(r * 0.3), r // 2, WHITE)
    for dx, dy in ((3, 4), (-3, 6), (5, -5)):
        v.px(mx + dx, my + dy, LGREEN)
    for _ in range(18):                                         # green sparks
        x, y = rnd.randint(0, 159), rnd.randint(4, hor - 20)
        if v.a[y, x] in (GREEN, BLACK):
            v.px(x, y, LGREEN)
    for y0 in (hor - 30, hor - 12):                             # fog bands
        for x in range(0, 160):
            for y in range(y0, y0 + 3):
                if (x * 3 + y) % 5 == 0:
                    v.px(x, y, LGREEN)


def spire(v, x, top, base, w, c=BLACK, rim=DGREY, lean=0):
    pts = [(x - w, base), (x - w // 2 + lean // 2, (top + base) // 2),
           (x - 1 + lean, top + 6), (x + lean, top), (x + 1 + lean, top + 6),
           (x + w // 3 + lean // 2, (top + base) // 2), (x + w, base)]
    v.poly(pts, c)
    v.line(x + lean, top, x + w // 3 + lean // 2, (top + base) // 2, rim)
    v.line(x + w // 3 + lean // 2, (top + base) // 2, x + w, base, rim)
    for k in range(3):                                          # cracks
        y = top + (base - top) * (k + 1) // 4
        v.px(x + (lean * (base - y)) // max(1, base - top), y, DGREY)


def wet_ground(v, hor, rnd, pools=()):
    for y in range(hor, 168):
        for x in range(160):
            v.px(x, y, DGREY if (x * 7 + y * 5) % 19 else GREEN)
    for cx, cy, rx in pools:                                    # glowing pools
        v.ellipse(cx, cy, rx, max(1, rx // 4), GREEN)
        v.ellipse(cx, cy, rx - 2, max(1, rx // 5), LGREEN)
        v.hline(cx - rx // 2, cx, cy, WHITE)
    for _ in range(26):                                         # rocks
        x, y = rnd.randint(0, 155), rnd.randint(hor + 4, 164)
        r = rnd.randint(1, 3)
        v.ellipse(x, y, r + 1, r, BLACK)
        v.px(x - 1, y - r, LGREEN)


def draw_space(v):
    rnd = random.Random(25)
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd, 120)
    cx, cy, r = 78, 92, 62                                      # Fuzzbol
    rx = r * 0.55
    for y in range(cy - r, cy + r + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            u, w = (x - cx) / rx, (y - cy) / r
            d = u * u + w * w
            if d > 1 or not (0 <= x < 160 and 0 <= y < 168):
                continue
            light = u * 0.6 - w * 0.5 + math.sqrt(1 - d) * 0.4
            c = LGREEN if light > 0.45 else GREEN if light > 0.0 else (GREEN if (x + y) % 2 else BLACK)
            if ((x * 7 + y * 11) % 37 < 3 or (x * 3 + y * 5) % 29 == 0) and light > -0.2:
                c = DGREY                                       # spire forests
            v.px(x, y, c)
    for a in range(0, 360, 2):
        t = math.radians(a)
        x, y = cx + (rx + 1) * math.cos(t), cy + (r + 1) * math.sin(t)
        if 0 <= x < 160 and 0 <= y < 168 and (a < 120 or a > 300):
            v.px(int(x), int(y), LGREEN)
    v.ellipse(140, 20, 6, 11, YELLOW)                           # its sun-moon
    v.ellipse(139, 18, 3, 6, WHITE)


def rip_small(v, x0, foot, k=2):
    """The Rust in Peace at half size, for the landing place."""
    from ploxx_rooms import rip_full
    lay = _layer()
    rip_full(lay)
    for y in range(60, 145):
        for x in range(10, 145):
            c = lay.a[y, x]
            if c != TRANS and x % k == 0 and y % k == 0:
                v.px(x0 + (x - 10) // k, foot - (142 - y) // k, int(c))


def draw_landing(v):
    rnd = random.Random(26)
    hor = 104
    green_sky(v, hor, rnd, moon=(112, 30, 18))
    for x, top, w, lean in ((14, 20, 9, 2), (40, 44, 6, -1), (64, 60, 4, 0),
                            (92, 50, 5, 1), (124, 36, 8, -2), (150, 54, 6, 0)):
        spire(v, x, top, hor + 4, w, lean=lean)
    wet_ground(v, hor, rnd, pools=((40, 140, 14), (118, 156, 10)))
    rip_small(v, 76, 132)


def landing_pic():
    pic = Picture()
    draw_landing(pic.vis)
    banded(pic)
    pic.pri.hline(0, 159, 110, 0)
    pic.pri.rect(78, 128, 142, 132, 0)                         # the ship's feet
    return pic


def gate_building(v):
    """The Grabbarium seen from outside: a fortress dug into a black
    mountain, a huge round gate, searchlight towers, a laser fence."""
    v.poly([(20, 104), (40, 40), (60, 30), (100, 24), (128, 36), (148, 104)], BLACK)
    v.poly([(40, 40), (60, 30), (100, 24), (104, 30), (66, 36)], DGREY)
    v.rect(54, 60, 114, 104, DGREY)                            # the wall
    for y in range(64, 104, 6):
        v.hline(54, 114, y, BLACK)
    v.rect(52, 56, 116, 60, LGREY)
    v.rect(46, 50, 56, 104, DGREY)                             # towers
    v.rect(112, 50, 122, 104, DGREY)
    for x in (46, 112):
        v.rect(x - 1, 46, x + 11, 50, LGREY)
        v.rect(x + 3, 40, x + 7, 46, BLACK)
        v.px(x + 5, 42, YELLOW)
    v.ellipse(84, 96, 16, 22, BLACK)                           # the round gate
    v.ellipse(84, 96, 14, 20, LGREY)
    for dx in range(-12, 14, 4):
        v.vline(84 + dx, 78, 104, DGREY)
    v.hline(70, 98, 90, DGREY)
    v.rect(62, 62, 106, 70, BLACK)                             # the sign
    text(v, 64, 64, "GRABBARIUM", LGREEN)
    # searchlight beams
    for x0, x1 in ((51, 20), (117, 150)):
        for k in range(26):
            t = k / 25
            x = round(x0 + (x1 - x0) * t)
            y = round(42 + 60 * t)
            if 0 <= x < 160 and v.a[y, x] in (GREEN, LGREEN, BLACK):
                v.px(x, y, YELLOW if k % 3 else WHITE)


def draw_gate(v):
    rnd = random.Random(27)
    hor = 104
    green_sky(v, hor, rnd, moon=(24, 26, 14))
    for x, top, w in ((8, 54, 5), (150, 46, 6)):
        spire(v, x, top, hor + 4, w)
    gate_building(v)
    wet_ground(v, hor, rnd, pools=((20, 150, 10),))
    # the road: from the gate down, and a branch off to the right
    v.poly([(72, 104), (96, 104), (110, 167), (60, 167)], DGREY)
    v.poly([(100, 128), (159, 122), (159, 134), (104, 140)], DGREY)
    for y in range(108, 167, 8):
        v.px(84 + (y - 104) // 12, y, YELLOW)
    text(v, 128, 114, "SUPPLY", LGREEN)
    v.hline(126, 151, 120, LGREEN)
    v.px(151, 119, LGREEN)
    v.px(151, 121, LGREEN)
    # the laser fence across the gate's forecourt
    for x in range(30, 140, 2):
        v.px(x, 118, LRED)
    for x in (30, 60, 108, 138):
        v.rect(x - 1, 112, x + 1, 120, LGREY)
        v.px(x, 111, LRED)


def gate_pic():
    pic = Picture()
    draw_gate(pic.vis)
    banded(pic)
    pic.pri.hline(0, 159, 121, 0)
    return pic


def draw_yard(v):
    """The supply yard: hover carts with crates float into a tunnel."""
    rnd = random.Random(28)
    hor = 100
    green_sky(v, hor, rnd, moon=(136, 22, 12))
    v.poly([(0, 30), (30, 20), (70, 34), (100, 26), (120, 100), (0, 100)], BLACK)  # the mountain
    v.poly([(0, 30), (30, 20), (40, 26), (8, 36)], DGREY)
    v.rect(10, 60, 52, 100, BLACK)                             # the tunnel mouth
    v.ellipse(31, 60, 21, 12, BLACK)
    v.ellipse(31, 60, 19, 10, DGREY)
    v.rect(12, 60, 50, 100, DGREY)
    v.rect(16, 64, 46, 100, BLACK)
    v.ellipse(31, 64, 15, 8, BLACK)
    for x in range(14, 50, 4):                                 # warning stripes
        v.rect(x, 56, x + 1, 58, YELLOW)
    v.rect(16, 46, 46, 52, DGREY)
    text(v, 18, 47, "SUPPLY", LGREEN)
    for x in (12, 50):                                         # green lamps
        v.ellipse(x, 66, 1, 2, LGREEN)
    wet_ground(v, hor, rnd, pools=((132, 150, 10),))
    # the hover track: a glowing strip from the right into the tunnel
    for y in range(124, 130):
        v.hline(30, 159, y, BLACK if y in (124, 129) else DGREY)
    for x in range(30, 160, 6):
        v.rect(x, 126, x + 2, 127, LGREEN)
    v.poly([(16, 100), (46, 100), (60, 124), (30, 124)], DGREY)
    # stacks of crates waiting on the right
    for x, y in ((120, 104), (132, 104), (126, 92), (144, 108), (144, 96)):
        v.rect(x, y, x + 11, y + 11, BROWN)
        v.frame(x, y, x + 11, y + 11, BLACK)
        v.line(x, y, x + 11, y + 11, BLACK)
        v.line(x + 11, y, x, y + 11, BLACK)
    v.rect(118, 116, 158, 118, DGREY)


def yard_pic():
    pic = Picture()
    draw_yard(pic.vis)
    banded(pic)
    pic.pri.hline(0, 159, 131, 0)                               # behind the track
    pic.pri.vline(56, 100, 127, 0)
    return pic


def metal_room(v, top=8, floor=118, wall=DGREY, panel=BLACK):
    v.rect(0, 0, 159, 167, BLACK)
    v.rect(0, top, 159, floor, wall)
    for x in range(0, 160, 16):
        v.vline(x, top, floor, panel)
    for y in range(top + 10, floor, 22):
        v.hline(0, 159, y, panel)
    for x in range(8, 160, 32):                                # green lights
        v.rect(x, top + 2, x + 6, top + 4, LGREEN)
    for y in range(floor + 1, 168):
        for x in range(160):
            v.px(x, y, LGREY if ((x // 10) + (y // 6)) % 2 else DGREY)
    v.hline(0, 159, floor, LGREEN)


def draw_bay(v):
    metal_room(v)
    v.rect(0, 40, 22, 118, BLACK)                              # the tunnel door, shut
    for y in range(44, 118, 6):
        v.hline(2, 20, y, DGREY)
    v.rect(26, 60, 40, 118, BLACK)                             # door to the lockers
    v.rect(27, 61, 39, 118, LGREY)
    v.rect(28, 50, 40, 56, BLACK)
    text(v, 28, 51, "KEEP", LGREEN)
    v.rect(118, 40, 159, 118, BLACK)                           # the big cave door
    v.rect(120, 42, 159, 118, DGREY)
    for x in range(124, 160, 6):
        v.vline(x, 44, 116, BLACK)
    v.rect(122, 30, 158, 37, BLACK)
    text(v, 124, 31, "CAVE  A", YELLOW)
    for x, y in ((56, 94), (68, 94), (62, 82), (92, 96)):     # stacked crates
        v.rect(x, y, x + 11, y + 11, BROWN)
        v.frame(x, y, x + 11, y + 11, BLACK)
        v.line(x, y, x + 11, y + 11, BLACK)
        v.line(x + 11, y, x, y + 11, BLACK)
    v.rect(50, 106, 108, 110, DGREY)                           # the conveyor
    v.hline(50, 108, 106, LGREEN)


def bay_pic():
    pic = Picture()
    draw_bay(pic.vis)
    banded(pic)
    pic.pri.hline(0, 159, 121, 0)
    return pic


def draw_lockers(v):
    metal_room(v, wall=LGREY, panel=DGREY)
    v.rect(2, 20, 159, 24, DGREY)                              # the vent shaft
    v.rect(120, 22, 134, 30, BLACK)                            # its grille, open
    v.frame(120, 22, 134, 30, LGREY)
    for i, x in enumerate(range(20, 132, 16)):                # a row of lockers
        v.rect(x, 36, x + 14, 118, LGREEN if i % 2 else GREEN)
        v.frame(x, 36, x + 14, 118, BLACK)
        for y in (44, 48, 52):
            v.hline(x + 4, x + 10, y, BLACK)
        text(v, x + 5, 60, str(i + 1), BLACK)
        v.px(x + 11, 80, YELLOW)
    lx = 20 + 6 * 16                                           # locker 7, padlocked
    v.rect(lx + 10, 82, lx + 13, 86, LGREY)
    v.ellipse(lx + 11, 81, 1, 1, LGREY)
    v.rect(10, 104, 150, 106, BROWN)                           # a bench in front
    v.rect(16, 107, 18, 112, BROWN)
    v.rect(142, 107, 144, 112, BROWN)
    text(v, 2, 10, "KEEPERS ONLY", YELLOW)


def lockers_pic(opened=False):
    pic = Picture()
    draw_lockers(pic.vis)
    if opened:                                     # locker 7 open, empty
        v = pic.vis
        lx = 20 + 6 * 16
        v.rect(lx, 36, lx + 14, 118, BLACK)
        v.rect(lx + 2, 40, lx + 12, 116, DGREY)
        v.hline(lx + 3, lx + 11, 46, LGREY)
        v.poly([(lx + 14, 36), (lx + 20, 40), (lx + 20, 122), (lx + 14, 118)], GREEN)
        v.line(lx + 14, 36, lx + 20, 40, BLACK)
        v.line(lx + 20, 40, lx + 20, 122, BLACK)
    banded(pic)
    pic.pri.hline(0, 159, 121, 0)
    return pic


CAGES = [(6, 30), (30, 30), (54, 30), (106, 30), (130, 30),
         (6, 64), (30, 64), (106, 64), (130, 64)]
RIENTS_CAGE = (122, 96, 152, 130)        # x1, y1, x2, y2 on the floor


def creature(v, x, y, kind, rnd):
    """Something rare in each cage (20 x 26), every one different."""
    k = kind % 9
    if k == 0:      # a Slurpent from the goo of part 1: coiled, glowing, fangs
        for r, c in ((7, MAGENTA), (5, LMAGENTA), (3, MAGENTA)):
            v.ellipse(x + 10, y + 19, r, max(1, r // 2), c)
        v.ellipse(x + 10, y + 19, 1, 1, BLACK)
        v.line(x + 12, y + 15, x + 14, y + 7, MAGENTA)
        v.ellipse(x + 14, y + 6, 3, 2, LMAGENTA)
        v.px(x + 15, y + 5, YELLOW)
        v.px(x + 16, y + 8, WHITE)
        v.px(x + 13, y + 8, WHITE)
        v.line(x + 17, y + 6, x + 19, y + 5, LRED)          # forked tongue
    elif k == 1:    # an octopus with the head of a bird
        v.ellipse(x + 10, y + 13, 5, 4, LRED)
        for i, dx in enumerate((-5, -2, 1, 4, 7)):
            v.line(x + 10 + dx // 2, y + 16, x + 5 + dx + i % 2, y + 24, LRED)
            v.px(x + 5 + dx + i % 2, y + 24, LMAGENTA)
        v.ellipse(x + 10, y + 7, 3, 3, LCYAN)                # the bird's head
        v.poly([(x + 13, y + 6), (x + 18, y + 7), (x + 13, y + 8)], YELLOW)
        v.px(x + 11, y + 6, BLACK)
        v.line(x + 9, y + 3, x + 7, y, LCYAN)                # a crest
        v.line(x + 10, y + 3, x + 10, y, BLUE)
    elif k == 2:    # a two-headed alien, the heads arguing
        v.rect(x + 6, y + 13, x + 14, y + 22, GREEN)
        v.rect(x + 7, y + 23, x + 8, y + 25, GREEN)
        v.rect(x + 12, y + 23, x + 13, y + 25, GREEN)
        v.line(x + 8, y + 13, x + 5, y + 9, GREEN)
        v.line(x + 12, y + 13, x + 15, y + 9, GREEN)
        for hx, eye in ((x + 4, 1), (x + 16, -1)):
            v.ellipse(hx, y + 7, 3, 3, LGREEN)
            v.px(hx + eye, y + 6, BLACK)
            v.hline(hx - 1, hx + 1, y + 9, BLACK)
        v.px(x + 9, y + 4, WHITE)                            # a speech spark
        v.px(x + 11, y + 4, WHITE)
    elif k == 3:    # a floating eyeball with tiny bat wings
        v.ellipse(x + 10, y + 12, 5, 5, WHITE)
        v.ellipse(x + 10, y + 12, 2, 2, LBLUE)
        v.px(x + 10, y + 12, BLACK)
        for d in (-1, 1):
            v.poly([(x + 10 + 5 * d, y + 10), (x + 10 + 9 * d, y + 6),
                    (x + 10 + 8 * d, y + 12), (x + 10 + 6 * d, y + 13)], DGREY)
        v.line(x + 7, y + 15, x + 6, y + 17, LRED)            # red veins
        v.ellipse(x + 10, y + 24, 3, 1, BLACK)                 # its shadow
    elif k == 4:    # a ball of fluff on long skinny legs
        for _ in range(40):
            dx, dy = rnd.randint(-6, 6), rnd.randint(-5, 5)
            if dx * dx + dy * dy < 34:
                v.px(x + 10 + dx, y + 10 + dy, (YELLOW, BROWN, WHITE)[rnd.randint(0, 2)])
        v.px(x + 8, y + 9, BLACK)
        v.px(x + 12, y + 9, BLACK)
        v.line(x + 7, y + 15, x + 5, y + 25, BROWN)
        v.line(x + 13, y + 15, x + 15, y + 25, BROWN)
    elif k == 5:    # a cactus with a grumpy face and a flower on top
        v.rect(x + 8, y + 8, x + 12, y + 25, GREEN)
        v.rect(x + 4, y + 13, x + 7, y + 15, GREEN)
        v.rect(x + 4, y + 9, x + 5, y + 13, GREEN)
        v.rect(x + 13, y + 15, x + 16, y + 17, GREEN)
        v.rect(x + 15, y + 11, x + 16, y + 15, GREEN)
        v.px(x + 9, y + 11, BLACK)
        v.px(x + 11, y + 11, BLACK)
        v.hline(x + 9, x + 11, y + 14, BLACK)
        v.ellipse(x + 10, y + 6, 2, 2, LMAGENTA)
        v.px(x + 10, y + 6, YELLOW)
    elif k == 6:    # a wobbly jelly cube with a fish swimming inside
        v.rect(x + 3, y + 10, x + 17, y + 25, LCYAN)
        v.frame(x + 3, y + 10, x + 17, y + 25, CYAN)
        v.hline(x + 4, x + 8, y + 11, WHITE)
        v.ellipse(x + 10, y + 18, 3, 1, LRED)                  # the fish
        v.poly([(x + 6, y + 18), (x + 4, y + 16), (x + 4, y + 20)], LRED)
        v.px(x + 12, y + 17, BLACK)
        v.px(x + 7, y + 13, WHITE)
        v.px(x + 14, y + 14, WHITE)
    elif k == 7:    # a tiny long-trunked fellow standing on one leg
        v.ellipse(x + 10, y + 12, 4, 4, LBLUE)
        v.ellipse(x + 6, y + 8, 3, 3, LBLUE)                   # big ears
        v.ellipse(x + 14, y + 8, 3, 3, LBLUE)
        v.px(x + 9, y + 11, BLACK)
        v.px(x + 11, y + 11, BLACK)
        v.line(x + 10, y + 14, x + 12, y + 20, LBLUE)
        v.line(x + 12, y + 20, x + 15, y + 18, LBLUE)
        v.vline(x + 10, y + 16, y + 25, BLUE)
        v.line(x + 10, y + 19, x + 13, y + 19, BLUE)           # the other leg up
    else:           # a blob with three mouths, all singing
        v.ellipse(x + 10, y + 17, 8, 7, YELLOW)
        v.ellipse(x + 10, y + 14, 6, 3, WHITE) if False else None
        for mx, my in ((x + 6, y + 15), (x + 13, y + 14), (x + 9, y + 20)):
            v.ellipse(mx, my, 2, 1, BLACK)
            v.px(mx, my, LRED)
        for ex in (x + 5, x + 9, x + 14):
            v.px(ex, y + 11, BLACK)
        v.px(x + 17, y + 6, WHITE)                             # a music note
        v.vline(x + 18, y + 3, y + 6, WHITE)


def cage(v, x, y, w=20, h=26, open_=False):
    v.rect(x, y, x + w, y + 1, LGREY)
    v.rect(x, y + h, x + w, y + h + 1, LGREY)
    if not open_:
        for bx in range(x, x + w + 1, 3):
            v.vline(bx, y, y + h, LGREY)
    else:
        v.vline(x, y, y + h, LGREY)
        v.poly([(x + w, y), (x + w + 6, y + 3), (x + w + 6, y + h + 3), (x + w, y + h)], LGREY)


def draw_cave(v, opened=False):
    rnd = random.Random(31)
    v.rect(0, 0, 159, 167, BLACK)
    for y in range(0, 120):                                    # the cave wall
        for x in range(160):
            if (x * 5 + y * 3) % 7:
                v.px(x, y, DGREY if (x // 9 + y // 7) % 3 else BROWN)
    for _ in range(30):                                        # glowing crystals
        x, y = rnd.randint(0, 155), rnd.randint(0, 110)
        v.line(x, y, x + 1, y - 3, LGREEN)
        v.px(x + 1, y - 4, WHITE)
    # walkways along the tiers
    for y in (58, 92):
        v.rect(0, y, 159, y + 2, LGREY)
        for x in range(0, 160, 8):
            v.vline(x, y + 3, y + 5, DGREY)
    for i, (x, y) in enumerate(CAGES):
        v.rect(x, y, x + 20, y + 26, BLACK)
        if not opened:
            creature(v, x, y, i, rnd)
        cage(v, x, y, open_=opened)
    # the control room high above, a glass booth on a shaft
    v.rect(72, 8, 100, 28, LGREY)
    v.rect(74, 10, 98, 22, LCYAN)
    v.rect(78, 14, 81, 22, BLACK)                             # a silhouette inside
    v.ellipse(79, 13, 2, 2, BLACK)
    v.hline(74, 98, 16, WHITE)
    v.rect(80, 28, 92, 118, DGREY)                             # the lift shaft
    v.frame(80, 28, 92, 118, BLACK)
    for y in range(32, 118, 8):
        v.hline(81, 91, y, BLACK)
    v.rect(78, 98, 94, 118, BLACK)                             # the lift door
    v.rect(79, 99, 93, 118, LGREY)
    v.vline(86, 99, 118, DGREY)
    v.rect(96, 104, 99, 110, BLACK)                            # the keycard slot
    v.px(97, 106, LRED if not opened else LGREEN)
    # the floor of the cave
    for y in range(119, 168):
        for x in range(160):
            v.px(x, y, DGREY if (x * 3 + y * 7) % 11 else BLACK)
    v.hline(0, 159, 119, LGREEN)
    # Rients's cage on the floor, with its label
    x1, y1, x2, y2 = RIENTS_CAGE
    v.rect(x1, y1, x2, y2, BLACK)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2, DGREY)
    v.rect(x1 + 2, y2 - 4, x2 - 2, y2, BROWN)                  # some straw
    v.rect(x1 - 2, y1 - 8, x2 + 2, y1 - 2, BLACK)
    text(v, x1, y1 - 7, "WRITER", YELLOW)
    # the door to the office, right; the way back, left
    v.rect(152, 70, 159, 118, BLACK)
    v.rect(0, 88, 8, 118, BLACK)


def cave_bars(pic, opened=False):
    # opened: True = every cage open; "grabbz" = open, but the writer's cage shut
    """The bars of Rients's cage stand in front of him."""
    x1, y1, x2, y2 = RIENTS_CAGE
    v, pr = pic.vis, pic.pri
    if opened != True:
        for bx in range(x1, x2 + 1, 4):
            v.vline(bx, y1, y2, LGREY)
            pr.vline(bx, y1, y2, band(y2))
    else:
        v.vline(x1, y1, y2, LGREY)
        v.poly([(x2, y1), (x2 + 5, y1 + 4), (x2 + 5, y2 + 4), (x2, y2)], LGREY)
    v.hline(x1, x2, y1, LGREY)
    v.hline(x1, x2, y2 + 1, LGREY)


def cave_pic(opened=False):
    pic = Picture()
    draw_cave(pic.vis, bool(opened))
    banded(pic)
    cave_bars(pic, opened)
    pr = pic.pri
    pr.hline(0, 159, 121, 0)                                   # the back of the floor
    # the whole cage stands solid on the floor: nobody walks into it. v0.23:
    # only its outline is a barrier (a solid block of control colour made
    # the interpreter take the priority of the floor below it, and that hid
    # Rients's lower half); inside, priority 9: Rients (10) stands in front
    # of the straw, the bars (11) in front of him
    x1, y1, x2, y2 = RIENTS_CAGE
    for y in range(y1 + 1, y2 + 1):
        for x in range(x1 + 1, x2):
            if (x - x1) % 4 or opened == True:
                pr.px(x, y, 9)
    bx1, bx2, by2 = x1 - 3, x2 + 6, y2 + 2
    pr.vline(bx1, 121, by2, 0)
    pr.vline(min(159, bx2), 121, by2, 0)
    pr.hline(bx1, min(159, bx2), by2, 0)
    return pic


def draw_office(v):
    metal_room(v, wall=BROWN, panel=BLACK)
    v.rect(8, 76, 70, 82, BROWN)                               # the desk
    v.frame(8, 76, 70, 82, BLACK)
    v.rect(10, 83, 14, 118, BLACK)
    v.rect(64, 83, 68, 118, BLACK)
    v.rect(20, 60, 36, 75, BLACK)                              # a monitor
    v.rect(21, 61, 35, 72, GREEN)
    text(v, 22, 63, "ZZZ", LGREEN)
    v.rect(96, 30, 156, 34, DGREY)                             # the high shelf
    v.rect(96, 56, 156, 60, DGREY)
    v.rect(96, 82, 156, 86, DGREY)
    for x in (96, 154):
        v.rect(x, 30, x + 2, 118, DGREY)
    for x, y, c in ((100, 22, LRED), (110, 24, YELLOW), (130, 48, LCYAN),
                    (104, 74, MAGENTA), (140, 74, LGREEN)):
        v.rect(x, y, x + 6, y + 7, c)
        v.frame(x, y, x + 6, y + 7, BLACK)
    v.rect(140, 12, 143, 16, LGREY)                            # the hook, high up
    v.px(141, 17, LGREY)
    v.rect(106, 104, 146, 118, BROWN)                          # Nibbles' basket
    v.ellipse(126, 104, 20, 4, BROWN)
    v.frame(106, 104, 146, 118, BLACK)
    text(v, 110, 108, "NIBBLES", YELLOW)
    v.rect(2, 16, 50, 24, BLACK)
    text(v, 4, 17, "CHIEF KEEPER", YELLOW)


def office_pic():
    pic = Picture()
    draw_office(pic.vis)
    banded(pic)
    pic.pri.hline(0, 159, 121, 0)
    return pic


BUTTONS = (24, 132)       # x of button A and button B (two-keeper rule)


def draw_control(v):
    metal_room(v, wall=DGREY)
    v.rect(10, 12, 150, 60, BLACK)                             # the big window
    v.rect(12, 14, 148, 58, GREEN)
    for x in range(14, 148, 12):                               # cages far below
        for y in (40, 50):
            v.rect(x, y, x + 8, y + 6, BLACK)
            v.px(x + 4, y + 3, (LMAGENTA, YELLOW, LCYAN, LRED)[(x // 12) % 4])
    v.vline(80, 14, 58, BLACK)
    # the console: screens and two big buttons far apart
    v.rect(4, 70, 155, 96, LGREY)
    v.frame(4, 70, 155, 96, BLACK)
    for x in range(40, 120, 14):
        v.rect(x, 74, x + 10, 84, BLACK)
        v.rect(x + 1, 75, x + 9, 83, LGREEN if (x // 14) % 2 else GREEN)
    for bx, label in zip(BUTTONS, ("A", "B")):
        v.ellipse(bx + 3, 82, 6, 5, BLACK)
        v.ellipse(bx + 3, 81, 5, 4, LRED)
        text(v, bx + 2, 88, label, BLACK)
    v.rect(30, 100, 130, 108, BLACK)
    text(v, 32, 102, "TWO KEEPER RULE", YELLOW)
    text(v, 4, 62, "PRESS A AND B TOGETHER", LGREEN) if False else None
    v.rect(68, 112, 92, 118, BLACK)                            # the lift door, down
    v.rect(69, 113, 91, 118, LGREY)


def control_pic():
    pic = Picture()
    draw_control(pic.vis)
    banded(pic)
    pic.pri.rect(4, 70, 155, 96, band(97))
    pic.pri.hline(0, 159, 121, 0)
    return pic


# --- views ---------------------------------------------------------------------

def layer_cel(draw, w, h):
    from views import layer_cel as lc
    return lc(draw, w, h)


def _both(draw, w, h, n=2):
    right = [layer_cel(lambda v, ox, oy, k=k: draw(v, k), w, h) for k in range(n)]
    return [right, [c.mirrored() for c in right]]


def view38():
    import plum
    return plum.plum_loops()[:4]


def view39():
    import stanley
    keeper = dict(stanley.UNIFORM, g=BROWN, p=BROWN, P=YELLOW, d=BLACK)

    def cel(rows):
        return Cel(rows, keeper)
    side = [cel(r) for r in stanley.SIDE_FRAMES]
    return [side, [c.mirrored() for c in side],
            [cel(r) for r in stanley.FRONT_FRAMES],
            [cel(r) for r in stanley.BACK_FRAMES]]


def _guard(v, k, zap=False):
    """A Grabbarium guard: a big grey-green brute in armour, a stun-stick."""
    v.rect(3, 10, 13, 26, DGREY)
    v.frame(3, 10, 13, 26, BLACK)
    v.hline(4, 12, 18, LGREEN)
    v.ellipse(8, 5, 5, 5, BLACK)
    v.ellipse(8, 5, 4, 4, GREEN)
    v.hline(6, 12, 4, LRED)                                    # visor
    v.rect(4, 27, 6, 33 - (k and 1 or 0), BLACK)
    v.rect(10, 27, 12, 32 + (k and 1 or 0), BLACK)
    v.line(13, 14, 17, 10 if not zap else 18, LGREY)           # the stun-stick
    v.px(17, 9 if not zap else 19, LCYAN if zap else YELLOW)


def view40():
    walk = _both(lambda v, k: _guard(v, k), 19, 34)
    zap = [layer_cel(lambda v, ox, oy, k=k: (_guard(v, 0, True),
                                             [v.px(17 + d, 18 + (d * k) % 3, LCYAN)
                                              for d in range(1, 3)]), 21, 34) for k in (0, 1)]
    return walk + [zap]


def view41():
    def d(v, k):
        v.rect(2, 6, 16, 16, YELLOW)                           # body
        v.frame(2, 6, 16, 16, BLACK)
        v.rect(5, 0, 13, 6, DGREY)                             # head with one eye
        v.px(11, 3, LRED if k else LGREEN)
        v.rect(16, 10, 22, 11, LGREY)                          # forks
        v.rect(16, 14, 22, 15, LGREY)
        v.ellipse(5, 18, 3, 2, BLACK)
        v.ellipse(13, 18, 3, 2, BLACK)
        v.px(5 + k, 18, LGREY)
    return _both(d, 23, 21)


def view42():
    def crate(v, ox, oy, lid_open):
        v.rect(0, 22, 27, 25, DGREY)                           # the hover cart
        v.hline(2, 25, 26, LGREEN)
        v.rect(2, 6, 25, 21, BROWN)
        v.frame(2, 6, 25, 21, BLACK)
        v.line(2, 6, 25, 21, BLACK)
        text(v, 6, 12, "FEED", BLACK) if False else None
        if lid_open:
            v.rect(3, 7, 24, 9, BLACK)
            v.poly([(2, 6), (25, 6), (30, 0), (7, 0)], BROWN)
            v.line(2, 6, 7, 0, BLACK)
            v.line(25, 6, 30, 0, BLACK)
        else:
            v.rect(1, 4, 26, 6, BROWN)
            v.hline(1, 26, 4, BLACK)
    return [[layer_cel(lambda v, ox, oy: crate(v, ox, oy, False), 31, 27)],
            [layer_cel(lambda v, ox, oy: crate(v, ox, oy, True), 31, 27)]]


class _Shift:
    """Draw with Layer primitives shifted by (dx, dy)."""
    def __init__(self, v, dx, dy):
        self.v, self.dx, self.dy = v, dx, dy

    def px(self, x, y, c):
        self.v.px(x + self.dx, y + self.dy, c)

    def rect(self, x1, y1, x2, y2, c):
        self.v.rect(x1 + self.dx, y1 + self.dy, x2 + self.dx, y2 + self.dy, c)

    def hline(self, x1, x2, y, c):
        self.v.hline(x1 + self.dx, x2 + self.dx, y + self.dy, c)

    def vline(self, x, y1, y2, c):
        self.v.vline(x + self.dx, y1 + self.dy, y2 + self.dy, c)

    def line(self, x1, y1, x2, y2, c):
        self.v.line(x1 + self.dx, y1 + self.dy, x2 + self.dx, y2 + self.dy, c)

    def ellipse(self, cx, cy, rx, ry, c):
        self.v.ellipse(cx + self.dx, cy + self.dy, rx, ry, c)

    @property
    def a(self):
        return self.v.a


def view44():
    """The chief keeper asleep at his desk: a big purple alien with three
    eyes on top of his head and two long tendrils for arms that hang down
    over the desk to the floor. His cap has slipped. (Snoring: 3 cels.)"""
    cels = []
    for k in range(3):
        def d(v0, ox, oy, k=k):
            v = _Shift(v0, 0, 8)
            v.ellipse(16, 12, 14, 11, BLACK)                   # the big body
            v.ellipse(16, 12, 13, 10, MAGENTA)
            v.ellipse(13, 9, 8, 5, LMAGENTA)
            for ex, top in ((8, -5), (16, -7), (24, -5)):      # three eyes on stalks, shut
                v.line(ex, 3, ex, top + 2, MAGENTA)
                v.ellipse(ex, top, 2, 2, WHITE)
                v.hline(ex - 2, ex + 2, top, MAGENTA)
                v.hline(ex - 2, ex + 2, top - 1, MAGENTA)
            v.hline(11, 21, 14, BLACK)                         # a wide mouth
            v.px(16, 15 + (k % 2), WHITE)                      # drool
            v.rect(20, 0, 28, 2, BROWN)                        # cap, slipped
            v.hline(19, 29, 3, BROWN)
            for tx, sway in ((4, -1), (28, 1)):                # the tendrils
                for y in range(16, 40):
                    xx = tx + sway * ((y // 4 + k) % 3 - 1)
                    v.px(xx, y, MAGENTA)
                    v.px(xx + 1, y, LMAGENTA)
                v.hline(tx - 2, tx + 3, 40, MAGENTA)           # curled on the floor
            for i in range(k + 1):
                text(v, 26 + i * 3, 0 - i * 3 + 6, "Z", WHITE) if i < 2 else None
        cels.append(layer_cel(d, 34, 49))
    return [cels]


def view45():
    def beast(v, k, mode):
        v.ellipse(12, 12, 10, 6, MAGENTA)                      # body
        v.ellipse(22, 9, 5, 5, MAGENTA)                        # head
        for x in (5, 9, 15, 19):
            v.rect(x, 16, x + 1, 20, MAGENTA)
        if mode == 2:                                          # asleep
            v.hline(21, 24, 8, BLACK)
            text(v, 25, 0, "Z", WHITE) if k else None
        else:
            v.px(23, 7, YELLOW)
            v.px(24, 7, BLACK)
            for x in range(20, 27, 2):                         # teeth
                v.px(x, 12 + (k if mode == 0 else 0), WHITE)
        if mode == 1:                                          # eating
            v.rect(26, 12 + k, 29, 14 + k, BROWN)
        v.line(2, 10, 0, 6 - k, MAGENTA)                       # tail
    return [[layer_cel(lambda v, ox, oy, k=k: beast(v, k, m), 30, 21) for k in (0, 1)]
            for m in (0, 1, 2)]


def view46():
    return [[layer_cel(lambda v, ox, oy: (v.rect(0, 0, 4, 2, WHITE),
                                          v.hline(0, 4, 1, LRED),
                                          v.px(2, 3, LGREY)), 5, 4)]]


def view47():
    off = layer_cel(lambda v, ox, oy: v.rect(0, 0, 3, 1, DGREY), 4, 2)
    on = [layer_cel(lambda v, ox, oy, c=c: v.rect(0, 0, 3, 1, c), 4, 2) for c in (LRED, YELLOW)]
    return [[off], on]


def view48():
    """The Rust in Peace crossing space (rooms 25, 34). v0.23 (the author:
    she flew backwards): mirrored, nose to the right, the way she flies,
    and a blue flame flickering out of her engines."""
    from ploxx_rooms import rip_full
    lay = _layer()
    rip_full(lay)
    small = {}
    for y in range(70, 135, 3):
        for x in range(20, 142, 3):
            c = lay.a[y, x]
            if c != TRANS:
                small[((x - 20) // 3, (y - 70) // 3)] = int(c)
    F = 7                                   # room for the flame on the left
    cels = []
    for k in (0, 1):
        def d(v, ox, oy, k=k):
            for (x, y), c in small.items():
                v.px(F + 40 - x, y, c)
            # the engines' flame, out of the back (now on the left)
            ys = [y for (x, y) in small if x >= 36]
            cy = (min(ys) + max(ys)) // 2 if ys else 11
            back = min(F + 40 - x for (x, y) in small)
            ln = 6 if k == 0 else 4
            for i in range(ln):
                h = 2 if i < ln - 2 else 1
                for dy in range(-h, h + 1):
                    v.px(back - 1 - i, cy + dy, LCYAN if abs(dy) < h or i < 1 else BLUE)
            v.px(back - 1, cy, WHITE)
            v.px(F + 40 - 41, 10 + k, YELLOW)
        cels.append(layer_cel(d, 44 + F, 23))
    return [cels]


def view49():
    import rients
    return rients.loops()[:4]


def view50():
    """Freed creatures on the run (v0.23, the author: the old ones were too
    simple): the nine rare creatures from the cages (creature()), one per
    loop, two cels each: a hop. More than four loops, so the view never
    turns by itself; the room picks the loop."""
    import random as _r
    loops = []
    for kind in range(9):
        cels = []
        for k in (0, 1):
            def d(v, ox, oy, kind=kind, k=k):
                creature(v, 0, k - 1 + 1 - k * 2 + 1, kind, _r.Random(kind))
            cels.append(layer_cel(d, 21, 28))
        loops.append(cels)
    return loops


def build(out_dir, preview_dir=None):
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    os.makedirs(f"{out_dir}/view", exist_ok=True)
    space = Picture()
    draw_space(space.vis)
    pics = {25: space, 26: landing_pic(), 27: gate_pic(), 28: yard_pic(), 29: bay_pic(),
            30: lockers_pic(), 130: lockers_pic(True), 31: cave_pic(), 131: cave_pic(True), 231: cave_pic("grabbz"), 32: office_pic(),
            33: control_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", 3)
    views = {38: view38(), 39: view39(), 40: view40(), 41: view41(), 42: view42(),
             44: view44(), 45: view45(), 46: view46(), 47: view47(), 48: view48(),
             49: view49(), 50: view50()}
    import room18_market
    views[52] = room18_market.view69()             # Vendo Grabbz (GGW 1)
    for n, loops in views.items():
        open(f"{out_dir}/view/{n}.agiview", "wb").write(build_view(loops))
    if preview_dir:
        cels = [c for n in (39, 40, 41, 42, 44, 45, 48, 50) for l in views[n] for c in l[:1]]
        preview_cels(cels, f"{preview_dir}/fuzzbol_views.png", scale=4)


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
