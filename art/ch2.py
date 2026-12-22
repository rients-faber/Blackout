"""Blackout, chapter 2: Day 3, "No Way Out" (rooms 14-21).

Pics: 114 the title card, 14 the north harbour (afternoon), 15 the quay
and the fouled river, 16 the great bridge at dusk, 17 under the bridge
(the service walkway and its gate), 18 the boathouse, 19 / 119 / 219 the
boat's hull in close-up (the hole, the canvas patch, the patch tarred),
20 the crossing at night (the city burning behind), 21 the far bank, the
boat upturned.
Views: 40 Ana (0 stand/talk with the radio, 1 the radio at her ear, 2
without it: plain/smile), 41 (0 the volunteer: plain/arm up, 1 a smoke
plume, 2 a barrel fire, 3 a building on fire far off, 4 a muzzle flash),
42 the family (0 walking left, 1 standing: sad / the child with the
chocolate), 44 (0 the gate shut/open, 1 the strap slack/pulled), 45 the
boathouse's things (0 canvas, 1 tin of tar, 2 boat hook, 3 oars, 4 the
toolbox shut/open, 5 the hull's hole / patched / tarred, 6 the boat
afloat and empty), 46 (0 the boat rowed to the right with Mitchell and
Murphy, 1 the drifting wreck, 2 the boat still: oars shipped), 47 Mitchell
crouching to Murphy (the water, the whistle).
Sounds: 30 two short notes, 31 a shot far off, 32 hammering, 33 a splash.
Figures by hand: art/ch2_figs.py (ANA: ch2_figs.ana_cel()). Spots: the
constants below (tools/gen_ch2.py imports them).
"""
import random
from agi import *          # noqa: F401,F403
import kit
from kit import text, lay_cel, cel_of, paste
import ch2_figs as F

# ------------------------------------------------------------------ spots
# 14 the north harbour
FL14 = 116                     # feet from here down
ANA = (44, 124)                # Ana (view 40), bottom-left
VOL = (100, 118)                # the volunteer at the tanker's tap
TAP = (112, 112)                # the tap manifold (x of its left side)
SMOKE14 = (118, 30)
# 15 the quay
FL15 = 116
BENCH = (50, 128, 30)          # x, base y, width
STEPS = (98, 112)              # the gap in the railing: x range
FOUNTAIN = (124, 120)
SNIFF = (100, 119)             # where Murphy goes to sniff at the river
# 16 the bridge
FL16 = 118                     # the warning line: feet above it = too close
FAMILY_FROM = (66, 112)
FAMILY_AT = (30, 150)
STAIRS16 = (132, 150)          # y range of the gap in the right rail
BARREL1 = (52, 104)
BARREL2 = (104, 104)
FLASH16 = (78, 88)
# 17 under the bridge
FL17 = 122
GATE = (86, 147)               # the gate object's spot
GATE_X = 88                    # Mitchell can't pass this x while it is shut
GAP_L = (62, 124)              # Murphy's side of the gap
GAP_R = (108, 124)             # and where he comes out
STRAP = (97, 122)
PULL_TO = (119, 124)           # he backs off to here with the strap (his mouth)
# 18 the boathouse
FL18 = 118
CANVAS = (4, 96)
TAR = (36, 62)
HOOK = (60, 112)
OARS = (20, 24)
TOOLBOX = (30, 86)
BOAT = (62, 148)               # the boat on its cradle: x, base y
BOAT_W = 66
HULL = (104, 137)              # the hole (object on the boat's side)
WATER18 = 140                  # x where the wet dock starts
# 20 the crossing
ROW_Y = 138
ROW_FROM = 4
ROW_MID = 54
ROW_TO = 112
WRECK_FROM = (150, 132)
FIRES = [(34, 64), (88, 58), (126, 66)]
# 21 the far bank
BOAT21 = (52, 132)


# ---------------------------------------------------------------- helpers
def piece(p, draw, pri=None, foot=None):
    """Draw on a layer of its own; only its pixels get the priority."""
    lay = Layer(255)
    draw(lay)
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    if pri is not None:
        p.pri.a[m] = pri
    if foot:
        p.pri.rect(*foot, 0)


def plate(v, x, y, s, fg=BLACK, bg=WHITE, edge=BLACK):
    w = len(s) * 4 + 2
    v.rect(x, y, x + w, y + 8, edge)
    v.rect(x + 1, y + 1, x + w - 1, y + 7, bg)
    text(v, x + 2, y + 2, s, fg)
    return x + w


def sky(v, bands, y0=0):
    """Bands [(last row, colour)] from the top, a two-row dither on a seam."""
    y = y0
    prev = None
    for y2, c in bands:
        v.rect(0, y, 159, y2, c)
        if prev is not None:
            for x in range(160):
                if (x + y) % 2 == 0:
                    v.px(x, y, prev)
                if (x + y) % 4 == 1:
                    v.px(x, y + 1, prev)
        prev = c
        y = y2 + 1


def plume(v, x, y, n=7, lean=3, c=DGREY, c2=LGREY, grow=1.0, seed=1):
    """A column of smoke rising from (x, y), leaning to the right."""
    rnd = random.Random(seed)
    for i in range(n):
        rx = max(1, round((2 + i * 0.8) * grow))
        ry = max(1, round((2 + i * 1.1) * grow))
        cx = x + round(i * lean * (1 + i / 8)) + rnd.randrange(-1, 2)
        cy = y - round(i * 4 * grow)
        v.ellipse(cx, cy, rx, ry, c)
        if c2 is not None and i > 1:
            v.ellipse(cx - 1, cy - 1, max(1, rx - 2), max(1, ry - 2), c2)


def block(v, x1, y1, x2, y2, c, win=BLACK, cols=3, rows=4, edge=BLACK, lit=None):
    """A building: a flat block with rows of dark windows."""
    v.rect(x1, y1, x2, y2, edge)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2, c)
    if lit is not None:
        v.vline(x2 - 1, y1 + 1, y2, lit)
    if win is None:
        return
    w = x2 - x1 - 3
    for j in range(rows):
        yy = y1 + 3 + j * 6
        if yy + 2 > y2 - 2:
            break
        for i in range(cols):
            xx = x1 + 2 + round(i * w / cols)
            v.rect(xx, yy, xx + max(1, w // cols - 2), yy + 2, win)


def skyline(v, base, seed, cols=(DGREY, LGREY), x1=0, x2=159, hmin=10, hmax=34, win=BLACK,
            edge=BLACK):
    rnd = random.Random(seed)
    x = x1
    while x < x2:
        w = rnd.randrange(9, 19)
        h = rnd.randrange(hmin, hmax)
        block(v, x, base - h, min(x2, x + w), base, rnd.choice(cols), win,
              cols=rnd.choice((2, 3)), rows=8, edge=edge)
        x += w + rnd.choice((0, 0, 1, 2))


def ripples(v, y1, y2, c, seed=1, n=26, x1=0, x2=159, wmax=9):
    rnd = random.Random(seed)
    for _ in range(n):
        y = rnd.randrange(y1, y2 + 1)
        x = rnd.randrange(x1, x2)
        w = 2 + (y - y1) * wmax // max(1, y2 - y1)
        v.hline(x, min(x2, x + w), y, c)


def big(v, x, y, s, c, k=2):
    """kit.text's 3x5 capitals, k times as large (k wide, k high)."""
    for ch in s:
        g = kit.F3[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    v.rect(x + i * k, y + j * k * 2, x + i * k + k - 1, y + j * k * 2 + k * 2 - 1, c)
        x += 4 * k


def car(l, x, base, c, c2, w=34, left=False):
    """An abandoned car from the side (a saloon), bottom-left at (x, base)."""
    h = 13
    y = base - h
    l.rect(x, y + 6, x + w, base - 2, BLACK)
    l.rect(x + 1, y + 7, x + w - 1, base - 3, c)
    l.hline(x + 1, x + w - 1, y + 7, c2)
    a, b = (x + 7, x + w - 9) if not left else (x + 9, x + w - 7)
    l.poly([(a, y + 6), (a + 4, y), (b - 4, y), (b, y + 6)], BLACK)
    l.poly([(a + 2, y + 5), (a + 5, y + 1), (b - 5, y + 1), (b - 2, y + 5)], BLUE)
    l.vline((a + b) // 2, y + 1, y + 5, BLACK)
    for wx in (x + 5, x + w - 9):
        l.rect(wx, base - 5, wx + 4, base, BLACK)
        l.rect(wx + 1, base - 3, wx + 3, base - 2, DGREY)
    l.px(x + 1, y + 8, LGREY)
    l.px(x + w - 1, y + 8, RED)


# ============================================================ 114: the card
def card_pic():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    # the last light under the title: a red band, the bridge black on it
    v.rect(0, 112, 159, 121, RED)
    v.rect(0, 118, 159, 121, LRED)
    v.rect(0, 122, 159, 167, BLACK)
    v.rect(0, 116, 159, 117, BLACK)                        # the deck
    for x in (50, 108):                                    # the towers
        v.rect(x, 92, x + 2, 121, BLACK)
    for x0 in (51, 109):                                   # the cables
        for d in range(-28, 29):
            v.px(x0 + d, 93 + round(22 * (abs(d) / 28) ** 1.5), LGREY if d % 2 else DGREY)
    big(v, 60, 34, "DAY 3", LGREY, 2)
    big(v, 41, 62, "NO WAY OUT", WHITE, 2 + 0)
    v.rect(30, 56, 129, 56, DGREY)
    return p


# ====================================================== 14: the north harbour
def crane(v, x, top, base, c=DGREY):
    """A dock crane, dead: a portal on legs and a jib."""
    v.rect(x, top + 14, x + 1, base, c)
    v.rect(x + 12, top + 14, x + 13, base, c)
    v.rect(x - 1, top + 12, x + 14, top + 14, c)
    v.line(x, base - 4, x + 13, top + 16, c)
    v.rect(x + 4, top + 4, x + 10, top + 12, c)
    v.line(x + 7, top + 4, x - 16, top - 6, c)
    v.line(x + 7, top + 8, x - 16, top - 6, c)
    v.line(x + 9, top + 4, x + 18, top, c)
    v.vline(x - 16, top - 6, top + 6, c)


def tanker(l, x, base):
    """The water tanker: a steel tank on a truck, cab to the right."""
    top = base - 44
    # the chassis and the wheels
    l.rect(x + 2, base - 12, x + 76, base - 9, BLACK)
    for wx in (x + 8, x + 18, x + 58):
        l.ellipse(wx + 3, base - 5, 4, 6, BLACK)
        l.ellipse(wx + 3, base - 5, 2, 3, DGREY)
        l.px(wx + 3, base - 5, LGREY)
    # the tank: a cylinder, lit from the upper left
    l.rect(x, top + 6, x + 52, base - 12, BLACK)
    l.rect(x + 1, top + 7, x + 51, base - 13, LGREY)
    l.rect(x + 1, top + 7, x + 51, top + 12, WHITE)
    l.rect(x + 1, base - 19, x + 51, base - 13, DGREY)
    l.hline(x + 1, x + 51, base - 20, BLACK)
    for bx in (x + 13, x + 26, x + 39):
        l.vline(bx, top + 7, base - 13, BLACK)
    l.rect(x + 20, top + 2, x + 30, top + 6, BLACK)       # the hatch
    l.rect(x + 21, top + 3, x + 29, top + 5, DGREY)
    l.rect(x + 3, top + 9, x + 49, top + 24, BLUE)
    text(l, x + 10, top + 11, "DRINKING", WHITE)
    text(l, x + 16, top + 18, "WATER", WHITE)
    # the cab
    l.rect(x + 54, top + 12, x + 78, base - 9, BLACK)
    l.rect(x + 55, top + 13, x + 77, base - 10, RED)
    l.rect(x + 55, top + 13, x + 77, top + 14, LRED)
    l.rect(x + 62, top + 16, x + 75, top + 24, BLACK)
    l.rect(x + 63, top + 17, x + 74, top + 23, BLUE)
    l.line(x + 64, top + 22, x + 68, top + 18, LBLUE)
    l.rect(x + 57, top + 16, x + 59, top + 30, BLACK)      # the door's edge, a handle
    l.px(x + 61, top + 27, LGREY)
    l.rect(x + 76, base - 15, x + 79, base - 11, LGREY)    # bumper
    l.px(x + 78, base - 18, YELLOW)
    # the tap manifold at the back, a hose, a puddle
    l.rect(x - 5, base - 22, x, base - 18, BLACK)
    l.rect(x - 4, base - 21, x - 1, base - 19, YELLOW)
    l.rect(x - 6, base - 18, x - 4, base - 12, BLACK)
    l.px(x - 5, base - 17, LGREY)
    l.px(x - 5, base - 14, LGREY)
    l.rect(x - 8, base - 24, x - 3, base - 23, RED)        # the valve wheel
    l.vline(x - 5, base - 23, base - 22, BLACK)


def barrier(l, x, base, w=22):
    """A steel crowd barrier."""
    l.rect(x, base - 12, x + w, base - 12, BLACK)
    l.rect(x, base - 11, x + w, base - 11, WHITE)
    l.rect(x, base - 3, x + w, base - 3, BLACK)
    for xx in range(x, x + w + 1, 3):
        l.vline(xx, base - 11, base - 3, LGREY)
    l.vline(x, base - 12, base, BLACK)
    l.vline(x + w, base - 12, base, BLACK)
    l.hline(x - 1, x + 1, base, BLACK)
    l.hline(x + w - 1, x + w + 1, base, BLACK)


def harbour_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL14 - 2
    sky(v, [(16, LCYAN), (40, WHITE), (54, WHITE)])
    # smoke over the city, far off (two plumes, baked; a third is an object)
    plume(v, 66, 44, 6, 4, LGREY, None, 0.8, 3)
    plume(v, 142, 46, 5, -3, LGREY, None, 0.7, 5)
    # the far shore of the harbour basin and the dead cranes
    v.rect(0, 50, 159, 54, DGREY)
    skyline(v, 54, 4, (LGREY, DGREY), 56, 159, 5, 13, None, DGREY)
    crane(v, 78, 22, 56)
    crane(v, 126, 26, 56)
    # the basin
    v.rect(0, 55, 159, 100, CYAN)
    v.hline(0, 159, 55, BLACK)
    ripples(v, 58, 96, LCYAN, 2, 30)
    ripples(v, 62, 98, BLUE, 7, 12)
    # a moored freighter, low and rusty, nobody aboard
    v.poly([(60, 66), (118, 66), (114, 78), (64, 78)], BLACK)
    v.poly([(62, 67), (116, 67), (113, 72), (64, 72)], DGREY)
    v.poly([(64, 73), (113, 73), (112, 77), (65, 77)], RED)
    v.rect(96, 56, 110, 66, BLACK)
    v.rect(97, 57, 109, 65, WHITE)
    v.rect(99, 59, 107, 60, BLUE)
    v.rect(101, 50, 104, 56, BLACK)
    v.rect(102, 51, 103, 55, RED)
    for x in range(66, 94, 7):
        v.rect(x, 62, x + 5, 66, (BROWN, BLUE, GREEN, BROWN)[(x // 7) % 4])
        v.rect(x, 62, x + 5, 62, BLACK)
    # the quay's edge: a low kerb and bollards
    v.rect(0, 98, 159, 102, BLACK)
    v.rect(0, 99, 159, 101, LGREY)
    v.rect(0, 102, 159, wall + 1, LGREY)
    for bx in (72, 118, 150):
        v.rect(bx, 92, bx + 4, 99, BLACK)
        v.rect(bx + 1, 93, bx + 3, 98, YELLOW)
        v.rect(bx - 1, 92, bx + 5, 93, BLACK)
    # the warehouse: brick, a sliding door, dead windows
    v.rect(0, 10, 58, wall, BLACK)
    v.rect(0, 11, 57, wall, RED)
    v.rect(0, 11, 57, 13, LRED)
    for y in range(18, wall, 5):
        v.hline(0, 57, y, BROWN)
    for x in range(4, 58, 9):
        for y in range(18, wall - 4, 10):
            v.vline(x, y, y + 4, BROWN)
            v.vline(x + 4, y + 5, y + 9, BROWN)
    v.vline(57, 11, wall, BROWN)
    for wx in (4, 22, 40):
        v.rect(wx, 20, wx + 13, 34, BLACK)
        v.rect(wx + 1, 21, wx + 12, 33, BLUE)
        v.vline(wx + 6, 21, 33, BLACK)
        v.hline(wx + 1, wx + 12, 27, BLACK)
        v.rect(wx - 1, 35, wx + 14, 36, LGREY)
    v.px(26, 24, BLACK)
    v.line(24, 22, 30, 30, BLACK)                         # a broken pane
    v.line(30, 30, 27, 33, BLACK)
    v.rect(2, 44, 56, 54, BLACK)
    v.rect(3, 45, 55, 53, WHITE)
    text(v, 6, 47, "NORTH PIER 9", BLACK)
    # the aid post: a white canopy on poles against the wall, a table
    v.rect(4, 60, 5, wall, BLACK)
    v.rect(40, 60, 41, wall, BLACK)
    v.poly([(1, 62), (44, 62), (40, 54), (5, 54)], BLACK)
    v.poly([(3, 61), (42, 61), (39, 55), (6, 55)], WHITE)
    v.rect(2, 62, 43, 65, BLACK)
    v.rect(3, 63, 42, 64, LGREY)
    for x in range(8, 40, 8):
        v.vline(x, 55, 61, LGREY)
    v.rect(6, 66, 39, wall, DGREY)                        # its shade
    v.rect(14, 68, 32, 78, BLACK)
    v.rect(15, 69, 31, 77, WHITE)
    v.rect(22, 70, 24, 76, GREEN)                         # a green cross
    v.rect(19, 72, 27, 74, GREEN)
    v.rect(8, 96, 38, 99, BLACK)                          # the table
    v.rect(9, 97, 37, 98, BROWN)
    v.vline(10, 100, wall, BLACK)
    v.vline(36, 100, wall, BLACK)
    v.rect(12, 90, 17, 96, BLACK)                         # boxes of supplies
    v.rect(13, 91, 16, 95, WHITE)
    v.rect(20, 88, 29, 96, BLACK)
    v.rect(21, 89, 28, 95, BROWN)
    v.hline(21, 28, 92, YELLOW)
    F.put(v, F.BOTTLES, 32, 92)
    # the queue behind the barriers: people with cans and buckets
    q = [
        (48, F.tint(F.BACK, H="n", S="n", T="c", t="g", P="k", F="d")),
        (60, F.side(H="n", T="g", P="b")),
        (72, F.side(H="k", S="n", T="y", t="n", P="d")),
        (84, F.tint(F.BACK, H="y", T="M", t="m", P="b")),
        (104, F.side(H="l", T="b", t="B", P="n", F="d")),
    ]
    for x, rows in q:
        F.put_base(v, rows, x, 111)
    F.put_base(v, F.side(child=True, H="y", T="R", t="r", P="b"), 95, 111)
    F.put(v, F.JERRYCAN, 68, 101)
    F.put(v, F.BUCKET, 113, 103)
    v.rect(46, 112, 159, wall + 1, LGREY)
    piece(p, lambda l: [barrier(l, x, wall + 1) for x in (46, 70, 94)])
    # the ground: concrete, one colour, a shadow under everything at the back
    v.rect(0, FL14 - 1, 159, 167, LGREY)
    v.rect(0, FL14 - 1, 159, FL14, DGREY)
    v.hline(0, 159, FL14 - 2, BLACK)
    for x1, x2, y in ((10, 60, 134), (70, 150, 150), (0, 30, 158), (90, 159, 128)):
        v.hline(x1, x2, y, DGREY)                         # slab joints
    v.line(60, 134, 70, 150, DGREY)
    v.rect(20, 142, 44, 143, YELLOW)                      # worn dock markings
    v.rect(52, 142, 62, 143, YELLOW)
    v.rect(118, 160, 150, 161, YELLOW)
    # the tanker, parked on the quay at the back right
    piece(p, lambda l: tanker(l, TAP[0] + 6, FL14 + 4), None)
    v.ellipse(TAP[0] - 2, FL14 + 8, 9, 3, CYAN)           # the puddle under the tap
    v.ellipse(TAP[0] - 4, FL14 + 8, 4, 1, LCYAN)
    # barriers: the back line, the truck
    pr.hline(0, 159, FL14 - 1, 0)
    pr.rect(TAP[0] + 4, FL14 - 1, 159, FL14 + 5, 0)
    pr.rect(0, FL14 - 1, 42, FL14 + 1, 0)
    return p


# ============================================================== 15: the quay
def bridge_far(v, c=DGREY, y=40):
    """The great bridge seen from the quay: it leaves our bank on the right
    and runs out to the far shore."""
    v.poly([(159, y - 12), (159, y - 8), (72, y + 6), (72, y + 5)], c)
    for tx_, top, bot, w in ((132, y - 38, y + 24, 3), (96, y - 20, y + 10, 2)):
        v.rect(tx_, top, tx_ + w, bot, c)
        v.rect(tx_ - 1, top, tx_ + w + 1, top + 1, c)
    # the cables: sagging lines from tower to tower and down to the deck
    for (x1, y1, x2, y2) in ((159, y - 30, 134, y - 37), (132, y - 37, 98, y - 19),
                             (96, y - 19, 74, y + 4)):
        n = abs(x2 - x1)
        for i in range(n + 1):
            f = i / n
            sag = 9 * (f - f * f) * (n / 30)
            v.px(round(x1 + (x2 - x1) * f), round(y1 + (y2 - y1) * f + sag), c)
    for x in range(76, 159, 5):
        f = (159 - x) / 87
        v.vline(x, round(y - 12 + 18 * f) - 5, round(y - 12 + 18 * f), c)


def railing(l, x1, x2, base, c=BLACK, c2=LGREY):
    l.rect(x1, base - 11, x2, base - 11, c)
    l.rect(x1, base - 10, x2, base - 10, c2)
    l.rect(x1, base - 6, x2, base - 6, c)
    for x in range(x1, x2 + 1, 8):
        l.rect(x, base - 12, x + 1, base, c)


def bench(l, x, base, w=30):
    l.rect(x, base - 14, x + w, base - 9, BLACK)
    l.rect(x + 1, base - 13, x + w - 1, base - 12, BROWN)
    l.rect(x + 1, base - 10, x + w - 1, base - 10, BROWN)
    l.rect(x - 1, base - 7, x + w + 1, base - 5, BLACK)
    l.rect(x, base - 6, x + w, base - 6, YELLOW)
    for xx in (x + 2, x + w - 3):
        l.rect(xx, base - 14, xx + 1, base, BLACK)


def fountain(l, x, base):
    l.rect(x, base - 14, x + 6, base, BLACK)
    l.rect(x + 1, base - 13, x + 5, base, LGREY)
    l.vline(x + 1, base - 13, base, WHITE)
    l.rect(x - 1, base - 16, x + 7, base - 14, BLACK)
    l.rect(x, base - 15, x + 6, base - 15, CYAN)
    l.px(x + 5, base - 17, BLACK)
    l.px(x + 4, base - 18, BLACK)


def quay_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    sky(v, [(14, LCYAN), (34, WHITE), (46, YELLOW)])
    v.ellipse(40, 30, 5, 8, YELLOW)                       # the sun, low, behind haze
    v.ellipse(40, 30, 3, 5, WHITE)
    plume(v, 108, 36, 6, 4, LGREY, None, 0.8, 9)
    # the far bank: low country, a few trees and a silo
    v.rect(0, 44, 159, 50, GREEN)
    v.hline(0, 159, 44, BLACK)
    rnd = random.Random(4)
    for x in range(48, 159, 5):
        h = rnd.randrange(1, 5)
        v.ellipse(x, 44 - h // 2, 3, h, GREEN)
    v.rect(60, 36, 63, 44, LGREY)
    v.rect(60, 35, 63, 35, BLACK)
    # the river: wide, and brown along this side
    v.rect(0, 50, 159, 104, CYAN)
    v.hline(0, 159, 50, BLACK)
    ripples(v, 52, 80, LCYAN, 3, 34)
    for x in range(160):                                   # the seam, dithered
        edge = 80 + round(3 * ((x * 7) % 11) / 11)
        for y in range(edge, 105):
            if y > edge + 3 or (x + y) % 2 == 0:
                v.px(x, y, BROWN)
    ripples(v, 86, 103, BLACK, 5, 14)
    ripples(v, 84, 102, YELLOW, 8, 9, wmax=5)
    for fx, fy in ((70, 96), (86, 90), (116, 99), (140, 93), (128, 88)):  # dead fish
        v.hline(fx, fx + 3, fy, WHITE)
        v.px(fx + 4, fy - 1, WHITE)
        v.px(fx + 4, fy + 1, WHITE)
    v.rect(52, 91, 58, 93, LGREY)                          # a floating crate, a tyre
    v.rect(52, 91, 58, 91, BLACK)
    v.ellipse(150, 100, 3, 2, BLACK)
    bridge_far(v, DGREY, 44)
    # the pump station on the quay: concrete, shut, silent
    v.rect(0, 46, 46, FL15 - 2, BLACK)
    v.rect(0, 47, 45, FL15 - 2, LGREY)
    v.rect(40, 47, 45, FL15 - 2, DGREY)                    # its shaded side
    v.rect(0, 42, 48, 46, BLACK)
    v.rect(0, 43, 47, 45, WHITE)
    v.rect(2, 50, 42, 66, BLACK)
    v.rect(3, 51, 41, 65, WHITE)
    text(v, 14, 53, "PUMP", BLACK)
    text(v, 5, 59, "STATION 4", BLACK)
    v.rect(8, 72, 24, FL15 - 2, BLACK)                     # a steel door
    v.rect(9, 73, 23, FL15 - 2, BLUE)
    v.rect(9, 73, 23, 74, LBLUE)
    v.px(21, 94, YELLOW)
    v.rect(12, 78, 20, 84, BLACK)
    v.rect(13, 79, 19, 83, YELLOW)
    text(v, 15, 79, "!", BLACK)
    v.rect(29, 70, 38, 86, BLACK)                          # louvres: no hum behind them
    for y in range(72, 86, 3):
        v.hline(30, 37, y, DGREY)
    v.rect(30, 96, 44, 100, BLACK)                         # a fat pipe down into the quay
    v.rect(31, 97, 43, 99, GREEN)
    v.rect(40, 96, 44, FL15 - 2, BLACK)
    v.rect(41, 97, 43, FL15 - 2, GREEN)
    # the quay's edge and its railing, with a gap where steps go down
    v.rect(46, 104, 159, FL15 - 2, LGREY)
    v.rect(46, 104, 159, 105, BLACK)
    s1, s2 = STEPS
    piece(p, lambda l: (railing(l, 48, s1 - 2, FL15 - 2), railing(l, s2 + 2, 159, FL15 - 2)))
    v.rect(s1, 104, s2, FL15 - 2, BLACK)                   # the steps, going down
    for i, y in enumerate(range(106, FL15 - 1, 3)):
        v.hline(s1 + 1 + i, s2 - 1 - i, y, DGREY)
    # the ground
    v.rect(0, FL15 - 1, 159, 167, LGREY)
    v.rect(0, FL15 - 1, 159, FL15, DGREY)
    v.hline(0, 159, FL15 - 2, BLACK)
    v.rect(s1, FL15 - 2, s2, FL15, DGREY)
    for x1, x2, y in ((0, 70, 140), (84, 159, 146), (30, 120, 160)):
        v.hline(x1, x2, y, DGREY)
    v.line(70, 140, 84, 146, DGREY)
    bx, by, bw = BENCH
    piece(p, lambda l: bench(l, bx, by, bw), band(by), (bx, by - 2, bx + bw, by))
    fx, fy = FOUNTAIN
    piece(p, lambda l: fountain(l, fx, fy), band(fy), (fx, fy - 1, fx + 6, fy))
    for x in (8, 146):                                     # mooring bollards
        piece(p, lambda l, x=x: (l.rect(x, 148, x + 7, 158, BLACK),
                                 l.rect(x + 1, 149, x + 6, 157, DGREY),
                                 l.rect(x - 1, 147, x + 8, 149, BLACK),
                                 l.rect(x + 1, 150, x + 2, 156, LGREY)),
              band(158), (x, 156, x + 7, 158))
    v.hline(4, 20, 159, DGREY)
    v.hline(142, 158, 159, DGREY)
    pr.hline(0, 159, FL15 - 1, 0)
    return p


# ========================================================= 16: the bridge
def bridge_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    sky(v, [(12, BLUE), (30, MAGENTA), (48, RED), (62, LRED), (72, YELLOW)])
    # the far country, black under the last light; the river
    v.rect(0, 70, 159, 74, BLACK)
    v.rect(0, 75, 159, 112, BLUE)
    ripples(v, 76, 110, RED, 4, 16)
    ripples(v, 76, 110, BLACK, 9, 22)
    # the towers and the cables, head on: the road runs between them
    for x1, x2 in ((34, 44), (116, 126)):
        v.rect(x1, 4, x2, 112, BLACK)
        v.rect(x1 + 3, 10, x2 - 3, 60, BLACK)
        v.vline(x1 + 1, 6, 110, DGREY)
    v.rect(34, 14, 126, 19, BLACK)                         # the portal beams
    v.rect(34, 40, 126, 43, BLACK)
    v.line(44, 19, 116, 40, BLACK)
    v.line(116, 19, 44, 40, BLACK)
    for x0, s in ((34, -1), (126, 1)):                     # main cables, down to us
        for i in range(60):
            xx = x0 + s * i
            yy = 6 + round(100 * (i / 60) ** 1.7)
            v.px(xx, yy, BLACK)
            v.px(xx, yy + 1, BLACK)
            if i % 6 == 0:
                v.vline(xx, yy, 112, BLACK)
    for i in range(1, 9):                                  # far cables towards the middle
        v.line(44, 8 + i * 2, 80, 74, BLACK) if i == 1 else None
    v.line(44, 6, 78, 72, BLACK)
    v.line(116, 6, 82, 72, BLACK)
    # the roadway: perspective to a point on the far shore
    v.poly([(72, 74), (88, 74), (132, 112), (28, 112)], DGREY)
    v.line(72, 74, 28, 112, BLACK)
    v.line(88, 74, 132, 112, BLACK)
    for y in range(78, 112, 9):
        w = (y - 74) // 12
        v.rect(80 - w // 2, y, 80 + w // 2, y + 3, YELLOW)
    # the barricade: two cars nose to nose, men on them, black on the sky
    piece(p, lambda l: car(l, 40, 106, BLACK, DGREY, 36))
    piece(p, lambda l: car(l, 86, 106, BLACK, DGREY, 36, left=True))
    F.put_base(v, F.GUNMAN, 48, 92)
    F.put_base(v, F.GUNMAN2, 96, 92)
    F.put_base(v, F.flip(F.GUNMAN), 112, 93)
    F.put_base(v, F.GUNMAN2, 72, 105)
    v.rect(64, 100, 68, 106, BLACK)                        # a heap of taken things
    v.rect(69, 102, 74, 106, BROWN)
    v.rect(69, 102, 74, 102, BLACK)
    v.rect(60, 103, 63, 106, LGREY)
    for bx, by in (BARREL1, BARREL2):                      # oil drums (the fire is an object)
        v.rect(bx, by - 8, bx + 6, by + 2, BLACK)
        v.rect(bx + 1, by - 7, bx + 5, by + 1, RED)
        v.hline(bx + 1, bx + 5, by - 4, BLACK)
    # the foreground: the approach road, sidewalks, guard rails
    v.rect(0, 112, 159, 167, DGREY)
    v.hline(0, 159, 112, BLACK)
    v.poly([(0, 113), (27, 113), (4, 167), (0, 167)], LGREY)
    v.poly([(133, 113), (159, 113), (159, 167), (156, 167)], LGREY)
    v.line(28, 113, 5, 167, BLACK)
    v.line(132, 113, 155, 167, BLACK)
    for y in range(118, 167, 14):
        w = 1 + (y - 112) // 14
        v.rect(80 - w, y, 80 + w, y + 6, YELLOW)
    v.rect(0, 113, 159, 114, BLACK)
    # the family's and everybody's things, dropped: a suitcase, a shoe
    v.rect(96, 150, 108, 157, BLACK)
    v.rect(97, 151, 107, 156, BROWN)
    v.hline(97, 107, 153, YELLOW)
    v.rect(101, 148, 103, 150, BLACK)
    v.rect(56, 160, 60, 161, WHITE)
    # an abandoned car on the right, doors open, solid
    piece(p, lambda l: car(l, 98, 138, BLUE, LBLUE, 36), band(138), (98, 134, 134, 138))
    # the right rail, with the gap to the service stairs
    g1, g2 = STAIRS16
    def rail(l):
        for (xa, ya, xb, yb) in ((132, 113, 140, g1 - 2), (148, g2 + 2, 155, 167)):
            l.line(xa, ya - 9, xb, yb - 9, BLACK)
            l.line(xa, ya - 8, xb, yb - 8, LGREY)
            l.line(xa, ya - 4, xb, yb - 4, BLACK)
            n = max(1, (yb - ya) // 9)
            for i in range(n + 1):
                xx = round(xa + (xb - xa) * i / n)
                yy = round(ya + (yb - ya) * i / n)
                l.vline(xx, yy - 10, yy, BLACK)
    piece(p, rail)
    v.rect(138, g1 - 24, 159, g1 - 8, BLACK)
    v.rect(139, g1 - 23, 159, g1 - 9, YELLOW)
    text(v, 145, g1 - 22, "NO", BLACK)
    text(v, 140, g1 - 15, "ENTRY", BLACK)
    v.rect(150, g1 - 8, 151, g1, BLACK)
    v.poly([(142, g1), (159, g1), (159, g2), (147, g2)], BLACK)   # the stairs down
    for i, y in enumerate(range(g1 + 3, g2, 4)):
        v.hline(144 + i, 159, y, DGREY)
    # control: the rails (a gap at the stairs), nothing at the top (a zone)
    pr.line(28, 113, 5, 167, 0)
    pr.line(27, 113, 4, 167, 0)
    pr.line(132, 113, 140, g1 - 2, 0)
    pr.line(133, 113, 141, g1 - 2, 0)
    pr.line(148, g2 + 2, 155, 167, 0)
    pr.line(149, g2 + 2, 156, 167, 0)
    pr.hline(0, 159, 112, 0)
    return p


# ==================================================== 17: under the bridge
def mesh(l, x1, y1, x2, y2, c=LGREY, step=6):
    for x in range(x1, x2 + 1):
        for y in range(y1, y2 + 1):
            if (x * 2 + y) % step == 0 or (x * 2 - y) % step == 0:
                l.px(x, y, c)


def under_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL17 - 2
    # the open end on the right: the last light over the river
    sky(v, [(40, BLUE), (62, MAGENTA), (80, RED), (96, LRED)])
    v.rect(0, 97, 159, 100, BLACK)
    v.rect(0, 101, 159, wall, BLUE)
    ripples(v, 102, wall - 1, RED, 3, 10, 120, 159)
    # the boathouse, far along the bank: a roof against the sky
    v.poly([(140, 97), (140, 88), (148, 82), (159, 86), (159, 97)], BLACK)
    v.rect(151, 78, 152, 84, BLACK)
    # the abutment: a concrete wall along the back, in shadow
    v.rect(0, 30, 122, wall, BLACK)
    v.rect(0, 31, 121, wall, DGREY)
    v.poly([(122, 30), (128, 44), (128, wall), (122, wall)], BLACK)
    for x in (24, 60, 96):
        v.vline(x, 31, wall, BLACK)                         # pour joints
    v.hline(0, 121, 72, BLACK)
    for x, y, h in ((10, 31, 26), (44, 31, 14), (78, 73, 20), (110, 31, 30)):
        v.vline(x, y, y + h, BLACK)                         # water stains
        v.vline(x + 1, y, y + h * 2 // 3, BLACK)
    v.rect(0, 84, 121, 87, BLACK)                           # a cable tray, dead cables
    v.rect(0, 85, 121, 86, BLUE)
    for x in range(6, 120, 14):
        v.vline(x, 80, 84, BLACK)
    v.rect(30, 50, 52, 60, BLACK)
    v.rect(31, 51, 51, 59, YELLOW)
    text(v, 33, 53, "STAFF", BLACK)
    # the deck's underside: steel girders, black, a blue edge
    v.rect(0, 0, 159, 22, BLACK)
    v.poly([(0, 22), (159, 22), (159, 16), (120, 30), (0, 30)], BLACK)
    for x in range(8, 160, 16):
        v.vline(x, 2, 20, BLUE)
        v.px(x + 2, 6, DGREY)
        v.px(x + 2, 14, DGREY)
    v.hline(0, 159, 10, BLUE)
    v.hline(0, 118, 29, BLUE)
    # the stairs we came down, on the left
    v.poly([(0, 60), (16, 92), (16, wall), (0, wall)], BLACK)
    for i in range(8):
        v.rect(0, 64 + i * 7, 2 + i * 2, 66 + i * 7, LGREY)
    v.line(0, 48, 18, 84, LGREY)                            # the handrail
    v.vline(18, 84, wall, LGREY)
    # the walkway: a concrete ledge; the river below it
    v.rect(0, wall + 1, 159, 152, LGREY)
    v.rect(0, wall + 1, 159, wall + 2, BLACK)
    v.rect(0, wall + 3, 159, wall + 4, DGREY)
    v.rect(0, 151, 159, 153, BLACK)
    v.rect(0, 154, 159, 167, BLUE)
    v.rect(0, 154, 159, 156, BLACK)
    ripples(v, 157, 166, BLACK, 5, 14)
    ripples(v, 157, 166, RED, 8, 5, 100, 159)
    for x1, x2, y in ((20, 70, 136), (100, 159, 140)):
        v.hline(x1, x2, y, DGREY)
    # the fence across the walkway: mesh to the girders, wire on top; the
    # gateway itself is the gate object's
    gx, gy = GATE
    def fence(l):
        l.rect(gx - 2, 30, gx - 1, 150, BLACK)              # the near post
        l.rect(gx + 13, 30, gx + 14, wall + 1, BLACK)       # the far post (at the wall)
        mesh(l, gx, 31, gx + 12, 62, LGREY)
        l.rect(gx - 2, 62, gx + 14, 63, BLACK)
        for x in range(gx - 2, gx + 15, 3):                 # razor wire
            l.px(x, 29, WHITE)
            l.px(x + 1, 27, LGREY)
            l.px(x + 2, 29, LGREY)
    piece(p, fence, 15)
    v.rect(gx + 2, 66, gx + 11, 74, BLACK)
    v.rect(gx + 3, 67, gx + 10, 73, RED)
    text(v, gx + 3, 68, "NO", WHITE)
    # the gap: the mesh is torn up at the wall's foot, left of the gate
    for gx0, lid in ((GAP_L[0] + 2, True), (GAP_R[0] + 2, False)):
        v.rect(gx0 - 1, wall - 12, gx0 + 12, wall, LGREY)    # a cable duct through the wall
        v.rect(gx0, wall - 11, gx0 + 11, wall, BLACK)
        if lid:                                              # its grating hangs by one screw
            v.poly([(gx0 - 8, wall - 14), (gx0 - 1, wall - 12), (gx0 - 2, wall), (gx0 - 9, wall - 2)],
                   BLACK)
            for yy in range(wall - 11, wall - 2, 3):
                v.line(gx0 - 7, yy - 1, gx0 - 3, yy, LGREY)
    # control
    pr.hline(0, 159, wall + 1, 0)
    pr.hline(0, 159, 150, 0)
    return p


def gate_cels():
    """The gate: a mesh door across the walkway, seen a little from the
    left; shut, and swung open against the wall."""
    w, h = 16, 86

    def shut(l):
        l.rect(0, 0, 13, h - 1, BLACK)
        l.rect(2, 2, 11, h - 3, 255)
        mesh(l, 2, 2, 11, h - 3, LGREY)
        l.rect(0, h // 2 - 1, 13, h // 2, BLACK)
        l.rect(10, 36, 15, 43, BLACK)                        # the latch box, far side
        l.rect(11, 37, 14, 42, YELLOW)

    def opened(l):
        l.rect(11, 0, 15, h - 30, BLACK)
        l.rect(12, 2, 14, h - 32, DGREY)
        for y in range(4, h - 32, 4):
            l.px(13, y, LGREY)
    out = []
    for d in (shut, opened):
        lay = Layer(255)
        d(lay)
        a = lay.a[0:h, 0:w]
        c = Cel.__new__(Cel)
        c.pix = [[None if x == 255 else int(x) for x in row] for row in a]
        c.w, c.h = w, h
        out.append(c)
    return out


def strap_cels():
    def slack(l):
        l.vline(1, 0, 15, RED)
        l.vline(2, 0, 15, BROWN)
        l.rect(0, 15, 3, 19, RED)
        l.rect(1, 16, 2, 18, 255)

    def taut(l):
        l.line(1, 0, 20, 19, RED)
        l.line(2, 0, 21, 19, BROWN)
    return [lay_cel(slack, 22, 20), lay_cel(taut, 22, 20)]


# ======================================================== 18: the boathouse
def rowboat(l, x, base, w=BOAT_W, hole=False, c=WHITE, c2=LGREY, stripe=BLUE, h=13):
    """The rowing boat from the side, bow to the right; (x, base) = the
    keel's left end. Returns nothing; 13 high."""
    top = base - h + 1
    hull = [(x, top), (x + w, top - 2), (x + w - 7, base - 1), (x + 6, base)]
    l.poly(hull, BLACK)
    l.poly([(x + 2, top + 1), (x + w - 2, top - 1), (x + w - 8, base - 2), (x + 7, base - 1)], c)
    l.line(x + 1, top + 1, x + w - 1, top - 1, stripe)
    l.line(x + 1, top + 2, x + w - 2, top, stripe)
    for k in range(5, h - 3, 3 if h < 16 else 5):            # clinker planks
        l.line(x + 4, top + k, x + w - 5, top + k - 2, c2)
    l.line(x + 6, base - 1, x + w - 8, base - 2, BLACK)
    if hole:
        hx = x + w - 24
        l.poly([(hx, top + 4), (hx + 4, top + 2), (hx + 9, top + 4), (hx + 8, top + 8),
                (hx + 3, top + 9)], BLACK)


def boathouse_pic():
    p = Picture()
    v, pr = p.vis, p.pri
    wall = FL18 - 2
    # the back wall: weathered boards
    v.rect(0, 0, 159, wall, DGREY)
    for x in range(0, 160, 8):
        v.vline(x, 30, wall, BLACK)
    for x, y in ((12, 60), (44, 40), (84, 90), (68, 50)):
        v.px(x + 3, y, BLACK)
        v.px(x + 4, y + 1, BLACK)
    # the roof: dark, and the tie beams the oars lie on
    v.rect(0, 0, 159, 30, BLACK)
    for x in range(-20, 170, 24):
        v.line(x, 30, x + 14, 0, DGREY)
    v.rect(0, 26, 159, 30, BLACK)
    v.rect(0, 27, 159, 28, BROWN)
    v.rect(0, 12, 159, 14, BROWN)
    v.hline(0, 159, 15, BLACK)
    # the big doorway to the river: dusk outside, the ferry laid up
    d1, d2 = 96, 150
    v.rect(d1 - 2, 36, d2 + 2, wall, BLACK)
    v.rect(d1, 38, d2, 58, MAGENTA)
    v.rect(d1, 59, d2, 70, RED)
    v.rect(d1, 71, d2, 78, LRED)
    for x in range(d1, d2 + 1):
        if x % 2 == 0:
            v.px(x, 59, MAGENTA)
            v.px(x, 71, RED)
    v.rect(d1, 79, d2, 82, BLACK)                            # the far bank
    v.rect(d1, 83, d2, wall, BLUE)
    ripples(v, 84, wall - 1, RED, 2, 8, d1, d2, 6)
    ripples(v, 84, wall - 1, BLACK, 6, 8, d1, d2, 6)
    # the ferry at its pontoon, chained up
    v.poly([(d1 + 6, 92), (d2 - 4, 92), (d2 - 8, 102), (d1 + 10, 102)], BLACK)
    v.poly([(d1 + 8, 93), (d2 - 6, 93), (d2 - 9, 97), (d1 + 10, 97)], WHITE)
    v.rect(d1 + 14, 80, d2 - 14, 92, BLACK)
    v.rect(d1 + 15, 81, d2 - 15, 91, WHITE)
    for x in range(d1 + 17, d2 - 17, 5):
        v.rect(x, 84, x + 2, 87, BLUE)
    v.rect(d1 + 22, 74, d1 + 26, 80, BLACK)
    v.rect(d1 + 23, 75, d1 + 25, 79, RED)
    text(v, d1 + 14, 98, "FERRY", BLACK)
    v.rect(d1, 104, d2, wall, BLACK)                         # the pontoon
    v.rect(d1, 105, d2, 106, BROWN)
    v.rect(d1 + 4, 96, d1 + 5, 104, BLACK)
    v.line(d1 + 5, 97, d1 + 12, 101, LGREY)                  # the chain
    # the doors, slid open to both sides
    for x1, x2 in ((d1 - 14, d1 - 3), (d2 + 3, 159)):
        v.rect(x1, 36, x2, wall, BLACK)
        v.rect(x1 + 1, 37, x2 - 1, wall, BROWN)
        v.line(x1 + 1, 37, x2 - 1, wall, BLACK)
        v.hline(x1 + 1, x2 - 1, 76, BLACK)
    v.rect(d1 - 16, 33, 159, 35, BLACK)                      # the door rail
    v.hline(d1 - 16, 159, 34, LGREY)
    # a notice by the door
    v.rect(60, 44, 81, 62, BLACK)
    v.rect(61, 45, 80, 61, WHITE)
    text(v, 67, 47, "NO", RED)
    text(v, 61, 54, "FERRY", BLACK)
    v.hline(65, 76, 60, BLACK)
    # the workbench under a shelf, on the left
    v.rect(22, 62, 58, 64, BLACK)                            # the shelf
    v.rect(23, 63, 57, 63, BROWN)
    v.rect(24, 64, 25, 68, BLACK)
    v.rect(55, 64, 56, 68, BLACK)
    for x, c in ((25, RED), (30, GREEN), (48, LGREY), (53, BLUE)):   # old paint tins
        v.rect(x, 56, x + 3, 61, BLACK)
        v.rect(x + 1, 57, x + 2, 60, c)
    v.rect(20, 86, 60, 90, BLACK)                            # the bench top
    v.rect(21, 87, 59, 88, BROWN)
    v.rect(22, 90, 58, wall, BLACK)
    v.rect(23, 91, 57, wall, BROWN)
    v.vline(40, 91, wall, BLACK)
    v.rect(28, 98, 34, 99, BLACK)
    v.rect(46, 98, 52, 99, BLACK)
    v.rect(50, 78, 56, 86, BLACK)                            # a vice
    v.rect(51, 79, 55, 81, LGREY)
    v.rect(52, 82, 54, 85, DGREY)
    # a coil of rope on a peg, a life ring
    v.ellipse(74, 82, 5, 8, BROWN)
    v.ellipse(74, 82, 3, 5, DGREY)
    v.px(74, 73, BLACK)
    v.ellipse(86, 60, 5, 8, WHITE)
    v.ellipse(86, 60, 2, 4, DGREY)
    v.rect(85, 52, 87, 54, RED)
    v.rect(85, 66, 87, 68, RED)
    # the peg the sail hangs from (the canvas is an object)
    v.rect(6, 50, 9, 51, BLACK)
    # the floor: boards, one colour; the wet dock on the right
    v.rect(0, FL18 - 1, 159, 167, BROWN)
    v.rect(0, FL18 - 1, 159, FL18, BLACK)
    v.hline(0, 159, FL18 + 1, DGREY)
    for y in (132, 150):
        v.hline(0, WATER18 - 1, y, BLACK)
    for x, y in ((30, FL18 + 1), (90, FL18 + 1), (60, 133), (120, 133), (20, 151), (100, 151)):
        v.vline(x, y, y + (17 if y > 120 else 13), BLACK)
    v.poly([(WATER18, FL18 + 1), (159, FL18 + 1), (159, 167), (WATER18 - 8, 167)], BLACK)
    v.poly([(WATER18 + 2, FL18 + 2), (159, FL18 + 2), (159, 167), (WATER18 - 5, 167)], BLUE)
    ripples(v, FL18 + 4, 166, BLACK, 3, 12, WATER18 + 2, 159, 6)
    ripples(v, FL18 + 4, 166, RED, 4, 5, WATER18 + 4, 159, 5)
    # the slip: two greased rails from the cradle down into the water
    bx, by = BOAT
    for y in (by - 3, by + 4):
        v.line(bx + 8, y, WATER18 + 6, y + 3, BLACK)
        v.line(bx + 8, y + 1, WATER18 + 6, y + 4, LGREY)
    # the boat on its cradle
    def boat(l):
        for x in (bx + 12, bx + BOAT_W - 18):                # the cradle's trestles
            l.rect(x, by - 5, x + 6, by + 5, BLACK)
            l.rect(x + 1, by - 4, x + 5, by + 4, BROWN)
            l.line(x - 3, by + 5, x + 3, by - 2, BLACK)
            l.line(x + 9, by + 5, x + 3, by - 2, BLACK)
        rowboat(l, bx, by - 4, BOAT_W, h=22)
        text(l, bx + 8, by - 19, "TUESDAY", BLUE)
    piece(p, boat, band(by + 5), (bx + 4, by + 1, bx + BOAT_W - 6, by + 5))
    pr.hline(0, 159, FL18 - 1, 0)
    pr.line(WATER18 - 1, FL18, WATER18 - 9, 167, 0)
    pr.line(WATER18, FL18, WATER18 - 8, 167, 0)
    return p


def boathouse_cels():
    def canvas(l):                                           # a torn sail on its peg
        l.poly([(4, 0), (16, 6), (14, 44), (2, 40), (0, 20)], BLACK)
        l.poly([(4, 2), (14, 7), (12, 42), (3, 38), (2, 20)], WHITE)
        l.line(6, 6, 6, 38, LGREY)
        l.line(10, 8, 10, 40, LGREY)
        l.line(12, 30, 14, 44, BLACK)
        l.px(4, 1, YELLOW)

    def tar(l):
        l.rect(0, 2, 7, 9, BLACK)
        l.rect(1, 3, 6, 8, DGREY)
        l.rect(1, 5, 6, 6, YELLOW)
        l.rect(2, 0, 5, 1, BLACK)
        l.px(1, 3, LGREY)

    def hook(l):                                             # a boat hook against the wall
        l.line(0, 59, 6, 4, BLACK)
        l.line(1, 59, 7, 4, BROWN)
        l.rect(6, 0, 7, 4, LGREY)
        l.px(8, 1, LGREY)
        l.px(9, 2, LGREY)
        l.px(9, 3, LGREY)
        l.px(8, 4, LGREY)

    def oars(l):                                             # across the tie beams
        for y in (0, 4):
            l.rect(0, y, 70, y + 2, BLACK)
            l.rect(1, y + 1, 54, y + 1, YELLOW)
            l.rect(55, y, 70, y + 2, BLACK)
            l.rect(56, y + 1, 69, y + 1, RED)
            l.rect(2, y + 1, 5, y + 1, BROWN)

    def box(l, open_):
        l.rect(0, 5, 15, 12, BLACK)
        l.rect(1, 6, 14, 11, RED)
        l.hline(1, 14, 6, LRED)
        if open_:
            l.rect(0, 0, 15, 4, BLACK)
            l.rect(1, 1, 14, 3, DGREY)
            l.rect(3, 4, 9, 5, LGREY)                        # the hammer's head
            l.px(12, 4, YELLOW)
        else:
            l.rect(0, 3, 15, 5, BLACK)
            l.hline(1, 14, 4, RED)
            l.rect(6, 1, 9, 3, BLACK)
            l.px(7, 2, 255)
            l.px(8, 2, 255)
            l.px(7, 8, YELLOW)
            l.px(8, 8, YELLOW)

    def hull(l, k):
        if k == 0:
            l.poly([(0, 3), (4, 0), (10, 2), (9, 7), (3, 8)], BLACK)
            l.px(1, 2, LGREY)
            l.px(10, 6, LGREY)
        else:
            l.rect(0, 0, 11, 8, BLACK)
            l.rect(1, 1, 10, 7, YELLOW if k == 1 else BLACK)
            if k == 1:
                for x, y in ((1, 1), (10, 1), (1, 7), (10, 7), (5, 1), (5, 7)):
                    l.px(x, y, DGREY)
            else:
                l.hline(2, 6, 2, DGREY)
                l.px(8, 5, DGREY)

    def afloat(l):
        rowboat(l, 0, 14, 60)
        l.rect(0, 13, 60, 14, 255)
        l.hline(2, 58, 13, LBLUE)
    return [[lay_cel(canvas, 17, 45)], [lay_cel(tar, 8, 10)], [lay_cel(hook, 10, 60)],
            [lay_cel(oars, 71, 7)],
            [lay_cel(lambda l: box(l, False), 16, 13), lay_cel(lambda l: box(l, True), 16, 13)],
            [lay_cel(lambda l, k=k: hull(l, k), 12, 9) for k in range(3)],
            [lay_cel(afloat, 62, 15)]]


# ====================================================== 19: the hull close up
def hull_pic(state):
    """0 the hole, 1 canvas tacked over it, 2 the patch tarred."""
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BROWN)                            # the floor boards behind
    for y in (20, 150):
        v.hline(0, 159, y, BLACK)
    for x in (30, 110):
        v.vline(x, 0, 20, BLACK)
    v.rect(0, 0, 159, 8, BLACK)
    # the boat's side, bow to the right: big clinker planks
    side = [(0, 26), (159, 14), (159, 30), (132, 150), (0, 156)]
    v.poly(side, BLACK)
    v.poly([(0, 30), (156, 18), (156, 30), (130, 146), (0, 152)], WHITE)
    v.poly([(0, 30), (156, 18), (156, 24), (0, 37)], BLUE)   # the gunwale's stripe
    v.line(0, 38, 156, 25, BLACK)
    for k, y in enumerate((60, 84, 108, 130)):               # plank laps, a shadow under each
        xr = 150 - k * 6
        v.line(0, y, xr, y - 12 + k, BLACK)
        v.line(0, y + 1, xr, y - 11 + k, LGREY)
        v.line(0, y + 2, xr - 1, y - 10 + k, LGREY)
    for x in range(10, 150, 20):                             # copper rivets
        for k, y in enumerate((57, 81, 105)):
            yy = y - round(12 * x / 150)
            if x < 140 - k * 6:
                v.px(x, yy, BROWN)
    big(v, 12, 42, "TUESDAY", BLUE, 1)
    v.poly([(0, 152), (130, 146), (132, 150), (0, 156)], DGREY)      # the keel
    # the cradle under her
    v.rect(20, 152, 36, 167, BLACK)
    v.rect(21, 153, 35, 167, BROWN)
    v.rect(96, 148, 112, 167, BLACK)
    v.rect(97, 149, 111, 167, BROWN)
    # the hole: two planks stove in, splinters
    hole = [(64, 70), (74, 62), (90, 60), (104, 66), (110, 80), (104, 96), (88, 104),
            (72, 100), (62, 88)]
    if state == 0:
        v.poly(hole, BLACK)
        for xa, ya, xb, yb in ((60, 72, 70, 78), (108, 70, 98, 76), (70, 104, 78, 94),
                               (100, 100, 94, 90), (84, 58, 86, 68), (58, 90, 68, 88)):
            v.line(xa, ya, xb, yb, LGREY)
            v.line(xa, ya + 1, xb, yb + 1, WHITE)
        v.rect(78, 74, 92, 86, BLACK)
        v.line(76, 84, 82, 78, BROWN)                        # the floor seen through it
        v.line(88, 90, 96, 82, BROWN)
    else:
        patch = [(54, 58), (116, 52), (120, 104), (58, 112)]
        v.poly(patch, BLACK)
        inner = [(56, 60), (114, 54), (118, 102), (60, 110)]
        if state == 1:
            v.poly(inner, YELLOW)
            v.line(60, 70, 114, 64, WHITE)
            v.line(62, 96, 116, 90, BROWN)
            v.line(80, 58, 84, 108, BROWN)
            for i in range(9):                               # the tacks, all round
                f = i / 8
                for (xa, ya, xb, yb) in ((57, 61, 113, 55), (61, 109, 117, 101)):
                    v.px(round(xa + (xb - xa) * f), round(ya + (yb - ya) * f), BLACK)
            for i in range(1, 6):
                f = i / 6
                v.px(round(57 + 3 * f), round(61 + 48 * f), BLACK)
                v.px(round(114 + 3 * f), round(56 + 46 * f), BLACK)
        else:
            v.poly(inner, BLACK)
            v.poly([(60, 64), (112, 58), (115, 98), (63, 106)], DGREY)
            v.poly([(64, 68), (108, 63), (111, 94), (67, 102)], BLACK)
            v.line(66, 70, 100, 66, LGREY)                   # tar, still wet: a shine
            v.line(68, 74, 84, 72, LGREY)
            for x, y in ((62, 112), (90, 108), (118, 104)):  # runs
                v.vline(x, y, y + 8, BLACK)
                v.px(x, y + 9, DGREY)
    return p


# ======================================================== 20: the crossing
def night_city(v, base, seed=3, x1=0, x2=159, hmin=8, hmax=30):
    """The city across the water at night: black blocks, no lit window."""
    rnd = random.Random(seed)
    x = x1
    while x < x2:
        w = rnd.randrange(7, 16)
        h = rnd.randrange(hmin, hmax)
        v.rect(x, base - h, min(x2, x + w), base, BLACK)
        if rnd.random() < 0.3:
            v.vline(x + w // 2, base - h - 5, base - h, BLACK)
        x += w + rnd.choice((0, 0, 1))


def crossing_pic():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    kit.stars(v, 5, 40, 0, 30)
    # the sky behind the city: smoke lit from below, a dark blue band
    v.rect(0, 46, 159, 70, BLUE)
    for x in range(160):
        for y in (44, 45, 46, 47):
            if (x + y) % 2 == 0:
                v.px(x, y, BLUE if y < 46 else BLACK)
    for (fx, fy), s in zip(FIRES, (4, 6, 8)):
        plume(v, fx + 5, fy - 3, 10, 2, RED, None, 0.7, s)        # smoke, lit from below
        plume(v, fx + 7, fy - 6, 10, 2, DGREY, None, 0.7, s)
    night_city(v, 70, 3, hmin=5, hmax=22)
    for (fx, fy) in FIRES:                                    # the burning ones stand out
        v.rect(fx - 1, fy + 1, fx + 16, 70, BLACK)
        v.vline(fx + 16, fy + 1, 70, RED)
        for wy in range(fy + 4, 68, 5):
            v.px(fx + 3, wy, RED)
            v.px(fx + 9, wy, LRED if wy % 2 else RED)
    # the great bridge, on the left, its two fires tiny
    v.rect(0, 58, 50, 59, BLACK)
    for x in (8, 34):
        v.rect(x, 36, x + 1, 70, BLACK)
        v.line(x, 37, x - 12, 58, BLACK)
        v.line(x + 1, 37, x + 13, 58, BLACK)
    v.px(20, 57, YELLOW)
    v.px(24, 57, LRED)
    # the river: black water, the fires in it
    v.rect(0, 71, 159, 167, BLACK)
    v.hline(0, 159, 71, BLUE)
    ripples(v, 74, 166, BLUE, 2, 60, wmax=12)
    rnd = random.Random(8)
    for (fx, fy) in FIRES:
        for y in range(73, 120, 2):
            w = max(1, 6 - (y - 73) // 9)
            x = fx + 3 + rnd.randrange(-2, 3)
            v.hline(x - w // 2, x + w // 2, y, RED if (y // 2) % 3 else LRED)
    v.hline(18, 22, 74, RED)
    v.hline(19, 21, 77, RED)
    return p


def fire_cels():
    """A building burning far off (the crossing): flames above a roof line."""
    out = []
    for k in range(3):
        def d(l, k=k):
            tips = ((1, 6, 3), (4, 2, 5), (8, 5, 2), (11, 1 + k, 4))
            for i, (x, y, w) in enumerate(tips):
                yy = y + (k + i) % 3
                l.rect(x, yy + 3, x + w, 12, RED)
                l.rect(x + 1, yy, x + w - 1, 12, LRED)
                if w > 2:
                    l.rect(x + 1, yy + 4, x + w - 2, 12, YELLOW)
            l.hline(0, 15, 12, LRED)
        out.append(lay_cel(d, 16, 13))
    return out


def flame_cels():
    """An oil-drum fire (the bridge)."""
    shapes = (["..y....", ".yRy...", ".RyR.y.", "RyyRyR.", "RyyyyR.", ".RyyR.."],
              ["....y..", ".y.yR..", ".RyyR..", "RyyyRy.", "RyyyyR.", ".RyyR.."],
              ["...y...", "..yRy..", ".yRyR..", ".RyyyR.", "RyyyyR.", ".RyyR.."])
    return [F.cel(s) for s in shapes]


def smoke_cels():
    out = []
    for k in range(3):
        def d(l, k=k):
            plume(l, 8 + k % 2, 46, 6, 3 if k != 1 else 4, DGREY, LGREY, 1.0, 11 + k)
        out.append(lay_cel(d, 40, 48))
    return out


def rowing_cels(still=False):
    """The boat under way to the right: Mitchell rows with his back to the
    far bank (heroes' rowing pose, mirrored: he faces the city), Murphy sits
    in the bow, ears blown back. The oar is the room's: from his fists over
    the oarlock into the water."""
    import heroes
    row = heroes.mitchell_poses()[2]
    bow = heroes.murphy_poses()[5]
    w, h = 62, 40
    base = h - 1
    fists = ((15, 10), (13, 10), (11, 12), (13, 13))         # in heroes' cels (facing right)
    out = []
    for k in range(1 if still else 4):
        def draw(l, k=k):
            paste(l, bow[k % len(bow)], 43, base - 13)
            m = row[k].mirrored()
            mx, mb = 20, base - 13
            paste(l, m, mx, mb)
            rowboat(l, 0, base - 1, 60)
            fx, fy = mx + m.w - 1 - fists[k][0], mb - m.h + 1 + fists[k][1]
            lx, ly = 30, base - 13                           # the oarlock on the gunwale
            l.rect(lx, ly - 1, lx + 1, ly, BLACK)
            if still:
                ex, ey = lx + 16, ly - 1
            else:
                ex, ey = lx + (lx - fx) * 14 // 10 + 4, (base, base - 1, base - 7, base - 6)[k]
            l.line(fx, fy, lx, ly, BROWN)
            l.line(lx, ly, ex, ey, BROWN)
            l.rect(ex - 1, ey - 1, ex + 2, ey, YELLOW)
            if not still and k < 2:
                l.hline(ex - 3, ex + 4, base, LBLUE)
            l.hline(2, 56, base, BLUE)                       # she sits in the water
        out.append(lay_cel(draw, w, h))
    return out


def wreck_cels():
    """What comes down the river: a cabin cruiser, half under, dark."""
    out = []
    for k in range(2):
        def d(l, k=k):
            y = k
            l.poly([(0, 12 + y), (10, 4 + y), (34, 0 + y), (44, 6 + y), (40, 15), (2, 15)], BLACK)
            l.poly([(4, 12 + y), (11, 6 + y), (33, 2 + y), (41, 7 + y), (38, 14), (5, 14)], DGREY)
            l.rect(16, 5 + y, 22, 9 + y, BLACK)
            l.rect(26, 4 + y, 31, 8 + y, BLACK)
            l.line(10, 4 + y, 6, y, LGREY)
            l.hline(0, 44, 15, BLUE)
            l.hline(4 + k * 3, 12 + k * 3, 15, LBLUE)
        out.append(lay_cel(d, 46, 16))
    return out


# ========================================================= 21: the far bank
def bank_pic():
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    kit.stars(v, 9, 70, 0, 52)
    # the city, far now, across all that water: small, and burning
    v.rect(0, 56, 159, 66, BLUE)
    night_city(v, 66, 6, 0, 159, 3, 10)
    for x, y in ((30, 60), (71, 58), (112, 61), (140, 60)):
        plume(v, x + 2, y - 2, 8, 2, RED, None, 0.5, x)
        plume(v, x + 3, y - 4, 8, 2, DGREY, None, 0.5, x)
        v.rect(x, y, x + 2, y + 2, LRED)
        v.px(x + 1, y - 1, YELLOW)
    v.rect(0, 67, 159, 104, BLACK)
    v.hline(0, 159, 67, BLUE)
    ripples(v, 69, 102, BLUE, 4, 40, wmax=10)
    for x in (31, 72, 113, 141):
        for y in range(69, 96, 3):
            v.hline(x - 1 + (y % 2), x + 1 + (y % 2), y, RED)
    # the bank: mud and rough grass, reeds along the water
    v.poly([(0, 104), (40, 100), (90, 103), (159, 98), (159, 167), (0, 167)], BLACK)
    for x in range(0, 160):
        yb = 104 - round(4 * abs(((x * 5) % 37) / 37 - 0.5))
        v.px(x, yb - 2, GREEN)
    rnd = random.Random(12)
    for _ in range(14):                                       # tufts of rough grass
        x, y = rnd.randrange(4, 156), rnd.randrange(114, 166)
        for dx, hh in ((-2, 3), (-1, 5), (0, 4), (1, 6), (2, 3)):
            v.vline(x + dx, y - hh, y, GREEN)
    for x in list(range(2, 40, 5)) + list(range(118, 158, 4)):       # reeds
        h = rnd.randrange(12, 26)
        v.line(x, 106, x + rnd.randrange(-2, 3), 106 - h, GREEN)
        v.rect(x, 106 - h - 3, x, 106 - h, BROWN)
    # the boat, upturned on two stones: the keel up, a dark gap under her
    bx, by = BOAT21
    for x in range(0, 65):
        f = (x - 32) / 32
        hh = round(19 * (1 - abs(f) ** 2.6) ** 0.7)
        if hh > 0:
            v.vline(bx + x, by - hh, by, DGREY)
            v.px(bx + x, by - hh, LGREY)                             # starlight on the keel
            v.px(bx + x, by - hh - 1, BLUE)
            for k in (6, 11):
                if hh > k + 2:
                    v.px(bx + x, by - hh + k + abs(round(f * 3)), BLACK)
    v.rect(bx + 38, by - 13, bx + 48, by - 6, BLACK)                 # the patch
    v.rect(bx + 4, by + 1, bx + 58, by + 5, BLACK)
    v.rect(bx - 2, by, bx + 4, by + 5, DGREY)
    v.rect(bx + 58, by, bx + 64, by + 5, DGREY)
    # two pairs of feet at the open end: sneakers, and paws
    v.rect(bx + 10, by + 2, bx + 14, by + 4, LGREY)
    v.rect(bx + 17, by + 2, bx + 21, by + 4, LGREY)
    v.rect(bx + 28, by + 3, bx + 30, by + 4, BROWN)
    v.rect(bx + 33, by + 3, bx + 35, by + 4, BROWN)
    # the oars and the boat hook, laid beside her
    v.line(bx + 70, by + 8, bx + 100, by + 2, BROWN)
    v.line(bx + 68, by + 12, bx + 98, by + 7, BROWN)
    v.rect(bx + 98, by + 1, bx + 104, by + 2, YELLOW)
    return p


# ------------------------------------------------------------------ views
def family_cels():
    """Father (a bag over his shoulder), mother, a girl between them."""
    dad = dict(H="k", S="R", T="g", t="d", P="d", F="k")
    mum = dict(H="n", S="R", T="m", t="r", P="b", F="k")
    kid = dict(H="n", S="R", T="y", t="n", P="b", F="k")
    walk = []
    for k in range(2):
        def d(l, k=k):
            F.put(l, F.flip(F.side(stride=k == 0, **dad)), 0, 0)
            F.put(l, F.flip(F.side(stride=k == 1, child=True, **kid)), 12, 12)
            F.put(l, F.flip(F.side(stride=k == 0, **mum)), 22, 0)
            l.line(10, 17, 13, 24, 255)
        walk.append(lay_cel(d, 33, 32))
    stand = []
    for k in range(2):
        def d(l, k=k):
            F.put(l, F.tint(F.FRONT, **dad), 0, 0)
            F.put(l, F.tint(F.CHILD, **kid), 12, 12)
            F.put(l, F.tint(F.FRONT, **mum), 22, 0)
            if k == 1:                                       # the chocolate, both hands
                l.rect(14, 24, 18, 26, BROWN)
                l.rect(14, 24, 15, 26, LGREY)
                l.px(15, 17, RED)
                l.px(17, 17, RED)
        stand.append(lay_cel(d, 33, 32))
    return [walk, stand]


def build(out_dir, preview_dir=None):
    pics = {114: card_pic(), 14: harbour_pic(), 15: quay_pic(), 16: bridge_pic(),
            17: under_pic(), 18: boathouse_pic(), 19: hull_pic(0), 119: hull_pic(1),
            219: hull_pic(2), 20: crossing_pic(), 21: bank_pic()}
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2, with_pri=True)
    flash = [F.cel(["..y..", ".yyy.", "yywyy", ".yyy.", "..y.."])]
    views = {
        40: [[F.ana_cel("stand"), F.ana_cel("talk")],
             [F.ana_cel("listen"), F.ana_cel("listen2")],
             [F.ana_cel("plain"), F.ana_cel("smile")]],
        41: [[F.cel(F.VOLUNTEER), F.cel(F.VOLUNTEER, F.VOL_ARM)], smoke_cels(), flame_cels(),
             fire_cels(), flash],
        42: family_cels(),
        44: [gate_cels(), strap_cels()],
        45: boathouse_cels(),
        46: [rowing_cels(), wreck_cels(), rowing_cels(still=True)],
    }
    for n, loops in views.items():
        open(f"{out_dir}/view/{n}.agiview", "wb").write(build_view(loops))
        if preview_dir:
            preview_cels([c for lp in loops for c in lp], f"{preview_dir}/view{n}.png", 4)
    import sounds as S
    snd = {
        30: build_sound([tone_voice([("E6", 2), ("R", 1), ("E6", 2)], 0, 5, vol=2)]),
        31: build_sound([tone_voice([("C3", 1), ("G2", 2)], 0, 3, vol=1, gap=0), b"\xFF\xFF",
                         b"\xFF\xFF",
                         noise_voice([(2, 4 | 2, 0), (4, 4 | 3, 1)]
                                     + [(8, 4 | 3, a) for a in (4, 6, 8, 10, 12, 14)])]),
        32: build_sound([b"\xFF\xFF", b"\xFF\xFF", b"\xFF\xFF",
                         noise_voice(sum([[(2, 4 | 1, 1), (3, 4 | 2, 7), (9, 0, 15)]
                                          for _ in range(5)], []))]),
        33: build_sound([b"\xFF\xFF", b"\xFF\xFF", b"\xFF\xFF",
                         noise_voice([(3, 4 | 0, 2), (4, 4 | 1, 3), (6, 4 | 2, 5), (8, 4 | 2, 8),
                                      (10, 4 | 3, 11), (10, 4 | 3, 13)])]),
    }
    for n, d in snd.items():
        open(f"{out_dir}/sound/{n}.agisound", "wb").write(d)
