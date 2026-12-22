"""Pic 13: Binny's face in close-up (the car park, at night): his cream box
head with orange trim, the red light on his antenna, and his black screen
face, on which the camera footage plays (view 16, grainy cyan CCTV):

  0  CAM 2  23:41  a figure in black kicks in the back door
  1  CAM 2  23:52  he comes out carrying a man in a flat cap
  2  CAM 1  23:55  the black arrowhead ship lifts off over the lawn
  3  his eyes again (the footage is over)
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402
from city import text                                # noqa: E402

SX1, SY1, SX2, SY2 = 40, 46, 120, 118   # the screen inside his face
W, H = SX2 - SX1 + 1, SY2 - SY1 + 1


def draw_face(v):
    v.rect(0, 0, 159, 167, BLACK)
    for x, y in ((10, 10), (150, 20), (5, 140), (154, 150), (20, 60), (146, 90)):
        v.px(x, y, DGREY)
    # antenna with its red light
    v.rect(78, 4, 81, 16, DGREY)
    v.ellipse(79, 4, 4, 4, RED)
    v.ellipse(79, 3, 2, 2, LRED)
    # the box head: cream with an orange band on top, orange "ears"
    v.rect(22, 16, 137, 150, BLACK)
    v.rect(24, 18, 135, 148, WHITE)
    v.rect(24, 18, 135, 22, LGREY)
    v.rect(56, 24, 103, 30, BROWN)
    v.hline(56, 103, 24, YELLOW)
    for x1 in (12, 136):
        v.rect(x1, 60, x1 + 11, 104, BLACK)
        v.rect(x1 + 1, 61, x1 + 10, 103, BROWN)
        v.hline(x1 + 1, x1 + 10, 61, YELLOW)
    # the screen face
    v.rect(SX1 - 4, SY1 - 4, SX2 + 4, SY2 + 4, DGREY)
    v.rect(SX1 - 2, SY1 - 2, SX2 + 2, SY2 + 2, BLACK)
    # a grille below it
    for x in range(52, 108, 6):
        v.rect(x, 128, x + 3, 140, LGREY)
        v.vline(x, 128, 140, DGREY)


def _scan(v):
    """CCTV scan lines over a frame."""
    for y in range(0, H, 3):
        for x in range(W):
            if v.a[y, x] == BLACK:
                v.px(x, y, BLUE if (x // 7 + y) % 5 == 0 else BLACK)


def vex(v, x, y):
    """Vex Malloc in black, about 40 rows tall; (x, y) = his feet, left."""
    v.ellipse(x + 8, y - 34, 4, 6, BLACK)              # helmet
    v.rect(x + 9, y - 36, x + 13, y - 34, LCYAN)       # visor
    v.rect(x + 3, y - 28, x + 13, y - 12, BLACK)       # body
    v.poly([(x + 3, y - 26), (x - 3, y), (x + 6, y)], BLACK)   # the coat
    v.rect(x + 5, y - 12, x + 7, y, BLACK)             # legs
    v.rect(x + 10, y - 12, x + 12, y, BLACK)


def frame(k):
    lay = Layer(0)
    lay.a[:] = BLACK
    v = lay
    if k == 3:                                         # his eyes again
        v.rect(18, 22, 30, 40, LCYAN)
        v.rect(50, 22, 62, 40, LCYAN)
        v.rect(20, 24, 22, 28, WHITE)
        v.rect(52, 24, 54, 28, WHITE)
        return lay
    if k in (0, 1):
        v.rect(0, 10, W - 1, 62, CYAN)                 # the back wall
        for y in range(14, 62, 6):
            v.hline(0, W - 1, y, BLUE)
        v.rect(44, 18, 62, 62, LCYAN)                  # the lit hallway
        v.rect(44, 18, 62, 19, WHITE)
        v.rect(0, 63, W - 1, H - 1, BLUE)              # the car park
        v.hline(0, W - 1, 63, LCYAN)
        v.rect(50, 13, 56, 15, WHITE)                  # the lamp
        if k == 0:
            # a figure in black kicks the door in
            v.poly([(62, 18), (72, 24), (72, 66), (62, 62)], WHITE)   # the door
            v.line(62, 18, 72, 24, BLACK)
            v.line(72, 24, 72, 66, BLACK)
            vex(v, 24, 66)
            v.line(37, 54, 46, 48, BLACK)              # the kicking leg
            v.line(37, 55, 46, 49, BLACK)
            v.line(37, 56, 46, 50, BLACK)
            text(v, 52, 2, "23:41", LCYAN)
        else:
            # he comes out with a man in a flat cap over his shoulder
            v.poly([(62, 18), (72, 24), (72, 66), (62, 62)], WHITE)
            vex(v, 44, 68)
            v.rect(30, 36, 56, 41, WHITE)              # the man's shirt, slung across
            v.rect(56, 36, 66, 40, LGREY)              # his legs
            v.rect(66, 39, 68, 41, BLACK)              # his shoes
            v.rect(23, 33, 30, 41, LGREY)              # his head, hanging,
            v.rect(23, 33, 30, 34, WHITE)              # grey hair, no cap
            v.rect(24, 40, 28, 42, LGREY)              # the beard
            text(v, 52, 2, "23:52", LCYAN)
        text(v, 2, 2, "CAM 2", LCYAN)
    if k == 2:
        v.rect(0, 10, W - 1, 50, CYAN)                 # the night sky, on camera
        v.rect(0, 51, W - 1, H - 1, BLUE)              # the lawn
        v.hline(0, W - 1, 51, LCYAN)
        v.rect(2, 18, 16, 51, LGREY)                   # the flats' corner
        for y in (22, 32, 42):
            v.rect(6, y, 10, y + 4, WHITE)
        # the black arrowhead lifting off, light below it
        v.poly([(24, 34), (44, 24), (70, 26), (78, 32), (46, 38)], BLACK)
        v.line(44, 24, 70, 26, WHITE)
        v.rect(52, 22, 60, 25, BLACK)                  # its canopy
        for i in range(1, 14):
            for dx in range(-i // 2, i // 2 + 1):
                if (dx + i) % 2 == 0:
                    v.px(50 + dx, 38 + i, WHITE)
        text(v, 2, 2, "CAM 1", LCYAN)
        text(v, 52, 2, "23:55", LCYAN)
    _scan(v)
    return lay


def view16():
    cels = []
    for k in range(4):
        lay = frame(k)
        c = Cel.__new__(Cel)
        c.w, c.h = W, H
        c.pix = [[int(lay.a[y, x]) for x in range(W)] for y in range(H)]
        cels.append(c)
    return [cels]


def build(out_dir, preview_dir=None):
    pic = Picture()
    draw_face(pic.vis)
    os.makedirs(f"{out_dir}/pic", exist_ok=True)
    os.makedirs(f"{out_dir}/view", exist_ok=True)
    pic.save(f"{out_dir}/pic/13.agipic")
    loops = view16()
    open(f"{out_dir}/view/16.agiview", "wb").write(build_view(loops))
    if preview_dir:
        for k, c in enumerate(loops[0]):
            img = Layer(0)
            img.a[:] = pic.vis.a
            for y in range(H):
                for x in range(W):
                    img.a[SY1 + y, SX1 + x] = c.pix[y][x]
            render(img.a, 4).save(f"{preview_dir}/footage{k}.png")


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
