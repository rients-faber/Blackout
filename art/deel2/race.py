"""GGW 2: the chase (the author's idea and picture): the heroes flee from
Vex in Rients's Citroen Acadiane down a Dutch motorway (an A7: three lanes,
a solid white line along each edge), seen from behind the van, a windmill
and a church on the horizon. Zigzag between the cars, dodge Vex's shots,
and escape under the viaduct.

Pictures:
 37  the motorway in perspective (horizon y 70, the road's middle at x 80)
 38  the viaduct from the side, with a ditch and ducks in front
Views:
 53  the Acadiane from behind: 0 straight, 1 leaning left, 2 leaning right
 54  cars from behind: 4 colours (loops) x 5 sizes (cels)
 55  a dash of the lane line (5 sizes)
 56  a roadside tree (5 sizes)
 57  Vex's black ship seen from behind/above (2 cels, engine flicker)
 58  Vex's laser bolt (2 cels)
 59  the viaduct coming closer (5 sizes)
 61  Vex standing in the hatch of his hovering ship over the flats
 62  the explosion (4 cels)
 63  Vex hanging from a parachute (2 cels)
 64  the Acadiane from the side (2 cels, wheels turning)
 65  Vex's ship from the side, flying (2 cels)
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

HOR = 70


def layer_cel(draw, w, h):
    from views import layer_cel as lc
    return lc(draw, w, h)


def half_road(y):
    """Half the road's width at screen row y (2 at the horizon)."""
    d = y - HOR
    return 2 + d * 68 // 96


def cloud(v, x, y, s):
    for dx, dy, r in ((0, 0, 1.0), (-1.0, 0.3, 0.7), (1.0, 0.3, 0.7), (0.4, -0.5, 0.6)):
        rx = max(2, round(s * r))
        v.ellipse(round(x + dx * s), round(y + dy * s * 0.6), rx, max(1, rx // 2), WHITE)


def windmill(v, x, base):
    v.poly([(x - 3, base), (x - 2, base - 12), (x + 2, base - 12), (x + 3, base)], BROWN)
    v.rect(x - 2, base - 14, x + 2, base - 12, BLACK)
    v.line(x - 7, base - 21, x + 7, base - 7, WHITE)
    v.line(x - 7, base - 7, x + 7, base - 21, WHITE)
    v.px(x, base - 14, BLACK)


def church(v, x, base):
    v.rect(x - 2, base - 12, x + 2, base, LRED)
    v.poly([(x - 2, base - 12), (x, base - 22), (x + 2, base - 12)], BLUE)
    v.px(x, base - 23, YELLOW)
    v.rect(x - 9, base - 6, x - 3, base, LRED)
    v.poly([(x - 10, base - 6), (x - 6, base - 9), (x - 2, base - 6)], RED)
    v.rect(x + 3, base - 5, x + 10, base, LRED)
    v.poly([(x + 2, base - 5), (x + 6, base - 8), (x + 11, base - 5)], RED)


def draw_road(v):
    rnd = random.Random(37)
    v.rect(0, 0, 159, HOR, LCYAN)
    for y in range(0, 26):
        for x in range(160):
            if (x + y) % 2 == 0 or y < 12:
                v.px(x, y, LBLUE)
    cloud(v, 104, 16, 10)
    cloud(v, 40, 26, 6)
    cloud(v, 142, 34, 5)
    for x in range(0, 160):                                # the far tree line
        top = HOR - 4 - (x * 7 + (x // 5) * 3) % 4
        v.vline(x, top, HOR, BLUE)
    windmill(v, 62, HOR - 2)
    church(v, 98, HOR - 1)
    for y in range(HOR + 1, 168):                          # fields and the road
        hw = half_road(y)
        for x in range(160):
            v.px(x, y, GREEN if (x * 3 + y * 7) % 13 else LGREEN)
        v.hline(80 - hw, 80 + hw, y, DGREY)
        v.px(80 - hw, y, WHITE)                            # solid edge lines (A7)
        v.px(80 + hw, y, WHITE)
        if hw > 20:
            v.px(80 - hw + 1, y, WHITE)
            v.px(80 + hw - 1, y, WHITE)
        if hw > 40:                                        # the verge
            v.px(80 - hw - 1, y, LGREY)
            v.px(80 + hw + 1, y, LGREY)
    for _ in range(40):                                    # grass tufts
        x, y = rnd.randint(0, 159), rnd.randint(HOR + 4, 166)
        if abs(x - 80) > half_road(y) + 3:
            v.hline(x, x + 2, y, LGREEN)
    for x, y in ((24, 78), (136, 80), (10, 74)):           # little trees far off
        v.ellipse(x, y - 4, 3, 3, GREEN)
        v.vline(x, y - 1, y, BROWN)


def road_pic():
    pic = Picture()
    draw_road(pic.vis)
    for y in range(168):
        pic.pri.hline(0, 159, y, band(y))
    return pic


# pic 38 (v0.25, the author: a better viaduct, the Acadiane properly on
# the road, more from the side). A low camera beside the A7, looking
# across it: the A7 runs straight from left to right, the viaduct (after
# the author's photo: a concrete deck on Y-pillars) crosses it overhead,
# running from above the camera off towards the horizon. Real one-point
# perspective: a point X metres along the A7, d metres away, H metres up
# lands on x = 80 + F X / d, y = HOR38 + F (EYE - H) / d.
HOR38, F38, EYE38 = 120, 90.0, 2.2
ROAD38_D = (9.0, 20.0)          # the A7's near and far edge
DECK38_X = (2.0, 8.0)           # the viaduct's sides (metres along the A7)
DECK38_H = (5.6, 6.4)           # its underside and top
VAN38_Y = 137                   # the Acadiane's wheels (near lane, d 11.5)


def P38(X, d, H=0.0):
    return (round(80 + F38 * X / d), round(HOR38 + F38 * (EYE38 - H) / d))


def _poly_d(v, pts, c):
    v.poly([P38(*p) for p in pts], c)


def draw_bridge(v, part="back"):
    x0, x1 = DECK38_X
    lo, hi = DECK38_H
    if part == "front":
        # the near Y-pillar on the near verge, in front of the Acadiane
        d = 7.5
        bx, by = P38((x0 + x1) / 2, d)
        jx, jy = P38((x0 + x1) / 2, d, 3.0)
        w = 5
        v.rect(bx - w, jy, bx + w, by, LGREY)
        v.vline(bx - w, jy, by, WHITE)
        v.vline(bx + w, jy, by, DGREY)
        v.hline(bx - w, bx + w, by, DGREY)
        for xa in (x0 + 0.6, x1 - 0.6):
            ax, ay = P38(xa, d, lo)
            side = -1 if xa < (x0 + x1) / 2 else 1
            v.poly([(bx - w, jy), (bx + w, jy), (ax + w // 2 * (1 if side > 0 else 1), ay),
                    (ax - w // 2, ay)], LGREY)
            v.line(bx + side * w, jy, ax + side * (w // 2), ay, DGREY if side > 0 else WHITE)
        return
    v.rect(0, 0, 159, 167, LCYAN)                          # the sky
    for y in range(0, 26):
        for x in range(160):
            if (x + y) % 2 == 0 or y < 12:
                v.px(x, y, LBLUE)
    cloud(v, 30, 30, 8)
    cloud(v, 64, 52, 5)
    for x in range(0, 160):                                # the far tree line
        top = HOR38 - 3 - (x * 5 + (x // 7) * 3) % 3
        v.vline(x, top, HOR38, BLUE)
    windmill(v, 24, HOR38)
    church(v, 138, HOR38)
    v.rect(0, HOR38 + 1, 159, 167, GREEN)                  # the fields
    for y in range(HOR38 + 2, 168, 3):
        for x in range((y * 7) % 11, 160, 11):
            v.px(x, y, LGREEN)
    # the A7: straight across, three lanes, solid white edges
    yn, yf = P38(0, ROAD38_D[0])[1], P38(0, ROAD38_D[1])[1]
    v.rect(0, yf, 159, yn, DGREY)
    v.hline(0, 159, yf, WHITE)
    v.hline(0, 159, yn, WHITE)
    for k in (1, 2):                                       # dashed lane lines
        dk = ROAD38_D[0] + (ROAD38_D[1] - ROAD38_D[0]) * k / 3
        y = P38(0, dk)[1]
        for x in range(0, 160, 12):
            v.hline(x, x + 5, y, WHITE)
    v.hline(0, 159, yn + 1, LGREY)
    # the ditch, reeds and ducks in front
    v.rect(0, 156, 159, 160, BLUE)
    for x in range(0, 160, 3):
        v.px(x, 157 + (x % 2), LBLUE)
    for x in range(2, 160, 7):
        v.vline(x, 152, 155, GREEN)
        v.px(x, 151, BROWN)
    for x in (28, 46, 84):
        v.ellipse(x, 158, 3, 1, BROWN)
        v.ellipse(x + 3, 156, 1, 1, GREEN)
        v.px(x + 5, 156, YELLOW)
    # the viaduct's shadow on the road
    _poly_d(v, [(x0 + 1.5, ROAD38_D[0]), (x1 + 1.5, ROAD38_D[0]),
                (x1 + 1.5, ROAD38_D[1]), (x0 + 1.5, ROAD38_D[1])], BLACK)
    v.hline(0, 159, yn, WHITE)
    # the far Y-pillars, beyond the A7
    for d in (23.0, 40.0):
        for xa in ((x0 + x1) / 2,):
            bx, by = P38(xa, d)
            tx_, ty_ = P38(xa, d, lo)
            w = max(1, round(F38 * 0.4 / d))
            jy = P38(xa, d, 3.0)[1]
            v.rect(bx - w, jy, bx + w, by, LGREY)
            v.vline(bx + w, jy, by, DGREY)
            for xe in (x0 + 0.6, x1 - 0.6):
                ax, ay = P38(xe, d, lo)
                v.line(bx, jy, ax, ay, LGREY)
                v.line(bx + (1 if xe > xa else -1), jy, ax, ay, LGREY)
    # the deck overhead: its underside (we look up at it), cross beams,
    # and its left face with the railing, towards the traffic
    near, far = 2.2, 400.0
    _poly_d(v, [(x0, near, lo), (x1, near, lo), (x1, far, lo), (x0, far, lo)], DGREY)
    for d in (3.0, 4.2, 6.0, 9.0, 14.0, 22.0, 36.0):        # beams under it
        a_, b_ = P38(x0, d, lo), P38(x1, d, lo)
        v.line(*a_, *b_, BLACK)
    _poly_d(v, [(x0, near, lo), (x0, far, lo), (x0, far, hi), (x0, near, hi)], LGREY)
    v.line(*P38(x0, near, lo), *P38(x0, far, lo), BLACK)
    v.line(*P38(x0, near, hi), *P38(x0, far, hi), WHITE)
    rail = hi + 0.9
    v.line(*P38(x0, near, rail), *P38(x0, far, rail), WHITE)
    for d in (2.4, 2.7, 3.0, 3.4, 3.9, 4.5, 5.2, 6.1, 7.2, 8.6, 10.5, 13, 16.5, 21, 28):
        v.line(*P38(x0, d, hi), *P38(x0, d, rail), LGREY)
    # the blue A7 sign on the face, over the motorway
    sx, sy = P38(x0, 14.0, lo)
    v.rect(sx - 1, sy, sx + 11, sy + 6, BLUE)
    v.frame(sx - 1, sy, sx + 11, sy + 6, WHITE)
    text(v, sx + 2, sy + 1, "A7", WHITE)


def bridge_pic():
    pic = Picture()
    draw_bridge(pic.vis)
    for y in range(168):
        pic.pri.hline(0, 159, y, band(y))
    lay = Layer(255)
    draw_bridge(lay, "front")
    for y in range(168):
        for x in range(160):
            if lay.a[y, x] != 255:
                pic.vis.px(x, y, int(lay.a[y, x]))
                pic.pri.px(x, y, 15)
    return pic


# --- views ---------------------------------------------------------------------

def van_draw(v, lean):
    """The Acadiane from behind, after the author's drawing (v0.25): a tall
    white box with a black outline and stepped top corners, two rear doors
    with big blue windows, a grey seam and two grey ribs each, the yellow
    plate GGW-2 low on the left door, brown-and-red rear lights at the
    very edges, a bumper (grey, white, black) and two black tyres."""
    sh = lambda y: (lean * (26 - y)) // 12 if y < 26 else 0   # the body leans
    for y in range(1, 32):                                 # the white body
        x1, x2 = 2 + sh(y), 33 + sh(y)
        if y == 1:
            x1, x2 = x1 + 3, x2 - 3
        elif y == 2:
            x1, x2 = x1 + 2, x2 - 2
        elif y == 3:
            x1, x2 = x1 + 1, x2 - 1
        v.hline(x1, x2, y, WHITE)
        v.px(x1, y, BLACK)
        v.px(x2, y, BLACK)
    v.hline(5 + sh(1), 30 + sh(1), 1, BLACK)               # the roof line
    for y in (2, 3):                                        # stepped corners
        v.px(4 + sh(y) - (y - 2), y, BLACK)
        v.px(31 + sh(y) + (y - 2), y, BLACK)
    for y in range(6, 16):                                  # the door windows
        v.hline(6 + sh(y), 15 + sh(y), y, BLUE)
        v.hline(19 + sh(y), 29 + sh(y), y, BLUE)
    for x, y in ((8, 7), (10, 9), (21, 7), (23, 9)):        # glints
        v.px(x + sh(y), y, LCYAN)
    for y in range(4, 28):                                  # the door seam
        v.px(17 + sh(y), y, LGREY)
    for y in (18, 21):                                      # the ribs
        v.hline(4 + sh(y), 15 + sh(y), y, LGREY)
        v.hline(19 + sh(y), 31 + sh(y), y, LGREY)
    p = sh(24)
    v.rect(7 + p, 22, 12 + p, 27, YELLOW)                   # the plate GGW-2
    v.frame(7 + p, 22, 12 + p, 27, BLACK)
    for x, y in ((8, 24), (10, 24), (9, 25), (11, 25)):
        v.px(x + p, y, BLACK)
    for x in (3, 30):                                       # rear lights
        v.rect(x + p, 23, x + 2 + p, 25, BROWN)
        v.rect(x + p, 26, x + 2 + p, 27, LRED)
    v.hline(2, 33, 28, DGREY)                               # the bumper
    v.rect(1, 29, 34, 30, WHITE)
    v.px(1, 29, BLACK)
    v.px(1, 30, BLACK)
    v.px(34, 29, BLACK)
    v.px(34, 30, BLACK)
    v.hline(0, 34, 31, BLACK)
    for x in (3, 27):                                       # tyres
        v.rect(x, 32, x + 5, 36, BLACK)
        v.hline(x + 1, x + 4, 32, DGREY)


def van_cel(lean):
    return layer_cel(lambda v, ox, oy: van_draw(v, lean), 36, 38)


def view53():
    return [[van_cel(0)], [van_cel(-1)], [van_cel(1)]]


CAR_HALF = (2, 4, 7, 10, 14)
CAR_COLOURS = (LRED, YELLOW, LBLUE, LMAGENTA)


def car_cel(stage, c):
    hw = CAR_HALF[stage]
    w = hw * 2 + 1
    h = max(3, hw + hw + 2)

    def d(v, ox, oy):
        v.rect(0, h // 2, w - 1, h - 2, c)                 # the body
        v.rect(hw // 3, 0, w - 1 - hw // 3, h // 2, c)     # the cabin
        if hw >= 7:
            v.frame(hw // 3, 0, w - 1 - hw // 3, h // 2, BLACK)
        if hw >= 4:
            v.rect(hw // 3 + 1, 1, w - 2 - hw // 3, h // 2 - 1, BLUE)   # rear window
            v.px(0, h // 2, LRED)
            v.px(w - 1, h // 2, LRED)
            v.rect(hw - 1, h - 4, hw + 1, h - 3, YELLOW)   # plate
        v.hline(0, w - 1, h - 1, BLACK)                    # tyres
        v.frame(0, h // 2, w - 1, h - 2, BLACK) if hw >= 7 else None
    return layer_cel(d, w, h)


def view54():
    return [[car_cel(s, c) for s in range(5)] for c in CAR_COLOURS]


def view55():
    sizes = ((1, 1), (1, 2), (2, 3), (2, 5), (3, 7))
    return [[layer_cel(lambda v, ox, oy, w=w, h=h: v.rect(0, 0, w - 1, h - 1, WHITE), w, h)
             for w, h in sizes]]


TREE_W = (3, 6, 10, 16, 22)


def tree_cel(stage):
    w = TREE_W[stage]
    h = w + w // 2 + 2

    def d(v, ox, oy):
        r = w // 2
        v.rect(r - max(0, w // 10), r + r // 2, r + max(0, w // 10), h - 1, BROWN)
        v.ellipse(r, r, max(1, r), max(1, r), BLACK)
        if r > 1:
            v.ellipse(r, r, r - 1, r - 1, GREEN)
        if w >= 6:
            v.ellipse(r - r // 3, r - r // 3, max(1, r // 2), max(1, r // 2), LGREEN)
            v.ellipse(r, r, max(1, r), max(1, r), GREEN) if False else None
    return layer_cel(d, w, h)


def view56():
    return [[tree_cel(s) for s in range(5)]]


def view57():
    """Vex's own ship (flat.vex_ship) from behind, in the chase: a flat grey
    wedge with LGREY edges, the blue canopy, the tail fin with its red
    light, the engine glowing in the middle."""
    cels = []
    for k in (0, 1):
        def d(v, ox, oy, k=k):
            v.poly([(0, 9), (16, 5), (32, 9), (16, 12)], DGREY)      # the flat wedge
            v.line(0, 9, 16, 5, LGREY)
            v.line(16, 5, 32, 9, LGREY)
            v.line(0, 9, 16, 12, BLACK)
            v.line(16, 12, 32, 9, BLACK)
            v.rect(13, 4, 19, 6, BLUE)                               # the canopy
            v.hline(14, 18, 4, LCYAN)
            v.rect(15, 0, 17, 4, DGREY)                              # the tail fin
            v.vline(15, 0, 4, LGREY)
            v.px(16, 0, LRED)
            v.rect(14, 8, 18, 10, LRED if k else YELLOW)             # engine glow
            v.px(16, 11, YELLOW if k else LRED)
        cels.append(layer_cel(d, 33, 13))
    return [cels]


def view58():
    return [[layer_cel(lambda v, ox, oy: (v.rect(1, 0, 1, 6, LRED), v.rect(0, 2, 2, 4, YELLOW)), 3, 7),
             layer_cel(lambda v, ox, oy: (v.rect(1, 0, 1, 6, YELLOW), v.rect(0, 3, 2, 5, LRED)), 3, 7)]]


VIA_W = (34, 79, 124, 160, 160)    # the cel per depth stage (gen_race.py's table)
VIA_R = (18, 46, 74, 102, 130)     # the road's width under it at that stage


def via_cel(stage):
    """v0.23 (the author: it stood in the middle of the road): the A7
    viaduct from the driver's seat, after the author's photos: a concrete
    deck right across the motorway, its abutments just beside the road,
    green embankments sloping away on both sides; nothing in the road."""
    w, r = VIA_W[stage], VIA_R[stage]
    h = max(8, w * 7 // 20)

    def d(v, ox, oy):
        deck = max(2, h // 4)
        a1, a2 = (w - r) // 2 - 1, (w + r) // 2       # the abutments' inner faces
        aw = max(1, w // 40)
        for x in range(w):                             # the embankments
            if x < a1 - aw or x > a2 + aw:
                far = (a1 - aw - x) if x < a1 else (x - a2 - aw)
                side = max(1, (w - r) // 2 - aw)
                top = deck + (h - 1 - deck) * far // side
                if top <= h - 1:
                    v.vline(x, top, h - 1, GREEN)
                    if (x * 3) % 7 == 0:
                        v.px(x, min(h - 1, top + 1), LGREEN)
        for x0 in (a1 - aw, a2):                       # concrete abutments
            v.rect(x0, deck, x0 + aw, h - 1, LGREY)
        v.vline(a1, deck, h - 1, DGREY)                # shade on the inside
        v.vline(a2, deck, h - 1, DGREY)
        v.rect(0, 0, w - 1, deck, LGREY)               # the deck
        v.hline(0, w - 1, deck, DGREY)
        v.hline(0, w - 1, 0, WHITE)                    # the railing
        if deck >= 3:
            for x in range(0, w, 4):
                v.px(x, 1, WHITE)
        if w >= 79:                                    # the blue sign: A7
            sw = w // 10
            v.rect(w // 2 - sw, 1, w // 2 + sw, deck - 1, BLUE)
            if w >= 124 and deck >= 7:
                text(v, w // 2 - 6, 2, "A7", WHITE)
    return layer_cel(d, w, h)


def view59():
    return [[via_cel(s) for s in range(5)]]


def view61():
    """Vex in the open hatch of his black ship, hovering, pointing down."""
    import flat
    cels = []
    for k in (0, 1):
        def d(v, ox, oy, k=k):
            flat.vex_ship(v, 2, 30, False)
            v.rect(22, 8, 27, 20, BLACK)                   # Vex in the hatch
            v.ellipse(24, 6, 2, 3, BLACK)
            v.hline(23, 26, 6, LRED)
            v.line(22, 12, 16 - k * 2, 18 + k, BLACK)      # pointing at you
        cels.append(layer_cel(d, 46, 58))
    return [cels]


def view62():
    cels = []
    for k in range(4):
        def d(v, ox, oy, k=k):
            r = 4 + k * 5
            v.ellipse(20, 20, r, r, LRED if k < 3 else DGREY)
            v.ellipse(20, 20, max(1, r - 4), max(1, r - 4), YELLOW if k < 3 else LGREY)
            if k < 2:
                v.ellipse(20, 20, max(1, r - 7), max(1, r - 7), WHITE)
            for dx, dy in ((-r, -2), (r, 3), (-3, -r), (4, r)):
                v.px(20 + dx, 20 + dy, BLACK)
        cels.append(layer_cel(d, 41, 41))
    return [cels]


def view63():
    cels = []
    for k in (0, 1):
        def d(v, ox, oy, k=k):
            v.ellipse(10, 4, 10, 4, WHITE)                 # the parachute
            v.hline(0, 20, 4, LRED)
            for x in (1, 10, 19):
                v.line(x, 5, 10, 16, LGREY)
            v.rect(8 + k, 16, 12 + k, 24, BLACK)           # Vex, dangling
            v.ellipse(10 + k, 15, 2, 2, BLACK)
            v.hline(9 + k, 12 + k, 15, LRED)
            v.line(8 + k, 24, 6 + 2 * k, 28, BLACK)
            v.line(12 + k, 24, 14, 28 - k, BLACK)
        cels.append(layer_cel(d, 21, 29))
    return [cels]


def _mirror(cel):
    cel.pix = [list(reversed(r)) for r in cel.pix]
    return cel


def view64():
    """Rients's Acadiane as in the car park (earth2.van), nose right."""
    import earth2
    cels = []
    for k in (0, 1):
        def d(v, ox, oy, k=k):
            earth2.van(v, 1, 37 - k)
            v.rect(39, 9 - k, 42, 13 - k, LMAGENTA)       # Plum at the box window
            v.rect(23, 7 - k, 26, 11 - k, BROWN)          # Rients at the wheel
        cels.append(_mirror(layer_cel(d, 50, 38)))
    return [cels]


def view65():
    """Vex's own black arrowhead (flat.vex_ship), nose right, engine glow."""
    import flat
    cels = []
    for k in (0, 1):
        def d(v, ox, oy, k=k):
            flat.vex_ship(v, 4, 18, False)
            v.rect(0, 9, 3, 13, BLACK)
            v.rect(46, 10, 47, 15, YELLOW if k else LRED)  # the engine (mirrored)
        c = layer_cel(d, 48, 22)
        cels.append(_mirror(c))
    return [cels]


def view66():
    """The end (room 36): the heroes' ship goes to warp: a streak that
    stretches (cels 0, 1), then a flash far off (2)."""
    cels = []
    for n in (40, 110):
        def d(v, ox, oy, n=n):
            for x in range(n):
                c = WHITE if x > n - 8 else (LCYAN if x > n // 3 else BLUE)
                v.px(x, 2, c)
                if x > n // 2:
                    v.px(x, 1, LCYAN if x < n - 4 else WHITE)
                    v.px(x, 3, LCYAN if x < n - 4 else WHITE)
            v.rect(n - 3, 0, n - 1, 4, WHITE)
        cels.append(layer_cel(d, n, 5))

    def flash(v, ox, oy):
        v.hline(0, 8, 4, WHITE)
        v.vline(4, 0, 8, WHITE)
        v.px(4, 4, YELLOW)
        for d_ in (1, 2):
            v.px(4 - d_, 4 - d_, LCYAN)
            v.px(4 + d_, 4 + d_, LCYAN)
            v.px(4 - d_, 4 + d_, LCYAN)
            v.px(4 + d_, 4 - d_, LCYAN)
    cels.append(layer_cel(flash, 9, 9))
    return [cels]


def build(out_dir, preview_dir=None):
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    os.makedirs(f"{out_dir}/view", exist_ok=True)
    pics = {37: road_pic(), 38: bridge_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", 3)
    views = {53: view53(), 54: view54(), 55: view55(), 56: view56(), 57: view57(),
             58: view58(), 59: view59(), 61: view61(), 62: view62(), 63: view63(),
             64: view64(), 65: view65(), 66: view66()}
    for n, loops in views.items():
        open(f"{out_dir}/view/{n}.agiview", "wb").write(build_view(loops))
    if preview_dir:
        cels = [c for n in sorted(views) for l in views[n] for c in l]
        preview_cels(cels, f"{preview_dir}/race_views.png", scale=3)


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
