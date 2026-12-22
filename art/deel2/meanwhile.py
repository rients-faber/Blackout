"""GGW 2 intro, draft: "Meanwhile, elsewhere in the galaxy..."

v0.23 (the author: the ship was out of proportion and not the one that
lands by the flat): now a close-up of the very ship of room 4
(flat.vex_ship, mirrored, four times as big; the tail runs off the left
edge), Earth with its real coastlines (flight.earth) ahead.

Pic 3 (before v0.23): deep space, Earth big on the right with its moon; Vex Malloc's
black ship, a long arrowhead with red running lights and a hot engine,
races towards it. Through the big canopy we see Vex himself in close-up
(in the style of the GGW 1 hunter: dark helmet, red visor slit, high
black coat collar) wearing big headphones with a microphone, a green
screen in front of him showing the sound he's listening to.
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
from agi import *                                    # noqa: E402

def earth(v, cx, cy, ry):
    """Earth, round on screen (AGI pixels are twice as wide as tall)."""
    rx = ry * 11 // 20
    v.ellipse(cx, cy, rx, ry, BLUE)
    rnd = random.Random(11)
    for _ in range(6):                                   # continents
        x = cx + rnd.randint(-rx + 3, rx - 3)
        y = cy + rnd.randint(-ry * 2 // 3, ry * 2 // 3)
        v.ellipse(x, y, rnd.randint(2, 4), rnd.randint(3, 7), GREEN)
    for _ in range(8):                                   # clouds
        x = cx + rnd.randint(-rx + 2, rx - 2)
        y = cy + rnd.randint(-ry + 4, ry - 4)
        v.hline(x - rnd.randint(1, 3), x + rnd.randint(1, 3), y, WHITE)
    for y in range(max(0, cy - ry), min(168, cy + ry + 1)):   # night side
        for x in range(max(0, cx - rx - 1), min(160, cx + rx + 1)):
            if v.a[y, x] in (BLUE, GREEN, WHITE):
                dx = (x - cx) / rx
                dy = (y - cy) / ry
                if dx + 0.3 * dy < -0.35:
                    v.px(x, y, BLACK)
                elif v.a[y, x] == BLUE and dx + 0.3 * dy > 0.75:
                    v.px(x, y, LBLUE)


def ship(v):
    """The black arrowhead, nose to the right, lit grey along its edges."""
    hull = [(0, 128), (0, 104), (40, 96), (96, 92), (159, 116), (150, 124),
            (96, 136), (30, 140)]
    v.poly(hull, DGREY)
    v.poly([(0, 118), (96, 114), (159, 116), (150, 124), (96, 136), (30, 140),
            (0, 128)], BLACK)                                       # underside
    for a_, b_ in ((hull[1], hull[2]), (hull[2], hull[3]), (hull[3], hull[4])):
        v.line(*a_, *b_, LGREY)                                     # lit top edge
    v.line(0, 118, 96, 114, BLACK)
    v.line(96, 114, 159, 116, BLACK)
    for x in (24, 48, 132):                                         # panel seams
        v.line(x, 99 - x // 12, x + 6, 117, BLACK)
    for (x1, y1), (x2, y2) in (((159, 116), (150, 124)), ((150, 124), (96, 136)),
                               ((96, 136), (30, 140)), ((30, 140), (0, 128))):
        v.line(x1, y1, x2, y2, DGREY)                               # underside edge
    v.poly([(10, 136), (36, 132), (52, 152), (22, 156)], BLACK)    # lower fin
    v.line(22, 156, 52, 152, LGREY)
    v.line(36, 132, 52, 152, DGREY)
    v.line(10, 136, 22, 156, DGREY)
    for x, y in ((158, 116), (52, 152), (2, 104)):                  # red lights
        v.px(x, y, LRED)
        v.px(x - 1, y, RED)
    v.rect(0, 108, 3, 124, RED)                                     # engine glow
    v.rect(0, 112, 1, 120, YELLOW)
    # the canopy: a big glass bubble
    v.poly([(60, 104), (62, 62), (71, 46), (99, 44), (114, 54), (124, 104)], BLACK)
    v.poly([(63, 102), (65, 63), (73, 49), (98, 47), (111, 56), (121, 102)], BLUE)
    v.line(66, 62, 73, 51, LCYAN)                                   # glints
    v.line(66, 66, 69, 62, WHITE)
    v.line(104, 50, 110, 56, LCYAN)


def vex(v):
    """Vex Malloc in the canopy, facing right towards Earth."""
    v.poly([(66, 102), (70, 86), (78, 81), (94, 81), (101, 86), (106, 102)], BLACK)
    v.line(70, 86, 66, 102, DGREY)                                  # coat collar
    v.line(78, 81, 76, 101, DGREY)
    v.line(94, 81, 97, 101, DGREY)
    v.px(96, 92, YELLOW)                                            # a buckle
    v.rect(83, 74, 89, 81, BLACK)                                   # neck
    v.ellipse(86, 63, 7, 12, BLACK)                                 # helmet
    v.ellipse(86, 63, 6, 11, DGREY)
    v.line(82, 53, 86, 52, LGREY)                                   # highlight
    v.px(81, 54, LGREY)
    v.poly([(90, 59), (95, 60), (95, 68), (90, 68)], BLACK)         # face plate
    v.rect(90, 61, 95, 63, LRED)                                    # visor slit
    v.hline(90, 91, 63, RED)
    v.ellipse(83, 63, 3, 6, BLACK)                                  # headphones
    v.ellipse(83, 63, 2, 5, LGREY)
    v.rect(83, 61, 83, 65, DGREY)
    for (x1, y1), (x2, y2) in (((83, 57), (84, 51)), ((84, 51), (89, 50)),
                               ((89, 50), (92, 53))):
        v.line(x1, y1, x2, y2, LGREY)                               # headband
    v.line(84, 69, 93, 71, LGREY)                                   # microphone
    v.rect(94, 70, 95, 72, LRED)
    # the green screen with the sound waves he listens to
    v.rect(104, 76, 118, 94, BLACK)
    v.rect(105, 77, 117, 93, GREEN)
    for i, h in enumerate((2, 6, 3, 9, 4, 1, 7, 3, 5, 2, 8, 4, 2)):
        v.vline(105 + i, 85 - h // 2, 85 + h // 2, LGREEN)
    v.rect(60, 100, 124, 106, BLACK)                                # dashboard
    for x in range(66, 120, 8):
        v.px(x, 102, (LRED, YELLOW, LGREEN)[x % 3])


NOSE_X, BELLY_Y, S = 154, 150, 4      # v0.23: the ship of room 4, close up
SCREEN_X, SCREEN_Y = 69, 86           # view 5 (bottom left) in the canopy


def P(dx, dy):
    """flat.vex_ship's units (nose at 0, dy up, x1.5 for AGI's tall pixels),
    mirrored (nose to the right) and blown up S times."""
    return (NOSE_X - dx * S, BELLY_Y - round(dy * 1.5 * S))


def hull(v):
    v.poly([P(0, 5), P(14, 10), P(34, 11), P(40, 7), P(40, 0), P(12, 0)], DGREY)
    v.poly([P(0, 5), P(12, 0), P(40, 0), P(40, 3), P(10, 3)], BLACK)
    v.line(*P(0, 5), *P(14, 10), LGREY)
    v.line(*P(14, 10), *P(34, 11), LGREY)
    v.line(*P(0, 5), *P(10, 3), BLACK)
    v.line(*P(0, 5), *P(12, 0), DGREY)                              # the belly's rim
    v.line(*P(12, 0), *P(40, 0), DGREY)
    for d in (16, 24, 32):                                          # belly plates
        x, y = P(d, 0)
        v.line(x, y - 1, x + 2, P(0, 3)[1] + 1, DGREY)
    for d in (6, 22, 30):                                           # panel seams
        x, y = P(d, 9 if d > 12 else 7)
        v.line(x, y + 1, x - 3, P(0, 3)[1] - 1, BLACK)
    for d in (9, 18, 26):                                           # running lights
        x, y = P(d, 2)
        v.px(x, y, LRED)
    x, y = P(0, 5)
    v.rect(x - 1, y - 1, x, y, LRED)                                # nose light


def ship_big(v):
    hull(v)
    v.poly([P(30, 11), P(38, 19), P(41, 19), P(40, 7)], DGREY)     # tail fin
    v.line(*P(30, 11), *P(38, 19), LGREY)
    v.line(*P(38, 19), *P(41, 19), LGREY)
    v.line(*P(32, 11.5), *P(39, 17.5), BLACK)
    x, y = P(38, 19)
    v.rect(x - 1, y, x, y + 1, LRED)
    # the canopy, a little taller than the far-off ship's (we're close)
    v.poly([P(15, 10), P(20, 16), P(28, 16), P(31, 11)], BLACK)
    v.poly([P(16, 10), P(20, 15.6), P(28, 15.6), P(30, 11)], BLUE)


def draw(v):
    rnd = random.Random(7)
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(90):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, DGREY, DGREY)))
    import flight
    flight.earth(v, 128, 34, 26)
    v.ellipse(150, 70, 3, 6, LGREY)                                 # the moon
    v.px(149, 69, DGREY)
    v.px(151, 73, DGREY)
    ship_big(v)
    # Vex in the canopy: drawn apart and shifted in
    lay = Layer(255)
    vex(lay)
    lay.rect(60, 100, 124, 106, 255)                                # no dashboard
    lay.rect(104, 76, 118, 94, 255)                                 # nor screen
    ox, oy = -28, 10
    cx1, cy1 = P(30, 16)
    cx2, cy2 = P(16, 10)
    for y in range(168):
        for x in range(160):
            c = lay.a[y, x]
            if c != 255 and 0 <= y + oy < 168 and 0 <= x + ox < 160:
                if v.a[y + oy, x + ox] == BLUE:
                    v.px(x + ox, y + oy, c)
    # his green screen, in front of him (view 5 dances on it)
    v.rect(SCREEN_X - 1, SCREEN_Y - 15, SCREEN_X + 13, SCREEN_Y + 1, BLACK)
    v.rect(SCREEN_X, SCREEN_Y - 14, SCREEN_X + 12, SCREEN_Y, GREEN)
    # glints on the glass
    a_ = P(19, 14.5)
    v.line(a_[0], a_[1], a_[0] - 5, a_[1], LCYAN)
    b_ = P(29, 12)
    v.line(b_[0], b_[1], b_[0] + 2, b_[1] - 4, WHITE)


def build(out_dir, preview_dir=None, num=3):
    pic = Picture()
    draw(pic.vis)
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    pic.save(f"{out_dir}/pic/{num}.agipic")
    if preview_dir:
        img = Layer(0)
        img.a[:] = pic.vis.a
        render(img.a, 4).save(f"{preview_dir}/meanwhile.png")


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
