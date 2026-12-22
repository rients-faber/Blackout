"""GGW 3, round 33 (draft): HAGGLESTONE made futuristic, after the
author's two reference pictures (a tiered saucer city on a stem; a pixel
space station with decks, railings, lit windows, a big moon and a cloudy
planet below).

Only drawing functions; haggle.py uses them when NEW_LOOK is on. Every
spot, walking strip and control line stays as in haggle.py (DOCK, MARKET,
HALL), so the logic does not change.

 139 Hagglestone from space: an asteroid with a tiered saucer city on a
     stem, window bands, towers, docking arms; the moon, the cloudy planet
     below, the Glimmorian fleet keeping watch.
 140 the customs dock: a hangar deck of the station, a panoramic window
     onto the planet and the moon, ceiling girders with lamps.
 141 the market: the promenade deck under a huge window with the station's
     towers outside; a gallery full of alien shoppers; FUEL and BITS as
     neon kiosks; the AUCTION house with a holo sign.
 142 the auction hall: a round theatre under a dome with rings of light,
     balconies of glowing eyes, the stage with holo pedestals, two rows of
     very different bidders seen from behind.
"""

import math
import random

from agi import *                                    # noqa: F401,F403
import haggle as H


# ----------------------------------------------------------- shared bits
def moon(v, cx, cy, r, rnd):
    v.ellipse(cx, cy, r + 1, r + 1, BLACK)
    v.ellipse(cx, cy, r, r, LGREY)
    for y in range(cy - r, cy + r + 1):                              # the shadow side
        for x in range(cx - r, cx + r + 1):
            d = (x - cx) ** 2 + (y - cy) ** 2
            if d <= r * r and (x - cx + r * 0.45) ** 2 + (y - cy - r * 0.2) ** 2 > (r * 1.05) ** 2:
                v.px(x, y, DGREY if (x + y) % 2 else BLUE)
    for _ in range(max(3, r // 2)):
        a, d = rnd.random() * 6.28, rnd.random() * 0.7 * r
        x, y = int(cx + d * math.cos(a)), int(cy + d * math.sin(a))
        rr = rnd.randrange(1, max(2, r // 4))
        v.ellipse(x, y, rr, rr, BROWN)


def cloud_horizon(v, x1, x2, y, y2, rnd):
    """The planet below: a pale cloud sea, LBLUE haze, LMAGENTA and WHITE
    streaks (reference 2)."""
    v.rect(x1, y, x2, y2, BLUE)
    for k, yy in enumerate(range(y, y2 + 1)):
        t = (yy - y) / max(1, y2 - y)
        for x in range(x1, x2 + 1):
            n = math.sin(x * 0.21 + yy * 1.3) + math.sin(x * 0.07 - yy * 0.5)
            if t < 0.12:
                c = LBLUE if (x + yy) % 2 else LCYAN
            elif n > 0.9 - t:
                c = WHITE
            elif n > 0.1 - t:
                c = LMAGENTA if (x // 3 + yy) % 3 else LBLUE
            else:
                c = LBLUE
            v.px(x, yy, c)
    v.hline(x1, x2, y, WHITE)


def station_towers(v, x1, x2, ybase, rnd, far=True):
    """Station decks and towers seen through a window: dark blocks with
    railings and rows of lit windows."""
    x = x1
    while x < x2:
        w = rnd.randrange(8, 18)
        h = rnd.randrange(14, 40) if far else rnd.randrange(24, 50)
        top = ybase - h
        v.rect(x, top, min(x2, x + w), ybase, BLACK)
        v.rect(x + 1, top + 1, min(x2, x + w - 1), ybase, DGREY if far else BLUE)
        for yy in range(top + 3, ybase - 1, 4):                      # window rows
            for xx in range(x + 2, min(x2, x + w - 1), 2):
                if rnd.random() < 0.45:
                    v.px(xx, yy, rnd.choice((YELLOW, YELLOW, LRED, LCYAN, BROWN)))
        if rnd.random() < 0.5:                                       # a deck with a railing
            dy = top + h // 2
            v.hline(max(x1, x - 3), min(x2, x + w + 3), dy, LGREY)
            v.hline(max(x1, x - 3), min(x2, x + w + 3), dy - 2, LRED)
            for xx in range(max(x1, x - 3), min(x2, x + w + 3), 3):
                v.px(xx, dy - 1, LRED)
        if rnd.random() < 0.5:                                       # an antenna
            v.vline(x + w // 2, top - rnd.randrange(4, 10), top, LGREY)
            v.px(x + w // 2, top - 10, LRED)
        x += w + rnd.randrange(2, 6)


def window_frame(v, x1, y1, x2, y2, mullions=()):
    v.frame(x1 - 2, y1 - 2, x2 + 2, y2 + 2, BLACK)
    v.frame(x1 - 1, y1 - 1, x2 + 1, y2 + 1, LGREY)
    for mx in mullions:
        v.vline(mx - 1, y1, y2, BLACK)
        v.vline(mx, y1, y2, LGREY)
        v.vline(mx + 1, y1, y2, BLACK)


def panel_wall(v, x1, y1, x2, y2, rnd, base=DGREY, seam=BLACK, lights=True):
    """Station panels: plates with seams, a band of trim, small status
    lights."""
    v.rect(x1, y1, x2, y2, base)
    for y in range(y1 + 10, y2, 12):
        v.hline(x1, x2, y, seam)
        v.hline(x1, x2, y + 1, LGREY if base == DGREY else base)
    for x in range(x1 + 16, x2, 20):
        v.vline(x, y1, y2, seam)
    if lights:
        for _ in range((x2 - x1) * (y2 - y1) // 500):
            x, y = rnd.randrange(x1 + 2, x2 - 2), rnd.randrange(y1 + 2, y2 - 2)
            v.hline(x, x + 1, y, rnd.choice((LCYAN, LGREEN, YELLOW, LRED)))


def girders(v, y, rnd, lamp=YELLOW):
    """Ceiling girders with a row of lamps."""
    v.rect(0, 0, 159, y, BLACK)
    v.rect(0, 0, 159, y - 2, DGREY)
    for x in range(0, 160, 10):
        v.line(x, 0, x + 10, y - 2, BLACK)
        v.line(x + 10, 0, x, y - 2, BLACK)
    v.hline(0, 159, y - 1, LGREY)
    for x in range(8, 160, 24):
        v.rect(x, y, x + 8, y + 1, BLACK)
        v.hline(x + 1, x + 7, y, lamp)


def tiles(v, y1, y2, c=DGREY, seam=BLACK, glow=LCYAN):
    """A station floor: perspective plates with glowing strips."""
    v.rect(0, y1, 159, y2, c)
    v.hline(0, 159, y1, BLACK)
    for k in range(1, 7):
        y = y1 + k * k * 2
        if y < y2:
            v.hline(0, 159, y, seam)
    for x in range(-80, 250, 20):
        v.line(round(80 + (x - 80) * 0.3), y1, x, y2, seam)
    v.hline(0, 159, y1 + 1, glow)


def hex_dome(v, cx, cy, rx, ry, line=LGREY, s=0.34, ylim=None, panes=None, rnd=None,
             clip=(0, 0, 159, 167)):
    """A geodesic glass dome: a hexagon lattice laid on a half sphere and
    projected (azimuth u, elevation e: x = cx + rx sin u cos e, y = cy - ry
    sin e). panes(x, y) colours the glass first, if given."""
    ylim = cy if ylim is None else ylim
    if panes:
        for y in range(max(0, cy - ry), min(168, ylim + 1)):
            for x in range(max(0, cx - rx), min(160, cx + rx + 1)):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                    c = panes(x, y)
                    if c is not None:
                        v.px(x, y, c)

    if line is None:
        return

    def proj(u, e):
        e = max(0.0, min(math.pi / 2, e))
        return (cx + rx * math.sin(u) * math.cos(e), cy - ry * math.sin(e))
    r = s / math.sqrt(3) * 1.02
    for j in range(-1, int(1.6 / (s * 0.866)) + 2):
        for i in range(-8, 9):
            u0 = i * s + (s / 2 if j % 2 else 0)
            e0 = j * s * 0.866
            vs = [(u0 + r * math.cos(math.radians(60 * k + 30)),
                   e0 + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
            for k in range(6):
                (a1, b1), (a2, b2) = vs[k], vs[(k + 1) % 6]
                if max(abs(a1), abs(a2)) > math.pi / 2 or min(b1, b2) < 0:
                    continue
                pts = [proj(a1 + (a2 - a1) * t / 4, b1 + (b2 - b1) * t / 4) for t in range(5)]
                for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                    if max(y1, y2) <= ylim:
                        n = max(1, int(max(abs(x2 - x1), abs(y2 - y1))))
                        for t in range(n + 1):
                            x = round(x1 + (x2 - x1) * t / n)
                            y = round(y1 + (y2 - y1) * t / n)
                            if clip[0] <= x <= clip[2] and clip[1] <= y <= clip[3]:
                                v.px(x, y, line)
            px_, py_ = proj(u0, e0)                                    # a node bolt
            if (py_ <= ylim and abs(u0) < math.pi / 2 and e0 >= 0
                    and clip[0] <= px_ <= clip[2] and clip[1] <= py_ <= clip[3]):
                v.px(round(px_), round(py_), WHITE)


def tape_patch(v, x, y, n=5):
    """The running gag: a crack in the glass, patched with a big X of tape."""
    v.line(x - n, y - n, x + n, y + n, YELLOW)
    v.line(x - n + 1, y - n, x + n + 1, y + n, YELLOW)
    v.line(x - n, y + n, x + n, y - n, YELLOW)
    v.line(x - n + 1, y + n, x + n + 1, y - n, YELLOW)
    v.line(x + n + 1, y - n - 1, x + n + 4, y - n - 3, WHITE)         # the crack goes on


def inside_sky(v, y2, rnd, cx=80, ry=None):
    """Seen from inside the glass globe: stars through hexagonal panes,
    the lattice arching overhead, one taped-up crack."""
    v.rect(0, 0, 159, y2, BLACK)
    for _ in range(70):
        v.px(rnd.randrange(160), rnd.randrange(0, y2), rnd.choice((WHITE, LGREY, LGREY, LCYAN)))
    hex_dome(v, cx, y2 + 30, 120, ry or (y2 + 34), LGREY, s=0.3, ylim=y2,
             panes=lambda x, y: (BLUE if (x * 3 + y * 5) % 23 == 0 else None))


# ------------------------------------------------------------------ 139
def space_pic():
    """Pic 139 (round 33c, the author's fourth reference): the glass globe
    on a wide deck, a busy lit under-structure on golden struts and legs
    standing on the rock itself, docking bays, spires; the SALE tag, NO
    REFUNDS and the taped pane."""
    rnd = random.Random(1393)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    for y in range(0, 70):                                          # a faint blue haze
        for x in range(160):
            if (x * 7 + y * 13) % 29 == 0 and y > 20:
                v.px(x, y, BLUE)
    for _ in range(80):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, LCYAN, LGREY)))
    gy = 90
    # the rock at the bottom: Hagglestone itself
    pts = [(30, 167), (36, 152), (50, 146), (66, 149), (84, 143), (102, 148), (118, 145),
           (132, 152), (138, 167)]
    v.poly([(x, y - 1) for x, y in pts], BLACK)
    v.poly(pts, DGREY)
    for x, y, r in ((52, 156, 5), (92, 153, 4), (116, 159, 6), (72, 162, 3)):
        v.ellipse(x, y, r, max(1, r // 2), BLACK)
        v.hline(x - r + 1, x, y - r // 2, LGREY)
    v.line(50, 147, 66, 150, LGREY)
    v.line(84, 144, 101, 149, LGREY)
    # the legs and the golden struts
    for x in (46, 70, 96, 120):
        v.rect(x - 3, 118, x + 3, 150, BLACK)
        v.rect(x - 2, 118, x + 2, 150, DGREY)
        v.vline(x - 1, 118, 150, LGREY)
        for y in range(122, 148, 7):
            v.px(x + 1, y, YELLOW)
    # the under-structure: machinery full of lit windows
    under = [(16, 94), (150, 94), (136, 108), (128, 122), (36, 122), (26, 108)]
    v.poly([(x, y + 1) for x, y in under], BLACK)
    v.poly(under, DGREY)
    urnd = random.Random(8)
    for y in range(97, 121, 3):
        for x in range(24, 144, 2):
            if urnd.random() < 0.28:
                v.px(x, y, urnd.choice((YELLOW, YELLOW, BROWN, LRED, LCYAN, WHITE)))
    for x in range(30, 140, 14):
        v.vline(x, 96, 120, BLACK)
    v.hline(26, 136, 108, BLACK)
    v.hline(26, 136, 109, BROWN)
    for x1, y1, x2, y2 in ((18, 95, 46, 120), (148, 95, 120, 120), (46, 120, 70, 140),
                           (120, 120, 96, 140), (70, 120, 46, 140), (96, 120, 120, 140)):
        v.line(x1, y1, x2, y2, BROWN)
        v.line(x1, y1 + 1, x2, y2 + 1, YELLOW)
    # docking bays: one with a parked ship on the right, the left arm for us
    v.rect(126, 104, 146, 112, BLACK)
    v.rect(127, 105, 145, 112, BLUE)
    v.rect(131, 107, 141, 109, LGREY)
    v.px(130, 108, LCYAN)
    v.line(16, 96, 8, 100, LGREY)
    v.rect(8, 100, 34, 104, BLACK)
    v.rect(9, 101, 33, 103, LGREY)
    v.px(10, 101, LGREEN)
    v.px(32, 101, LGREEN)
    H.neon(v, 41, 112, "HAGGLESTONE", LMAGENTA)
    # the deck
    v.rect(4, gy, 156, gy + 5, BLACK)
    v.rect(5, gy + 1, 155, gy + 4, LGREY)
    v.hline(5, 155, gy + 3, DGREY)
    for x in range(8, 154, 6):
        v.px(x, gy + 2, YELLOW)
    # the second, smaller dome on the right
    hex_dome(v, 130, gy, 22, 20, None, s=0.55,
             panes=lambda x, y: LCYAN if y < gy - 8 else LBLUE)
    # the big glass globe: the panes, the city inside, then the lattice
    cx = 70
    hex_dome(v, cx, gy, 54, 58, None, s=0.5,
             panes=lambda x, y: (WHITE if (x - cx + 26) ** 2 + (y - gy + 40) ** 2 < 40 else
                                 LCYAN if y < gy - 24 + (x - cx) // 6 else LBLUE))
    crnd = random.Random(21)
    x = 28
    while x < 112:
        w, h = crnd.randrange(5, 10), crnd.randrange(8, 36)
        if abs(x + w / 2 - cx) < 20:
            h += 10
        v.rect(x, gy - h, x + w, gy, BLACK)
        v.rect(x + 1, gy - h + 1, x + w - 1, gy, DGREY)
        for yy in range(gy - h + 3, gy - 1, 3):
            for xx in range(x + 2, x + w - 1, 2):
                if crnd.random() < 0.55:
                    v.px(xx, yy, crnd.choice((YELLOW, YELLOW, WHITE, LMAGENTA)))
        x += w + crnd.randrange(1, 4)
    hex_dome(v, cx, gy, 54, 58, WHITE, s=0.5)
    hex_dome(v, 130, gy, 22, 20, LGREY, s=0.55)
    tape_patch(v, 96, 48, 4)
    # spires on top
    for x, h in ((70, 16), (64, 9), (130, 10)):
        top = gy - (58 if x != 130 else 20) - h
        v.vline(x, top, top + h, LGREY)
        v.px(x, top - 1, LRED)
    v.ellipse(70, gy - 60, 3, 2, LGREY)
    # the giant price tag hanging off the small dome (the joke)
    v.line(140, 76, 146, 62, LGREY)
    tag = [(138, 46), (158, 46), (158, 62), (138, 62), (132, 54)]
    v.poly([(x + 1, y + 1) for x, y in tag], BLACK)
    v.poly(tag, LMAGENTA)
    v.ellipse(136, 54, 1, 1, BLACK)
    H.text(v, 141, 49, "SALE", WHITE)
    H.text(v, 142, 55, "!!!", YELLOW)
    H.text(v, 64, 158, "NO REFUNDS", YELLOW)
    import flight3
    flight3.warship(v, 4, 10, 0.4, rnd)
    v.rect(120, 14, 126, 15, LGREY)                                 # a little shuttle
    v.px(127, 14, LCYAN)
    return p


def space_pic_rock():
    """Pic 139 (round 33b, the author's third reference): a round cratered
    asteroid, a deck round its top with the gate house, and a huge
    geodesic glass globe full of market roofs. A neon price tag hangs off
    it and one pane is patched with tape."""
    rnd = random.Random(1392)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(70):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((LCYAN, LGREY, WHITE, CYAN)))
    cx, cy, R = 82, 120, 46
    # the asteroid
    v.ellipse(cx, cy, R + 1, R - 3, BLACK)
    v.ellipse(cx, cy, R, R - 4, CYAN)
    for y in range(cy - R, cy + R):
        for x in range(cx - R, cx + R + 1):
            if ((x - cx) / R) ** 2 + ((y - cy) / (R - 4)) ** 2 <= 1:
                if (x - cx + 14) ** 2 / (R * 1.05) ** 2 + (y - cy + 18) ** 2 / (R * 0.95) ** 2 > 1:
                    v.px(x, y, BLUE if (x + y) % 2 else DGREY)
    crnd = random.Random(33)
    for _ in range(16):
        a, d = crnd.random() * 6.28, crnd.random() ** 0.6 * (R - 8)
        x, y = int(cx + d * math.cos(a)), int(cy + 4 + d * 0.75 * math.sin(a))
        if y < 94:
            continue
        r = crnd.randrange(2, 7)
        v.ellipse(x, y, r + 1, max(2, r - 1), BLACK)
        v.ellipse(x, y, r, max(1, r - 2), DGREY)
        v.ellipse(x - 1, y + 1, max(1, r - 2), max(1, r - 3), BLACK)
        v.hline(x - r + 1, x + 1, y - max(1, r - 2), LCYAN)
    # the deck round the top, the gate house, a ramp
    dy = 84
    v.rect(26, dy, 140, dy + 6, BLACK)
    v.rect(27, dy + 1, 139, dy + 5, LGREY)
    v.hline(27, 139, dy + 3, DGREY)
    for x in range(30, 138, 9):
        v.rect(x, dy + 4, x + 5, dy + 6, DGREY)
    v.line(140, dy + 6, 132, dy + 18, LGREY)
    v.line(144, dy + 2, 136, dy + 16, DGREY)
    # the glass globe
    gy = dy
    hex_dome(v, cx, gy, 44, 46, WHITE, s=0.5,
             panes=lambda x, y: (WHITE if (x - cx + 20) ** 2 + (y - gy + 30) ** 2 < 30 else
                                 LCYAN if y < gy - 18 + (x - cx) // 6 else LBLUE))
    # market roofs under the glass
    for x, w, h, c in ((50, 10, 8, LRED), (62, 8, 12, YELLOW), (96, 12, 9, LMAGENTA),
                       (110, 8, 6, LGREEN), (72, 6, 5, RED)):
        v.rect(x, gy - h, x + w, gy, BLACK)
        v.rect(x + 1, gy - h + 1, x + w - 1, gy, c)
        v.px(x + w // 2, gy - h + 3, WHITE)
    v.ellipse(cx, gy, 45, 2, BLACK)
    v.hline(cx - 44, cx + 44, gy, LGREY)
    tape_patch(v, 104, 56, 4)
    # the gate house in front of the glass
    gx1, gx2 = 72, 92
    v.rect(gx1, gy - 16, gx2, gy, BLACK)
    v.rect(gx1 + 1, gy - 15, gx2 - 1, gy, LGREY)
    v.rect(gx1 + 1, gy - 15, gx2 - 1, gy - 13, DGREY)
    v.rect(cx - 3, gy - 11, cx + 3, gy, BLACK)
    v.rect(cx - 2, gy - 10, cx + 2, gy, LCYAN)
    v.px(gx1 + 3, gy - 8, LGREEN)
    v.px(gx2 - 3, gy - 8, LRED)
    for k in range(3):
        v.hline(cx - 4 - k, cx + 4 + k, gy + 1 + k, DGREY)
    # antennas with lights
    for x, h, c in ((30, 10, LRED), (136, 14, LRED), (120, 8, LGREEN)):
        v.vline(x, dy - h, dy, LGREY)
        v.px(x, dy - h - 1, c)
    # the docking arm on the left, where the ship comes in (film 39)
    v.line(26, dy + 3, 24, 100, LGREY)
    v.rect(16, 100, 40, 104, BLACK)
    v.rect(17, 101, 39, 103, LGREY)
    v.px(18, 101, LGREEN)
    v.px(38, 101, LGREEN)
    # the giant neon price tag on a string (the joke)
    v.line(124, 50, 138, 40, LGREY)
    tag = [(134, 38), (156, 38), (156, 54), (134, 54), (128, 46)]
    v.poly([(x + 1, y + 1) for x, y in tag], BLACK)
    v.poly(tag, LMAGENTA)
    v.ellipse(132, 46, 1, 1, BLACK)
    H.text(v, 137, 41, "SALE", WHITE)
    H.text(v, 137, 47, "!!!", YELLOW)
    H.neon(v, 59, 140, "HAGGLESTONE", LMAGENTA)
    H.text(v, 64, 151, "NO REFUNDS", YELLOW)
    import flight3
    flight3.warship(v, 4, 14, 0.45, rnd)
    flight3.warship(v, 96, 6, 0.35, rnd)
    return p


def space_pic_v1():
    rnd = random.Random(1391)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    H.stars(v, rnd, 90)
    moon(v, 132, 26, 17, rnd)
    cloud_horizon(v, 0, 159, 140, 167, rnd)
    # the asteroid, lower middle, its underside in the clouds
    pts = []
    for k in range(36):
        a = k / 36 * math.pi * 2
        r = 1 + 0.1 * math.sin(a * 5 + 2) + 0.06 * math.sin(a * 11)
        pts.append((int(84 + 44 * r * math.cos(a)), int(128 + 20 * r * math.sin(a))))
    v.poly([(x, y + 1) for x, y in pts], BLACK)
    v.poly(pts, DGREY)
    for _ in range(14):
        x, y = rnd.randrange(50, 120), rnd.randrange(122, 142)
        r = rnd.randrange(2, 6)
        v.ellipse(x, y, r, max(1, r // 2), BROWN)
    v.hline(52, 116, 112, LGREY)
    # the stem up from the rock
    v.rect(78, 70, 90, 114, BLACK)
    v.rect(79, 70, 89, 114, DGREY)
    v.vline(81, 70, 114, LGREY)
    for y in range(76, 112, 6):
        v.hline(79, 89, y, BLACK)
        v.px(86, y + 3, YELLOW)
    # the saucer city: two tiers with window bands (reference 1)
    def disc(cy, rx, ry, top, rim):
        v.ellipse(84, cy, rx + 1, ry + 1, BLACK)
        v.ellipse(84, cy, rx, ry, top)
        v.rect(84 - rx, cy, 84 + rx, cy + 3, BLACK)
        v.rect(84 - rx + 1, cy, 84 + rx - 1, cy + 2, rim)
        for x in range(84 - rx + 3, 84 + rx - 2, 2):
            if rnd.random() < 0.7:
                v.px(x, cy + 1, rnd.choice((YELLOW, LCYAN, YELLOW, WHITE)))
        v.ellipse(84, cy + 4, rx - 4, 2, BLACK)
    disc(68, 60, 9, BROWN, DGREY)
    disc(56, 46, 9, BROWN, DGREY)
    v.hline(50, 118, 51, LRED)                                         # the lit edge
    disc(46, 30, 7, LRED, DGREY)
    # towers on top
    for x, h in ((70, 10), (76, 16), (82, 22), (88, 14), (94, 18), (100, 9)):
        v.rect(x, 40 - h, x + 3, 40, BLACK)
        v.rect(x + 1, 41 - h, x + 2, 40, LGREY)
        v.px(x + 1, 39 - h, YELLOW)
    # docking arms; the left one is where the ship docks (film 39)
    for x1, y1, x2, y2 in ((26, 71, 34, 100), (142, 71, 150, 96)):
        v.line(x1, y1, x2, y2, LGREY)
        v.line(x1 + 1, y1, x2 + 1, y2, BLACK)
    v.rect(22, 100, 40, 104, BLACK)
    v.rect(23, 101, 39, 103, LGREY)
    v.px(24, 101, LGREEN)
    v.px(38, 101, LGREEN)
    v.rect(140, 96, 156, 100, BLACK)
    v.rect(141, 97, 155, 99, LGREY)
    H.neon(v, 61, 118, "HAGGLESTONE", LMAGENTA)
    H.text(v, 74, 130, "FREE PORT", YELLOW)
    # traffic and the fleet
    import flight3
    flight3.warship(v, 6, 20, 0.5, rnd)
    flight3.warship(v, 52, 8, 0.4, rnd)
    for x, y in ((128, 86), (8, 84)):
        v.rect(x, y, x + 5, y + 1, LGREY)
        v.px(x + 6, y, LCYAN)
    return p


# ------------------------------------------------------------------ 140
def dock_pic():
    rnd = random.Random(1401)
    p = Picture()
    v = p.vis
    panel_wall(v, 0, 0, 159, 112, rnd)
    girders(v, 10, rnd)
    # the panoramic window onto the planet
    wx1, wy1, wx2, wy2 = 4, 18, 92, 62
    v.rect(wx1, wy1, wx2, wy2, BLACK)
    H.stars(v, rnd, 0)
    for _ in range(40):
        v.px(rnd.randrange(wx1, wx2), rnd.randrange(wy1, wy2 - 14), rnd.choice((WHITE, LGREY)))
    # the crater field outside, and the edge of the glass globe
    v.rect(wx1, wy2 - 10, wx2, wy2, BLUE)
    for x in range(wx1, wx2 + 1):
        v.px(x, wy2 - 10 + int(1.5 * math.sin(x * 0.2)), CYAN)
    for x, r in ((14, 4), (40, 3), (56, 5), (84, 3)):
        v.ellipse(x, wy2 - 4, r, 2, BLACK)
        v.hline(x - r + 1, x, wy2 - 6, LCYAN)
    hex_dome(v, 100, wy2 - 9, 52, 40, LGREY, s=0.5, ylim=wy2 - 9,
             clip=(wx1, wy1, wx2, wy2),
             panes=lambda x, y: (LBLUE if x <= wx2 and (x * 3 + y * 5) % 11 == 0 else None))
    v.rect(56, 40, 63, 42, LGREY)                                     # a ship going by
    v.px(55, 41, LCYAN)
    v.rect(wx2 + 3, wy1 - 2, 97, wy2 + 2, DGREY)
    window_frame(v, wx1, wy1, wx2, wy2, (34, 63))
    # a trim band with hazard stripes along the wall's foot
    v.rect(0, 100, 159, 106, BLACK)
    for x in range(0, 160, 6):
        v.rect(x, 101, x + 2, 105, YELLOW)
    v.rect(0, 107, 159, 112, DGREY)
    v.hline(0, 159, 107, LGREY)
    # pipes along the wall under the window
    for y, c in ((70, LBLUE), (74, BROWN)):
        v.hline(0, 96, y, BLACK)
        v.hline(0, 96, y + 1, c)
        v.hline(0, 96, y + 2, BLACK)
    # the way to the market: a lit arch on the right
    v.rect(144, 58, 159, 112, BLACK)
    v.ellipse(152, 60, 9, 5, BLACK)
    v.vline(144, 58, 112, LMAGENTA)
    v.line(144, 58, 150, 55, LMAGENTA)
    for y in range(64, 110, 8):
        v.hline(148, 159, y, MAGENTA)
    H.neon(v, 108, 30, "MARKET", LMAGENTA)
    v.line(136, 33, 150, 33, LMAGENTA)
    v.line(150, 33, 148, 31, LMAGENTA)
    v.line(150, 33, 148, 35, LMAGENTA)
    import hag3
    if hag3.ON:
        hag3.dock_floor(v)
    else:
        tiles(v, 112, 167, LGREY, DGREY, LCYAN)
    v.ellipse(44, 140, 36, 10, YELLOW)                                # the pad
    v.ellipse(44, 140, 34, 9, LGREY)
    v.ellipse(44, 140, 22, 5, YELLOW)
    v.ellipse(44, 140, 21, 4, LGREY)
    ship = H.half_ship(2)
    h, w = ship.shape
    H.paste(v, ship, 44 - w // 2, 136 - h)
    H.booth(v, 98, 52, 138, 112)
    v.rect(98, 40, 138, 41, LCYAN)                                    # a holo strip above
    v.rect(140, 100, 152, 112, BLACK)                                 # the crate of forms
    v.rect(141, 101, 151, 112, BLUE)
    v.rect(142, 96, 148, 100, WHITE)
    v.hline(142, 148, 98, LGREY)
    p.pri.hline(0, 159, 117, 0)
    p.pri.hline(0, 159, 166, 0)
    p.pri.vline(1, 117, 166, 0)
    sx1 = 44 - w // 2 + 4
    for y in (126, 136):
        p.pri.hline(sx1, sx1 + w - 8, y, 0)
    p.pri.vline(sx1, 126, 136, 0)
    p.pri.vline(sx1 + w - 8, 126, 136, 0)
    return p


# ------------------------------------------------------------------ 141
def shopper(v, cx, base, kind, c, rnd):
    """A small alien silhouette on the gallery (head and shoulders)."""
    v.rect(cx - 3, base - 6, cx + 3, base, BLACK)
    v.rect(cx - 2, base - 5, cx + 2, base, c)
    if kind == 0:                                                    # round head
        v.ellipse(cx, base - 9, 3, 3, BLACK)
        v.ellipse(cx, base - 9, 2, 2, c)
    elif kind == 1:                                                  # eye stalks
        v.ellipse(cx, base - 8, 2, 2, BLACK)
        v.line(cx - 1, base - 9, cx - 3, base - 13, BLACK)
        v.line(cx + 1, base - 9, cx + 3, base - 13, BLACK)
        v.px(cx - 3, base - 14, WHITE)
        v.px(cx + 3, base - 14, WHITE)
    elif kind == 2:                                                  # tall dome
        v.ellipse(cx, base - 11, 2, 5, BLACK)
        v.ellipse(cx, base - 11, 1, 4, c)
        v.px(cx, base - 12, YELLOW)
    elif kind == 3:                                                  # horns
        v.ellipse(cx, base - 9, 3, 2, BLACK)
        v.line(cx - 3, base - 10, cx - 5, base - 14, WHITE)
        v.line(cx + 3, base - 10, cx + 5, base - 14, WHITE)
    else:                                                            # a robot
        v.rect(cx - 2, base - 11, cx + 2, base - 7, BLACK)
        v.rect(cx - 1, base - 10, cx + 1, base - 8, LGREY)
        v.px(cx, base - 9, LRED)
        v.vline(cx, base - 14, base - 12, LGREY)


def kiosk(v, x1, x2, top, base, c1, c2, sign, sc):
    """A rounded neon kiosk: a capsule roof, a lit counter."""
    cx = (x1 + x2) // 2
    rx = (x2 - x1) // 2
    v.ellipse(cx, top, rx + 1, 7, BLACK)
    v.ellipse(cx, top, rx, 6, c1)
    v.hline(x1 + 2, x2 - 2, top + 2, c2)
    v.rect(x1, top, x2, base, BLACK)
    v.rect(x1 + 1, top + 1, x2 - 1, base, DGREY)
    v.rect(x1 + 1, base - 12, x2 - 1, base, BLUE)
    v.hline(x1 + 1, x2 - 1, base - 12, c2)
    v.hline(x1 + 1, x2 - 1, base - 13, BLACK)
    H.neon(v, cx - len(sign) * 2, top - 14, sign, sc)


def market_pic():
    rnd = random.Random(1411)
    p = Picture()
    v = p.vis
    # inside the glass globe: stars through the panes, the market's
    # upper storeys standing round under the glass
    inside_sky(v, 66, rnd)
    moon(v, 24, 14, 8, rnd)
    station_towers(v, 0, 159, 66, random.Random(7))
    tape_patch(v, 116, 12, 5)
    # the gallery: a walkway with a railing and shoppers
    v.rect(0, 67, 159, 80, DGREY)
    v.hline(0, 159, 67, LGREY)
    v.hline(0, 159, 80, BLACK)
    srnd = random.Random(14)
    for k, x in enumerate(range(6, 156, 11)):
        shopper(v, x + srnd.randrange(-2, 3), 77, srnd.randrange(5),
                srnd.choice((GREEN, BROWN, MAGENTA, LBLUE, CYAN, RED)), srnd)
    v.hline(0, 159, 74, LRED)                                        # the railing
    for x in range(0, 160, 5):
        v.vline(x, 74, 79, LRED)
    v.hline(0, 159, 79, LRED)
    # the deck wall behind the stalls
    panel_wall(v, 0, 81, 159, 118, rnd, BLUE, BLACK)
    v.hline(0, 159, 81, LCYAN)
    # FUEL and BITS
    kiosk(v, 6, 50, 92, 118, YELLOW, BROWN, "FUEL", YELLOW)
    v.rect(10, 95, 20, 116, BLACK)
    v.rect(11, 96, 19, 116, LRED)
    v.rect(12, 98, 18, 102, BLACK)
    H.text(v, 13, 98, "88", LGREEN)
    v.line(19, 106, 26, 113, BLACK)
    H.text(v, 30, 95, "CASH", WHITE)
    H.text(v, 30, 101, "ONLY", WHITE)
    kiosk(v, 58, 96, 94, 118, LMAGENTA, MAGENTA, "BITS", LMAGENTA)
    for x, y, c in ((62, 105, LCYAN), (70, 104, YELLOW), (82, 105, LGREEN), (90, 103, WHITE),
                    (66, 99, LRED), (86, 99, LBLUE)):
        v.rect(x, y, x + 3, y + 2, BLACK)
        v.rect(x, y, x + 2, y + 1, c)
    # the auction house: gold and red, a holo sign, the big door
    v.rect(102, 82, 159, 118, BLACK)
    v.rect(103, 83, 159, 118, RED)
    for x in range(106, 159, 10):
        v.rect(x, 86, x + 1, 118, LRED)
    v.rect(102, 82, 159, 84, YELLOW)
    v.poly([(100, 82), (130, 70), (160, 82)], BLACK)                 # a gold pediment
    v.poly([(103, 81), (130, 71), (159, 81)], YELLOW)
    v.poly([(110, 80), (130, 74), (152, 80)], BROWN)
    H.neon(v, 110, 87, "AUCTION", YELLOW)
    dx1, dx2 = 116, 138
    v.rect(dx1, 96, dx2, 118, BLACK)
    v.rect(dx1 + 1, 97, dx2 - 1, 118, BROWN)
    v.vline((dx1 + dx2) // 2, 97, 118, BLACK)
    v.px((dx1 + dx2) // 2 - 2, 108, YELLOW)
    v.px((dx1 + dx2) // 2 + 2, 108, YELLOW)
    v.ellipse((dx1 + dx2) // 2, 96, 11, 3, YELLOW)
    H.text(v, 112, 60, "TONIGHT", LCYAN)                             # holo text in the window
    v.hline(110, 141, 66, LCYAN)
    import hag3
    if hag3.ON:
        hag3.market_floor(v)
    else:
        tiles(v, 118, 167, DGREY, BLACK, LMAGENTA)
    v.poly([(dx1, 118), (dx2, 118), (dx2 + 10, 167), (dx1 - 10, 167)], RED)
    v.line(dx1, 118, dx1 - 10, 167, YELLOW)
    v.line(dx2, 118, dx2 + 10, 167, YELLOW)
    p.pri.hline(0, 159, 121, 0)
    p.pri.hline(0, 159, 166, 0)
    p.pri.vline(158, 121, 166, 0)
    # the stall keepers stand in the street: Stanley walks round them
    # (GRUNDLE 27 wide, ZIBBO 23 wide, both with their feet at y 122); the
    # bouncer's right half, where he also stands once he has stepped aside
    for x0, x1, y1 in ((H.MARKET["fuel"][0], H.MARKET["fuel"][0] + 26, 130),
                       (H.MARKET["gossip"][0], H.MARKET["gossip"][0] + 22, 130),
                       (136, 157, 129)):
        p.pri.rect(x0, 122, x1, y1, 0)
    return p


# ------------------------------------------------------------------ 142
def bidder(v, cx, y, kind, c, rnd):
    """A bidder seen from behind, sitting: shoulders over the seat back."""
    v.rect(cx - 4, y - 5, cx + 4, y, BLACK)
    v.rect(cx - 3, y - 4, cx + 3, y, c)
    top = y - 5
    if kind == 0:                                                    # big round head
        v.ellipse(cx, top - 4, 4, 4, BLACK)
        v.ellipse(cx, top - 4, 3, 3, c)
    elif kind == 1:                                                  # eye stalks
        v.ellipse(cx, top - 2, 3, 2, BLACK)
        v.ellipse(cx, top - 2, 2, 1, c)
        v.line(cx - 1, top - 3, cx - 3, top - 9, BLACK)
        v.line(cx + 1, top - 3, cx + 3, top - 9, BLACK)
        v.ellipse(cx - 3, top - 10, 1, 1, WHITE)
        v.ellipse(cx + 3, top - 10, 1, 1, WHITE)
    elif kind == 2:                                                  # a tall cone
        v.poly([(cx - 3, top), (cx, top - 11), (cx + 3, top)], BLACK)
        v.poly([(cx - 2, top), (cx, top - 9), (cx + 2, top)], c)
    elif kind == 3:                                                  # horns
        v.ellipse(cx, top - 3, 3, 3, BLACK)
        v.ellipse(cx, top - 3, 2, 2, c)
        v.line(cx - 3, top - 4, cx - 6, top - 9, WHITE)
        v.line(cx + 3, top - 4, cx + 6, top - 9, WHITE)
    elif kind == 4:                                                  # a robot
        v.rect(cx - 3, top - 7, cx + 3, top, BLACK)
        v.rect(cx - 2, top - 6, cx + 2, top - 1, LGREY)
        v.vline(cx, top - 11, top - 8, LGREY)
        v.px(cx, top - 12, LRED)
    elif kind == 5:                                                  # a long neck
        v.rect(cx - 1, top - 12, cx + 1, top, BLACK)
        v.vline(cx, top - 12, top, c)
        v.ellipse(cx + 1, top - 13, 3, 2, BLACK)
        v.ellipse(cx + 1, top - 13, 2, 1, c)
    elif kind == 6:                                                  # a jelly dome
        v.ellipse(cx, top - 4, 5, 4, BLACK)
        v.ellipse(cx, top - 4, 4, 3, LCYAN)
        v.px(cx - 1, top - 5, WHITE)
    else:                                                            # fins
        v.ellipse(cx, top - 3, 3, 3, BLACK)
        v.ellipse(cx, top - 3, 2, 2, c)
        v.poly([(cx - 3, top - 2), (cx - 7, top - 7), (cx - 2, top - 5)], c)
        v.poly([(cx + 3, top - 2), (cx + 7, top - 7), (cx + 2, top - 5)], c)


def seat_row(v, y, heads, rnd):
    v.rect(0, y, 159, y + 6, BLACK)
    v.rect(0, y + 1, 159, y + 5, MAGENTA)
    v.hline(0, 159, y + 3, LMAGENTA)
    for k, hx in enumerate(heads):
        bidder(v, hx, y, rnd.randrange(8), rnd.choice((GREEN, BROWN, LBLUE, RED, CYAN, DGREY,
                                                         LGREEN, YELLOW)), rnd)


# the audience: (cx, feet y, kind, scale); folk3.alien draws the kinds
CROWD = [
    (18, 121, "longneck"), (31, 122, "slug"), (44, 121, "furball"), (57, 122, "grey"),
    (70, 121, "shroom"), (80, 122, "monk"),
    (121, 121, "twohead"), (134, 122, "bird"), (146, 121, "octo"), (155, 122, "jelly"),
    (40, 134, "robot"), (53, 135, "lizard"), (66, 134, "jelly"), (78, 135, "bird"),
    (122, 135, "grey"), (135, 134, "shroom"), (148, 135, "slug"),
]


def hall_pic(dark=False):
    rnd = random.Random(1421)
    p = Picture()
    v = p.vis
    import hag3
    if dark and hag3.DARK:
        return hag3.dark_hall(hall_pic(), CROWD)
    if dark:
        v.rect(0, 0, 159, 167, BLACK)
        for _ in range(44):
            x, y = rnd.randrange(4, 156), rnd.randrange(30, 150)
            c = rnd.choice((WHITE, YELLOW, LGREEN, LRED, WHITE, LCYAN))
            v.px(x, y, c)
            v.px(x + 2, y, c)
        return p
    # the hall stands right under the glass: stars overhead
    v.rect(0, 0, 159, 118, BLUE)
    inside_sky(v, 34, rnd)
    v.rect(0, 34, 159, 36, BLACK)
    v.hline(0, 159, 35, YELLOW)
    for x in range(4, 160, 8):
        v.px(x, 35, WHITE)
    # balconies left and right, full of glowing eyes
    for x1, x2 in ((0, 22), (138, 159)):
        for y in (36, 60):
            v.rect(x1, y, x2, y + 14, BLACK)
            for x in range(x1 + 2, x2 - 1, 4):
                c = rnd.choice((YELLOW, LGREEN, WHITE, LRED))
                v.px(x, y + 5 + rnd.randrange(3), c)
                v.px(x + 1, y + 5 + rnd.randrange(3), c)
            v.rect(x1, y + 10, x2, y + 14, MAGENTA)
            v.hline(x1, x2, y + 10, LMAGENTA)
    # the stage: a gold rim, a holo screen with the lots
    v.rect(24, 38, 136, 40, BLACK)
    v.rect(24, 24, 136, 40, BLACK)
    v.frame(24, 24, 136, 40, LCYAN)
    H.text(v, 46, 27, "LOT 5", LCYAN)
    H.text(v, 70, 27, "LOT 6", LCYAN)
    H.text(v, 96, 27, "LOT 7", YELLOW)
    H.text(v, 54, 33, "NO REFUNDS", LGREEN)
    for x in range(26, 135, 2):
        v.px(x, 39, BLUE)
    v.rect(20, 100, 150, 112, BLACK)
    v.rect(21, 101, 149, 112, DGREY)
    v.hline(21, 149, 101, YELLOW)
    v.hline(21, 149, 104, LGREY)
    for x in range(24, 150, 12):
        v.px(x, 108, LCYAN)
    # light beams from the dome onto the lots
    for cx in (62, 84, 106):
        for y in range(42, 100):
            w = (y - 42) // 8
            for x in (cx - w, cx + w):
                if (x + y) % 3 == 0:
                    v.px(x, y, LBLUE)
    # the podium
    v.rect(30, 80, 48, 100, BLACK)
    v.rect(31, 81, 47, 100, BROWN)
    v.rect(31, 81, 47, 83, YELLOW)
    H.text(v, 33, 88, "SOLD", YELLOW)
    for y in range(80, 101):
        p.pri.hline(30, 48, y, 7)
    # holo pedestals: lot 5 a glowing bird, lot 6 a crate with eyes, lot 7's base
    for cx in (62, 84, 106):
        v.ellipse(cx, 100, 9, 2, BLACK)
        v.ellipse(cx, 99, 8, 2, LCYAN)
    for cx in (62, 84):
        v.rect(cx - 7, 76, cx + 7, 98, BLACK)
        v.rect(cx - 6, 77, cx + 6, 97, DGREY)
    v.ellipse(62, 88, 3, 4, LCYAN)
    v.px(63, 86, BLACK)
    v.line(59, 90, 56, 93, LCYAN)
    for x in range(56, 70, 3):
        v.vline(x, 77, 97, LGREY)
    v.rect(78, 85, 90, 97, BROWN)
    v.px(82, 90, YELLOW)
    v.px(86, 90, YELLOW)
    # v0.30: no chairs any more; the floor runs up to the stage and the
    # audience stands, every species different, with an aisle up the
    # middle to lot 7 (x 88..112)
    import hag3
    if hag3.ON:
        hag3.hall_floor(v)
    else:
        v.rect(0, 112, 159, 167, MAGENTA)
        for y in range(115, 168, 5):
            v.hline(0, 159, y, RED if y % 10 else MAGENTA)
        for x in range(0, 160, 16):
            v.line(80 + (x - 80) // 3, 112, x, 167, RED)
        v.hline(0, 159, 112, BLACK)
        v.hline(0, 159, 113, LMAGENTA)
    v.rect(88, 113, 112, 136, RED)                                   # a red runner
    v.vline(88, 113, 136, YELLOW)
    v.vline(112, 113, 136, YELLOW)
    import folk3
    folk3.crowd(p, CROWD)
    # the light panel by the door, the catalogue stand
    px_, py_ = 2, 108
    v.rect(px_, py_, px_ + 9, py_ + 14, BLACK)
    v.rect(px_ + 1, py_ + 1, px_ + 8, py_ + 13, LGREY)
    H.text(v, px_ + 1, py_ + 2, "LT", BLACK)
    v.rect(px_ + 3, py_ + 9, px_ + 6, py_ + 11, BLACK)
    v.px(px_ + 4, py_ + 10, LGREEN)
    sx = 18
    v.rect(sx, 132, sx + 12, 150, BLACK)
    v.rect(sx + 1, 133, sx + 11, 150, BLUE)
    for k in range(3):
        v.rect(sx + 2, 129 - k, sx + 10, 131 - k, WHITE)
    v.hline(sx + 2, sx + 10, 132, LCYAN)
    for y in range(129, 151):
        p.pri.hline(sx, sx + 12, y, band(150))
    p.pri.hline(sx, sx + 12, 150, 0)
    p.pri.hline(0, 87, 136, 0)
    p.pri.hline(113, 159, 136, 0)
    p.pri.vline(87, 113, 136, 0)
    p.pri.vline(113, 113, 136, 0)
    p.pri.hline(87, 113, 113, 0)
    p.pri.vline(1, 136, 167, 0)
    p.pri.vline(158, 136, 167, 0)
    return p
