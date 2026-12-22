"""GGW 2, drafts: the city planet Ploxx.

After the author's ideas and reference pictures (a planet that is one big
city, seen from space a ball of orange lights; down below a rainy neon night
with sky bridges, flying ships and an art-deco bar on a street corner).

space: Ploxx from space, the night side a web of city lights, a thin blue
       day side on the right (pic for the arrival cutscene).
street: draft of the street with the bar THE EVENT HORIZON on the corner.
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


# --- Ploxx from space -----------------------------------------------------------
# A desert planet grown over by one big alien city: sand in between, the
# city in round districts and long roads; on the night side its lights.

def planet(v, cx, cy, ry, seed=7):
    rnd = random.Random(seed)
    rx = ry * 0.55
    lon0 = 10.0
    districts = [(rnd.uniform(-180, 180), rnd.uniform(-70, 70), rnd.uniform(6, 16))
                 for _ in range(55)]
    roads = [(rnd.uniform(0, 360), rnd.uniform(-60, 60), rnd.uniform(0, 360))
             for _ in range(9)]
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            u, w = (x - cx) / rx, (y - cy) / ry
            d = u * u + w * w
            if d > 1 or not (0 <= x < 160 and 0 <= y < 168):
                continue
            z = math.sqrt(1 - d)
            lat = math.degrees(math.asin(-w))
            lon = lon0 + math.degrees(math.atan2(u, z))
            city = 0
            for dl, dt, r in districts:
                dd = ((lon - dl + 180) % 360 - 180) ** 2 + (lat - dt) ** 2
                if dd < r * r:
                    city = 2 if dd < (r * 0.45) ** 2 else max(city, 1)
            for ph, amp, sh in roads:
                if abs(lat - amp * math.sin(math.radians(lon + ph))) < 1.4:
                    city = max(city, 1)
            light = u * 0.8 + w * -0.3 + z * 0.35        # the sun upper right
            if light > 0.15:                             # day: sand and city
                c = YELLOW
                if city == 1:
                    c = BROWN
                if city == 2:
                    c = LRED if (x * 3 + y) % 4 else BROWN
                if light < 0.3:
                    c = BROWN if c == YELLOW else (DGREY if (x + y) % 2 else BROWN)
            else:                                        # night: city lights
                c = BLACK
                if city == 2 and rnd.random() < 0.7:
                    c = rnd.choice((YELLOW, YELLOW, LRED, WHITE))
                elif city == 1 and rnd.random() < 0.35:
                    c = rnd.choice((BROWN, YELLOW))
                elif rnd.random() < 0.03:
                    c = BROWN
            v.px(x, y, c)
    for a in range(0, 360):                              # a thin haze all round
        t = math.radians(a)
        x, y = cx + (rx + 1) * math.cos(t), cy + (ry + 1) * math.sin(t)
        if 0 <= x < 160 and 0 <= y < 168:
            day = a > 250 or a < 70
            v.px(int(round(x)), int(round(y)), (LRED if a > 250 else YELLOW) if day else DGREY)


def draw_space(v):
    rnd = random.Random(40)
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd, 110)
    planet(v, 76, 90, 68)
    v.ellipse(18, 26, 4, 7, LGREY)                       # a little moon
    v.ellipse(19, 27, 2, 4, DGREY)


# --- the street to the bar ----------------------------------------------------
# Late afternoon on Ploxx: a sandy street runs towards a big low sun, between
# adobe buildings with onion domes, market stalls with awnings and strings
# of lamps; rock spires and alien towers far off, an airship overhead.

VX, VY = 74, 96          # the vanishing point (the sun sits there)
GROUND = 100             # where the far street meets the sky


def sky(v):
    bands = ((0, 14, MAGENTA, MAGENTA), (15, 26, MAGENTA, LRED),
             (27, 50, LRED, LRED), (51, 66, LRED, YELLOW),
             (67, GROUND, YELLOW, YELLOW))
    for y1, y2, c1, c2 in bands:
        for y in range(y1, y2 + 1):
            for x in range(160):
                v.px(x, y, c1 if (x + y) % 2 == 0 else c2)
    v.ellipse(VX, VY - 6, 9, 16, WHITE)                   # the big low sun
    v.ellipse(VX, VY - 6, 7, 13, WHITE)


def spire(v, x, w, top, c, shade):
    """A rock needle in the far desert."""
    v.poly([(x - w, GROUND), (x - w // 2, top + 8), (x - 1, top), (x + 1, top),
            (x + w // 3, top + 12), (x + w, GROUND)], c)
    v.poly([(x + 1, top), (x + w // 3, top + 12), (x + w, GROUND), (x + 1, GROUND)], shade)


def onion_tower(v, x, base, height, w, c, dome):
    """A tall alien tower: a stalk with bulbs and an onion dome."""
    v.rect(x - 1, base - height, x + 1, base, c)
    v.ellipse(x, base - height + 10, w, 5, c)
    v.ellipse(x, base - height * 2 // 3, w - 1, 3, c)
    v.ellipse(x, base - height + 3, w - 1, 5, dome)
    v.vline(x, base - height - 6, base - height - 2, dome)


def airship(v, cx, cy):
    """A fat whale of an airship, riveted panels, a gondola under its belly."""
    v.ellipse(cx, cy, 24, 14, BLACK)
    v.ellipse(cx, cy, 23, 13, LGREY)
    v.ellipse(cx + 2, cy + 5, 20, 8, DGREY)                # belly in shade
    v.ellipse(cx - 2, cy - 2, 19, 9, LGREY)
    for dx in range(-16, 18, 8):
        v.vline(cx + dx, cy - 10, cy + 8, DGREY)
    for dx in (-14, -7, 0, 7, 14):
        v.px(cx + dx + 3, cy - 1, LCYAN)
    v.poly([(cx + 21, cy - 4), (cx + 30, cy - 12), (cx + 29, cy), (cx + 22, cy + 4)], DGREY)
    v.rect(cx - 8, cy + 13, cx + 8, cy + 18, BROWN)        # gondola
    v.frame(cx - 8, cy + 13, cx + 8, cy + 18, BLACK)
    for dx in (-5, -1, 3):
        v.px(cx + dx, cy + 15, YELLOW)
    for dx in (-18, 14):                                   # little engines
        v.rect(cx + dx, cy + 8, cx + dx + 4, cy + 11, DGREY)
        v.px(cx + dx + 2, cy + 12, LRED)


def lamp_string(v, x1, y1, x2, y2, sag, rnd):
    n = abs(x2 - x1)
    for i in range(n + 1):
        t = i / n
        x = round(x1 + (x2 - x1) * t)
        y = round(y1 + (y2 - y1) * t + sag * 4 * t * (1 - t))
        v.px(x, y, BLACK)
        if i % 5 == 2:
            v.px(x, y + 1, rnd.choice((YELLOW, YELLOW, LRED, WHITE)))


def stall(v, x1, x2, top, foot, stripe):
    """A market stall with a striped awning and alien fruit."""
    v.rect(x1, top + 6, x2, foot, BROWN)
    v.frame(x1, top + 6, x2, foot, BLACK)
    v.poly([(x1 - 2, top + 6), (x1 + 2, top), (x2 + 2, top), (x2 + 4, top + 6)], WHITE)
    for x in range(x1, x2 + 3, 4):
        v.poly([(x, top + 6), (x + 2, top), (x + 4, top), (x + 2, top + 6)], stripe)
    v.line(x1 - 2, top + 6, x2 + 4, top + 6, BLACK)
    for i, x in enumerate(range(x1 + 2, x2 - 1, 3)):
        v.ellipse(x, top + 9, 1, 1, (LGREEN, MAGENTA, YELLOW, LCYAN)[i % 4])


def adobe(v, x1, x2, top, foot, c, shade, dome=None):
    """A clay building with round windows and maybe an onion dome."""
    v.rect(x1, top, x2, foot, c)
    v.rect(x2 - (x2 - x1) // 4, top, x2, foot, shade)
    v.frame(x1, top, x2, foot, BLACK)
    for i, y in enumerate(range(top + 6, foot - 8, 14)):
        x = x1 + 3 + (i * 5) % max(1, (x2 - x1 - 8))
        v.ellipse(x + 1, y, 1, 3, BLACK)
        v.vline(x + 1, y - 1, y + 1, YELLOW)
    if dome:
        cx = (x1 + x2) // 2
        r = (x2 - x1) // 2
        v.ellipse(cx, top - 4, r, 6, BLACK)
        v.ellipse(cx, top - 4, r - 1, 5, dome)
        v.vline(cx, top - 14, top - 10, BLACK)
        v.px(cx, top - 15, LRED)


def bar_building(v):
    """THE EVENT HORIZON: a fat bulbous clay building on the right, with a
    black hole for a sign."""
    x1, x2, top, foot = 112, 159, 62, 132
    v.ellipse(138, 78, 28, 22, BLACK)                     # the big bulb
    v.ellipse(138, 78, 27, 21, LRED)
    v.ellipse(146, 80, 18, 18, BROWN)                     # its shady side
    v.ellipse(134, 74, 18, 14, LRED)
    v.rect(x1 + 4, 92, x2, foot, BROWN)
    v.rect(x1 + 4, 92, x1 + 30, foot, LRED)
    v.vline(x1 + 4, 92, foot, BLACK)
    v.hline(x1 + 4, x2, 92, BLACK)
    v.rect(136, 52, 140, 58, BROWN)                       # chimney with steam
    v.frame(136, 52, 140, 58, BLACK)
    for i, (dx, dy) in enumerate(((0, -3), (2, -6), (-1, -9), (1, -12))):
        v.ellipse(138 + dx, 50 + dy, 2, 1, WHITE if i < 2 else LGREY)
    for x, y in ((124, 74), (138, 66), (152, 74), (130, 86)):   # portholes
        v.ellipse(x, y, 3, 4, BLACK)
        v.ellipse(x, y, 2, 3, YELLOW)
    # the round door with a warm glow
    v.ellipse(124, 112, 8, 12, BLACK)
    v.rect(116, 112, 132, foot, BLACK)
    v.ellipse(124, 112, 7, 11, YELLOW)
    v.rect(117, 112, 131, foot, YELLOW)
    v.rect(118, 116, 122, foot, BROWN)                    # someone inside
    v.ellipse(120, 115, 2, 2, BROWN)
    # the sign on a bracket: a black hole with a glowing ring
    v.hline(140, 154, 98, BLACK)
    v.vline(146, 98, 100, BLACK)
    v.vline(150, 98, 100, BLACK)
    v.rect(136, 100, 158, 118, BLACK)
    v.ellipse(147, 106, 9, 4, LMAGENTA)
    v.ellipse(147, 106, 6, 3, YELLOW)
    v.ellipse(147, 106, 4, 2, BLACK)
    text(v, 138, 112, "EVENT", YELLOW)
    v.rect(130, 119, 159, 125, BLACK)
    text(v, 131, 120, "HORIZON", YELLOW)


def alien(v, x, foot, kind, c):
    """A passer-by seen against the light, with a long shadow."""
    if kind == 0:      # tall and thin, with antennae
        v.rect(x, foot - 16, x + 2, foot, c)
        v.ellipse(x + 1, foot - 18, 2, 2, c)
        v.px(x - 1, foot - 22, c)
        v.px(x + 3, foot - 22, c)
    elif kind == 1:    # round, in a robe
        v.ellipse(x + 2, foot - 5, 4, 6, c)
        v.ellipse(x + 2, foot - 13, 2, 3, c)
    else:              # with a big hat
        v.rect(x, foot - 11, x + 3, foot, c)
        v.ellipse(x + 1, foot - 13, 2, 2, c)
        v.hline(x - 3, x + 5, foot - 15, c)
        v.hline(x - 1, x + 3, foot - 16, c)
    v.line(x + 1, foot + 1, x - 4, foot + 6, BROWN)       # shadow towards us


def cloud(v, x, y, size):
    for dx, dy, r in ((0, 0, 1.0), (-0.9, 0.35, 0.7), (0.9, 0.3, 0.75),
                      (-0.4, -0.45, 0.65), (0.45, -0.5, 0.7)):
        rx = round(size * r)
        v.ellipse(round(x + dx * size), round(y + dy * size * 0.6), rx, max(2, round(rx * 0.6)), WHITE)
    v.ellipse(x, round(y + size * 0.45), round(size * 1.3), max(1, round(size * 0.25)), LGREY)


def round_tower(v, x1, x2, top, foot, body, shade, bands=DGREY):
    v.rect(x1, top, x2, foot, body)
    v.rect(x2 - (x2 - x1) // 3, top, x2, foot, shade)
    v.vline(x1, top, foot, BLACK)
    v.vline(x2, top, foot, BLACK)
    for y in range(top + 6, foot - 4, 11):
        v.rect(x1, y, x2, y + 1, bands)                    # metal bands
        for x in range(x1 + 3, x2 - 2, 5):
            v.rect(x, y + 4, x + 1, y + 6, BLACK)           # little windows
            v.px(x, y + 4, LCYAN)


def dome_tower(v, cx, w, top, foot):
    """The big domed tower in the middle, a glass ring under its dome."""
    x1, x2 = cx - w, cx + w
    v.ellipse(cx, top + 14, w + 3, 16, BLACK)               # the dome
    v.ellipse(cx, top + 14, w + 2, 15, LGREY)
    v.ellipse(cx - 3, top + 9, w - 4, 9, WHITE)
    v.vline(cx, top - 8, top - 1, DGREY)                     # antenna
    v.px(cx, top - 9, LRED)
    v.rect(x1 - 4, top + 14, x2 + 4, top + 15, DGREY)        # its rim
    v.rect(x1 - 2, top + 16, x2 + 2, top + 21, LCYAN)       # the glass ring
    for x in range(x1, x2 + 1, 4):
        v.vline(x, top + 16, top + 21, DGREY)
    v.hline(x1 - 2, x2 + 2, top + 22, BLACK)
    v.poly([(x1 - 3, foot), (x1, top + 23), (x2, top + 23), (x2 + 3, foot)], BROWN)
    v.poly([(cx + w // 3, top + 23), (x2, top + 23), (x2 + 3, foot), (cx + w // 2, foot)], LRED)
    v.line(x1 - 3, foot, x1, top + 23, BLACK)
    v.line(x2 + 3, foot, x2, top + 23, BLACK)
    for y in range(top + 30, foot - 2, 7):
        v.hline(x1 - 1, x2 + 1, y, BLACK)
    for x in (cx - 8, cx + 4):
        v.rect(x, top + 26, x + 4, top + 30, DGREY)         # balcony boxes
        v.frame(x, top + 26, x + 4, top + 30, BLACK)


def sky_sphere(v, cx, cy, ry):
    """A floating city-sphere hanging in the sky, half hidden by cloud."""
    rx = round(ry * 0.6)
    v.ellipse(cx, cy, rx + 1, ry + 1, DGREY)
    v.ellipse(cx, cy, rx, ry, LGREY)
    v.ellipse(cx - 3, cy - 4, rx - 5, ry - 6, WHITE)
    for dy in (-12, -4, 4, 12):
        v.hline(cx - rx + 2, cx + rx - 2, cy + dy, DGREY)
    v.rect(cx - rx - 4, cy + 2, cx + rx + 4, cy + 4, DGREY)  # its ring
    v.ellipse(cx, cy + ry - 2, rx - 6, 4, DGREY)              # engines below
    for x in (cx - 6, cx, cx + 6):
        v.px(x, cy + ry + 2, LCYAN)


def canopy_bar(v):
    """The XNORBAR: a round clay hall under a big dome, a flat canopy on
    struts round it, a black hole for a logo."""
    v.ellipse(140, 102, 20, 24, BLACK)                      # the dome
    v.ellipse(140, 102, 19, 23, LGREY)
    v.ellipse(136, 96, 12, 14, WHITE)
    v.ellipse(140, 88, 6, 4, BLACK)                         # the black hole logo
    v.ellipse(140, 88, 5, 3, LMAGENTA)
    v.ellipse(140, 88, 3, 2, YELLOW)
    v.ellipse(140, 88, 1, 1, BLACK)
    v.rect(116, 102, 159, 140, LRED)                        # the round hall
    v.rect(148, 102, 159, 140, BROWN)
    v.vline(116, 102, 140, BLACK)
    v.rect(108, 102, 159, 105, BROWN)                       # the canopy
    v.hline(108, 159, 101, BLACK)
    v.hline(108, 159, 106, BLACK)
    for x in (110, 158):
        v.rect(x, 107, x + 1, 140, DGREY)                    # struts
    # the sign over the door, the door, two arched windows
    v.rect(119, 109, 148, 115, BLACK)
    text(v, 120, 110, "XNORBAR", YELLOW)
    v.ellipse(133, 122, 5, 5, BLACK)
    v.rect(128, 122, 138, 140, BLACK)
    v.ellipse(133, 122, 4, 4, YELLOW)
    v.rect(129, 122, 137, 140, YELLOW)
    v.rect(130, 127, 133, 140, BROWN)                       # someone in the door
    v.ellipse(131, 125, 1, 1, BROWN)
    for x in (122, 151):
        v.ellipse(x, 123, 2, 3, BLACK)
        v.rect(x - 2, 123, x + 2, 131, BLACK)
        v.ellipse(x, 123, 1, 2, LCYAN)
        v.rect(x - 1, 123, x + 1, 130, LCYAN)


def lamp_post(v, x, foot, h):
    v.rect(x, foot - h, x + 1, foot, DGREY)
    v.hline(x - 4, x + 5, foot - h, LGREY)
    v.hline(x - 3, x + 4, foot - h - 1, DGREY)
    v.hline(x - 2, x + 3, foot - h + 1, YELLOW)
    v.rect(x - 1, foot, x + 2, foot + 1, BLACK)


def wheel_droid(v, x, foot):
    v.ellipse(x, foot - 7, 3, 3, LGREY)
    v.hline(x - 3, x + 3, foot - 7, DGREY)
    v.px(x + 1, foot - 8, LRED)
    v.rect(x - 1, foot - 4, x + 1, foot, DGREY)
    v.ellipse(x, foot - 1, 2, 1, BLACK)


def walker(v, x, foot, c, kind):
    if kind == 0:
        v.rect(x, foot - 12, x + 3, foot, c)
        v.ellipse(x + 1, foot - 14, 2, 2, c)
    elif kind == 1:                                        # a tall one in a hood
        v.poly([(x - 1, foot), (x + 1, foot - 18), (x + 3, foot - 18), (x + 5, foot)], c)
        v.ellipse(x + 2, foot - 19, 2, 2, c)
    else:                                                  # a squat one, four arms
        v.ellipse(x + 2, foot - 5, 4, 5, c)
        v.ellipse(x + 2, foot - 11, 2, 2, c)
        v.line(x - 2, foot - 7, x - 4, foot - 3, c)
        v.line(x + 6, foot - 7, x + 8, foot - 3, c)
    v.line(x + 1, foot + 1, x + 6, foot + 3, BROWN)        # a short shadow


def draw_street(v):
    rnd = random.Random(47)
    hor = 100
    bands = ((0, 24, BLUE, BLUE), (25, 40, BLUE, LBLUE), (41, 78, LBLUE, LBLUE),
             (79, hor, LBLUE, LCYAN))
    for y1, y2, c1, c2 in bands:
        for y in range(y1, y2 + 1):
            for x in range(160):
                v.px(x, y, c1 if (x + y) % 2 == 0 else c2)
    sky_sphere(v, 104, 40, 24)
    for x, y, sz in ((124, 66, 14), (152, 54, 10), (44, 74, 9), (20, 86, 6)):
        cloud(v, x, y, sz)
    for x, y in ((56, 18), (70, 30), (138, 16)):            # little ships
        v.ellipse(x, y, 5, 1, DGREY)
        v.px(x - 5, y, LRED)
        v.px(x + 5, y, LCYAN)
    # far city in the haze
    for _ in range(14):
        x = rnd.randint(30, 120)
        w = rnd.randint(3, 7)
        top = rnd.randint(78, 92)
        v.rect(x, top, x + w, hor, LCYAN)
        if rnd.random() < 0.5:
            v.ellipse(x + w // 2, top, w // 2 + 1, 2, LCYAN)
    # the ground: dusty red earth, a pale plaza in front of the bar
    for y in range(hor, 168):
        for x in range(160):
            v.px(x, y, LRED if (x * 5 + y * 3) % 17 else BROWN)
    v.poly([(40, hor + 6), (118, hor + 6), (159, 140), (159, 167), (0, 167), (0, 128)], LGREY)
    for _ in range(30):                                    # dust on the plaza
        x, y = rnd.randint(0, 159), rnd.randint(hor + 8, 166)
        if v.a[y, x] == LGREY:
            v.hline(x, x + rnd.randint(2, 6), y, WHITE if rnd.random() < 0.5 else BROWN)
    v.ellipse(62, 150, 6, 1, DGREY)                        # a manhole
    v.ellipse(62, 150, 4, 0, BLACK)
    # buildings
    dome_tower(v, 80, 12, 44, hor + 8)
    v.rect(46, 88, 64, hor + 10, BROWN)                     # low clay houses
    v.rect(46, 88, 52, hor + 10, LRED)
    v.ellipse(55, 88, 9, 4, LRED)
    v.frame(46, 88, 64, hor + 10, BLACK)
    v.ellipse(56, hor + 2, 3, 5, BLACK)
    v.rect(53, hor + 2, 59, hor + 10, BLACK)
    v.rect(96, 90, 112, hor + 8, LRED)
    v.ellipse(104, 90, 8, 8, LGREY)
    v.rect(96, 90, 112, 92, LRED)
    v.frame(96, 90, 112, hor + 8, BLACK)
    for x in (100, 107):
        v.rect(x, 96, x + 2, 100, BLACK)
    round_tower(v, -2, 30, 0, 140, LRED, BROWN)
    v.rect(30, 60, 44, 64, DGREY)                          # a balcony on struts
    v.line(30, 72, 42, 64, DGREY)
    v.rect(30, 96, 40, 140, BROWN)                          # the tower's annex
    v.frame(30, 96, 40, 140, BLACK)
    v.ellipse(35, 120, 3, 5, BLACK)
    v.rect(32, 120, 38, 140, BLACK)
    canopy_bar(v)
    # cables strung overhead
    for (x1, y1, x2, y2, sag) in ((30, 20, 159, 46, 18), (30, 28, 120, 60, 12),
                                  (30, 40, 86, 52, 6)):
        n = x2 - x1
        for i in range(n + 1):
            t = i / n
            v.px(x1 + i, round(y1 + (y2 - y1) * t + sag * 4 * t * (1 - t)), BLACK)
    # life on the plaza
    lamp_post(v, 48, 150, 30)
    lamp_post(v, 100, 120, 18)
    for x, foot, c, k in ((70, 116, DGREY, 0), (86, 114, BROWN, 1), (60, 120, DGREY, 2),
                          (108, 130, BLACK, 1), (20, 156, BLACK, 0)):
        walker(v, x, foot, c, k)
    wheel_droid(v, 94, 124)


def build(out_dir, preview_dir=None):
    if not preview_dir:
        return
    for name, fn in (("ploxx_space", draw_space), ("ploxx_street", draw_street)):
        img = Layer(0)
        fn(img)
        render(img.a, 4).save(f"{preview_dir}/{name}.png")


if __name__ == "__main__":
    build(None, os.path.join(HERE, "..", "preview"))
