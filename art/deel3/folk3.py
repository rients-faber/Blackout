"""GGW 3, v0.30 (author: "the bouncer and the other two aliens may look a
lot better; the auctioneer looks backwards with a huge grin; take the
chairs out of the hall and put standing aliens in it, very different
species; go to the extreme").

Drawing functions only:
 - fuel_seller, gossip, bouncer, auctioneer: view 31 loops 0-2 and 4
   (haggle.view_folk uses these when FOLK3 is on). Same cel sizes and
   bottom-left spots as before, so the logic does not change.
 - crowd(): the standing audience of the auction hall (haggle2.hall_pic),
   every figure with the priority of its own feet.
"""

import random

from agi import *                                    # noqa: F401,F403


def blob(v, cx, cy, rx, ry, c, dark=None, light=None):
    """An outlined ellipse with a dark crescent lower right and a light
    spot upper left."""
    v.ellipse(cx, cy, rx + 1, ry + 1, BLACK)
    if dark is not None:
        v.ellipse(cx, cy, rx, ry, dark)
        v.ellipse(cx - max(1, rx // 4), cy - max(1, ry // 4), max(1, rx - 1), max(1, ry - 1), c)
    else:
        v.ellipse(cx, cy, rx, ry, c)
    if light is not None and rx > 1 and ry > 1:
        v.px(cx - rx // 2, cy - ry // 2, light)
        if rx > 3:
            v.px(cx - rx // 2 + 1, cy - ry // 2, light)


# ----------------------------------------------------------- the market
def fuel_seller(v, cx, base, k):
    """A squat orange alien with a frog's mouth and two tusks, goggles up
    on his brow, brown overalls with a pocket, a fuel hose and nozzle that
    he waves about (k)."""
    cx -= 1
    # boots
    for bx in (cx - 4, cx + 3):
        v.rect(bx - 2, base - 3, bx + 2, base, BLACK)
        v.rect(bx - 1, base - 2, bx + 1, base - 1, DGREY)
    # overalls: a pear of a body
    v.ellipse(cx, base - 11, 8, 9, BLACK)
    v.ellipse(cx, base - 11, 7, 8, BROWN)
    v.ellipse(cx + 3, base - 9, 4, 6, RED)          # shade
    v.ellipse(cx - 1, base - 12, 6, 7, BROWN)
    v.rect(cx - 3, base - 14, cx + 2, base - 9, BLACK)   # bib pocket
    v.rect(cx - 2, base - 13, cx + 1, base - 10, BROWN)
    v.px(cx - 1, base - 12, YELLOW)                  # a pen
    v.vline(cx - 1, base - 15, base - 13, YELLOW)
    v.vline(cx - 5, base - 19, base - 13, YELLOW)    # strap buckles
    v.vline(cx + 4, base - 19, base - 13, YELLOW)
    # head: a wide orange dome straight on the shoulders
    v.ellipse(cx, base - 23, 8, 6, BLACK)
    v.ellipse(cx, base - 23, 7, 5, LRED)
    v.ellipse(cx + 3, base - 21, 4, 3, RED)
    v.ellipse(cx - 1, base - 24, 6, 4, LRED)
    v.px(cx - 4, base - 26, YELLOW)                  # shine
    v.px(cx - 3, base - 27, YELLOW)
    # goggles pushed up on the brow
    v.rect(cx - 6, base - 29, cx + 6, base - 27, BLACK)
    for gx in (cx - 3, cx + 3):
        v.ellipse(gx, base - 29, 2, 2, BLACK)
        v.ellipse(gx, base - 29, 1, 1, LCYAN)
        v.px(gx - 1, base - 30, WHITE)
    # little eyes under them, a wide mouth with two tusks
    v.px(cx - 3, base - 25, BLACK)
    v.px(cx + 2, base - 25, BLACK)
    v.px(cx - 3, base - 26, WHITE)
    v.px(cx + 2, base - 26, WHITE)
    v.hline(cx - 5, cx + 5, base - 21, BLACK)
    v.px(cx - 5, base - 22, BLACK)
    v.px(cx + 5, base - 22, BLACK)
    v.px(cx - 3, base - 22, WHITE)                   # tusks up
    v.px(cx + 3, base - 22, WHITE)
    # arms: the left one on the hip, the right one waves the nozzle
    v.line(cx - 8, base - 15, cx - 6, base - 9, BLACK)
    v.line(cx - 7, base - 15, cx - 5, base - 10, LRED)
    hy = base - 18 + 2 * k
    v.line(cx + 7, base - 15, cx + 10, hy, BLACK)
    v.line(cx + 6, base - 15, cx + 9, hy, LRED)
    v.rect(cx + 9, hy - 3, cx + 13, hy, BLACK)       # nozzle
    v.rect(cx + 10, hy - 2, cx + 12, hy - 1, LGREY)
    v.px(cx + 13, hy - 4, LGREEN if k else BLACK)    # a drip
    # the hose runs off to the pump on the left
    v.line(cx + 10, hy + 1, cx + 6, base - 4, BLACK)
    v.line(cx + 6, base - 4, cx - 9, base - 2, BLACK)


def gossip(v, cx, base, k):
    """A tiny old alien in a patterned robe: huge floppy ears, a long
    drooping nose, sleepy eyes, a red fez with a tassel and a cane. In cel
    1 he leans in, a hand at his mouth, and an ear twitches up."""
    # robe
    v.poly([(cx - 6, base), (cx - 3, base - 13), (cx + 3, base - 13), (cx + 6, base)], BLACK)
    v.poly([(cx - 5, base - 1), (cx - 2, base - 12), (cx + 2, base - 12), (cx + 5, base - 1)],
           MAGENTA)
    v.poly([(cx + 1, base - 1), (cx + 1, base - 12), (cx + 2, base - 12), (cx + 5, base - 1)],
           BLUE)
    for y in range(base - 10, base - 1, 3):          # a pattern of little stars
        v.px(cx - 1 + (y % 2), y, YELLOW)
    v.hline(cx - 5, cx + 5, base - 1, YELLOW)        # the hem
    v.px(cx - 3, base, BLACK)
    v.px(cx + 3, base, BLACK)
    # the cane
    v.vline(cx - 8, base - 12, base, BLACK)
    v.vline(cx - 7, base - 12, base - 1, BROWN)
    v.hline(cx - 8, cx - 6, base - 12, BROWN)
    # the hand on the cane, the other one at his mouth in cel 1
    v.px(cx - 6, base - 9, YELLOW)
    v.line(cx - 4, base - 10, cx - 6, base - 9, BLACK)
    # head: a wrinkled yellow pear
    v.ellipse(cx, base - 18, 5, 5, BLACK)
    v.ellipse(cx, base - 18, 4, 4, YELLOW)
    v.ellipse(cx + 2, base - 17, 2, 3, BROWN)
    v.ellipse(cx - 1, base - 18, 3, 3, YELLOW)
    v.hline(cx - 2, cx + 1, base - 21, BROWN)        # wrinkles
    # the ears: huge, floppy, pink inside
    for d in (-1, 1):
        up = 3 if (k and d == 1) else 0
        ex, ey = cx + d * 8, base - 18 - up
        v.ellipse(ex, ey, 4, 3, BLACK)
        v.ellipse(ex, ey, 3, 2, YELLOW)
        v.ellipse(ex + d, ey, 1, 1, LMAGENTA)
        v.px(ex + d * 3, ey + 2, BLACK)
    # sleepy eyes, half shut
    for ex in (cx - 2, cx + 1):
        v.hline(ex - 1, ex, base - 19, BLACK)
        v.px(ex, base - 18, WHITE)
    # the long drooping nose
    v.line(cx, base - 18, cx + 2, base - 13, BLACK)
    v.line(cx - 1, base - 17, cx + 1, base - 13, LRED)
    v.px(cx + 2, base - 14, LRED)
    # a sly little grin under it
    v.px(cx - 2, base - 15, BLACK)
    v.px(cx - 1, base - 14, BLACK)
    if k:                                            # hand up to the mouth
        v.line(cx + 2, base - 11, cx + 4, base - 15, BLACK)
        v.px(cx + 4, base - 15, YELLOW)
    # the fez with a tassel that swings
    v.rect(cx - 3, base - 26, cx + 2, base - 22, BLACK)
    v.rect(cx - 2, base - 25, cx + 1, base - 22, RED)
    v.vline(cx + 1, base - 25, base - 22, LRED)
    v.hline(cx - 3, cx + 2, base - 22, YELLOW)
    v.line(cx, base - 27, cx + 3 + k, base - 24, BLACK)
    v.px(cx + 3 + k, base - 23, YELLOW)


def bouncer(v, cx, base, aside):
    """A huge rock creature: craggy grey plates with lava glowing in the
    cracks, a small head sunk between boulder shoulders, black shades with a
    glint, an earpiece. aside: he has stepped right and waves you in."""
    if aside:
        cx += 6
    # legs: two stumps
    for lx in (cx - 5, cx + 4):
        v.rect(lx - 3, base - 8, lx + 3, base, BLACK)
        v.rect(lx - 2, base - 7, lx + 2, base - 1, DGREY)
        v.px(lx - 1, base - 6, LGREY)
    # the body: a stack of boulders
    blob(v, cx, base - 18, 10, 10, DGREY, BLACK, LGREY)
    blob(v, cx - 8, base - 30, 6, 6, DGREY, BLACK, LGREY)        # shoulders
    blob(v, cx + 8, base - 30, 6, 6, DGREY, BLACK, LGREY)
    blob(v, cx, base - 28, 7, 7, DGREY, BLACK, LGREY)
    # lava in the cracks
    for pts in (((cx - 4, base - 22), (cx - 1, base - 17), (cx + 3, base - 19)),
                ((cx + 2, base - 12), (cx + 5, base - 9)),
                ((cx - 10, base - 31), (cx - 7, base - 27)),
                ((cx + 7, base - 33), (cx + 10, base - 30))):
        for a, b in zip(pts, pts[1:]):
            v.line(a[0], a[1], b[0], b[1], LRED)
        v.px(pts[0][0], pts[0][1], YELLOW)
    # the head: small, sunk in
    blob(v, cx, base - 38, 4, 4, DGREY, BLACK, LGREY)
    v.rect(cx - 5, base - 40, cx + 5, base - 38, BLACK)          # shades
    v.px(cx - 3, base - 40, WHITE)
    v.px(cx + 2, base - 40, WHITE)
    v.hline(cx - 2, cx + 2, base - 35, BLACK)                     # a flat mouth
    v.px(cx + 5, base - 37, LCYAN)                                # earpiece
    v.line(cx + 5, base - 36, cx + 3, base - 33, BLACK)
    if not aside:                                                 # arms crossed
        v.rect(cx - 11, base - 27, cx + 11, base - 21, BLACK)
        v.rect(cx - 10, base - 26, cx + 10, base - 22, DGREY)
        v.hline(cx - 10, cx + 10, base - 26, LGREY)
        v.vline(cx - 1, base - 26, base - 22, BLACK)
        for fx in (cx - 9, cx + 7):                               # rocky knuckles
            v.px(fx, base - 24, LGREY)
            v.px(fx + 2, base - 24, LGREY)
    else:
        v.line(cx - 11, base - 30, cx - 18, base - 34, BLACK)    # waves you in
        v.line(cx - 11, base - 29, cx - 18, base - 33, DGREY)
        v.rect(cx - 21, base - 37, cx - 17, base - 33, BLACK)
        v.rect(cx - 20, base - 36, cx - 18, base - 34, LGREY)
        v.line(cx + 11, base - 26, cx + 12, base - 18, BLACK)
        v.px(cx + 12, base - 17, LGREY)


def auctioneer(v, cx, base, k):
    """The auctioneer: a slim chrome robot facing the hall, a domed glass
    head with two round eyes and a small speaker mouth, a red bow tie and
    a striped waistcoat; the gavel arm goes up and comes down (k)."""
    # body: a waistcoat
    v.rect(cx - 5, base - 13, cx + 5, base, BLACK)
    v.rect(cx - 4, base - 12, cx + 4, base, LGREY)
    v.rect(cx - 3, base - 11, cx + 3, base, RED)
    for x in range(cx - 2, cx + 3, 2):
        v.vline(x, base - 10, base, LRED)
    v.vline(cx, base - 10, base, BLACK)
    for y in (base - 8, base - 5, base - 2):
        v.px(cx, y, YELLOW)
    # bow tie
    v.poly([(cx - 3, base - 15), (cx, base - 13), (cx - 3, base - 11)], LRED)
    v.poly([(cx + 3, base - 15), (cx, base - 13), (cx + 3, base - 11)], LRED)
    v.px(cx, base - 13, RED)
    # neck
    v.vline(cx, base - 16, base - 14, DGREY)
    # head: a glass dome with the face on a dark screen
    v.ellipse(cx, base - 21, 6, 5, BLACK)
    v.ellipse(cx, base - 21, 5, 4, LGREY)
    v.rect(cx - 4, base - 23, cx + 4, base - 18, BLACK)
    for ex in (cx - 2, cx + 2):
        v.ellipse(ex, base - 21, 1, 1, LCYAN)
        v.px(ex, base - 21, WHITE)
    v.hline(cx - 1, cx + 1, base - 19, LCYAN if k else DGREY)    # talking mouth
    v.px(cx - 4, base - 24, WHITE)                                # the dome's shine
    v.px(cx - 3, base - 25, WHITE)
    v.vline(cx, base - 28, base - 26, DGREY)                      # an antenna
    v.px(cx, base - 29, LRED)
    # the left hand points at the lots
    v.line(cx - 5, base - 11, cx - 5 - 3, base - 15, BLACK)
    v.px(cx - 8, base - 16, LGREY)
    # the gavel
    gy = base - 22 if k == 0 else base - 11
    v.line(cx + 5, base - 11, cx + 9, gy, BLACK)
    v.rect(cx + 8, gy - 3, cx + 13, gy - 1, BLACK)
    v.rect(cx + 9, gy - 2, cx + 12, gy - 2, BROWN)


# --------------------------------------------------------- the audience
def _legs(v, cx, base, c, w=2, gap=2):
    for lx in (cx - gap, cx + gap):
        v.rect(lx - w // 2, base - 5, lx + (w - 1) // 2, base, BLACK)
    v.px(cx - gap, base - 4, c)
    v.px(cx + gap, base - 4, c)


def alien(v, cx, base, kind, s=1.0):
    """A standing alien, seen from behind or three-quarter as it watches
    the stage; s scales (the back row is smaller)."""
    h = int(round(s * 10))
    if kind == 0:      # a classic grey: big bald cranium, thin body, tunic
        _legs(v, cx, base, DGREY, 1, 1)
        v.rect(cx - 3, base - h - 4, cx + 3, base - 5, BLACK)
        v.rect(cx - 2, base - h - 3, cx + 2, base - 5, LBLUE)
        v.vline(cx + 2, base - h - 3, base - 5, BLUE)
        blob(v, cx, base - h - 9, 4, 5, LGREY, DGREY, WHITE)
        v.px(cx - 4, base - h - 9, BLACK)                         # an eye's edge
    elif kind == 1:    # a fat green slug with eye stalks
        v.ellipse(cx, base - 4, 7, 4, BLACK)
        v.ellipse(cx, base - 4, 6, 3, GREEN)
        blob(v, cx, base - h - 2, 5, h // 2 + 2, LGREEN, GREEN, WHITE)
        for d in (-1, 1):
            v.line(cx + d * 2, base - h - 6, cx + d * 5, base - h - 12, BLACK)
            v.ellipse(cx + d * 5, base - h - 13, 1, 1, WHITE)
            v.px(cx + d * 5 + d, base - h - 13, BLACK)
    elif kind == 2:    # a boxy robot with an antenna and a lamp
        _legs(v, cx, base, LGREY, 2, 2)
        v.rect(cx - 5, base - h - 6, cx + 5, base - 5, BLACK)
        v.rect(cx - 4, base - h - 5, cx + 4, base - 6, LGREY)
        v.rect(cx + 2, base - h - 5, cx + 4, base - 6, DGREY)
        v.rect(cx - 3, base - h - 3, cx + 1, base - h, LBLUE)     # a back hatch
        v.rect(cx - 3, base - h - 12, cx + 3, base - h - 7, BLACK)
        v.rect(cx - 2, base - h - 11, cx + 2, base - h - 8, LGREY)
        v.vline(cx, base - h - 16, base - h - 13, BLACK)
        v.px(cx, base - h - 17, LRED)
    elif kind == 3:    # a tall purple long-neck in a cape
        _legs(v, cx, base, MAGENTA, 1, 2)
        v.poly([(cx - 5, base - 4), (cx - 2, base - h - 6), (cx + 2, base - h - 6),
                (cx + 5, base - 4)], BLACK)
        v.poly([(cx - 4, base - 5), (cx - 1, base - h - 5), (cx + 1, base - h - 5),
                (cx + 4, base - 5)], MAGENTA)
        v.line(cx + 1, base - h - 5, cx + 3, base - 5, BLUE)
        v.rect(cx - 1, base - h - 15, cx + 1, base - h - 6, BLACK)
        v.vline(cx, base - h - 15, base - h - 6, LMAGENTA)
        blob(v, cx + 1, base - h - 17, 3, 2, LMAGENTA, MAGENTA, WHITE)
        v.px(cx + 4, base - h - 18, YELLOW)                       # a little horn
    elif kind == 4:    # a jelly blob on a hover ring
        v.ellipse(cx, base - 1, 5, 1, BLACK)
        v.hline(cx - 4, cx + 4, base - 1, LRED)
        blob(v, cx, base - h // 2 - 5, 5, h // 2 + 2, LCYAN, CYAN, WHITE)
        v.ellipse(cx + 1, base - h // 2 - 4, 1, 1, LGREEN)       # something it ate
        v.px(cx - 2, base - h // 2 - 2, WHITE)
    elif kind == 5:    # a lizard in a red cape with a tall crest
        _legs(v, cx, base, GREEN, 2, 2)
        v.poly([(cx - 6, base - 3), (cx - 3, base - h - 5), (cx + 3, base - h - 5),
                (cx + 6, base - 3)], BLACK)
        v.poly([(cx - 5, base - 4), (cx - 2, base - h - 4), (cx + 2, base - h - 4),
                (cx + 5, base - 4)], RED)
        v.line(cx + 2, base - h - 4, cx + 5, base - 4, LRED)
        blob(v, cx, base - h - 8, 3, 3, GREEN, BLACK, LGREEN)
        for i in range(4):
            v.vline(cx - 2 + i, base - h - 14 + abs(i - 1), base - h - 11, YELLOW)
        v.line(cx + 3, base - 6, cx + 7, base - 2, GREEN)        # a tail
    elif kind == 6:    # a squat furry orange ball with curly horns
        _legs(v, cx, base, BROWN, 2, 2)
        blob(v, cx, base - h // 2 - 5, 6, h // 2 + 2, BROWN, RED, YELLOW)
        for x in range(cx - 5, cx + 6, 2):                        # fur tufts
            v.px(x, base - h - 6 + (x % 3), YELLOW)
        for d in (-1, 1):
            v.line(cx + d * 4, base - h - 6, cx + d * 7, base - h - 9, WHITE)
            v.px(cx + d * 8, base - h - 8, WHITE)
    elif kind == 7:    # an octopus in a fishbowl helmet, on a walker
        v.line(cx - 4, base, cx - 2, base - 5, BLACK)
        v.line(cx + 4, base, cx + 2, base - 5, BLACK)
        v.rect(cx - 4, base - 8, cx + 4, base - 5, BLACK)
        v.rect(cx - 3, base - 7, cx + 3, base - 6, YELLOW)
        v.ellipse(cx, base - h - 6, 6, 6, BLACK)
        v.ellipse(cx, base - h - 6, 5, 5, BLUE)
        v.ellipse(cx, base - h - 6, 3, 3, LMAGENTA)
        for d in (-2, 0, 2):
            v.line(cx + d, base - h - 4, cx + d * 2, base - h, LMAGENTA)
        v.px(cx - 3, base - h - 9, WHITE)
        v.px(cx - 2, base - h - 10, WHITE)
    elif kind == 8:    # a mushroom-capped alien in a long coat
        _legs(v, cx, base, BROWN, 1, 2)
        v.rect(cx - 3, base - h - 3, cx + 3, base - 4, BLACK)
        v.rect(cx - 2, base - h - 2, cx + 2, base - 4, BROWN)
        v.vline(cx + 2, base - h - 2, base - 4, BLACK)
        v.rect(cx - 1, base - h - 6, cx + 1, base - h - 3, WHITE)
        v.ellipse(cx, base - h - 8, 7, 3, BLACK)
        v.ellipse(cx, base - h - 8, 6, 2, LRED)
        v.hline(cx - 6, cx + 6, base - h - 6, BLACK)
        for x in (cx - 4, cx, cx + 3):
            v.px(x, base - h - 9, WHITE)
    elif kind == 9:    # a yellow bird-folk with a beak turned to the stage
        _legs(v, cx, base, YELLOW, 1, 1)
        blob(v, cx, base - h // 2 - 4, 4, h // 2 + 1, YELLOW, BROWN, WHITE)
        blob(v, cx - 1, base - h - 6, 3, 3, YELLOW, BROWN, WHITE)
        v.poly([(cx - 4, base - h - 7), (cx - 8, base - h - 6), (cx - 4, base - h - 5)], LRED)
        v.px(cx - 2, base - h - 7, BLACK)
        for i, c in enumerate((LRED, LBLUE, LGREEN)):             # tail feathers
            v.line(cx + 3, base - h // 2 - 3, cx + 7, base - h // 2 - 7 + i * 2, c)
    elif kind == 10:   # a two-headed alien arguing with itself
        _legs(v, cx, base, CYAN, 2, 2)
        v.rect(cx - 5, base - h - 4, cx + 5, base - 5, BLACK)
        v.rect(cx - 4, base - h - 3, cx + 4, base - 5, CYAN)
        v.rect(cx + 2, base - h - 3, cx + 4, base - 5, BLUE)
        for d in (-1, 1):
            blob(v, cx + d * 3, base - h - 7, 2, 2, LGREEN, GREEN, WHITE)
            v.px(cx + d * 5, base - h - 7, BLACK)
    else:              # a hooded monk with two glowing eyes, in profile
        v.poly([(cx - 5, base), (cx - 3, base - h - 6), (cx + 3, base - h - 6),
                (cx + 5, base)], BLACK)
        v.poly([(cx - 4, base - 1), (cx - 2, base - h - 5), (cx + 2, base - h - 5),
                (cx + 4, base - 1)], DGREY)
        v.ellipse(cx, base - h - 8, 4, 4, BLACK)
        v.ellipse(cx + 1, base - h - 8, 3, 3, DGREY)
        v.ellipse(cx - 1, base - h - 8, 2, 2, BLACK)
        v.px(cx - 2, base - h - 8, LGREEN)
        v.px(cx - 1, base - h - 9, LGREEN)


def crowd(p, spots):
    """v0.30: (cx, feet y, name) hand-drawn sprites from folk3_sprites.CROWD,
    each with the priority of its own feet, back to front."""
    import folk3_sprites as S
    for cx, base, name in sorted(spots, key=lambda t: t[1]):
        rows = S.CROWD[name]
        w = max(len(r) for r in rows)
        lay = _canvas(160, 168, rows, cx - w // 2, base - len(rows) + 1)
        m = lay.a != 255
        p.vis.a[m] = lay.a[m]
        p.pri.a[m] = band(base)


def crowd_old(p, spots):
    """Draw standing aliens into a Picture: spots is a list of
    (cx, base, kind, scale). Each one gets the priority of its own feet,
    only on its own pixels; drawn back to front."""
    for cx, base, kind, s in sorted(spots, key=lambda t: t[1]):
        lay = Layer(255)
        alien(lay, cx, base, kind, s)
        m = lay.a != 255
        p.vis.a[m] = lay.a[m]
        p.pri.a[m] = band(base)


# ------------------------------------------- v0.30 hand-drawn sprites
def _canvas(w, h, rows, x0=0, y0=0):
    import folk3_sprites as S
    lay = Layer(255)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            c = S.CMAP.get(ch)
            if c is not None:
                lay.px(x0 + i, y0 + j, c)
    return lay


def _cel(lay, w, h):
    a = lay.a[0:h, 0:w]
    c = Cel.__new__(Cel)
    c.pix = [[None if v_ == 255 else int(v_) for v_ in row] for row in a]
    c.w, c.h = w, h
    return c


def _thick(v, x1, y1, x2, y2, c):
    v.line(x1, y1 - 1, x2, y2 - 1, BLACK)
    v.line(x1, y1 + 1, x2, y2 + 1, BLACK)
    v.line(x1 + 1, y1, x2 + 1, y2, BLACK)
    v.line(x1, y1, x2, y2, c)


def cels_fuel():
    import folk3_sprites as S
    out = []
    for k in (0, 1):
        v = _canvas(27, 32, S.FUEL)
        hy = 13 + 3 * k
        _thick(v, 19, 18, 22, hy, LRED)
        v.rect(21, hy - 3, 26, hy - 1, BLACK)                     # the nozzle
        v.rect(22, hy - 2, 25, hy - 2, LGREY)
        v.px(26, hy - 1, BLACK)
        if k:
            v.px(26, hy, LGREEN)                                  # a drip
            v.px(26, hy + 2, LGREEN)
        v.line(22, hy, 21, 27, BLACK)                             # the hose
        v.line(21, 27, 21, 31, BLACK)
        out.append(_cel(v, 27, 32))
    return out


def cels_gossip():
    import folk3_sprites as S
    out = []
    for k in (0, 1):
        rows = list(S.GOSSIP)
        v = _canvas(23, 29, rows)
        if k:
            v.px(15, 2, 255)                                      # the tassel swings
            v.px(15, 3, 255)
            v.px(16, 1, BLACK)
            v.px(17, 2, YELLOW)
            v.line(16, 18, 15, 13, BLACK)                         # a hand at his mouth
            v.px(14, 12, YELLOW)
            v.px(15, 12, YELLOW)
            for x in range(19, 23):                               # an ear pricks up
                for y in range(5, 10):
                    v.px(x, y - 2, v.a[y, x] if v.a[y, x] != 255 else 255)
        out.append(_cel(v, 23, 29))
    return out


def cels_bouncer():
    import folk3_sprites as S
    body = S.BOUNCER_TOP + S.BOUNCER_TOP[9:13]
    tail = S.BOUNCER_LOW[0:4] + S.BOUNCER_LOW
    still = _canvas(40, 45, body + S.BOUNCER_ARMS + tail, 0, 45 - len(body + S.BOUNCER_ARMS + tail))
    rows = body + S.BOUNCER_WAVE + tail
    y0 = 45 - len(rows)
    aside = _canvas(40, 45, rows, 6, y0)
    _thick(aside, 8, y0 + 18, 2, y0 + 10, DGREY)                  # waves you in
    aside.rect(0, y0 + 6, 4, y0 + 10, BLACK)
    aside.rect(1, y0 + 7, 3, y0 + 9, LGREY)
    return [_cel(still, 40, 45), _cel(aside, 40, 45)]


def cels_auctioneer():
    import folk3_sprites as S
    out = []
    for k in (0, 1):
        v = _canvas(26, 31, S.AUCTION)
        if k == 0:
            _thick(v, 19, 17, 21, 9, LGREY)
            v.rect(19, 5, 25, 8, BLACK)
            v.rect(20, 6, 24, 7, BROWN)
            v.hline(20, 24, 6, YELLOW)
        else:
            _thick(v, 19, 17, 22, 21, LGREY)
            v.rect(20, 20, 25, 23, BLACK)
            v.rect(21, 21, 24, 22, BROWN)
            v.hline(21, 24, 21, YELLOW)
            v.px(10, 10, 255)                                     # the mouth opens
            v.rect(9, 10, 11, 11, LCYAN)
        out.append(_cel(v, 26, 31))
    return out
