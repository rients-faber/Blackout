"""GGW 2, drafts: inside Rients's block of flats.

Hall (draft): the back entrance at night. The broken back door on the left
(the car park's lamp light falls in), a tiled floor, the mailboxes on the
back wall (one says 3B RIENTS), a lamp, and the stairs going up on the
right towards his flat on the third floor.

Apartment (draft, the author's idea): the block of flats from outside,
zoomed in on the third floor: three windows side by side, and through
them Stanley walks from room to room: the kitchen (Rients's own espresso
machine, of course), the living room (the desk with the 1989 computer,
the chair knocked over, his cap on the desk, crumpled paper, the GGW
poster and, under the chair, Vex's parking ticket) and the bedroom (bed,
nightstand, wardrobe). The walls between the windows hide him as he goes
from one room to the next. He comes in through the kitchen door, left.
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

FLOOR_Y = 108          # where Stanley's feet go in the flat
WINDOWS = ((6, 50), (58, 102), (110, 154))
WIN_TOP, WIN_BOT = 30, 114


def paper_ball(v, x, y):
    v.sprite(x, y, [".kk.", "kWpk", "kpWk", ".kk."], {"k": BLACK, "W": WHITE, "p": LGREY})


# --- the hall ----------------------------------------------------------------

def bottle(v, x, y, c):
    v.rect(x, y - 5, x + 1, y, c)
    v.px(x, y - 6, c)
    v.px(x + 1, y - 2, WHITE)


def draw_hall(v):
    floor = 120
    v.rect(0, 0, 159, floor, LGREY)                       # the walls
    v.rect(0, 0, 159, 6, DGREY)
    for x in range(0, 92, 10):                            # wall panels below
        v.vline(x, 64, floor - 6, WHITE)
    v.hline(0, 159, 63, DGREY)
    v.rect(0, floor - 5, 159, floor, DGREY)               # skirting
    v.rect(0, floor + 1, 159, 167, LGREY)                 # tiled floor
    for y in range(floor + 1, 168):
        row = (y - floor - 1) // 6
        for x in range(160):
            if ((x // 10) + row) % 2:
                v.px(x, y, DGREY)
    # the broken back door, left: night outside, the car park lamp
    v.rect(6, 62, 30, floor, BLACK)
    v.rect(8, 64, 28, floor, BLUE)
    v.rect(8, 100, 28, floor, DGREY)
    v.rect(20, 70, 22, 98, BLACK)
    v.rect(18, 66, 24, 70, YELLOW)
    v.poly([(28, 64), (36, 70), (36, floor + 6), (28, floor)], BROWN)
    v.line(28, 64, 36, 70, BLACK)
    v.line(36, 70, 36, floor + 6, BLACK)
    v.poly([(8, floor + 1), (28, floor + 1), (40, 140), (0, 150)], YELLOW)
    for y in range(floor + 1, 150):
        for x in range(160):
            if v.a[y, x] == YELLOW and (x + y) % 2:
                v.px(x, y, LGREY)
    v.rect(6, floor + 2, 30, floor + 6, RED)              # the doormat
    v.rect(7, floor + 3, 29, floor + 5, BROWN)
    # the mailboxes (look at them to find his name)
    v.rect(44, 70, 80, 98, BLACK)
    v.rect(45, 71, 79, 97, LGREY)
    for j, y in enumerate((72, 81, 90)):
        for i, x in enumerate((46, 57, 68)):
            v.rect(x, y, x + 9, y + 6, DGREY)
            v.rect(x + 2, y + 1, x + 7, y + 2, WHITE)     # a little name card
            v.hline(x + 2, x + 7, y + 4, BLACK)           # the slot
    # a plant in a pot and a broom against the wall
    v.rect(38, floor - 12, 44, floor, BROWN)
    v.frame(38, floor - 12, 44, floor, BLACK)
    for dx, dy in ((-3, -20), (0, -26), (3, -22), (6, -18), (-5, -15)):
        v.line(41, floor - 12, 41 + dx, floor - 12 + dy, GREEN)
        v.ellipse(41 + dx, floor - 12 + dy, 2, 2, LGREEN)
    v.line(84, 68, 88, floor - 4, BROWN)                  # the broom
    v.poly([(85, floor - 6), (91, floor - 6), (93, floor + 1), (83, floor + 1)], YELLOW)
    for x in range(84, 93, 2):
        v.vline(x, floor - 5, floor, BROWN)
    # rubbish bags and empty bottles by the stairs
    for x, y, rx, ry in ((62, floor + 4, 7, 6), (72, floor + 6, 6, 5)):
        v.ellipse(x, y, rx, ry, BLACK)
        v.ellipse(x - 1, y - 1, rx - 2, ry - 2, DGREY)
        v.px(x - 2, y - ry, LGREY)
    for x, c in ((50, GREEN), (53, BROWN), (56, GREEN)):
        bottle(v, x, floor + 6, c)
    v.line(44, floor + 9, 50, floor + 8, GREEN)           # one fell over
    # a lamp on the ceiling
    v.rect(70, 6, 71, 12, BLACK)
    v.ellipse(70, 14, 5, 2, YELLOW)
    # the stairs: zigzag up, a flight to the right, a landing, a flight back
    v.rect(96, 8, 159, floor, DGREY)                      # the stairwell
    v.rect(98, 10, 157, floor, LGREY)

    def flight(x0, y0, steps, dx):
        """Steps with a solid stringer under them (side view)."""
        pts = []
        for i in range(steps):
            x = x0 + i * dx
            y = y0 - i * 6
            xa, xb = (x, x + dx) if dx > 0 else (x + dx, x)
            v.rect(xa, y, xb, y + 1, WHITE)               # the tread
            v.rect(xa, y + 2, xb, y + 5, LGREY)           # the riser
            v.hline(xa, xb, y, DGREY)
            pts.append((x, y))
        xe, ye = x0 + steps * dx, y0 - steps * 6
        # the stringer: a band under the steps
        if dx > 0:
            v.poly([(x0, y0 + 6), (xe, ye + 6), (xe, ye + 14), (x0, y0 + 14)], DGREY)
        else:
            v.poly([(x0, y0 + 6), (xe, ye + 6), (xe, ye + 14), (x0, y0 + 14)], DGREY)
        return xe, ye

    x, y = flight(100, floor - 6, 7, 6)                   # up to the right
    v.rect(142, y + 2, 157, y + 7, WHITE)                 # the landing
    v.rect(142, y + 8, 157, y + 14, DGREY)
    v.hline(142, 157, y + 2, BLACK)
    x2, y2 = flight(142, y - 4, 7, -6)                    # and back up to the left
    v.line(100, floor - 16, 144, y - 10, BROWN)           # banisters
    v.line(156, y - 10, 104, y2 - 10, BROWN)
    for i in range(0, 8, 2):
        v.vline(102 + i * 6, floor - 18 - i * 6, floor - 8 - i * 6, BLACK)
        v.vline(140 - i * 6, y - 12 - i * 6, y - 4 - i * 6, BLACK)
    v.rect(98, 10, 157, 14, BLACK)                        # up into the dark


# --- the apartment, from outside ----------------------------------------------
# After the author's mock-up: zoomed in on the living-room window (his study
# from the intro, door kicked open), with half the kitchen on the left and
# half the bedroom on the right. The bits of wall between them hide Stanley.

TOP, SILL = 46, 121                  # window top and sill
KIT = (0, 33)                        # the inner window spans
LIV = (52, 108)
BED = (126, 159)
LANE = (110, 119)                    # where Stanley's feet go
DOOR = (57, 68)                      # the study door, kicked open


def window_box(v, x1, x2):
    v.rect(max(0, x1 - 3), TOP - 3, min(159, x2 + 3), SILL + 3, WHITE)
    v.hline(max(0, x1 - 3), min(159, x2 + 3), SILL + 3, LGREY)


def curtain(v, cx, w=4):
    v.rect(cx, TOP, cx + w, SILL, RED)
    for x in range(cx + 1, cx + w + 1, 2):
        v.vline(x, TOP, SILL, LRED)
    v.frame(cx, TOP, cx + w, SILL, BLACK)


def kitchen(v):
    x1, x2 = KIT
    back = 96
    v.rect(x1, TOP, x2, back, WHITE)
    v.rect(x1, TOP, x2, TOP + 1, DGREY)                   # ceiling
    for y in range(TOP + 7, back - 12, 6):                # tiles
        v.hline(x1, x2, y, LCYAN)
    for x in range(x1 + 3, x2, 7):
        v.vline(x, TOP + 2, back - 13, LCYAN)
    v.rect(x1, 58, x1 + 8, back, BLACK)                   # the pantry door
    v.rect(x1, 59, x1 + 7, back, BROWN)
    v.frame(x1 + 1, 62, x1 + 5, 72, BLACK)
    v.px(x1 + 6, 79, YELLOW)
    v.hline(x1 + 11, x2, 59, BROWN)                       # a shelf of mugs
    for i, x in enumerate(range(x1 + 12, x2 - 4, 4)):
        v.rect(x, 55, x + 2, 58, (RED, BLUE, BROWN)[i % 3])
    v.rect(x1 + 11, back - 12, x2, back, BROWN)           # the counter
    v.hline(x1 + 11, x2, back - 12, YELLOW)
    v.vline(x1 + 19, back - 10, back - 1, BLACK)
    v.rect(x1 + 13, back - 22, x1 + 21, back - 13, BLACK)  # his espresso machine
    v.rect(x1 + 14, back - 21, x1 + 20, back - 13, LGREY)
    v.hline(x1 + 14, x1 + 20, back - 21, WHITE)
    v.rect(x1 + 16, back - 16, x1 + 17, back - 14, DGREY)
    v.rect(x1 + 18, back - 14, x1 + 19, back - 13, WHITE)  # a cup
    # a bowl of (organic) bananas
    v.rect(x1 + 23, back - 14, x1 + 28, back - 13, BROWN)
    v.hline(x1 + 24, x1 + 27, back - 12, BROWN)
    v.sprite(x1 + 23, back - 17, [".yyy..", "yyyyy.", ".yyyyk"],
             {"y": YELLOW, "k": BLACK})
    v.rect(x1, back + 1, x2, SILL, LGREY)                 # tiled floor
    for y in range(back + 4, SILL, 6):
        v.hline(x1, x2, y, BLACK)
    for i, y in enumerate(range(back + 1, SILL, 6)):
        for x in range(x1 + 2 + (i % 2) * 4, x2, 8):
            v.vline(x, y, min(SILL, y + 2), BLACK)
    curtain(v, x2 - 4)


def living(v):
    x1, x2 = LIV
    back = 107
    v.rect(x1, TOP, x2, back, YELLOW)
    v.rect(x1, TOP, x1 + 2, SILL, BROWN)                  # side wall in shade
    v.rect(x1, back - 2, x2, back, WHITE)                 # skirting
    v.rect(x1, back + 1, x2, SILL, BROWN)                 # floorboards
    for y in range(back + 3, SILL, 3):
        v.hline(x1, x2, y, BLACK)
    for i, y in enumerate(range(back + 1, SILL, 3)):
        for x in range(x1 + 3 + (i * 5) % 9, x2, 9):
            v.vline(x, y, min(SILL, y + 2), BLACK)
    # the door, kicked open: a dark hall behind it
    d1, d2 = DOOR
    v.rect(d1, 71, d2, back, BLACK)
    v.rect(d1 + 1, 72, d2 - 1, back, DGREY)
    v.rect(d1 + 1, 72, d2 - 1, 74, BLACK)
    v.poly([(d2, 71), (d2 + 4, 68), (d2 + 4, back + 3), (d2, back)], BROWN)
    v.line(d2, 71, d2 + 4, 68, BLACK)
    v.line(d2 + 4, 68, d2 + 4, back + 3, BLACK)
    v.px(d2 + 3, 90, YELLOW)
    # the GGW poster
    v.rect(72, 55, 84, 78, BLACK)
    text(v, 73, 56, "GGW", YELLOW)
    from stanley import FRONT, UNIFORM
    v.sprite(75, 62, [r[::2] for r in FRONT[::2]], UNIFORM)
    v.hline(73, 83, 77, MAGENTA)
    # the bookshelf
    v.rect(x2 - 8, 59, x2, back - 1, BLACK)
    v.rect(x2 - 7, 60, x2, back - 1, BROWN)
    rnd = random.Random(4)
    for sy in (60, 76, 92):
        for x in range(x2 - 6, x2, 2):
            v.rect(x, sy + 15 - rnd.randint(8, 12), x, sy + 14,
                   rnd.choice((RED, BLUE, GREEN, CYAN, MAGENTA)))
        v.hline(x2 - 7, x2, sy + 15, BLACK)
    # the desk, the 1989 computer (side-on), the lamp, his cap
    v.rect(86, 92, 99, 93, BROWN)
    v.frame(86, 92, 99, 93, BLACK)
    v.rect(96, 94, 98, back + 2, BROWN)
    v.vline(87, 94, back + 2, BLACK)
    v.rect(90, 82, 98, 91, BLACK)
    v.rect(91, 83, 97, 90, LGREY)
    v.rect(89, 84, 90, 89, BLUE)
    v.vline(88, 85, 88, LCYAN)
    v.line(94, 82, 96, 76, BLACK)
    v.poly([(91, 75), (97, 75), (96, 77), (92, 77)], DGREY)
    v.sprite(86, 89, ["..kkk.", ".kccck", "kCCCCC"],
             {"c": BROWN, "C": DGREY, "k": BLACK})       # his cap
    # the chair, knocked over; the parking ticket sticks out under it
    v.rect(83, back + 6, 85, back + 7, WHITE)
    v.px(84, back + 6, RED)
    v.poly([(72, back + 3), (90, back - 1), (91, back + 2), (73, back + 6)], BLACK)
    v.line(74, back + 3, 89, back, DGREY)
    v.rect(89, back - 10, 92, back + 1, BLACK)
    v.rect(90, back - 9, 91, back, DGREY)
    curtain(v, x1)
    curtain(v, x2 - 4)


def bedroom(v):
    x1, x2 = BED
    back = 96
    v.rect(x1, TOP, x2, back, LBLUE)
    v.rect(x1, TOP, x2, TOP + 1, DGREY)
    v.rect(x1 + 5, TOP, x1 + 7, SILL, DGREY)              # side wall
    v.rect(x1 + 8, back - 2, x2, back, WHITE)
    v.rect(x1 + 9, 56, x1 + 19, back, BLACK)              # the wardrobe
    v.rect(x1 + 10, 57, x1 + 18, back, BROWN)
    v.vline(x1 + 14, 58, back - 2, BLACK)
    v.rect(x1 + 24, 62, x1 + 30, 68, BLACK)               # a photo
    v.rect(x1 + 25, 63, x1 + 29, 67, LCYAN)
    v.rect(x1 + 8, back + 1, x2, SILL, BROWN)             # floorboards
    for y in range(back + 3, SILL, 3):
        v.hline(x1 + 8, x2, y, BLACK)
    for i, y in enumerate(range(back + 1, SILL, 3)):
        for x in range(x1 + 10 + (i * 5) % 9, x2, 9):
            v.vline(x, y, min(SILL, y + 2), BLACK)
    v.rect(x1 + 22, 86, x2, 101, RED)                     # the bed, unmade
    v.rect(x1 + 22, 84, x2, 86, LRED)
    v.rect(x2 - 6, 80, x2, 84, WHITE)                     # pillow
    v.rect(x1 + 22, 101, x2, 103, BROWN)
    v.rect(x1 + 20, 80, x1 + 22, 103, BROWN)              # bed end
    curtain(v, x1)


def draw_apartment(v):
    v.rect(0, 0, 159, 167, CYAN)                           # the facade
    # the neighbours, above and below
    for x1, x2, lit in ((0, 34, True), (53, 107, False), (126, 159, True)):
        v.rect(max(0, x1 - 3), 0, min(159, x2 + 3), 19, WHITE)
        v.rect(x1, 0, x2, 16, YELLOW if lit else BLUE)
        if not lit:
            v.rect(x1, 0, x2, 6, LGREY)
    for x1, x2, lit in ((0, 34, True), (54, 108, False), (126, 159, False)):
        v.rect(max(0, x1 - 3), 147, min(159, x2 + 3), 167, WHITE)
        v.rect(x1, 150, x2, 167, YELLOW if lit else BLUE)
        if x1 > 100:
            v.rect(x1, 150, x2, 156, LGREY)
    v.rect(0, 32, 159, 40, WHITE)                          # ledges
    v.hline(0, 159, 41, LGREY)
    v.rect(0, 128, 159, 136, WHITE)
    v.hline(0, 159, 137, LGREY)
    for (x1, x2), fn in ((KIT, kitchen), (LIV, living), (BED, bedroom)):
        window_box(v, x1, x2)
        fn(v)
    # the flower box and the iron railing in front of the study
    v.rect(93, 99, 106, 103, RED)
    v.frame(93, 99, 106, 103, BLACK)
    for x in range(95, 105, 3):
        v.ellipse(x, 97, 1, 1, GREEN)
        v.vline(x + 1, 104, 104 + (x * 7) % 5, GREEN)
    v.rect(48, 105, 112, 106, BLACK)
    v.rect(48, 121, 112, 122, BLACK)
    for x in range(48, 113, 4):
        v.vline(x, 105, 122, BLACK)


HALL_FLOOR = 120


def hall_pic():
    pic = Picture()
    draw_hall(pic.vis)
    pr = pic.pri
    for y in range(HALL_FLOOR + 1, 168):
        pr.hline(0, 159, y, band(y))
    # Stanley walks on the tiles; the stairwell is behind its frame
    pr.hline(4, 156, HALL_FLOOR + 3, 0)                 # along the back wall
    pr.vline(3, HALL_FLOOR + 3, 167, 0)
    pr.vline(156, HALL_FLOOR + 3, 167, 0)
    pr.rect(37, HALL_FLOOR + 1, 45, HALL_FLOOR + 3, 0)  # the plant pot
    pr.rect(55, HALL_FLOOR + 6, 78, HALL_FLOOR + 10, 0)  # the rubbish bags
    # the bags and bottles stand in front of the wall: their own priority
    a = pic.vis.a
    for y in range(HALL_FLOOR - 4, HALL_FLOOR + 12):
        for x in range(44, 80):
            if a[y, x] in (BLACK, DGREY, GREEN, BROWN) and y > HALL_FLOOR:
                pr.px(x, y, band(HALL_FLOOR + 10))
    return pic


def flat_pic():
    pic = Picture()
    draw_apartment(pic.vis)
    pr = pic.pri
    # everything but the rooms seen through the windows stands in front of
    # Stanley: the facade, the bits of wall between the rooms, the curtains,
    # the flower box and the railing
    pr.rect(0, 0, 159, 167, 15)
    a = pic.vis.a
    for x1, x2 in (KIT, LIV, BED):
        for y in range(TOP, SILL + 1):
            pr.hline(x1, x2, y, band(y))
    for x1, x2 in ((KIT[1] - 4, KIT[1]), (LIV[0], LIV[0] + 4),
                   (LIV[1] - 4, LIV[1]), (BED[0], BED[0] + 4)):
        pr.rect(x1, TOP, x2, SILL, 15)                  # curtains
    pr.rect(93, 96, 106, 106, 15)                       # flower box
    for y in range(105, 123):
        for x in range(48, 113):
            if a[y, x] == BLACK and (y in (105, 106, 121, 122) or (x - 48) % 4 == 0):
                pr.px(x, y, 15)
    # Stanley walks along the front of the floors; the study door is the
    # way out
    y1, y2 = LANE
    pr.hline(0, 159, y2 + 1, 0)
    pr.hline(0, 53, y1 - 1, 0)
    pr.hline(73, 159, y1 - 1, 0)
    pr.hline(53, 73, y1 - 3, 0)
    pr.vline(53, y1 - 3, y1 - 1, 0)
    pr.vline(73, y1 - 3, y1 - 1, 0)
    pr.vline(0, y1 - 1, y2 + 1, 0)
    pr.vline(159, y1 - 1, y2 + 1, 0)
    return pic


def build(out_dir, preview_dir=None):
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    hall_pic().save(f"{out_dir}/pic/16.agipic")
    flat_pic().save(f"{out_dir}/pic/17.agipic")
    if not preview_dir:
        return
    import stanley
    img = Layer(0)
    draw_hall(img)
    img.sprite(46, 150 - 30, stanley.FRONT, stanley.UNIFORM)
    render(img.a, 4).save(f"{preview_dir}/hall.png")
    img = Layer(0)
    draw_apartment(img)
    rows = stanley.SIDE_FRAMES[0]
    img.sprite(36, 115 - len(rows) + 1, rows, stanley.UNIFORM)
    render(img.a, 4).save(f"{preview_dir}/apartment.png")


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
