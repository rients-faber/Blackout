"""BLISTERVALE made alien (author, v0.33, after two reference pictures):
a toxic green sky, a big crescent moon, jagged dark rock spires, a teal
lake with rocky shores; the Blistervalers are slim green aliens with a
big smooth round head, huge purple eyes, a small smile, a segmented body
with buttons, long thin limbs, long fingers and toes, and they crouch.

Shared by flight3 (pics 34, 35, the alien itself), swamp3 (133, Granny)
and croak (134-137, the Plopps, the painter) behind flight3.NEW_BLV.
"""
import math
import random

from agi import *                                   # noqa: F401,F403

SKIN, SHADE = LGREEN, GREEN
EYE, EYE_HI = MAGENTA, LMAGENTA


# ---------------------------------------------------------------------------
# the Blistervaler
# ---------------------------------------------------------------------------

def alien(v, cx, base, look=0, mouth=False, lids=False, sad=False):
    """A crouching Blistervaler, about 17 wide and 32 high; base = the toes.
    A big round head (round on a 4:3 screen: ry 1.5 x rx), knees drawn up,
    the long fingers draped over the knees."""
    k, sk, sh = BLACK, SKIN, SHADE
    hy = base - 22                                        # the head's centre
    # the legs, folded up high
    for sd in (-1, 1):
        hip, knee, ank = (cx + sd, base - 5), (cx + 5 * sd, base - 13), (cx + 4 * sd, base - 1)
        v.line(hip[0], hip[1], knee[0], knee[1], sh)
        v.line(hip[0] + sd, hip[1], knee[0] + sd, knee[1] + 1, sk)
        v.line(knee[0], knee[1], ank[0], ank[1], sk)
        v.line(knee[0] + sd, knee[1], ank[0] + sd, ank[1], sh)
        v.px(knee[0], knee[1] - 1, k)                     # a bony knee
        v.px(knee[0] + sd, knee[1] - 1, k)
        # long toes, spread
        v.line(ank[0], ank[1], ank[0] + 4 * sd, base, sk)
        v.line(ank[0], ank[1], ank[0] + 2 * sd, base, sh)
        v.line(ank[0], ank[1], ank[0] - sd, base, sk)
        v.px(ank[0] + 4 * sd, base, sh)
    # the body: slim, in segments, a row of buttons
    for y in range(base - 12, base - 3):
        v.hline(cx - 2, cx + 2, y, k)
        v.hline(cx - 1, cx + 1, y, sk if (y - base) % 2 else sh)
    v.hline(cx - 1, cx + 1, base - 3, k)
    for y in (base - 10, base - 7):
        v.px(cx, y, EYE_HI)
    # the arms: long and thin, over the knees, the fingers hanging down
    for sd in (-1, 1):
        sx, sy = cx + 2 * sd, base - 12
        ex, ey = cx + 4 * sd, base - 8
        hx, hy2 = cx + 7 * sd, base - 13
        v.line(sx, sy, ex, ey, sk)
        v.line(ex, ey, hx, hy2, sk)
        v.px(ex, ey + 1, sh)
        for f in (0, 1, 2):                               # three long fingers
            v.line(hx + f * sd, hy2, hx + f * sd + sd * (f // 2), hy2 + 4 - f, sk if f != 1 else sh)
    # the head: big, smooth, round, lit from the upper left
    v.ellipse(cx, hy, 6, 9, k)
    v.ellipse(cx, hy, 5, 8, sh)
    v.ellipse(cx - 1, hy - 1, 4, 7, sk)
    v.px(cx - 3, hy - 6, WHITE)
    v.px(cx - 2, hy - 7, WHITE)
    v.px(cx - 4, hy - 4, WHITE)
    # huge purple eyes, slanting
    for sd in (-1, 1):
        ex = cx + 3 * sd
        v.ellipse(ex, hy + 1, 2, 4, k)
        v.px(ex + 2 * sd, hy - 3, k)                      # the slant
        v.px(ex + 3 * sd, hy - 3, k)
        v.ellipse(ex, hy + 1, 1, 3, EYE)
        v.px(ex + look, hy + 2, k)                        # the pupil
        v.px(ex + look, hy + 3, k)
        v.px(ex - 1, hy - 1, EYE_HI)
        v.px(ex - 1, hy, WHITE)
        if lids:                                          # heavy, old eyelids
            v.hline(ex - 2, ex + 2, hy - 3, k)
            v.hline(ex - 1, ex + 1, hy - 2, sh)
            v.hline(ex - 1, ex + 1, hy - 1, sk)
            v.hline(ex - 1, ex + 1, hy, sk)
            v.hline(ex - 2, ex + 2, hy + 1, k)
    # a small smile
    my = hy + 7
    if mouth:
        v.hline(cx - 1, cx + 1, my, RED)
        v.px(cx - 2, my - 1, k)
        v.px(cx + 2, my - 1, k)
        v.hline(cx - 1, cx + 1, my + 1, k)
    elif sad:
        v.hline(cx - 1, cx + 1, my, k)
        v.px(cx - 2, my + 1, k)
        v.px(cx + 2, my + 1, k)
    else:
        v.px(cx - 2, my - 1, k)
        v.hline(cx - 1, cx + 1, my, k)
        v.px(cx + 2, my - 1, k)


def peeping(v, x, y, look=0):
    """Only the top of a Blistervaler's head and its huge purple eyes over
    something (water, a lily pad, the reeds); y = the eyes."""
    for dy in range(-9, 4):
        for dx in range(-6, 7):
            r = (dx / 6.0) ** 2 + ((dy - 1) / 9.5) ** 2
            if r <= 1.0:
                c = BLACK if r > 0.72 else (SKIN if dx < 2 and dy < -1 else SHADE)
                v.px(x + dx, y + dy, c)
    for sd in (-1, 1):
        ex = x + 3 * sd
        v.ellipse(ex, y, 2, 3, BLACK)
        v.px(ex + 2 * sd, y - 3, BLACK)
        v.ellipse(ex, y, 1, 2, EYE)
        v.px(ex + look, y + 1, BLACK)
        v.px(ex - 1, y - 1, WHITE)


# ---------------------------------------------------------------------------
# the land
# ---------------------------------------------------------------------------

def dith(x, y, f):
    """True when an ordered 4x4 dither of strength f (0..1) is on here."""
    m = ((0, 8, 2, 10), (12, 4, 14, 6), (3, 11, 1, 9), (15, 7, 13, 5))
    return m[y % 4][x % 4] < f * 16


def sky(v, rnd, bottom, moon=(118, 26), stars_=True):
    """The toxic sky: deep green above, a sickly yellow-green glow at the
    horizon, dithered only where the colours meet; a big crescent moon."""
    stops = [(0, BLACK), (int(bottom * 0.22), GREEN), (int(bottom * 0.62), LGREEN),
             (int(bottom * 0.9), YELLOW)]
    for y in range(bottom + 1):
        for i in range(len(stops) - 1, -1, -1):
            if y >= stops[i][0]:
                break
        c = stops[i][1]
        if i + 1 < len(stops):
            nxt, y2 = stops[i + 1][1], stops[i + 1][0]
            f = 1 - (y2 - y) / 7.0
            for x in range(160):
                v.px(x, y, nxt if f > 0 and dith(x, y, f) else c)
        else:
            v.hline(0, 159, y, c)
    if stars_:
        for _ in range(26):
            x, y = rnd.randrange(160), rnd.randrange(max(1, int(bottom * 0.3)))
            v.px(x, y, rnd.choice((WHITE, LGREEN, LCYAN)))
    # streaks of poisonous cloud
    for cy, x1, x2 in ((int(bottom * 0.45), 4, 70), (int(bottom * 0.52), 30, 96),
                       (int(bottom * 0.7), 92, 156), (int(bottom * 0.38), 104, 150)):
        v.hline(x1, x2, cy, YELLOW if cy > bottom * 0.6 else LGREEN)
        v.hline(x1 + 6, x2 - 8, cy + 1, GREEN if cy < bottom * 0.6 else LGREEN)
    if moon:
        crescent(v, *moon)


def crescent(v, mx, my, rx=10, ry=16):
    """A big crescent moon: a pale disc, the dark part cut away by a second
    disc in the sky's colour behind it; craters on the lit horn."""
    for y in range(my - ry - 1, my + ry + 2):
        for x in range(mx - rx - 1, mx + rx + 2):
            d = ((x - mx) / rx) ** 2 + ((y - my) / ry) ** 2
            d2 = ((x - mx - 5) / (rx - 1)) ** 2 + ((y - my + 2) / (ry - 1)) ** 2
            if d <= 1.0 and d2 > 1.0:
                edge = d > 0.8 or d2 < 1.25
                v.px(x, y, LGREY if edge else WHITE)
    for cx_, cy_ in ((mx - 7, my - 3), (mx - 6, my + 6), (mx - 4, my - 10)):
        v.px(cx_, cy_, LGREY)
    v.px(mx - 8, my + 1, LGREY)


def spire_shape(x0, base, w, h, rnd, lean=0):
    """A jagged rock spire's outline: a list of (x, top) per column."""
    cols = []
    for i in range(w):
        t = i / max(1, w - 1)
        prof = 1 - abs(t - 0.5 + lean * 0.2) * 2
        top = base - int(h * max(0.05, prof) ** 0.7)
        top += int(h * 0.22 * abs(math.sin(i * 1.3 + x0 * 0.7)))   # notches
        if rnd.random() < 0.35:
            top -= rnd.randrange(1, 5)                     # jags
        cols.append((x0 + i, top))
    # a needle or two
    for _ in range(rnd.randrange(1, 3)):
        j = rnd.randrange(w // 4, max(w // 4 + 1, 3 * w // 4))
        x, top = cols[j]
        cols[j] = (x, top - rnd.randrange(4, 10))
    return cols


def spires(v, rnd, base, items, far=False):
    """A row of spires [(x0, w, h, lean)]: far ones flat DGREY; near ones
    black with a DGREY lit face on the left, a GREEN rim from the sky and
    a few cracks."""
    for x0, w, h, lean in items:
        cols = spire_shape(x0, base, w, h, rnd, lean)
        lit = int(len(cols) * 0.4)
        for i, (x, top) in enumerate(cols):
            if not 0 <= x < 160:
                continue
            top = max(0, top)
            if far:
                v.vline(x, top, base, DGREY)
                continue
            v.vline(x, top, base, BLACK)
            if 0 < i < lit:
                v.vline(x, top + 2, base, DGREY)
                v.px(x, top + 1, GREEN)
            if i == lit and (x + top) % 2:
                v.vline(x, top + 6, min(base, top + 14), DGREY)    # a ledge's edge
        for i, (x, top) in enumerate(cols[:2]):
            if 0 <= x < 160 and not far:
                v.vline(x, max(0, top + 1), min(base, top + (base - top) // 2), GREEN)


def lake(v, rnd, top, bottom=167, x1=0, x2=159):
    """The teal lake: CYAN, a line of light at the far edge, dark streaks
    (reflections of the spires), glints."""
    v.rect(x1, top, x2, bottom, CYAN)
    v.hline(x1, x2, top, LCYAN)
    for y in range(top + 1, bottom + 1):
        for x in range(x1, x2 + 1):
            if y < top + 6 and dith(x, y, 0.35 - (y - top) * 0.06):
                v.px(x, y, LCYAN)
    for _ in range((x2 - x1) // 5):
        x, y = rnd.randrange(x1, x2 - 6), rnd.randrange(top + 3, bottom)
        v.hline(x, x + rnd.randrange(2, 7), y, rnd.choice((LCYAN, LCYAN, BLUE)))


def reflect(v, src_top, line, depth, x1=0, x2=159, colours=(BLACK, DGREY)):
    """Mirror what stands above `line` into the water below it, in BLUE
    with every other row left out (ripples)."""
    for d in range(1, depth):
        sy, ty = line - d, line + d
        if sy < src_top or ty > 167 or d % 2 == 0:
            continue
        for x in range(x1, x2 + 1):
            xs = min(159, max(0, x + (1 if (d // 2) % 2 else 0)))
            if int(v.a[sy, xs]) in colours and int(v.a[ty, x]) in (CYAN, LCYAN):
                v.px(x, ty, BLUE)


def rock(v, cx, base, rx, ry, rnd, moss=True):
    """A boulder on the shore: black outline, DGREY, a LGREY lit top-left,
    a fleck of glowing moss."""
    v.ellipse(cx, base - ry, rx, ry, BLACK)
    v.ellipse(cx, base - ry, rx - 1, ry - 1, DGREY)
    v.ellipse(cx - rx // 3, base - ry - ry // 3, max(1, rx // 2), max(1, ry // 2), LGREY)
    v.ellipse(cx - rx // 3 + 1, base - ry - ry // 3 + 1, max(1, rx // 2), max(1, ry // 2), DGREY)
    v.hline(cx - rx + 1, cx + rx - 1, base, BLACK)
    if moss:
        v.hline(cx - rx // 2, cx + rx // 3, base - 2 * ry + 1, LGREEN)


def shore(v, rnd, y1, y2, x1=0, x2=159, n=None):
    """A rocky shore between rows y1 and y2: dark gravel and boulders."""
    v.rect(x1, y1, x2, y2, DGREY)
    for _ in range((x2 - x1) * (y2 - y1) // 12):
        x, y = rnd.randrange(x1, x2 + 1), rnd.randrange(y1, y2 + 1)
        v.px(x, y, rnd.choice((BLACK, LGREY, BROWN)))
    for _ in range(n if n is not None else (x2 - x1) // 14):
        rock(v, rnd.randrange(x1 + 4, x2 - 3), rnd.randrange(y1 + 3, y2 + 1),
             rnd.randrange(3, 7), rnd.randrange(2, 4), rnd)


def stalks(v, rnd, x1, x2, top1, top2, base=167, step=3):
    """Alien reeds: black stalks that curl at the top, each with a glowing
    purple bulb (they stand in for the bulrushes)."""
    for x in range(x1, x2, step):
        x += rnd.randrange(0, 2)
        top = rnd.randrange(top1, top2)
        lean = rnd.choice((-1, 1))
        v.line(x, base, x + lean, top + 3, BLACK)
        v.line(x + 1, base, x + 1 + lean, top + 4, rnd.choice((GREEN, GREEN, DGREY, BLACK)))
        v.line(x + lean, top + 3, x + 3 * lean, top, BLACK)  # the curl
        v.px(x + 3 * lean, top + 1, BLACK)
        if rnd.random() < 0.3:
            v.rect(x + lean - 1, top + 2, x + lean, top + 4, MAGENTA)
            v.px(x + lean - 1, top + 2, LMAGENTA)


def pad(v, lx, ly, r):
    """A giant lily pad, Blistervale style: dark green with pale veins and
    a purple rim (the story's lily pads stay where they were)."""
    v.ellipse(lx, ly, r, r // 2 + 1, BLACK)
    v.ellipse(lx, ly, r - 1, r // 2, GREEN)
    for a in (-0.8, 0.0, 0.8, 2.4, 3.2, 4.0):
        v.line(lx, ly, lx + int((r - 2) * math.cos(a)), ly + int((r // 2 - 1) * math.sin(a)), LGREEN)
    v.line(lx, ly, lx + r - 2, ly - 1, BLACK)              # the notch
    for x in range(lx - r + 1, lx + r):
        if (x - lx) % 3 == 0:
            dy = int((r // 2) * math.sqrt(max(0.0, 1 - ((x - lx) / float(r)) ** 2)))
            v.px(x, ly + dy, MAGENTA)


def hut(v, hx, hy, r=14, sign=None, lit=True, textf=None):
    """A Blistervaler house: a stone pod on thin black stilts, ribbed like
    a seed, round purple-lit windows, a crooked spike on top."""
    for sx in (hx - r + 4, hx + r - 4):
        v.vline(sx, hy, hy + 14, BLACK)
        v.vline(sx + 1, hy + 2, hy + 14, DGREY)
    cy = hy - r + 2
    v.ellipse(hx, cy, r, r + 2, BLACK)
    v.ellipse(hx, cy, r - 1, r + 1, DGREY)
    v.ellipse(hx - 2, cy - 2, r - 4, r - 2, LGREY)
    v.ellipse(hx - 1, cy - 1, r - 4, r - 2, DGREY)
    for dx in (-r // 2 - 1, r // 2 + 1):                    # two ribs, curving
        for y in range(cy - r, cy + r + 1):
            t = (y - cy) / float(r + 1)
            xx = hx + int(dx * math.sqrt(max(0.0, 1 - t * t)))
            v.px(xx, y, BLACK)
    v.line(hx, cy - r - 2, hx + 3, cy - r - 9, BLACK)       # the spike
    v.line(hx + 1, cy - r - 2, hx + 4, cy - r - 9, DGREY)
    v.px(hx + 4, cy - r - 10, LMAGENTA)
    v.ellipse(hx - r // 2, cy + 1, 2, 3, BLACK)              # windows
    v.ellipse(hx - r // 2, cy + 1, 1, 2, LMAGENTA if lit else BLACK)
    v.ellipse(hx + r // 2 - 1, cy - 4, 1, 2, BLACK)
    v.px(hx + r // 2 - 1, cy - 4, MAGENTA if lit else BLACK)
    v.ellipse(hx + 3, hy - 4, 3, 5, BLACK)                  # a round door
    v.ellipse(hx + 3, hy - 4, 2, 4, GREEN)
    v.rect(hx, hy - 1, hx + 6, hy, BLACK)
    if sign and textf:
        w = len(sign) * 4 + 2
        sy = cy - r - 4
        v.rect(hx - w // 2, sy - 6, hx + w // 2, sy, BLACK)
        v.rect(hx - w // 2 + 1, sy - 5, hx + w // 2 - 1, sy - 1, LMAGENTA)
        textf(v, hx - w // 2 + 2, sy - 5, sign, BLACK)


def backdrop(v, rnd, water_top=70, moon=(124, 20)):
    """Sky, spires and the lake for the Croakhollow rooms (croak.backdrop)."""
    sky(v, rnd, water_top, moon)
    spires(v, rnd, water_top, [(-6, 18, 22, 0), (40, 10, 14, 1), (70, 24, 30, -1),
                               (132, 14, 18, 0)], far=True)
    spires(v, rnd, water_top, [(8, 14, 34, 1), (98, 16, 40, -1), (146, 14, 26, 0)])
    lake(v, rnd, water_top + 1)
    reflect(v, water_top - 45, water_top + 1, 16)
