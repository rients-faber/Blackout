"""GGW 2, drafts: back on Earth with the Finders Keepers.

Field (draft): a small meadow hidden in the bushes at night (moonlit grey
grass with green tufts and fallen leaves: Stanley's green jumpsuit must
stand out), in the style
of the flat picture (the town on the horizon: church tower, windmill,
roofs; the moon). The patched Finders Keepers stands on her legs in the
grass with the ramp down; Plum stays inside (his face at the canopy).
A gap in the bushes on the right leads to the flats (their lit block
peeps over the bushes).

Parking (draft, the author's layout): the car park behind the block of
flats at night, green fields and layered bushes beside it, the lot
widening towards us with grass in the front corners. The
back of the teal block with the broken back door hanging out of its
frame, two cameras with red lights over it, a lamp; two cars on the
left; on the right Rients's car, a white classic delivery van (after the
author's photo: rounded bonnet, cab, tall box at the back with a small
window and ribbed sides, a roof rack, white wheels with chrome caps).
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "art"))
sys.path.insert(0, HERE)
from agi import *                                    # noqa: E402
import flat                                          # noqa: E402


def night(v, rnd, ground):
    v.rect(0, 0, 159, ground, BLUE)
    for _ in range(40):
        v.px(rnd.randint(0, 159), rnd.randint(0, ground - 30), WHITE)
    v.ellipse(132, 18, 5, 8, YELLOW)                  # the moon (round on screen)
    v.ellipse(133, 18, 4, 7, WHITE)


def bush(v, x, y, rx, ry):
    v.ellipse(x, y, rx, ry, BLACK)
    v.ellipse(x, y + 1, rx - 1, ry - 1, GREEN)
    for dx in range(-rx + 2, rx - 1, 3):
        v.px(x + dx, y - ry // 2 + (dx % 2), LGREEN)


def leaves(v, x, y, rx, ry, rnd):
    """A clump of leaves at night: dark green, black edge, a few light
    leaves catching the moon on top."""
    v.ellipse(x, y, rx, ry, BLACK)
    v.ellipse(x, y, max(1, rx - 1), max(1, ry - 1), GREEN)
    for _ in range(rx * ry // 6 + 1):
        dx = rnd.randint(-rx + 1, rx - 1)
        dy = rnd.randint(-ry + 1, 0)
        if v.a[y + dy, x + dx] == GREEN if 0 <= y + dy < 168 and 0 <= x + dx < 160 else False:
            v.px(x + dx, y + dy, LGREEN)
    for _ in range(rx * ry // 8 + 1):
        dx = rnd.randint(-rx + 1, rx - 1)
        dy = rnd.randint(1, ry - 1)
        if 0 <= y + dy < 168 and 0 <= x + dx < 160 and v.a[y + dy, x + dx] == GREEN:
            v.px(x + dx, y + dy, BLACK)


def walk(rnd, n, start, lo, hi, step=0.35, jump=2):
    """A stepped random walk: pixel-art edges that wander up and down."""
    out, y = [], start
    for _ in range(n):
        if rnd.random() < step:
            y += rnd.choice((-jump, -1, 1, jump))
            y = max(lo, min(hi, y))
        out.append(y)
    return out


def clump(v, rnd, cx, base, w, h, crown, inside):
    """One bush: a ragged dome of black with a crown of leaves on top,
    tongues of leaves hanging down from the crown into the dark, a few
    slanting fronds and now and then a red berry."""
    import math
    x1, x2 = cx - w // 2, cx + w // 2
    tops = {}
    noise = walk(rnd, w + 1, 0, -2, 2, step=0.5, jump=1)
    for i, x in enumerate(range(x1, x2 + 1)):
        t = (x - cx) / max(1, w / 2)
        tops[x] = base - round(h * math.sqrt(max(0.0, 1 - t * t)) ** 0.8) + noise[i]
    under = GREEN if crown == LGREEN else BLACK
    # the dark body
    for x in range(x1, x2 + 1):
        for y in range(tops[x], base + 1):
            if inside(x, y):
                v.px(x, y, BLACK)
    # the crown with tongues hanging down
    x = x1
    while x <= x2:
        tw = rnd.randint(4, 12)
        depth = rnd.randint(2, max(3, h * 2 // 3))
        jag = walk(rnd, tw, 0, -1, 1, step=0.4, jump=1)
        for j in range(tw):
            xx = x + j
            if xx > x2:
                break
            t = j / max(1, tw - 1)
            d = 2 + round(depth * (1 - (2 * t - 1) ** 2) ** 0.7) + jag[j]
            for y in range(tops[xx], min(base, tops[xx] + d) + 1):
                if inside(xx, y):
                    v.px(xx, y, crown)
            # a darker tongue below some of them
            if under != BLACK and rnd.random() < 0.5:
                for y in range(tops[xx] + d + 1, min(base, tops[xx] + d + rnd.randint(1, 4)) + 1):
                    if inside(xx, y):
                        v.px(xx, y, under)
        x += tw
    # slanting fronds
    for _ in range(max(1, w // 10)):
        fx = rnd.randint(x1, x2)
        fy = tops[fx] + rnd.randint(2, max(3, h // 2))
        dx = rnd.choice((-1, 1))
        for k in range(rnd.randint(3, 7)):
            xx, yy = fx + dx * k, fy + k // 2
            if inside(xx, yy) and v.a[yy, xx] == BLACK:
                v.px(xx, yy, crown if k % 3 else under if under != BLACK else GREEN)
    if rnd.random() < 0.3:                          # red berries in the dark
        for _ in range(rnd.randint(2, 6)):
            bx, by = rnd.randint(x1, x2), rnd.randint(base - h // 2, base)
            if inside(bx, by) and v.a[by, bx] == BLACK:
                v.px(bx, by, RED if rnd.random() < 0.6 else LRED)


def foliage(v, rnd, x1, x2, ytop, ybot, left=None, right=None, layers=4, tall=2.0):
    """Undergrowth after the author's references: many bushes of every
    size, back rows higher and darker, front rows lower, bigger and
    lighter; tall domes and low ones, black hollows under every crown.
    left / right: per-row x limits (callables y -> x) for ragged sides."""
    def inside(x, y):
        if not (x1 <= x <= x2) or y < 0 or y > ybot or y > 167 or x < 0 or x > 159:
            return False
        if left and x < left(y):
            return False
        if right and x > right(y):
            return False
        return True

    rows = max(1, layers)
    span = max(6, ybot - ytop)
    for i in range(rows):
        base = ytop + span * (i + 1) // rows + rnd.randint(-2, 2)
        rowh = span // rows + 4
        x = x1 - rnd.randint(0, 10)
        while x < x2 + 6:
            w = rnd.choice((rnd.randint(6, 14), rnd.randint(12, 26), rnd.randint(20, 40)))
            h = max(4, int(rowh * rnd.uniform(0.7, tall)))
            if i < rows - 1:
                crown = GREEN if rnd.random() < 0.6 else LGREEN
            else:
                crown = LGREEN if rnd.random() < 0.75 else GREEN
            clump(v, rnd, x + w // 2, min(ybot, base + rnd.randint(0, 3)), w, h, crown, inside)
            x += max(4, w - rnd.randint(2, w // 2))
    # fill any gap low down with the dark of the undergrowth
    for x in range(x1, x2 + 1):
        for y in range(ybot - 2, ybot + 1):
            if inside(x, y) and v.a[y, x] not in (BLACK, GREEN, LGREEN, RED, LRED):
                v.px(x, y, BLACK)


def _leafy(x, seed, amp):
    """A stepped leaf edge: small calm teeth, the same for the same x."""
    import random as _r
    period = 5 + (x // 6 + seed) % 3
    phase = (x + seed * 3) % period
    tooth = [0, 1, 2, 2, 1, 0, 0, 1][phase % 8]
    return round(tooth * amp / 2) - (1 if (x * 7 + seed) % 11 == 0 else 0)


def _amount(x, items, scale=1.0):
    """The largest rounded bump of (centre, half width, size) at x."""
    best = 0.0
    for cx, hw, size in items:
        u = (x - cx) / hw
        if abs(u) < 1:
            best = max(best, size * scale * (1 - u * u) ** 0.5)
    return best


def big_bush(v, x1, x2, base, height, humps, tongues, caps=(), berries=()):
    """A big, calm mass of undergrowth (after the author's references: few
    large shapes, clean stepped edges): mostly dark green, the black only
    in the hollows low down between the hanging tongues, a light green cap
    where the moon catches each hump.
    humps:   (centre x, half width, height factor) for its bumpy top;
    tongues: (x, half width, extra length) where the green hangs lower;
    caps:    (x, half width, thickness factor 0..1) of light green;
    berries: (x, y) red dots in the dark."""
    def top(x):
        best = base
        for cx, hw, f in humps:
            t = (x - cx) / hw
            if abs(t) < 1:
                best = min(best, base - round(height * f * (1 - t * t) ** 0.6))
        return best

    seed = x1 * 3 + base
    for x in range(max(0, x1), min(159, x2) + 1):
        t0 = top(x)
        if t0 >= base:
            continue
        t0 += _leafy(x, seed, 2)                          # leaf tips on the top
        local = base - t0
        for y in range(max(0, t0), min(167, base) + 1):
            v.px(x, y, BLACK)
        g = round(local * 0.45 + _amount(x, tongues)) + _leafy(x, seed + 1, 3)
        for y in range(t0, min(base, t0 + g) + 1):
            v.px(x, y, GREEN)
        c = round(local * _amount(x, caps))
        if c:
            c += _leafy(x, seed + 2, 2)                   # ragged edge of the light
        for y in range(t0, min(base, t0 + c)):
            v.px(x, y, LGREEN)
    for bx, by in berries:
        if v.a[by, bx] == BLACK:
            v.px(bx, by, RED)


def big_canopy(v, x1, x2, depth, humps, tongues, caps):
    """The leafy roof: a big mass hanging from the top edge; green with
    black hollows up in it, light green along its lower bulges."""
    def bottom(x):
        best = 0
        for cx, hw, f in humps:
            t = (x - cx) / hw
            if abs(t) < 1:
                best = max(best, round(depth * f * (1 - t * t) ** 0.6))
        return best

    for x in range(max(0, x1), min(159, x2) + 1):
        b = bottom(x)
        if b <= 0:
            continue
        b -= _leafy(x, 5, 2)                              # leaf tips hanging down
        for y in range(0, b + 1):
            v.px(x, y, BLACK)
        g = round(b * 0.5 + _amount(x, tongues)) + _leafy(x, 6, 3)
        for y in range(max(0, b - g), b + 1):
            v.px(x, y, GREEN)
        c = round(b * _amount(x, caps))
        if c:
            c += _leafy(x, 7, 2)
        for y in range(max(0, b - c + 1), b + 1):
            v.px(x, y, LGREEN)


def hanging_foliage(v, rnd, x1, x2, depth):
    """The leafy canopy along the top edge: foliage drawn upside down, so
    its ragged edge and lobes hang down."""
    tmp = Layer(0)
    tmp.a = tmp.a.astype("int16")
    tmp.a[:] = -1
    foliage(tmp, rnd, x1, x2, 168 - depth, 167, layers=3)
    for y in range(168):
        for x in range(160):
            c = tmp.a[167 - y, x]
            if c >= 0:
                v.px(x, y, int(c))


def bush_mass(v, rnd, blobs):
    """Layered bushes (the author's reference style, drawn our own way):
    overlapping blobs, each dark green with black hollows low down and a
    light green crown where the moon catches it. blobs: (x, y, rx, ry),
    drawn back to front."""
    for x, y, rx, ry in blobs:
        v.ellipse(x, y, rx, ry, BLACK)
        v.ellipse(x, y, max(1, rx - 1), max(1, ry - 1), GREEN)
        cx, cy = x - rx // 4, y - ry // 3                 # the lit crown
        for yy in range(cy - ry // 2, cy + ry // 2 + 1):
            for xx in range(cx - rx * 2 // 3, cx + rx * 2 // 3 + 1):
                if 0 <= yy < 168 and 0 <= xx < 160 and v.a[yy, xx] == GREEN:
                    dx = (xx - cx) / max(1, rx * 2 / 3)
                    dy = (yy - cy) / max(1, ry / 2)
                    if dx * dx + dy * dy < 1:
                        v.px(xx, yy, LGREEN)
        for _ in range(2):                                # black hollows
            hx = x + rnd.randint(-rx // 2, rx // 2)
            hy = y + rnd.randint(ry // 4, ry * 2 // 3)
            hrx, hry = max(1, rx // 3), max(1, ry // 4)
            for yy in range(hy - hry, hy + hry + 1):
                for xx in range(hx - hrx, hx + hrx + 1):
                    if 0 <= yy < 168 and 0 <= xx < 160 and v.a[yy, xx] in (GREEN, LGREEN):
                        dx = (xx - hx) / hrx
                        dy = (yy - hy) / hry
                        if dx * dx + dy * dy < 1 + 0.3 * ((xx * 7 + yy * 3) % 3):
                            v.px(xx, yy, BLACK)
        for k in range(rnd.randint(1, 3)):                # a few twigs
            sx = x + rnd.randint(-rx // 2, rx // 2)
            v.line(sx, y + ry - 2, sx + rnd.choice((-2, 2)), y + ry // 3, GREEN)


def bush_band(v, rnd, x1, x2, y, size=8):
    """A row of layered bushes along y, from x1 to x2."""
    blobs = []
    x = x1
    while x < x2:
        rx = rnd.randint(size - 2, size + 2)
        ry = rnd.randint(size, size + 5)
        blobs.append((x, y - rnd.randint(0, 4), rx, ry))
        x += rx + rnd.randint(0, 3)
    bush_mass(v, rnd, blobs)


def trunk(v, x1, x2, top, bottom, rnd, roots=True):
    """A big old trunk with bark lines and roots."""
    v.rect(x1, top, x2, bottom, BROWN)
    v.vline(x1, top, bottom, BLACK)
    v.vline(x2, top, bottom, BLACK)
    for _ in range((x2 - x1) * (bottom - top) // 40):
        x = rnd.randint(x1 + 1, x2 - 1)
        y = rnd.randint(top, bottom - 4)
        v.vline(x, y, y + rnd.randint(2, 6), BLACK)
    if roots:
        v.poly([(x1 - 6, bottom), (x1, bottom - 8), (x1 + 2, bottom)], BROWN)
        v.poly([(x2 - 2, bottom), (x2, bottom - 8), (x2 + 6, bottom)], BROWN)
        v.line(x1 - 6, bottom, x1, bottom - 8, BLACK)
        v.line(x2, bottom - 8, x2 + 6, bottom, BLACK)


def canopy(v, rnd, depth=22):
    """Leaves all along the top edge, branches and a few hanging twigs."""
    for x in range(-6, 168, 11):
        leaves(v, x, rnd.randint(2, depth // 2), rnd.randint(7, 10), rnd.randint(6, depth // 2 + 2), rnd)
    for x in range(4, 156, 23):                       # hanging twigs
        y0 = rnd.randint(depth - 4, depth + 2)
        for k in range(rnd.randint(6, 14)):
            v.px(x + (k // 4) % 2, y0 + k, BLACK)
        v.px(x + 1, y0 + 6, GREEN)
        v.px(x, y0 + 10, GREEN)


# --- the field -----------------------------------------------------------

def draw_field(v):
    rnd = random.Random(21)
    ground = 92
    night(v, rnd, ground)
    flat.town(v, ground - 4)
    # the block of flats peeps over the bushes on the right, lights on
    v.rect(118, 52, 146, ground, CYAN)
    v.rect(116, 50, 148, 52, WHITE)
    for fy in (58, 70, 82):
        v.hline(116, 148, fy - 2, WHITE)
        for wx in (121, 130, 139):
            v.rect(wx, fy, wx + 4, fy + 5, YELLOW if (wx + fy) % 3 else BLUE)
    v.rect(0, ground - 4, 159, 167, DGREY)            # the meadow by moonlight
    for _ in range(70):                               # green tufts
        x, y = rnd.randint(0, 159), rnd.randint(ground, 166)
        v.px(x, y, GREEN)
        v.px(x + 1, y - 1, GREEN)
        v.px(x + 2, y, GREEN)
    for _ in range(40):                               # fallen leaves
        x, y = rnd.randint(0, 159), rnd.randint(ground, 166)
        v.px(x, y, rnd.choice((YELLOW, LRED, RED)))
    # bushes all round: a dark hedge at the back, big bushes left and right,
    # a gap on the right where the path goes to the flats
    # the edge of the wood at the back: one long calm mass
    big_bush(v, 0, 125, ground + 3, 16,
             humps=[(8, 18, 0.9), (34, 16, 1.0), (58, 14, 0.7), (82, 18, 0.95),
                    (108, 16, 0.8), (124, 10, 0.6)],
             tongues=[(10, 6, 6), (36, 7, 8), (60, 5, 5), (84, 8, 7), (108, 6, 6)],
             caps=[(4, 12, 0.35), (32, 12, 0.4), (56, 8, 0.3), (80, 12, 0.35), (106, 10, 0.3)],
             berries=[(46, ground), (48, ground + 1), (95, ground - 1)])
    big_bush(v, 148, 159, ground + 3, 14, humps=[(156, 12, 1.0)],
             tongues=[(154, 5, 5)], caps=[(154, 8, 0.35)])
    # the Finders Keepers on her legs, ramp down
    from room23_parking import SHIP_MAP, ship_rows, stamp
    from part3_ship import patch_rows
    rows = patch_rows(ship_rows(1.1, legs=True, hatch=True), 1.1)
    stamp(v, 26, 122, rows, SHIP_MAP)
    # big old trees left and right, their leaves along the top: a frame
    trunk(v, 0, 13, 10, 150, rnd)
    trunk(v, 148, 159, 14, 140, rnd)
    v.line(13, 30, 30, 18, BROWN)                     # branches reaching in
    v.line(13, 31, 30, 19, BLACK)
    v.line(148, 34, 132, 22, BROWN)
    v.line(148, 35, 132, 23, BLACK)
    big_canopy(v, 0, 159, 34,
               humps=[(10, 24, 1.0), (40, 18, 0.7), (66, 16, 0.45), (92, 18, 0.55),
                      (122, 20, 0.8), (152, 20, 1.1)],
               tongues=[(14, 8, 8), (44, 7, 6), (96, 7, 5), (126, 8, 7), (150, 7, 8)],
               caps=[(10, 14, 0.3), (40, 10, 0.25), (92, 10, 0.25), (122, 12, 0.3),
                     (152, 12, 0.3)])
    # big undergrowth round the trunks, framing the meadow
    big_bush(v, 0, 44, 167, 60,
             humps=[(4, 20, 1.0), (24, 14, 0.62), (38, 8, 0.3)],
             tongues=[(6, 9, 14), (24, 7, 9), (38, 4, 4)],
             caps=[(4, 16, 0.35), (24, 10, 0.3), (38, 6, 0.25)],
             berries=[(14, 150), (16, 152), (30, 160)])
    big_bush(v, 116, 159, 167, 46,
             humps=[(156, 18, 1.0), (134, 14, 0.62), (120, 6, 0.3)],
             tongues=[(152, 9, 12), (134, 7, 8)],
             caps=[(154, 14, 0.35), (134, 9, 0.3), (120, 5, 0.25)])
    # little white flowers in the grass
    for x, y in ((40, 140), (90, 150), (110, 132), (64, 160), (128, 158)):
        v.px(x, y, WHITE)
        v.px(x + 1, y, YELLOW)


# --- the car park behind the flats ------------------------------------------

def van(v, x, base):
    """Rients's white delivery van, side on, nose to the left; (x, base) is
    the left end at the bottom of the wheels. Proportions after the
    author's photo and line drawing: 48 long, 34 high; a low rounded
    bonnet up to the windscreen at a third, the cab to 57%, the tall box
    to the back; wheel centres at 17% and 82%; louvred lower box sides."""
    def P(fx, h):
        return (x + round(48 * fx), base - h)
    body = [P(0.0, 6), P(0.0, 13), P(0.03, 15), P(0.18, 18), P(0.33, 22), P(0.42, 31),
            P(0.46, 32), P(0.57, 32), P(0.57, 34), P(0.97, 34), P(0.97, 6)]
    v.poly(body, WHITE)
    for a, c in zip(body, body[1:] + body[:1]):
        v.line(*a, *c, BLACK)
    v.line(*P(0.57, 32), *P(0.57, 7), BLACK)          # cab / box joint
    v.line(*P(0.33, 22), *P(0.33, 7), LGREY)          # front edge of the door
    v.line(*P(0.03, 14), *P(0.33, 20), LGREY)         # bonnet crease
    v.poly([P(0.36, 22), P(0.43, 29), P(0.55, 29), P(0.55, 22)], BLUE)   # door window
    v.line(*P(0.39, 23), *P(0.43, 27), LCYAN)
    v.px(*P(0.50, 18), DGREY)                         # door handle
    wx1, wx2 = x + round(48 * 0.60), x + round(48 * 0.72)
    v.rect(wx1, base - 30, wx2, base - 20, BLACK)     # the box window
    v.rect(wx1 + 1, base - 29, wx2 - 1, base - 21, BLUE)
    for y in range(base - 17, base - 8, 2):           # louvres, two sets
        v.hline(x + 29, x + 35, y, BLACK)
        v.hline(x + 37, x + 46, y, BLACK)
    v.vline(x + 36, base - 18, base - 7, LGREY)
    v.hline(x + 26, x + 47, base - 36, BLACK)         # roof rack
    for rx in (x + 26, x + 33, x + 40, x + 47):
        v.vline(rx, base - 36, base - 35, BLACK)
    v.hline(x + 4, x + 44, base - 6, BLACK)           # the dark sill
    import math
    for i in range(30):                               # the round front wing
        t = math.pi * i / 29
        v.px(x + 8 + round(6 * math.cos(t)), base - 6 - round(8 * math.sin(t)), BLACK)
    for cx in (x + 8, x + 39):                        # wheel arches and wheels
        v.ellipse(cx, base - 5, 4, 5, BLACK)
        v.ellipse(cx, base - 5, 2, 3, WHITE)
        v.px(cx, base - 5, LGREY)
    v.poly([P(0.0, 6), P(0.0, 9), P(0.03, 9)], LGREY) # bumper
    v.rect(x - 1, base - 12, x, base - 11, YELLOW)    # headlight
    v.px(x + 47, base - 10, RED)                      # tail light


def car(v, x, base, body, shade, nose_left=True):
    """A small hatchback, side on."""
    b = base - 4
    v.poly([(x, b), (x, b - 8), (x + 8, b - 10), (x + 12, b - 18), (x + 28, b - 18),
            (x + 34, b - 10), (x + 36, b - 9), (x + 36, b)], BLACK)
    v.poly([(x + 1, b - 1), (x + 1, b - 7), (x + 9, b - 9), (x + 13, b - 17), (x + 27, b - 17),
            (x + 33, b - 9), (x + 35, b - 8), (x + 35, b - 1)], body)
    v.hline(x + 1, x + 35, b - 4, shade)
    v.poly([(x + 11, b - 10), (x + 14, b - 15), (x + 21, b - 15), (x + 21, b - 10)], BLUE)
    v.poly([(x + 23, b - 10), (x + 23, b - 15), (x + 27, b - 15), (x + 31, b - 10)], BLUE)
    for cx in (x + 8, x + 28):
        v.ellipse(cx, base - 3, 2, 4, BLACK)
        v.px(cx, base - 3, DGREY)
    v.px(x, b - 6, YELLOW)


def draw_parking(v):
    rnd = random.Random(22)
    ground = 104
    night(v, rnd, ground)
    flat.town(v, 70)
    # green fields beside the flats (the skyline stays as it is)
    v.rect(0, 72, 159, ground, GREEN)
    big_bush(v, 0, 29, ground + 1, 20, humps=[(6, 12, 1.0), (22, 10, 0.7)],
             tongues=[(6, 6, 5), (22, 5, 4)], caps=[(6, 10, 0.35), (22, 8, 0.3)])
    big_bush(v, 131, 159, ground + 1, 18, humps=[(140, 10, 0.8), (155, 12, 1.0)],
             tongues=[(140, 5, 4), (155, 6, 5)], caps=[(140, 8, 0.3), (155, 10, 0.35)],
             berries=[(146, ground - 2)])
    # the back of the block of flats
    x1, x2 = 30, 130
    v.rect(x1, 0, x2, ground, CYAN)
    v.rect(x1, 0, x1 + 3, ground, DGREY)
    for fy in (30, 62):                               # cream ledges
        v.rect(x1 - 2, fy, x2 + 2, fy + 3, WHITE)
        v.hline(x1 - 2, x2 + 2, fy + 3, LGREY)
    for fy, lit in ((6, (0, 1, 0, 1)), (38, (1, 0, 0, 0))):
        for i, wx in enumerate((x1 + 10, x1 + 34, x1 + 62, x1 + 84)):
            v.rect(wx - 1, fy - 1, wx + 11, fy + 17, WHITE)
            v.rect(wx, fy, wx + 10, fy + 16, YELLOW if lit[i] else BLUE)
            if not lit[i]:
                v.rect(wx, fy, wx + 10, fy + 6, LGREY)
    # the back door: the frame dark and empty, the door hanging out of it
    dx1, dx2 = 72, 88
    v.rect(dx1 - 2, 66, dx2 + 2, ground, WHITE)
    v.rect(dx1, 68, dx2, ground, BLACK)
    v.rect(dx1 + 1, 70, dx2 - 1, ground, DGREY)       # the dark hallway
    v.hline(dx1 + 1, dx2 - 1, ground - 10, LGREY)     # a step up inside
    v.poly([(dx2 + 1, 70), (dx2 + 9, 76), (dx2 + 11, ground + 6), (dx2 + 3, ground)], BROWN)
    v.line(dx2 + 1, 70, dx2 + 9, 76, BLACK)
    v.line(dx2 + 9, 76, dx2 + 11, ground + 6, BLACK)
    v.line(dx2 + 11, ground + 6, dx2 + 3, ground, BLACK)
    v.line(dx2 + 2, 74, dx2 + 4, 74, LGREY)           # a hinge torn off
    v.px(dx2 + 8, 88, YELLOW)                         # the handle
    v.rect(dx1 + 6, 61, dx1 + 10, 64, YELLOW)         # lamp over the door
    for cx in (dx1 - 10, dx2 + 14):                   # two cameras
        v.rect(cx - 3, 58, cx + 3, 61, LGREY)
        v.rect(cx - 3, 58, cx + 3, 58, WHITE)
        v.px(cx + 3, 60, LRED)
        v.vline(cx, 55, 57, DGREY)
    # two wheelie bins by the wall
    for bx in (40, 50):
        v.rect(bx, ground - 12, bx + 7, ground, BLACK)
        v.rect(bx + 1, ground - 11, bx + 6, ground - 1, GREEN)
        v.hline(bx - 1, bx + 8, ground - 12, DGREY)
    # the car park: it widens towards us, grass in the front corners
    v.rect(0, ground + 1, 159, 167, GREEN)
    lot = [(28, ground + 1), (132, ground + 1), (159, 140), (159, 167), (0, 167), (0, 146)]
    v.poly(lot, DGREY)
    v.hline(28, 132, ground + 1, LGREY)
    v.line(28, ground + 1, 0, 146, LGREY)
    v.line(132, ground + 1, 159, 140, LGREY)
    for x in range(-60, 230, 24):                     # parking lines in perspective
        x0 = 80 + (x - 80) * 4 // 10
        n = 60
        for i in range(n + 1):
            px = round(x0 + (x - x0) * i / n)
            py = round(ground + 4 + (167 - ground - 4) * i / n)
            if v.a[py, min(159, max(0, px))] in (DGREY, BLACK) and 0 <= px < 160:
                v.px(px, py, WHITE)
    for _ in range(40):
        x, y = rnd.randint(0, 159), rnd.randint(ground + 2, 166)
        if v.a[y, x] == DGREY:
            v.px(x, y, BLACK)
    # layered bushes on the grass on both sides
    big_bush(v, 0, 22, 146, 28, humps=[(2, 14, 1.0), (16, 8, 0.55)],
             tongues=[(4, 7, 7), (16, 5, 4)], caps=[(3, 12, 0.35), (16, 7, 0.3)])
    big_bush(v, 140, 159, 142, 26, humps=[(158, 14, 1.0), (146, 8, 0.5)],
             tongues=[(156, 7, 6), (146, 4, 3)], caps=[(157, 12, 0.35), (146, 6, 0.3)])
    # a street lamp
    v.rect(146, 40, 147, 150, BLACK)
    v.rect(144, 36, 149, 40, BLACK)
    v.rect(145, 37, 148, 39, YELLOW)
    # two cars on the left, the van on the right
    car(v, 30, 130, RED, LRED)
    car(v, 6, 160, LGREY, WHITE)
    van(v, 98, 148)


def build(out_dir, preview_dir=None):
    if not preview_dir:
        return              # drafts only, not in the game yet
    import stanley
    import droid
    for name, fn in (("field", draw_field), ("parking", draw_parking)):
        img = Layer(0)
        fn(img)
        if name == "field":
            img.sprite(84, 140 - 30, stanley.FRONT, stanley.UNIFORM)
            bn = droid.front()
            img.sprite(100, 146 - len(bn) + 1, bn, droid.CMAP)
        else:
            img.sprite(66, 140 - 30, stanley.FRONT, stanley.UNIFORM)
            bn = droid.front()
            img.sprite(82, 146 - len(bn) + 1, bn, droid.CMAP)
        render(img.a, 4).save(f"{preview_dir}/{name}.png")


if __name__ == "__main__":
    build(os.path.join(HERE, "..", "src"), os.path.join(HERE, "..", "preview"))
