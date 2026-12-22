"""Shared drawing for the ship's rooms, shown as cutaways of a blue metallic
hull floating in space (cut-away tube rooms in metallic blue).

Clean, flat shapes with black outlines; rust only as a few deliberate drips.
"""

import random

from agi import *

STAR_COLORS = (WHITE, LGREY, LGREY, DGREY)


def space(p, seed, n=45):
    """Black sky with a few calm stars."""
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    rnd = random.Random(seed)
    for _ in range(n):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice(STAR_COLORS))


def rust_drip(v, x, y, length):
    """A neat rust streak running down from (x, y)."""
    v.vline(x, y, y + length, BROWN)
    v.px(x + 1, y, BROWN)
    v.px(x, y + length + 1, RED)


def hull(p, top, bottom, cut, left_cap=False, right_cap=False):
    """The tube: metallic blue bands above and below the cutaway.

    cut = (x1, y1, x2, y2) of the opening into the interior.
    left_cap/right_cap round the tube off at that end (the back of the ship
    has an engine nozzle too).
    """
    v = p.vis
    x_lo = 14 if left_cap else 0
    x_hi = 145 if right_cap else 159
    cy, ry = (top + bottom) // 2, (bottom - top) // 2

    def band(x1, x2):
        v.rect(x1, top, x2, bottom, BLUE)
        v.rect(x1, top + 1, x2, top + 6, LBLUE)
        v.hline(x1, x2, top + 2, LCYAN)
        v.hline(x1, x2, bottom - 2, BLACK)

    band(x_lo, x_hi)
    for cx, side in ((x_lo, -1), (x_hi, 1)) if (left_cap or right_cap) else ():
        if (side < 0 and not left_cap) or (side > 0 and not right_cap):
            continue
        rx = 12
        for y in range(top, bottom + 1):
            dy = (y - cy) / ry
            half = rx * max(0.0, 1 - dy * dy) ** 0.5
            xe = round(cx + side * half)
            a, b = sorted((cx, xe))
            v.hline(a, b, y, BLUE)
            if y < top + 7:
                v.hline(a, b, y, LBLUE)
            v.px(xe, y, BLACK)
        # ribbed end hatch
        for i in range(4):
            yy = cy - 15 + i * 9
            v.line(cx + side * 3, yy, cx + side * 8, yy, BLACK)
            v.line(cx + side * 3, yy + 1, cx + side * 8, yy + 1, LBLUE)
    if left_cap:
        # engine nozzle
        v.poly([(0, cy - 12), (x_lo - 10, cy - 9), (x_lo - 10, cy + 9), (0, cy + 12)], DGREY)
        v.line(0, cy - 12, x_lo - 10, cy - 9, LGREY)
        v.line(0, cy + 12, x_lo - 10, cy + 9, BLACK)
        v.rect(0, cy - 6, 1, cy + 6, RED)
        v.rect(0, cy - 3, 0, cy + 3, LRED)
    # outline of the whole tube
    v.hline(x_lo, x_hi, top, BLACK)
    v.hline(x_lo, x_hi, bottom, BLACK)
    # seams and rivets, kept to the bands above and below the cutaway
    x1, y1, x2, y2 = cut
    for x in range(x_lo + 8, x_hi - 4, 24):
        v.vline(x, top + 7, y1 - 3, BLACK)
        v.vline(x + 1, top + 7, y1 - 3, LBLUE)
        v.vline(x, y2 + 3, bottom - 3, BLACK)
        v.vline(x + 1, y2 + 3, bottom - 3, LBLUE)
    # the hull wall left and right of the cutaway
    for xa, xb in ((x_lo, x1 - 3), (x2 + 3, x_hi)):
        if xb - xa > 6:
            v.vline((xa + xb) // 2, y1, y2, BLACK)
            v.vline((xa + xb) // 2 + 1, y1, y2, LBLUE)
    # the cut edge: a thick black frame with a light bevel
    v.rect(x1 - 2, y1 - 2, x2 + 2, y2 + 2, BLACK)
    v.hline(x1 - 2, x2 + 2, y2 + 2, LBLUE)


def back_wall(p, x1, x2, ceil, wall_b, floor_f, seams=(), wainscot=10):
    """Interior: ceiling ledge, light blue panelled wall, dark floor band.

    Also puts the walls for ego on the priority screen.
    """
    v, pr = p.vis, p.pri
    # ceiling
    v.rect(x1, ceil, x2, ceil + 4, BLUE)
    v.hline(x1, x2, ceil + 1, LBLUE)
    v.hline(x1, x2, ceil + 4, BLACK)
    # wall
    v.rect(x1, ceil + 5, x2, wall_b - 1, LBLUE)
    v.hline(x1, x2, ceil + 5, LCYAN)
    for sx in seams:
        v.vline(sx, ceil + 5, wall_b - wainscot - 1, BLUE)
        v.vline(sx + 1, ceil + 5, wall_b - wainscot - 1, LCYAN)
    v.rect(x1, wall_b - wainscot, x2, wall_b - 1, BLUE)
    v.hline(x1, x2, wall_b - wainscot, BLACK)
    v.hline(x1, x2, wall_b - wainscot + 1, LBLUE)
    # floor
    v.rect(x1, wall_b, x2, floor_f, DGREY)
    v.hline(x1, x2, wall_b, BLACK)
    for y in range(wall_b + 6, floor_f, 7):
        v.hline(x1, x2, y, BLACK)
    for x in range(x1 + 10, x2, 16):
        v.vline(x, wall_b + 1, floor_f, BLACK)
    v.hline(x1, x2, floor_f, BLACK)
    # ego stays on the floor
    pr.hline(x1, x2, wall_b, 0)
    pr.hline(x1, x2, floor_f + 1, 0)


def doorway(p, x1, x2, ceil, floor_f):
    """An open doorway at the end of a room, with a hazard-striped header."""
    v = p.vis
    v.rect(x1, ceil + 5, x2, floor_f, BLACK)
    v.rect(x1, ceil + 9, x2, ceil + 11, YELLOW)
    for x in range(x1, x2 + 1, 2):
        v.px(x, ceil + 10, BLACK)


def outline_rect(v, x1, y1, x2, y2, fill, line=BLACK):
    v.rect(x1, y1, x2, y2, line)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, fill)


def jungle_color(nx, ny, x, y):
    """Colour of the jungle planet at normalised position (nx, ny) in -1..1,
    lit from the upper left: calm green continents with big pink and purple
    flower fields and a band of white cloud."""
    import math
    lit = nx * 0.8 + ny * 0.6
    if lit > 0.7:
        return BLUE
    if abs(ny + 0.35 + 0.15 * nx) < 0.06:
        return WHITE if lit < 0.45 else LGREY
    field = math.sin(nx * 11.1 + 1.3) + math.sin(ny * 9.3 + nx * 4.0) + math.sin((nx - ny) * 7.7)
    if lit > 0.45:
        return MAGENTA if field > 1.6 else GREEN
    if field > 1.9:
        return LMAGENTA
    if field > 1.5:
        return MAGENTA
    return LGREEN if lit < -0.55 else GREEN
