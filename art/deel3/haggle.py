"""GGW 3, rounds 26-28: HAGGLESTONE, the smugglers' rock, and the auction.

Pics (rooms 39-43):
 139 Hagglestone from space: a lumpy asteroid full of domes, neon and
     docking arms, Glimmorian war ships keeping watch.
 140 the customs dock: a hangar hewn in the rock, the SCARLET THUNDER (cyan
     and grey) parked on the left, the customs booth of the GLIMMORIAN
     FLEET on the right, the way to the market off the right edge.
 141 the market: a cavern street under neon, the FUEL stall, a junk stall,
     the AUCTION house with its big door.
 142 the auction hall: red velvet, a stage with three cages (lot 7 is
     MANGO), the auctioneer's podium, rows of bidders, the catalogue stand
     and the light panel by the door.
 143 the auction hall in the dark: only eyes.
View 30 (Glimmorians): 0 Inspector KRILL in his booth window (2 cels,
 talking), 1/2 Krill walking right/left (2 cels), 3 Krill standing, front.
View 31 (Hagglestone folk): 0 the fuel seller, 1 the gossip, 2 the
 bouncer (cel 0 arms crossed, 1 stepping aside), 3 MAXIMILIAN GLOAT in his
 armchair (2 cels), 4 the auctioneer robot (2 cels, gavel).
View 32 (things): 0 the hull patch (cel 0 red scrape, 1 the stamp over it),
 1 the barrier (0 down, 1 up), 2 lot 7's cage (0 Mango, 1 Plum, 2 empty),
 3 Gloat's yacht flying right (2 cels), 4 the same left, 5 a war ship
 small, flying right, 6 Mango standing (front).
View 33: MANGO walking (four loops; Plum without his strap).
"""

import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402

# where things stand (bottom-left corners for position())
DOCK = {"booth": (110, 94), "krill_out": (100, 142), "scratch": (60, 142), "patch": (50, 119),
        "barrier": (148, 166), "ship_cx": 44}
MARKET = {"fuel": (20, 122), "gossip": (68, 122), "bouncer": (110, 124), "door": (112, 136)}
HALL = {"auctioneer": (32, 84), "cage": (100, 104), "gloat": (124, 158), "panel": (26, 148),
        "stand": (40, 0)}


def font():
    import city
    return city.FONT


def text(v, x, y, s, c):
    F = font()
    for ch in s:
        for j, row in enumerate(F.get(ch, F[" "])):
            for i, b in enumerate(row):
                if b == "#":
                    v.px(x + i, y + j, c)
        x += 4


def stars(v, rnd, n=80):
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, LGREY, DGREY)))


def rock_wall(v, rnd, y1, y2, x1=0, x2=159):
    """Rough rock: DGREY with BROWN and BLACK cracks and lumps."""
    v.rect(x1, y1, x2, y2, DGREY)
    # calm strata: long wavy bands, a few big boulders
    for k, y in enumerate(range(y1 + 8, y2, 14)):
        for x in range(x1, x2 + 1):
            yy = y + int(3 * math.sin(x * 0.07 + k))
            if y1 <= yy <= y2:
                v.px(x, yy, BLACK)
                if yy + 1 <= y2 and k % 2 == 0:
                    v.px(x, yy + 1, BROWN)
    for _ in range((x2 - x1) * (y2 - y1) // 1400):
        x, y = rnd.randrange(x1 + 8, x2 - 8), rnd.randrange(y1 + 6, max(y1 + 7, y2 - 6))
        r = rnd.randrange(5, 10)
        v.ellipse(x, y, r, r // 2 + 1, BLACK)
        v.ellipse(x, y, r - 1, r // 2, BROWN)
        v.hline(x - r + 3, x + 1, y - r // 2 + 1, LGREY)


def metal_floor(v, y1, y2, c=LGREY, seam=DGREY):
    v.rect(0, y1, 159, y2, c)
    v.hline(0, 159, y1, BLACK)
    for k in range(1, 6):
        y = y1 + k * k * 2
        if y < y2:
            v.hline(0, 159, y, seam)
    for x in range(-60, 230, 24):
        v.line(round(80 + (x - 80) * 0.35), y1, x, y2, seam)


def neon(v, x, y, s, c, back=BLACK):
    w = len(s) * 4 + 2
    v.rect(x - 1, y - 2, x + w, y + 6, back)
    v.rect(x - 1, y - 2, x + w, y - 2, c)
    v.rect(x - 1, y + 6, x + w, y + 6, c)
    text(v, x + 1, y, s, c)


def half_ship(stage=2):
    """The painted SCARLET THUNDER from the front at half size (a Layer
    cropped to its box), as view 29 loop 10."""
    import numpy as np
    import croak
    big = Layer(255)
    croak.thunder_painted(big, 80, 120, stage)
    a = big.a
    out = Layer(255)
    for j in range(0, 125, 2):
        for i in range(0, 160, 2):
            blk = a[j:j + 2, i:i + 2]
            if (blk != 255).mean() >= 0.5:
                vals = blk[blk != 255]
                out.px(i // 2, j // 2, int(np.bincount(vals).argmax()))
    ys, xs = np.nonzero(out.a != 255)
    return out.a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def paste(v, arr, x0, y0):
    for j, row in enumerate(arr):
        for i, p in enumerate(row):
            if p != 255 and 0 <= x0 + i < 160 and 0 <= y0 + j < 168:
                v.px(x0 + i, y0 + j, int(p))


# -------------------------------------------------------------------- pics
def space_pic():
    """Pic 139: Hagglestone from space."""
    import flight3
    rnd = random.Random(139)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    stars(v, rnd)
    # the asteroid: a lumpy potato, lower right
    pts = []
    for k in range(40):
        a = k / 40 * math.pi * 2
        r = 1 + 0.08 * math.sin(a * 5 + 1) + 0.05 * math.sin(a * 9)
        pts.append((int(104 + 62 * r * math.cos(a)), int(116 + 46 * r * math.sin(a))))
    v.poly([(x, y + 1) for x, y in pts], BLACK)
    v.poly(pts, DGREY)
    for _ in range(26):                                             # craters
        a = rnd.random() * math.pi * 2
        d = rnd.random() ** 0.5
        x, y = int(104 + 54 * d * math.cos(a)), int(116 + 38 * d * math.sin(a))
        r = rnd.randrange(3, 8)
        v.ellipse(x, y, r, max(2, r // 2), BLACK)
        v.ellipse(x, y - 1, r - 1, max(1, r // 2 - 1), BROWN)
    v.ellipse(76, 84, 26, 10, LGREY)                                # the lit top edge
    v.poly(pts[20:34] + [(104, 116)], DGREY)
    # domes and towers
    for x, y, r in ((80, 82, 9), (104, 74, 12), (128, 80, 8), (92, 100, 6), (140, 96, 7)):
        v.ellipse(x, y, r, r - 2, BLACK)
        v.ellipse(x, y, r - 1, r - 3, LCYAN)
        v.rect(x - r, y, x + r, y + 2, DGREY)
        for i in range(-r + 3, r - 2, 3):
            v.px(x + i, y - 2, YELLOW)
    for x, h in ((116, 22), (68, 14), (148, 16)):
        v.rect(x, 82 - h, x + 2, 84, BLACK)
        v.vline(x + 1, 82 - h, 84, LGREY)
        v.px(x + 1, 81 - h, LRED)
    # docking arms with landing lights
    for x1, y1, x2, y2 in ((50, 112, 30, 104), (60, 130, 36, 140), (150, 132, 159, 140)):
        v.line(x1, y1, x2, y2, LGREY)
        v.line(x1, y1 + 1, x2, y2 + 1, BLACK)
        v.px(x2, y2 - 1, LGREEN)
    # neon on the rock
    neon(v, 86, 120, "HAGGLESTONE", LMAGENTA)
    text(v, 98, 132, "FREE PORT", YELLOW)
    # the fleet keeps watch
    flight3.warship(v, 8, 26, 0.7, rnd)
    flight3.warship(v, 96, 18, 0.55, rnd)
    return p


def booth(v, x1, y1, x2, y2):
    """The customs booth of the GLIMMORIAN FLEET: green-blue panels, a
    window with Krill behind it, a sign."""
    v.rect(x1, y1, x2, y2, BLACK)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2, CYAN)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y1 + 3, GREEN)
    v.rect(x1 + 1, y2 - 14, x2 - 1, y2, BLUE)
    v.hline(x1 + 1, x2 - 1, y2 - 14, BLACK)
    for x in range(x1 + 4, x2 - 2, 6):
        v.vline(x, y2 - 12, y2 - 1, LBLUE)
    # the window
    v.rect(x1 + 5, y1 + 14, x2 - 5, y2 - 18, BLACK)
    v.rect(x1 + 6, y1 + 15, x2 - 6, y2 - 19, DGREY)
    v.hline(x1 + 4, x2 - 4, y2 - 17, LGREY)                         # the counter
    # the sign on top
    v.rect(x1 - 2, y1 - 10, x2 + 2, y1, BLACK)
    v.rect(x1 - 1, y1 - 9, x2 + 1, y1 - 1, GREEN)
    text(v, x1 + 3, y1 - 7, "CUSTOMS", WHITE)
    # the fleet's badge: a green-blue arrowhead
    v.poly([(x2 - 10, y2 - 8), (x2 - 4, y2 - 11), (x2 - 4, y2 - 5)], LGREEN)


def dock_pic():
    """Pic 140: the customs dock."""
    rnd = random.Random(140)
    p = Picture()
    v = p.vis
    rock_wall(v, rnd, 0, 112)
    # the hangar mouth to space, top left: stars through a force field
    v.ellipse(46, 32, 41, 25, LBLUE)
    v.ellipse(46, 32, 39, 23, BLACK)
    for y in range(12, 54, 6):
        for x in range(8, 86):
            if ((x - 46) / 38) ** 2 + ((y - 32) / 22) ** 2 < 1:
                if x % 3 == 0:
                    v.px(x, y, BLUE)
    for _ in range(30):
        x, y = rnd.randrange(10, 84), rnd.randrange(10, 54)
        if ((x - 46) / 37) ** 2 + ((y - 32) / 21) ** 2 < 1:
            v.px(x, y, WHITE)
    # lamps along the wall
    for x in range(100, 160, 20):
        v.rect(x, 18, x + 6, 20, BLACK)
        v.hline(x + 1, x + 5, 19, YELLOW)
    # the way to the market on the right: a tunnel with a sign
    v.rect(146, 64, 159, 112, BLACK)
    v.ellipse(152, 66, 8, 4, BLACK)
    neon(v, 108, 34, "MARKET", LMAGENTA)
    v.line(136, 37, 150, 37, LMAGENTA)
    v.line(150, 37, 148, 35, LMAGENTA)
    v.line(150, 37, 148, 39, LMAGENTA)
    metal_floor(v, 112, 167)
    # landing pad marks under the ship
    v.ellipse(44, 140, 36, 10, YELLOW)
    v.ellipse(44, 140, 34, 9, LGREY)
    # the SCARLET THUNDER, cyan and grey, parked
    ship = half_ship(2)
    h, w = ship.shape
    paste(v, ship, 44 - w // 2, 136 - h)
    # the customs booth
    bx1, by1, bx2, by2 = 98, 52, 138, 112
    booth(v, bx1, by1, bx2, by2)
    # a stack of forms and a rubber stamp on a crate beside it
    v.rect(140, 100, 152, 112, BLACK)
    v.rect(141, 101, 151, 112, BROWN)
    v.rect(142, 96, 148, 100, WHITE)
    v.hline(142, 148, 98, LGREY)
    # control: the floor; the ship and the booth are solid
    p.pri.hline(0, 159, 117, 0)
    p.pri.hline(0, 159, 166, 0)
    p.pri.vline(1, 117, 166, 0)
    sx1 = 44 - w // 2 + 4
    for y in (126, 136):
        p.pri.hline(sx1, sx1 + w - 8, y, 0)
    p.pri.vline(sx1, 126, 136, 0)
    p.pri.vline(sx1 + w - 8, 126, 136, 0)
    for y in range(112, 168):
        for x in range(160):
            pass
    return p


def stall(v, x1, x2, top, base, awn1, awn2, sign, sc):
    v.rect(x1, top, x2, base, BLACK)
    v.rect(x1 + 1, top + 1, x2 - 1, base, BROWN)
    v.rect(x1 + 1, base - 12, x2 - 1, base, DGREY)
    v.hline(x1 + 1, x2 - 1, base - 12, BLACK)
    for x in range(x1, x2 + 1):                                     # a striped awning
        c = awn1 if ((x - x1) // 4) % 2 == 0 else awn2
        v.vline(x, top - 6, top, c)
        if (x - x1) % 4 == 2:
            v.px(x, top + 1, c)
    v.hline(x1, x2, top - 7, BLACK)
    neon(v, (x1 + x2) // 2 - len(sign) * 2, top - 16, sign, sc)


def market_pic():
    """Pic 141: the market of Hagglestone."""
    rnd = random.Random(141)
    p = Picture()
    v = p.vis
    rock_wall(v, rnd, 0, 118)
    # the cavern goes on far behind: darkness, little lit windows
    v.rect(0, 30, 159, 70, BLACK)
    for _ in range(40):
        x, y = rnd.randrange(160), rnd.randrange(34, 68)
        v.px(x, y, rnd.choice((YELLOW, LMAGENTA, LCYAN, YELLOW)))
    for x in range(0, 160, 7):
        v.vline(x, 30, 30 + rnd.randrange(3, 9), DGREY)              # stalactites
        v.vline(x + 3, 70 - rnd.randrange(2, 6), 70, DGREY)
    # the fuel stall: a pump and hoses
    stall(v, 6, 50, 88, 118, YELLOW, BLACK, "FUEL", YELLOW)
    v.rect(10, 92, 20, 116, BLACK)
    v.rect(11, 93, 19, 116, LRED)
    v.rect(12, 95, 18, 100, BLACK)
    text(v, 13, 96, "88", LGREEN)
    v.line(19, 104, 26, 112, BLACK)
    text(v, 30, 92, "CASH", WHITE)
    text(v, 30, 98, "ONLY", WHITE)
    # the junk stall
    stall(v, 58, 96, 90, 118, LMAGENTA, MAGENTA, "BITS", LMAGENTA)
    for x, y, c in ((62, 104, LCYAN), (70, 103, YELLOW), (82, 104, LGREEN), (90, 102, WHITE),
                    (66, 98, LRED), (86, 97, LBLUE)):
        v.rect(x, y, x + 3, y + 2, BLACK)
        v.rect(x, y, x + 2, y + 1, c)
    # the auction house: a heavy facade, a big door, a red carpet
    v.rect(102, 50, 159, 118, BLACK)
    v.rect(103, 51, 159, 118, RED)
    for x in range(106, 159, 10):
        v.rect(x, 54, x + 2, 118, LRED)
    v.rect(102, 50, 159, 54, YELLOW)
    neon(v, 110, 60, "AUCTION", YELLOW)
    text(v, 112, 70, "TONIGHT", WHITE)
    dx1, dx2 = 116, 138
    v.rect(dx1, 80, dx2, 118, BLACK)
    v.rect(dx1 + 1, 81, dx2 - 1, 118, BROWN)
    v.vline((dx1 + dx2) // 2, 81, 118, BLACK)
    v.px((dx1 + dx2) // 2 - 2, 100, YELLOW)
    v.px((dx1 + dx2) // 2 + 2, 100, YELLOW)
    v.ellipse((dx1 + dx2) // 2, 80, 11, 4, YELLOW)
    metal_floor(v, 118, 167, BROWN, DGREY)
    v.poly([(dx1, 118), (dx2, 118), (dx2 + 10, 167), (dx1 - 10, 167)], RED)  # the carpet
    v.line(dx1, 118, dx1 - 10, 167, LRED)
    v.line(dx2, 118, dx2 + 10, 167, LRED)
    p.pri.hline(0, 159, 121, 0)
    p.pri.hline(0, 159, 166, 0)
    p.pri.vline(158, 121, 166, 0)
    return p


def chair_row(v, y, x1, x2, heads, rnd):
    v.rect(x1, y, x2, y + 6, BLACK)
    v.rect(x1 + 1, y + 1, x2 - 1, y + 5, RED)
    for x in range(x1 + 2, x2 - 4, 9):
        v.rect(x, y - 4, x + 6, y, BLACK)
        v.rect(x + 1, y - 3, x + 5, y, RED)
    for hx in heads:                                                # bidders, seen from behind
        c = rnd.choice((GREEN, DGREY, BROWN, LBLUE, MAGENTA))
        r = rnd.randrange(3, 5)
        v.ellipse(hx, y - 4 - r, r, r, BLACK)
        v.ellipse(hx, y - 4 - r, r - 1, r - 1, c)
        if rnd.random() < 0.4:                                      # antennae, horns, a hat
            v.line(hx - 1, y - 4 - 2 * r, hx - 3, y - 7 - 2 * r, BLACK)
            v.line(hx + 1, y - 4 - 2 * r, hx + 3, y - 7 - 2 * r, BLACK)


def hall_pic(dark=False):
    """Pic 142: the auction hall (143: the same in the dark)."""
    rnd = random.Random(142)
    p = Picture()
    v = p.vis
    if dark:
        v.rect(0, 0, 159, 167, BLACK)
        for _ in range(28):
            x, y = rnd.randrange(8, 152), rnd.randrange(60, 150)
            c = rnd.choice((WHITE, YELLOW, LGREEN, LRED, WHITE))
            v.px(x, y, c)
            v.px(x + 2, y, c)
        return p
    v.rect(0, 0, 159, 167, MAGENTA)
    for x in range(0, 160, 8):                                      # velvet curtains
        v.vline(x, 0, 118, RED)
        v.vline(x + 1, 0, 118, RED)
        v.vline(x + 4, 0, 118, BLACK if x % 16 == 0 else MAGENTA)
    v.rect(0, 0, 159, 6, BLACK)
    for x in range(10, 160, 30):                                    # chandeliers
        v.vline(x, 0, 8, YELLOW)
        v.ellipse(x, 10, 5, 2, YELLOW)
        v.px(x - 4, 9, WHITE)
        v.px(x + 4, 9, WHITE)
    # the stage
    v.rect(20, 100, 150, 112, BLACK)
    v.rect(21, 101, 149, 112, BROWN)
    v.hline(21, 149, 101, YELLOW)
    v.rect(20, 20, 150, 22, YELLOW)                                 # the proscenium
    v.rect(20, 20, 22, 100, YELLOW)
    v.rect(148, 20, 150, 100, YELLOW)
    neon(v, 60, 26, "LOT 5 6 7", YELLOW, RED)
    # the podium
    v.rect(30, 80, 48, 100, BLACK)
    v.rect(31, 81, 47, 100, BROWN)
    v.rect(31, 81, 47, 83, YELLOW)
    text(v, 33, 88, "SOLD", YELLOW)
    for y in range(80, 101):                                        # the robot stands behind it
        p.pri.hline(30, 48, y, 7)
    # lot 5: a glowing bird in a cage, lot 6: a crate with eyes
    for cx, label in ((62, "5"), (84, "6")):
        v.rect(cx - 7, 76, cx + 7, 100, BLACK)
        v.rect(cx - 6, 77, cx + 6, 99, DGREY)
        text(v, cx - 1, 70, label, WHITE)
    v.ellipse(62, 90, 3, 4, LCYAN)
    v.px(63, 88, BLACK)
    v.line(59, 92, 56, 95, LCYAN)
    for x in range(56, 70, 3):
        v.vline(x, 77, 99, LGREY)
    v.rect(78, 86, 90, 99, BROWN)
    v.px(82, 91, YELLOW)
    v.px(86, 91, YELLOW)
    text(v, 109, 64, "7", WHITE)
    # the rows of bidders
    chair_row(v, 118, 0, 159, [10, 24, 46, 60, 96, 110, 138, 150], rnd)
    chair_row(v, 128, 0, 159, [16, 32, 52, 70, 88, 102, 120, 144], rnd)
    v.rect(0, 135, 159, 167, RED)
    for y in range(138, 168, 6):
        v.hline(0, 159, y, LRED if y % 12 == 0 else RED)
    v.hline(0, 159, 135, BLACK)
    # the light panel by the door, the catalogue stand
    px_, py_ = 2, 108
    v.rect(px_, py_, px_ + 9, py_ + 14, BLACK)
    v.rect(px_ + 1, py_ + 1, px_ + 8, py_ + 13, LGREY)
    text(v, px_ + 1, py_ + 2, "LT", BLACK)
    v.rect(px_ + 3, py_ + 9, px_ + 6, py_ + 11, BLACK)                # the data port
    v.px(px_ + 4, py_ + 10, LGREEN)
    sx = 18
    v.rect(sx, 132, sx + 12, 150, BLACK)
    v.rect(sx + 1, 133, sx + 11, 150, BROWN)
    for k in range(3):
        v.rect(sx + 2, 129 - k, sx + 10, 131 - k, WHITE)
    v.hline(sx + 2, sx + 10, 132, YELLOW)
    lay = Layer(255)
    lay.rect(sx, 129, sx + 12, 150, 1)
    m = lay.a != 255
    for y in range(129, 151):
        p.pri.hline(sx, sx + 12, y, band(150))
    p.pri.hline(sx, sx + 12, 150, 0)
    p.pri.hline(0, 159, 136, 0)
    p.pri.vline(1, 136, 167, 0)
    p.pri.vline(158, 136, 167, 0)
    return p


# ------------------------------------------------------------------- views
def lay_cel(draw, w, h):
    lay = Layer(255)
    draw(lay)
    a = lay.a[0:h, 0:w]
    c = Cel.__new__(Cel)
    c.pix = [[None if v_ == 255 else int(v_) for v_ in row] for row in a]
    c.w, c.h = w, h
    return c


def krill(v, cx, base, pose="front", k=0):
    """INSPECTOR KRILL of the GLIMMORIAN FLEET: tall and thin, blue-green
    skin, a tall green crest, big black eyes, a dark blue uniform with gold
    buttons. pose: front, booth (head and shoulders, talking), walk."""
    import figs3
    if figs3.ON:
        return figs3.krill(v, cx, base, pose, k)
    top = base - 35
    side = pose == "walk"
    # the crest
    for i in range(8):
        v.hline(cx - 1, cx + 1, top + i, BLACK)
        v.px(cx, top + i, LGREEN if i % 2 else GREEN)
    v.line(cx + 1, top + 1, cx + 3, top - 2, BLACK)
    v.px(cx + 2, top - 1, LGREEN)
    # the head
    hy = top + 12
    v.ellipse(cx, hy, 5, 5, BLACK)
    v.ellipse(cx, hy, 4, 4, CYAN)
    v.ellipse(cx - 1, hy - 2, 2, 1, LCYAN)
    if side:
        v.rect(cx + 1, hy - 2, cx + 3, hy, BLACK)
        v.px(cx + 2, hy - 2, WHITE)
        v.hline(cx + 1, cx + 4, hy + 3, BLACK)
    else:
        for ex in (cx - 3, cx + 1):
            v.rect(ex, hy - 2, ex + 2, hy, BLACK)
            v.px(ex, hy - 2, WHITE)
        if pose == "booth" and k:
            v.ellipse(cx, hy + 3, 2, 1, BLACK)
        else:
            v.hline(cx - 2, cx + 2, hy + 3, BLACK)
    if pose == "booth":
        v.rect(cx - 7, hy + 6, cx + 7, hy + 12, BLACK)
        v.rect(cx - 6, hy + 7, cx + 6, hy + 12, BLUE)
        v.vline(cx, hy + 7, hy + 12, YELLOW)
        v.hline(cx - 6, cx - 4, hy + 7, YELLOW)
        v.hline(cx + 4, cx + 6, hy + 7, YELLOW)
        return
    # body, arms, legs
    by1, by2 = hy + 5, hy + 18
    v.rect(cx - 4, by1, cx + 4, by2, BLACK)
    v.rect(cx - 3, by1 + 1, cx + 3, by2, BLUE)
    v.hline(cx - 4, cx - 2, by1 + 1, YELLOW)
    v.hline(cx + 2, cx + 4, by1 + 1, YELLOW)
    for y in range(by1 + 3, by2, 3):
        v.px(cx if not side else cx + 2, y, YELLOW)
    swing = (1 if k else -1) if side else 0
    for ax, d in ((cx - 5, -1), (cx + 5, 1)):
        if side and d < 0:
            continue
        v.line(ax, by1 + 1, ax + d + swing, by2 - 1, BLACK)
        v.px(ax + d + swing, by2, CYAN)
    for lx, s in ((cx - 2, -1), (cx + 2, 1)):
        off = s * (2 if k else -2) if side else 0
        v.line(lx, by2 + 1, lx + off, base - 1, BLACK)
        v.line(lx + (1 if lx < cx else -1), by2 + 1, lx + off, base - 1, BLUE)
        v.hline(lx + off - 1, lx + off + (2 if side else 1), base, BLACK)


def fuel_seller(v, cx, base, k):
    """A squat orange alien in brown overalls and big goggles."""
    v.ellipse(cx, base - 14, 6, 9, BLACK)
    v.ellipse(cx, base - 14, 5, 8, BROWN)
    v.ellipse(cx, base - 26, 6, 5, BLACK)
    v.ellipse(cx, base - 26, 5, 4, LRED)
    v.rect(cx - 5, base - 29, cx + 5, base - 26, BLACK)              # goggles
    v.ellipse(cx - 2, base - 27, 1, 1, LCYAN)
    v.ellipse(cx + 3, base - 27, 1, 1, LCYAN)
    v.hline(cx - 2, cx + 2, base - 23, BLACK)
    v.line(cx + 5, base - 16, cx + 9, base - 20 + k, BLACK)          # the nozzle
    v.rect(cx + 8, base - 22 + k, cx + 10, base - 20 + k, LGREY)
    v.rect(cx - 4, base - 2, cx - 1, base, BLACK)
    v.rect(cx + 1, base - 2, cx + 4, base, BLACK)


def gossip(v, cx, base, k):
    """A tiny old alien with huge floppy ears, a long nose and a red fez."""
    v.ellipse(cx, base - 8, 5, 8, BLACK)
    v.ellipse(cx, base - 8, 4, 7, LMAGENTA)
    v.hline(cx - 4, cx + 4, base - 6, MAGENTA)
    v.ellipse(cx, base - 20, 4, 4, BLACK)
    v.ellipse(cx, base - 20, 3, 3, YELLOW)
    for d in (-1, 1):                                                # the ears
        v.ellipse(cx + d * 7, base - 19 + k, 3, 5, BLACK)
        v.ellipse(cx + d * 7, base - 19 + k, 2, 4, YELLOW)
    v.line(cx, base - 19, cx + 3, base - 16, BLACK)                  # the nose
    v.px(cx - 1, base - 21, BLACK)
    v.px(cx + 2, base - 21, BLACK)
    v.rect(cx - 2, base - 27, cx + 2, base - 24, BLACK)              # the fez
    v.rect(cx - 1, base - 26, cx + 1, base - 24, RED)
    v.px(cx + 3, base - 25 - k, YELLOW)


def bouncer(v, cx, base, aside):
    """A huge rock creature in black shades, arms crossed."""
    if aside:
        cx += 6
    v.ellipse(cx, base - 18, 10, 18, BLACK)
    v.ellipse(cx, base - 18, 9, 17, DGREY)
    for x, y in ((cx - 4, base - 24), (cx + 3, base - 10), (cx - 5, base - 8), (cx + 5, base - 28)):
        v.px(x, y, BLACK)
        v.px(x + 1, y - 1, LGREY)
    v.ellipse(cx, base - 38, 5, 4, BLACK)
    v.ellipse(cx, base - 38, 4, 3, DGREY)
    v.rect(cx - 4, base - 40, cx + 4, base - 38, BLACK)              # shades
    v.px(cx - 3, base - 40, WHITE)
    if not aside:
        v.rect(cx - 9, base - 27, cx + 9, base - 22, BLACK)          # arms crossed
        v.rect(cx - 8, base - 26, cx + 8, base - 23, LGREY)
    else:
        v.line(cx - 9, base - 28, cx - 14, base - 30, BLACK)         # waves you in
        v.line(cx - 9, base - 27, cx - 14, base - 29, LGREY)
    v.rect(cx - 7, base - 2, cx - 2, base, BLACK)
    v.rect(cx + 2, base - 2, cx + 7, base, BLACK)


def gloat(v, cx, base, k):
    """MAXIMILIAN GLOAT, the Collector, in his gold armchair: a pale bald
    egg of a head, a thin curled moustache, little gold spectacles, a
    purple velvet coat with a white fur collar, a gold chain, a paddle."""
    import figs3
    if figs3.ON:
        return figs3.gloat(v, cx, base, k)
    v.rect(cx - 11, base - 30, cx + 11, base, BLACK)                 # the chair
    v.rect(cx - 10, base - 29, cx + 10, base, YELLOW)
    v.rect(cx - 8, base - 26, cx + 8, base - 8, RED)
    v.rect(cx - 7, base - 22, cx + 7, base - 4, BLACK)              # the coat
    v.rect(cx - 6, base - 21, cx + 6, base - 4, MAGENTA)
    v.rect(cx - 6, base - 22, cx + 6, base - 20, WHITE)              # fur collar
    v.line(cx - 3, base - 19, cx, base - 14, YELLOW)                 # gold chain
    v.line(cx + 3, base - 19, cx, base - 14, YELLOW)
    v.ellipse(cx, base - 28, 5, 6, BLACK)
    v.ellipse(cx, base - 28, 4, 5, WHITE)
    v.ellipse(cx - 1, base - 31, 2, 1, LGREY)
    v.px(cx - 2, base - 28, BLACK)
    v.px(cx + 2, base - 28, BLACK)
    v.hline(cx - 3, cx - 1, base - 29, YELLOW)                       # spectacles
    v.hline(cx + 1, cx + 3, base - 29, YELLOW)
    v.hline(cx - 2, cx + 2, base - 25, BLACK)                        # moustache
    v.px(cx - 3, base - 26, BLACK)
    v.px(cx + 3, base - 26, BLACK)
    v.rect(cx - 2, base - 4, cx - 1, base, BLACK)
    v.rect(cx + 1, base - 4, cx + 2, base, BLACK)
    # the bidding paddle, up and down
    py = base - 20 - 6 * k
    v.vline(cx + 8, py, py + 8, BROWN)
    v.rect(cx + 6, py - 6, cx + 11, py, BLACK)
    v.rect(cx + 7, py - 5, cx + 10, py - 1, WHITE)
    v.px(cx + 8, py - 3, BLACK)


def auctioneer(v, cx, base, k):
    """The brass auctioneer robot: a box head with a speaker grille and a
    gavel arm."""
    v.rect(cx - 6, base - 22, cx + 6, base - 10, BLACK)
    v.rect(cx - 5, base - 21, cx + 5, base - 11, YELLOW)
    v.rect(cx - 3, base - 19, cx - 1, base - 17, BLACK)
    v.rect(cx + 1, base - 19, cx + 3, base - 17, BLACK)
    v.px(cx - 2, base - 18, LRED)
    v.px(cx + 2, base - 18, LRED)
    for x in range(cx - 3, cx + 4, 2):
        v.vline(x, base - 15, base - 12, BROWN)
    v.vline(cx, base - 26, base - 22, BLACK)
    v.px(cx, base - 27, LRED)
    v.rect(cx - 4, base - 9, cx + 4, base, BLACK)
    v.rect(cx - 3, base - 8, cx + 3, base, BROWN)
    gy = base - 12 - 6 * k                                           # the gavel
    v.line(cx + 6, base - 12, cx + 10, gy, BLACK)
    v.rect(cx + 9, gy - 2, cx + 13, gy, BROWN)


def mango_rows(rows):
    """Plum's frames turned into MANGO (round 34: he must look different):
    no strap, pale pink spots on his fur, a white tuft on his crown."""
    out = []
    for y, row in enumerate(rows):
        r = list(row.replace("b", "m").replace("g", "m"))
        for x, c in enumerate(r):
            if c != "m":
                continue
            if y <= 1:
                r[x] = "W"                                  # the white tuft
            elif y >= 13 and (x * 5 + y * 3) % 7 == 0:
                inner = all(0 <= x + i < len(r) and r[x + i] != "k" for i in (-1, 1))
                if inner:
                    r[x] = "s"                              # pale pink spots
            elif 2 <= y <= 4 and (x + y) % 3 == 0:
                r[x] = "s"
        out.append("".join(r))
    return out


def mango_cels():
    """MANGO: a young Gibbonian, Plum's likeness with spots and a tuft."""
    import plum
    cmap = plum.CMAP
    side = [Cel(mango_rows(r), cmap) for r in plum.SIDE_FRAMES]
    return [side, [c.mirrored() for c in side],
            [Cel(mango_rows(r), cmap) for r in plum.FRONT_FRAMES],
            [Cel(mango_rows(r), cmap) for r in plum.BACK_FRAMES]]


def cage(v, inside):
    """Lot 7's cage, 21 x 33: bars, a gold plate; inside a Cel or None."""
    v.rect(0, 0, 20, 32, BLACK)
    v.rect(1, 1, 19, 31, DGREY)
    if inside is not None:
        for j, row in enumerate(inside.pix):
            for i, p_ in enumerate(row):
                if p_ is not None:
                    v.px(5 + i, 31 - inside.h + 1 + j, p_)
    for x in range(1, 20, 3):
        v.vline(x, 1, 31, LGREY)
    v.rect(0, 0, 20, 2, YELLOW)
    v.rect(0, 30, 20, 32, YELLOW)
    v.rect(7, 26, 13, 30, BLACK)
    v.rect(8, 27, 12, 29, YELLOW)
    v.px(10, 28, BLACK)


def yacht(v, k):
    """Gloat's yacht from the side, flying right: a long gold-and-purple
    teardrop with a bubble canopy and a fat engine."""
    v.ellipse(18, 7, 17, 5, BLACK)
    v.ellipse(18, 7, 16, 4, MAGENTA)
    v.ellipse(18, 6, 14, 2, LMAGENTA)
    v.hline(4, 34, 8, YELLOW)
    v.ellipse(22, 3, 4, 3, BLACK)
    v.ellipse(22, 3, 3, 2, LCYAN)
    v.rect(0, 5, 3, 9, BLACK)
    v.px(0, 6 + k, YELLOW)
    v.px(0, 8 - k, LRED)


def view_glimmorians():
    loops = [
        [lay_cel(lambda l, k=k: krill(l, 8, 35, "booth", k), 17, 25) for k in (0, 1)],
    ]
    walk = [lay_cel(lambda l, k=k: krill(l, 7, 37, "walk", k), 15, 38) for k in (0, 1)]
    loops.append(walk)
    loops.append([c.mirrored() for c in walk])
    loops.append([lay_cel(lambda l: krill(l, 7, 37, "front"), 15, 38)])
    return build_view(loops, "Glimmorians")


FOLK3 = True          # v0.30: art/folk3.py, the redrawn market folk


def view_folk():
    if FOLK3:
        import folk3
        loops = [folk3.cels_fuel(), folk3.cels_gossip(), folk3.cels_bouncer(),
                 [lay_cel(lambda l, k=k: gloat(l, 11, 31, k), 23, 32) for k in (0, 1)],
                 folk3.cels_auctioneer()]
        return build_view(loops, "Hagglestone folk")
    loops = [
        [lay_cel(lambda l, k=k: fuel_seller(l, 7, 31, k), 19, 32) for k in (0, 1)],
        [lay_cel(lambda l, k=k: gossip(l, 10, 27, k), 21, 28) for k in (0, 1)],
        [lay_cel(lambda l, a=a: bouncer(l, 12, 44, a), 30, 45) for a in (False, True)],
        [lay_cel(lambda l, k=k: gloat(l, 11, 31, k), 23, 32) for k in (0, 1)],
        [lay_cel(lambda l, k=k: auctioneer(l, 6, 27, k), 20, 28) for k in (0, 1)],
    ]
    return build_view(loops, "Hagglestone folk")


def view_things():
    import flight3
    mango = mango_cels()
    import plum
    plum_front = Cel(plum.FRONT_FRAMES[0], plum.CMAP)

    def patch(l, stamped):
        if not stamped:
            l.rect(1, 2, 7, 4, RED)
            l.rect(2, 1, 6, 5, RED)
            l.px(1, 1, LGREY)
            l.px(7, 5, LGREY)
        else:
            l.rect(0, 0, 8, 7, WHITE)
            for x in range(0, 9, 2):
                l.px(x, 0, LGREY)
                l.px(x, 7, LGREY)
            l.rect(2, 2, 6, 5, LBLUE)
            l.px(4, 3, WHITE)
    loops = [[lay_cel(lambda l: patch(l, False), 9, 8), lay_cel(lambda l: patch(l, True), 9, 8)]]

    def barrier(l, up):
        l.rect(0, 30, 3, 50, BLACK)
        l.rect(1, 31, 2, 50, DGREY)
        if not up:
            for y in range(0, 31):
                c = LRED if (y // 4) % 2 == 0 else WHITE
                l.hline(0, 3, y + 20, BLACK if y in (0, 30) else c)
        else:
            for y in range(0, 31):
                c = LRED if (y // 4) % 2 == 0 else WHITE
                l.px(1, y, c)
                l.px(2, y, c)
    loops.append([lay_cel(lambda l: barrier(l, False), 4, 51), lay_cel(lambda l: barrier(l, True), 4, 51)])
    loops.append([lay_cel(lambda l, c=c: cage(l, c), 21, 33)
                  for c in (mango[2][0], plum_front, None)])
    y = [lay_cel(lambda l, k=k: yacht(l, k), 36, 13) for k in (0, 1)]
    loops.append(y)
    loops.append([c.mirrored() for c in y])
    rnd = random.Random(5)
    ws = lay_cel(lambda l: flight3.warship(l, 0, 6, 0.3, rnd), 24, 12)
    loops.append([ws.mirrored()])
    loops.append([mango[2][0]])
    return build_view(loops, "Hagglestone things")


NEW_LOOK = True       # round 33 draft: art/haggle2.py, the futuristic station


def build(out_dir, preview_dir=None):
    pics = {139: space_pic(), 140: dock_pic(), 141: market_pic(), 142: hall_pic(),
            143: hall_pic(dark=True)}
    if NEW_LOOK:
        import haggle2
        pics = {139: haggle2.space_pic(), 140: haggle2.dock_pic(), 141: haggle2.market_pic(),
                142: haggle2.hall_pic(), 143: haggle2.hall_pic(dark=True)}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    for n, data in ((30, view_glimmorians()), (31, view_folk()), (32, view_things()),
                    (33, build_view(mango_cels(), "Mango walking"))):
        with open(f"{out_dir}/view/{n}.agiview", "wb") as f:
            f.write(data)


if __name__ == "__main__":
    from PIL import Image
    out = os.path.join(HERE, "..", "drafts")
    ims = [render(f().vis.a, 2) for f in (space_pic, dock_pic, market_pic, hall_pic)]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * 2 + 8, h * 2 + 8), (40, 40, 40))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % 2) * (w + 8), (i // 2) * (h + 8)))
    sheet.save(os.path.join(out, "v0.20_rooms.png"))
