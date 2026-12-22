"""PIC 1: title screen of Galaxy Gone Wrong. Starfield, a chunky extruded
logo: GALAXY big and golden, GONE WRONG below in red with its letters
knocked out of line, and a little planet."""

import random

from agi import *

FONT = {
    "G": ["01111", "10000", "10000", "10011", "10001", "10001", "01111"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    ".": ["00", "00", "00", "00", "00", "11", "11"],
    " ": ["000", "000", "000", "000", "000", "000", "000"],
}


def text_mask(text, sx, sy):
    """Return set of (x, y) pixels for text scaled sx by sy."""
    pts = set()
    x0 = 0
    for ch in text:
        g = FONT[ch]
        for gy, row in enumerate(g):
            for gx, bit in enumerate(row):
                if bit == "1":
                    for dy in range(sy):
                        for dx in range(sx):
                            pts.add((x0 + gx * sx + dx, gy * sy + dy))
        x0 += (len(g[0]) + 1) * sx
    return pts, x0 - sx


def draw_logo(layer, text, cx, y, sx, sy, ramp, outline):
    pts, width = text_mask(text, sx, sy)
    x = cx - width // 2
    h = 7 * sy
    # drop shadow / outline first
    for px, py in pts:
        for dx, dy in ((1, 1), (2, 1), (1, 2), (-1, 0), (1, 0), (0, -1), (0, 1)):
            layer.px(x + px + dx, y + py + dy, outline)
    for px, py in pts:
        layer.px(x + px, y + py, ramp[min(len(ramp) - 1, py * len(ramp) // h)])


def starfield(layer, seed, n=110, y1=0, y2=167):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.randrange(160), rnd.randrange(y1, y2 + 1)
        layer.px(x, y, rnd.choice([WHITE, LGREY, LGREY, DGREY, DGREY, LCYAN]))
    for _ in range(6):  # a few bright twinkly crosses
        x, y = rnd.randrange(4, 156), rnd.randrange(y1 + 3, y2 - 3)
        layer.px(x, y, WHITE)
        for d in (-1, 1):
            layer.px(x + d, y, LGREY)
            layer.px(x, y + d, LGREY)


ASPECT = 0.6  # AGI pixels are wide: horizontal radius = vertical * 0.6


def ring_arc(layer, cx, cy, rx, ry, front, c):
    import math
    for i in range(240):
        t = 2 * math.pi * i / 240
        y = cy + ry * math.sin(t)
        if (y >= cy) == front:
            layer.px(round(cx + rx * math.cos(t)), round(y), c)


def planet(layer, cx, cy, r, ring=True):
    """Banded gas giant, lit from the upper left."""
    bands = [LRED, BROWN, BROWN, LRED, BROWN, RED, BROWN, BROWN, RED]
    if ring:
        ring_arc(layer, cx, cy, r * 1.15, r * 0.28, False, LGREY)
    for y in range(cy - r, cy + r + 1):
        dy = (y - cy) / r
        half = r * ASPECT * max(0.0, 1 - dy * dy) ** 0.5
        c = bands[(y - cy + r) * len(bands) // (2 * r + 1)]
        layer.hline(round(cx - half), round(cx + half), y, c)
        shade = {LRED: BROWN, BROWN: RED, RED: BLACK}[c]
        layer.hline(round(cx + half * 0.45), round(cx + half), y, shade)
        if dy < -0.3:
            layer.hline(round(cx - half * 0.7), round(cx - half * 0.3), y, LRED)
    if ring:
        ring_arc(layer, cx, cy, r * 1.15, r * 0.28, True, LGREY)
        ring_arc(layer, cx, cy + 1, r * 1.15, r * 0.28, True, DGREY)


def logo_mask(text, block_w, block_h, x0, y_center, shrink):
    """Pixels of `text` in chunky letters, shrinking toward the right as if
    the word recedes into the distance. Returns a set of (x, y)."""
    cols = []
    for ch in text:
        g = FONT[ch]
        for gx in range(len(g[0])):
            cols.append([g[gy][gx] == "1" for gy in range(7)])
        cols.append([False] * 7)
    cols.pop()
    total = len(cols)
    pts = set()
    steps = 8
    for ci, col in enumerate(cols):
        for sub in range(steps):
            X = ci + sub / steps                      # 0..total
            s = 1 - shrink * X / total                # perspective scale
            sx = x0 + block_w * (X - shrink * X * X / (2 * total))
            for gy, bit in enumerate(col):
                if not bit:
                    continue
                for subj in range(steps * 2):
                    Y = gy + subj / (steps * 2)
                    sy = y_center + (Y - 3.5) * block_h * s
                    pts.add((round(sx), round(sy)))
    # close tiny holes left by the forward mapping
    filled = set(pts)
    for x, y in pts:
        if (x + 2, y) in pts:
            filled.add((x + 1, y))
        if (x, y + 2) in pts:
            filled.add((x, y + 1))
    return filled


def draw_extruded(layer, masks, depth, face, side, light, mid, dx=-0.6, dy=-1.0):
    """Extrude each mask away from the viewer (up-left), then draw faces."""
    for pts in masks:
        for d in range(depth, 0, -1):
            ox, oy = round(d * dx), round(d * dy)
            for x, y in pts:
                layer.px(x + ox, y + oy, side)
    for pts in masks:
        for x, y in pts:
            layer.px(x, y, face)
        for x, y in pts:   # dark seam where the face meets its extrusion
            for nx, ny in ((x - 1, y), (x, y - 1), (x - 1, y - 1)):
                if (nx, ny) not in pts and 0 <= nx < 160 and 0 <= ny < 168 \
                        and layer.a[ny, nx] == side:
                    layer.px(nx, ny, BLACK)
        for x, y in pts:
            if (x, y - 1) not in pts and (x, y + 1) in pts:
                layer.px(x, y, light)
            elif (x - 1, y) not in pts and (x + 1, y) in pts:
                layer.px(x, y, mid)


def word_masks(text, block_w, block_h, x0, y_center, wobble=None):
    """One mask per letter of text, side by side; wobble: per letter a
    (dy, slant) to knock it out of line."""
    masks = []
    x = x0
    for i, ch in enumerate(text):
        if ch == " ":
            x += 3 * block_w
            continue
        dy, slant = wobble[i] if wobble else (0, 0)
        pts = logo_mask(ch, block_w, block_h, 0, 0, 0.0)
        ys = [py for _, py in pts]
        mid = (min(ys) + max(ys)) / 2
        moved = set()
        for px, py in pts:
            moved.add((round(x + px + slant * (py - mid) / 6), round(y_center + dy + py)))
        masks.append(moved)
        x += 6 * block_w
    return masks


def build(out_dir, preview_dir=None):
    import title3
    open(f"{out_dir}/view/39.agiview", "wb").write(title3.view_title())
    if title3.ON:           # GGW 3's own title: the letter, the 3, PIDGE
        p = title3.title_pic()
        p.save(f"{out_dir}/pic/1.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic1.png", scale=2, with_pri=False)
        return
    p = Picture()
    p.vis.rect(0, 0, 159, 167, BLACK)
    starfield(p.vis, 1)
    planet(p.vis, 146, 112, 9, ring=True)
    galaxy = word_masks("GALAXY", 4.0, 5.0, 12, 32)
    draw_extruded(p.vis, galaxy, 6, YELLOW, BROWN, WHITE, YELLOW, dx=0.7, dy=0.8)
    wobble = [(0, 0), (-2, 0), (1, 0), (0, 0), None, (2, 0), (-1, 0), (3, 0), (0, 0), (-2, 0)]
    gone = word_masks("GONE WRONG", 2.6, 3.4, 4, 82, [w or (0, 0) for w in wobble])
    draw_extruded(p.vis, gone, 3, LRED, RED, YELLOW, LRED, dx=0.7, dy=0.8)
    p.save(f"{out_dir}/pic/1.agipic")
    # the little ship that whooshes past (view 26, part 1's room2_space)
    from room2_space import ship_cels
    open(f"{out_dir}/view/26.agiview", "wb").write(build_view(ship_cels()))
    if preview_dir:
        p.preview(f"{preview_dir}/pic1.png", scale=2, with_pri=False)
