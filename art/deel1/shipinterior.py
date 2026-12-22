"""Shared drawing helpers for the interior of Stanley's (very) pre-owned ship."""

import random

from agi import *

FLOOR_Y = 111  # back edge of the floor; horizon for ego


def shell(p, right_opening=True, left_opening=False):
    """Ceiling, back wall, side walls and grated floor common to all rooms."""
    v = p.vis
    # back wall
    v.rect(0, 0, 159, FLOOR_Y, LGREY)
    # ceiling
    v.rect(0, 0, 159, 9, DGREY)
    v.hline(0, 159, 9, BLACK)
    for x in range(4, 160, 16):  # ceiling ribs
        v.rect(x, 0, x + 1, 8, BLACK)
    v.hline(0, 159, 4, LGREY)
    # wall panels
    v.hline(0, 159, 10, WHITE)
    v.rect(0, 26, 159, 27, BLUE)
    v.hline(0, 159, 28, DGREY)
    v.rect(0, 98, 159, 101, DGREY)
    v.hline(0, 159, 98, BLUE)
    for x in range(10, 160, 24):
        v.vline(x, 11, 97, DGREY)
        v.vline(x + 1, 11, 97, WHITE)
        for y in (14, 94):  # rivets
            v.px(x - 3, y, DGREY)
            v.px(x + 4, y, DGREY)
    # floor: dark grating in perspective
    v.rect(0, FLOOR_Y + 1, 159, 167, DGREY)
    v.hline(0, 159, FLOOR_Y, BLACK)
    v.hline(0, 159, FLOOR_Y + 1, LGREY)
    for y in (116, 122, 130, 140, 152):
        v.hline(0, 159, y, BLACK)
    for i in range(-8, 9):
        x0 = 80 + i * 10
        v.line(x0, FLOOR_Y + 2, 80 + i * 26, 167, BLACK)
    # side walls in perspective
    if not left_opening:
        v.poly([(0, 0), (9, 10), (9, FLOOR_Y), (0, 124)], DGREY)
        v.line(9, 10, 9, FLOOR_Y, BLACK)
        v.line(0, 124, 9, FLOOR_Y, BLACK)
        p.pri.line(0, 125, 10, FLOOR_Y + 1, 0)
        p.pri.line(0, 126, 11, FLOOR_Y + 1, 0)
    else:
        bulkhead(p, left=True)
    if not right_opening:
        v.poly([(159, 0), (150, 10), (150, FLOOR_Y), (159, 124)], DGREY)
        v.line(150, 10, 150, FLOOR_Y, BLACK)
        v.line(159, 124, 150, FLOOR_Y, BLACK)
        p.pri.line(159, 125, 149, FLOOR_Y + 1, 0)
        p.pri.line(159, 126, 148, FLOOR_Y + 1, 0)
    else:
        bulkhead(p, left=False)
    # the floor's back edge is a wall for ego
    p.pri.hline(0, 159, FLOOR_Y, 0)


def bulkhead(p, left):
    """Open doorway at the side of the room leading on to the next room."""
    v = p.vis
    lo, hi = (0, 10) if left else (147, 159)
    # dim corridor beyond
    v.rect(lo, 12, hi, FLOOR_Y, DGREY)
    v.rect(lo, FLOOR_Y + 1, hi, 167, BLACK)
    for y in (116, 122, 130, 140, 152):
        v.hline(lo, hi, y, DGREY)
    post = (hi - 2, hi) if left else (lo, lo + 2)
    v.rect(post[0], 0, post[1], 167, LGREY)
    v.vline(post[0], 0, 167, WHITE)
    v.vline(post[1], 0, 167, DGREY)
    # hazard stripes on the header
    v.rect(lo, 9, hi, 13, YELLOW)
    for x in range(lo, hi + 1):
        for y in range(9, 14):
            if (x + y) % 4 < 2:
                v.px(x, y, BLACK)


def lamp(p, x):
    """Ceiling mount of the red alarm lamp (the lamp itself is a view)."""
    v = p.vis
    v.rect(x - 2, 9, x + 2, 11, BLACK)
    v.rect(x - 1, 10, x + 1, 11, DGREY)


def porthole(p, cx, cy, r, seed=3):
    """Round window into space (planet in it is a separate view)."""
    v = p.vis
    rx = round(r * 0.6)
    v.ellipse(cx, cy, rx + 3, r + 3, DGREY)
    v.ellipse(cx, cy, rx + 2, r + 2, LGREY)
    v.ellipse(cx, cy, rx + 1, r + 1, BLACK)
    v.ellipse(cx, cy, rx, r, BLACK)
    rnd = random.Random(seed)
    for _ in range(r * 2):
        x = cx + rnd.randint(-rx + 1, rx - 1)
        y = cy + rnd.randint(-r + 1, r - 1)
        if ((x - cx) / rx) ** 2 + ((y - cy) / r) ** 2 < 0.8:
            v.px(x, y, rnd.choice([WHITE, LGREY, DGREY]))
    for i in range(8):  # bolts
        import math
        t = i * math.pi / 4
        v.px(round(cx + (rx + 2) * math.cos(t)), round(cy + (r + 2) * math.sin(t)), WHITE)
