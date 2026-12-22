"""Part 3, the underground droid factory, and the bounty hunter.

All factory rooms are seen face on, like the hangar: a back wall of dark
steel panels with pipes, a light grey floor with a yellow and black hazard
stripe along the back. Stanley walks between y 105 and the bottom; side
rooms are reached through doorways at the left and right edges.

PIC 48: inside the goods lift: the floor panel on the right wall.
PIC 171-175: the lift lobby on floors -1..-5 (room 49 picks one).
PIC 50: control room (-1 left): production screen, the desk with the form.
PIC 51: assembly hall (-1 right): conveyor, an overhead arm on a rail.
PIC 52: storage (-2 left): three stacks of crates, a patrol robot.
PIC 53: wheel sorting (left of 52): the wheel belt and the sorter.
PIC 54: drive line (-2 right): half-built droids.
PIC 55: battery testing (-3 right): the test bench with its lamp.
PIC 56: surveillance (-4 left): monitors and the keypad.
PIC 57: guard-robot bay (-4 right): alcoves, the override key on a hook.
PIC 58: arm assembly (-5 right): the machine, START/STOP/RESET.
PIC 59: the hunter's den: the monitor with Stanley's face.
PIC 61: the hunter on a junk tower, watching the factory.

VIEW 80: the bounty hunter (0 binoculars, 1 back, 2 walking left).
VIEW 81: robots: 0/1 patrol robot right/left, 2 its searchlight,
         3 guard robot asleep, 4 guard robot awake.
VIEW 82: machinery: 0 the overhead arm (up, down), 1 a wheel on the belt,
         2 a lamp (red, yellow, green, dark), 3 the arm being assembled
         (empty .. complete), 4 the lift's floor display (0, -1 .. -5),
         5 the floor labels in green (0, -1 .. -5) for the lift panel,
         6 a striped shaft rail (3 cels: scrolls), 7 a floor slab passing.
"""

import random

from agi import *
from city import text
from jungle import dith
from droid import G, CMAP as DROID, head, torso, arm as droid_arm, wheel as droid_wheel
from scrap import desert_sky, far_scrap, solid

FLOOR_TOP = 100       # the back of the floor
WALK_TOP = 105        # Stanley can't walk further back than this
STACKS = ((14, 38), (56, 80), (98, 122))   # the crate stacks in storage (x ranges)
STACK_BASE = 128

# a big 5x7 font for the floor numbers
BIG = {
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
}

LOBBY_SIGNS = {1: ("CONTROL", "ASSEMBLY"), 2: ("STORAGE", "DRIVE LINE"),
               3: (None, "BATTERY TEST"), 4: ("SURVEILLANCE", "GUARD BAY"),
               5: (None, "ARM ASSEMBLY")}


def big_text(v, x, y, s, c):
    for i, ch in enumerate(s):
        for j, row in enumerate(BIG.get(ch, BIG["-"] if ch == "-" else ["....."] * 7)):
            for k, px in enumerate(row):
                if px == "#":
                    v.px(x + i * 6 + k, y + j, c)


def hazard(v, x0, x1, y0, y1):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            v.px(x, y, YELLOW if ((x + y) // 3) % 2 else BLACK)


def board(v, x, y, s, c=YELLOW, bg=BLACK):
    """A small painted sign with the tiny font."""
    w = len(s) * 4 + 3
    v.rect(x, y, x + w - 1, y + 8, bg)
    v.frame(x, y, x + w - 1, y + 8, c)
    text(v, x + 2, y + 2, s, c)
    return w


def side_door(v, left):
    """A doorway at the left or right edge of the back wall."""
    if left:
        v.poly([(0, 34), (14, 44), (14, 104), (0, 114)], BLACK)
        hazard(v, 14, 16, 44, 102)
        v.poly([(0, 38), (11, 46), (11, 102), (0, 110)], DGREY)
        v.poly([(0, 42), (8, 48), (8, 100), (0, 106)], BLACK)
    else:
        v.poly([(159, 34), (145, 44), (145, 104), (159, 114)], BLACK)
        hazard(v, 143, 145, 44, 102)
        v.poly([(159, 38), (148, 46), (148, 102), (159, 110)], DGREY)
        v.poly([(159, 42), (151, 48), (151, 100), (159, 106)], BLACK)


def interior(seed, left=False, right=False, wall=DGREY, floor=LGREY):
    """The bare factory room: wall, pipes, floor, doors, priorities."""
    p = Picture()
    v, pr = p.vis, p.pri
    rnd = random.Random(seed)
    v.rect(0, 0, 159, FLOOR_TOP - 1, wall)
    v.rect(0, 0, 159, 7, BLACK)
    for x in range(0, 160, 10):
        v.vline(x, 0, 7, DGREY)
    # pipes along the top
    for y0, c in ((10, LGREY), (17, BROWN)):
        v.rect(0, y0, 159, y0 + 3, c)
        v.hline(0, 159, y0, BLACK)
        v.hline(0, 159, y0 + 3, BLACK)
        for x in range(rnd.randint(4, 20), 160, 34):
            v.rect(x, y0 - 1, x + 3, y0 + 4, DGREY)
            v.frame(x, y0 - 1, x + 3, y0 + 4, BLACK)
    # steel panels with rivets
    for x in range(0, 160, 20):
        v.vline(x, 22, FLOOR_TOP - 1, BLACK)
    for y in (22, 56, 86):
        v.hline(0, 159, y, BLACK)
    for x in range(3, 160, 20):
        for y in (25, 59, 89):
            v.px(x, y, LGREY)
            v.px(x + 14, y, LGREY)
    for _ in range(4):
        x, y = rnd.randint(4, 150), rnd.randint(30, 90)
        v.px(x, y, BROWN)
        v.px(x, y + 1, BROWN)
    # the floor
    v.rect(0, FLOOR_TOP, 159, 167, floor)
    v.hline(0, 159, FLOOR_TOP, BLACK)
    hazard(v, 0, 159, FLOOR_TOP + 1, FLOOR_TOP + 2)
    v.hline(0, 159, FLOOR_TOP + 3, BLACK)
    for y in (112, 126, 144):
        v.hline(0, 159, y, DGREY)
    for x in range(-60, 230, 24):
        v.line(80 + (x - 80) // 3, FLOOR_TOP + 4, x, 167, DGREY)
    for y in range(FLOOR_TOP, 168):
        pr.hline(0, 159, y, band(y))
    pr.hline(0, 159, WALK_TOP - 1, 0)
    if left:
        side_door(v, True)
    if right:
        side_door(v, False)
    return p


class Piece:
    """A free-standing piece of furniture, drawn on a layer of its own and
    then placed: only its own pixels get its priority (a priority box would
    hide Stanley behind thin air), and a footprint keeps him out of it."""

    def __init__(self):
        self.vis = Layer(16)


def place(p, piece, base, x0, x1, depth=6):
    m = piece.vis.a != 16
    p.vis.a[m] = piece.vis.a[m]
    p.pri.a[m] = band(base)
    p.pri.hline(x0, x1, base, 0)
    p.pri.hline(x0, x1, base - depth, 0)
    p.pri.vline(x0, base - depth, base, 0)
    p.pri.vline(x1, base - depth, base, 0)


def solid_box(p, x0, x1, top, base, pri_base=None):
    """Give the pixels drawn in a box their base priority and a footprint."""
    pb = band(pri_base or base)
    for y in range(top, base + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < 160:
                p.pri.a[y, x] = pb
    p.pri.hline(x0, x1, base, 0)


# ---------------------------------------------------------------------------
# The lift
# ---------------------------------------------------------------------------

def lift_doors(v, x0=58, x1=102, top=36, base=FLOOR_TOP):
    v.rect(x0, top, x1, base, BLACK)
    hazard(v, x0 + 1, x1 - 1, top + 1, top + 3)
    v.rect(x0 + 2, top + 5, x1 - 2, base, LGREY)
    mid = (x0 + x1) // 2
    v.vline(mid, top + 5, base, BLACK)
    for y in range(top + 9, base, 8):
        v.hline(x0 + 4, mid - 2, y, DGREY)
        v.hline(mid + 2, x1 - 4, y, DGREY)
    v.vline(x0 + 1, top + 4, base, DGREY)
    v.vline(x1 - 1, top + 4, base, DGREY)
    # the call button
    v.rect(x1 + 3, 64, x1 + 7, 72, BLACK)
    v.rect(x1 + 4, 65, x1 + 6, 67, LRED)
    v.rect(x1 + 4, 69, x1 + 6, 71, LGREEN)


def pic_lobby(level):
    left, right = LOBBY_SIGNS[level]
    p = interior(4900 + level, left=bool(left), right=bool(right))
    v, pr = p.vis, p.pri
    lift_doors(v)
    v.rect(68, 24, 92, 33, BLACK)
    v.frame(68, 24, 92, 33, LGREY)
    big_text(v, 74, 26, f"-{level}", LRED)
    if left:
        board(v, 18, 60, "<" + left)
    else:
        # no door: a barrier and some drums
        hazard(v, 0, 3, 40, 99)
        pc = Piece()
        for x, c in ((6, BLUE), (16, LRED)):
            pc.vis.rect(x, 108, x + 8, 124, c)
            pc.vis.frame(x, 108, x + 8, 124, BLACK)
            pc.vis.hline(x, x + 8, 112, BLACK)
            pc.vis.hline(x, x + 8, 120, BLACK)
        place(p, pc, 124, 6, 24, 8)
    if right:
        w = len(right) * 4 + 4
        board(v, 141 - w, 60, right + ">")
    else:
        hazard(v, 156, 159, 40, 99)
    text(v, 4, 92, f"LEVEL -{level}", YELLOW)
    # a lamp on the wall each side of the lift
    for x in (40, 116):
        v.rect(x, 40, x + 4, 44, BLACK)
        v.rect(x + 1, 41, x + 3, 43, YELLOW)
    # Stanley can step into the lift between the doors
    pr.hline(52, 108, WALK_TOP - 1, band(WALK_TOP - 1))
    pr.vline(51, 86, WALK_TOP - 1, 0)
    pr.vline(109, 86, WALK_TOP - 1, 0)
    return p


CAB = (60, 52, 100, 128)          # the lift cabin in its shaft: x0, top, x1, bottom
BACK = (70, 68, 90, 104)          # its back wall
RAILS = (47, 108)                 # x of the two striped rails (view 82 loop 6)
PANEL_ROWS = [74 + 6 * i for i in range(6)]   # the floor labels 0, -1 .. -5 (top y)


def pic48():
    """The goods lift: a small cabin seen from the front, hanging in a dark
    shaft between two striped rails (which are view 82 loop 6, so they can
    scroll while the lift moves). After the author's drawing."""
    p = Picture()
    v, pr = p.vis, p.pri
    x0, top, x1, bot = CAB
    bx0, btop, bx1, bbot = BACK
    v.rect(0, 0, 159, 167, BLACK)
    for x in range(0, 160):
        for y in range(0, 168):
            if (x + y * 2) % 9 == 0 and (x < 46 or x > 113):
                v.px(x, y, DGREY)
    v.rect(46, 0, 113, 167, DGREY)
    v.vline(46, 0, 167, BLACK)
    v.vline(113, 0, 167, BLACK)
    # the cable
    v.rect(79, 0, 81, top - 1, LGREY)
    v.vline(78, 0, top - 1, BLACK)
    v.vline(82, 0, top - 1, BLACK)
    # the cabin: a frame with hazard stripes top and bottom
    v.rect(x0, top, x1, bot, BLACK)
    hazard(v, x0 + 1, x1 - 1, top + 1, top + 3)
    hazard(v, x0 + 1, x1 - 1, bot - 3, bot - 1)
    ix0, itop, ix1, ibot = x0 + 2, top + 5, x1 - 2, bot - 5
    v.rect(ix0, itop, ix1, ibot, LGREY)
    # back wall, side walls, floor (one-point perspective)
    v.poly([(bx0, bbot), (bx1, bbot), (ix1, ibot), (ix0, ibot)], LBLUE)
    v.line(ix0, itop, bx0, btop, BLACK)
    v.line(ix1, itop, bx1, btop, BLACK)
    v.line(ix0, ibot, bx0, bbot, BLACK)
    v.line(ix1, ibot, bx1, bbot, BLACK)
    v.frame(bx0, btop, bx1, bbot, BLACK)
    # the panel on the left wall: 0, -1 .. -5 in red (green = here: view 82 loop 5)
    v.poly([(ix0 + 1, PANEL_ROWS[0] - 3), (ix0 + 8, PANEL_ROWS[0] - 1),
            (ix0 + 8, PANEL_ROWS[-1] + 7), (ix0 + 1, PANEL_ROWS[-1] + 10)], BLACK)
    for i, y in enumerate(PANEL_ROWS):
        text(v, ix0 + 1, y, "0" if i == 0 else f"-{i}", LRED)
    v.rect(ix0 + 3, PANEL_ROWS[-1] + 7, ix0 + 4, PANEL_ROWS[-1] + 8, YELLOW)   # OVERRIDE
    v.rect(76, itop, 84, itop + 1, WHITE)          # a little ceiling lamp
    # priorities: the cabin hides what passes behind it; Stanley stands on
    # its floor (he gets priority 15 while in here)
    for y in range(top, bot + 1):
        pr.hline(x0, x1, y, 14)
    pr.hline(bx0 - 2, bx1 + 2, bbot + 1, 0)
    pr.line(bx0 - 2, bbot + 1, ix0 + 1, ibot - 2, 0)
    pr.line(bx1 + 2, bbot + 1, ix1 - 1, ibot - 2, 0)
    return p


def lift_rail(phase):
    rows = []
    for y in range(168):
        rows.append("".join("y" if ((x + y + phase * 2) // 3) % 2 else "k" for x in range(5)))
    return rows


def lift_slab():
    """A floor of the building passing by, seen in the gap between the
    rail and the cabin (one piece each side)."""
    w = 8
    return ["g" * w, "d" * w, "d" * w, "d" * w, "k" * w,
            "".join("y" if (x // 3) % 2 else "k" for x in range(w))]


def panel_label(i):
    s = "0" if i == 0 else f"-{i}"
    g = G(8, 5)
    from city import FONT
    for k, ch in enumerate(s):
        for j, row in enumerate(FONT[ch]):
            for m, c in enumerate(row):
                if c == "#":
                    g.px(k * 4 + m, j, "G")
    return g.rows()


# ---------------------------------------------------------------------------
# The side rooms
# ---------------------------------------------------------------------------

def desk(p, x0, x1, top, base, c=BROWN, extra=None):
    """A desk standing on row base; extra(v) draws what stands on it."""
    pc = Piece()
    v = pc.vis
    v.rect(x0, top, x1, top + 4, c)
    v.frame(x0, top, x1, top + 4, BLACK)
    v.rect(x0 + 2, top + 5, x0 + 4, base, BLACK if c == DGREY else DGREY)
    v.rect(x1 - 4, top + 5, x1 - 2, base, BLACK if c == DGREY else DGREY)
    v.rect(x0 + 5, top + 5, x1 - 5, top + 7, BLACK if c == DGREY else DGREY)
    if extra:
        extra(v)
    place(p, pc, base, x0, x1, 6)


def chair(p, x, y, c):
    """A swivel chair, seat at row y, standing at y + 13."""
    pc = Piece()
    v = pc.vis
    v.rect(x, y, x + 12, y + 6, BLACK)
    v.rect(x + 1, y + 1, x + 11, y + 5, c)
    v.vline(x + 6, y + 7, y + 12, BLACK)
    v.hline(x + 1, x + 11, y + 13, BLACK)
    place(p, pc, y + 13, x + 1, x + 11, 3)


def monitor(v, x0, y0, x1, y1, seed, c=LGREEN):
    rnd = random.Random(seed)
    v.rect(x0, y0, x1, y1, BLACK)
    v.frame(x0 - 1, y0 - 1, x1 + 1, y1 + 1, LGREY)
    pts = [(x, rnd.randint(y0 + 2, y1 - 2)) for x in range(x0 + 2, x1 - 1, 3)]
    for a, b in zip(pts, pts[1:]):
        v.line(*a, *b, c)


def pic50():
    p = interior(5000, right=True)
    v = p.vis
    # the big production screen
    v.rect(34, 24, 126, 62, BLACK)
    v.frame(33, 23, 127, 63, LGREY)
    text(v, 46, 27, "PRODUCTION CYCLES", LCYAN)
    v.hline(36, 124, 33, CYAN)
    for i, s in enumerate(("ARM ASSEMBLY: 5 SEC", "WHEEL BELT: 6 ON 2 OFF",
                           "BATTERY TEST: GREEN OK", "GUARD UNITS: ACTIVE")):
        text(v, 37, 36 + i * 6, s, LGREEN)
    # small monitors
    for k, x in enumerate((6, 132)):
        monitor(v, x, 30, x + 20, 44, 50 + k)
        monitor(v, x, 52, x + 20, 66, 60 + k, LCYAN)
    # employee of the month
    v.rect(10, 72, 26, 92, WHITE)
    v.frame(10, 72, 26, 92, BLACK)
    v.rect(13, 75, 23, 84, LGREY)
    v.rect(15, 77, 21, 81, BLACK)
    v.px(16, 78, LCYAN)
    v.px(19, 78, LCYAN)
    text(v, 12, 86, "NO.7", BLACK)
    # the desk with a coffee mug (the form is view 76 loop 4)
    def mug(d):
        d.rect(64, 108, 67, 111, WHITE)
        d.frame(64, 108, 67, 111, BLACK)
        d.px(68, 109, BLACK)
    desk(p, 18, 74, 112, 126, extra=mug)
    # a console along the back wall
    v.rect(84, 76, 138, 99, DGREY)
    v.frame(84, 76, 138, 99, BLACK)
    rnd = random.Random(5050)
    for x in range(88, 136, 5):
        for y in (80, 86, 92):
            v.rect(x, y, x + 2, y + 2, rnd.choice((LRED, LGREEN, YELLOW, LCYAN, DGREY)))
    chair(p, 40, 128, BLUE)
    return p


def pic51():
    p = interior(5100, left=True)
    v, pr = p.vis, p.pri
    # the rail for the overhead arm
    v.rect(0, 24, 159, 28, DGREY)
    v.frame(-1, 24, 160, 28, BLACK)
    for x in range(4, 160, 12):
        v.px(x, 26, YELLOW)
    # the conveyor at the back with droid torsos on it
    v.rect(0, 84, 159, 98, BLACK)
    v.rect(0, 86, 159, 92, DGREY)
    for x in range(2, 160, 6):
        v.rect(x, 94, x + 3, 97, LGREY)
    for x in range(10, 150, 28):
        v.rect(x, 70, x + 12, 85, WHITE)
        v.frame(x, 70, x + 12, 85, BLACK)
        v.rect(x + 3, 73, x + 9, 75, BROWN)
        v.hline(x - 1, x + 13, 69, BROWN)
    # the arm's lane, marked on the floor
    for y in (114, 140):
        hazard(v, 0, 159, y, y + 1)
    # a crate of reject arms
    pc = Piece()
    c = pc.vis
    for x in range(124, 150, 6):
        c.line(x, 132, x + 3, 124, DGREY)
        c.line(x + 1, 132, x + 4, 124, LGREY)
        c.px(x + 3, 123, BLACK)
        c.px(x + 5, 123, BLACK)
    c.rect(120, 132, 152, 152, BROWN)
    c.frame(120, 132, 152, 152, BLACK)
    board(c, 121, 142, "REJECTS", BLACK, YELLOW)
    place(p, pc, 152, 120, 152, 10)
    board(v, 54, 40, "KEEP CLEAR", BLACK, YELLOW)
    board(v, 46, 52, "AUTOMATED ARM", BLACK, YELLOW)
    # the packing machine on the right
    v.rect(126, 46, 159, 83, LGREY)
    v.frame(126, 46, 160, 83, BLACK)
    text(v, 128, 50, "PACK", BLACK)
    v.rect(130, 58, 154, 80, BLACK)
    v.rect(133, 64, 151, 80, BROWN)
    return p


def crate_stack(p, x0, x1, base, seed):
    v = p.vis
    rnd = random.Random(seed)
    y = base
    while y > 64:
        h = rnd.randint(12, 16)
        dx = rnd.randint(-2, 2)
        c = rnd.choice((BROWN, BROWN, YELLOW, DGREY))
        v.rect(x0 + dx, y - h, x1 + dx, y, c)
        p.pri.rect(x0 + dx, y - h, x1 + dx, y, band(base))
        v.frame(x0 + dx, y - h, x1 + dx, y, BLACK)
        v.line(x0 + dx, y - h, x1 + dx, y, BLACK if c != DGREY else LGREY)
        if c == BROWN:
            text(v, x0 + dx + 3, y - h + 3, rnd.choice(("BOLTS", "NUTS", "EYES", "GEAR")), BLACK)
        y -= h + 1
        if y < base - 26:
            break
    p.pri.hline(x0, x1, base, 0)
    p.pri.hline(x0, x1, base - 6, 0)
    p.pri.vline(x0, base - 6, base, 0)
    p.pri.vline(x1, base - 6, base, 0)


def pic52():
    p = interior(5200, left=True, right=True)
    v = p.vis
    # shelves along the back wall
    for y in (40, 66):
        v.rect(20, y, 140, y + 2, BROWN)
        v.hline(20, 140, y + 3, BLACK)
        for x in range(24, 140, 9):
            v.rect(x, y - 8, x + 6, y - 1, random.Random(x + y).choice((BROWN, DGREY, BLUE)))
            v.frame(x, y - 8, x + 6, y - 1, BLACK)
    for k, (x0, x1) in enumerate(STACKS):
        crate_stack(p, x0, x1, STACK_BASE, 5210 + k)
    board(v, 62, 26, "STORAGE C", YELLOW)
    return p


def pic53():
    p = interior(5300, right=True)
    v, pr = p.vis, p.pri
    # the sorting machine on the right
    v.rect(112, 40, 150, 120, LGREY)
    v.frame(112, 40, 150, 120, BLACK)
    hazard(v, 113, 149, 41, 43)
    v.rect(116, 60, 146, 100, BLACK)
    v.rect(118, 62, 144, 98, DGREY)
    # the claw hanging inside
    v.vline(131, 62, 80, LGREY)
    v.poly([(124, 80), (138, 80), (140, 88), (136, 88), (131, 83), (126, 88), (122, 88)], LGREY)
    v.line(124, 80, 122, 88, BLACK)
    v.line(138, 80, 140, 88, BLACK)
    text(v, 116, 48, "WHEEL", BLACK)
    text(v, 116, 54, "SORTER", BLACK)
    v.rect(140, 104, 146, 110, BLACK)     # the lamp housing (lamp: view 82 loop 2)
    # the belt
    v.rect(0, 108, 116, 120, BLACK)
    v.rect(0, 110, 116, 114, DGREY)
    for x in range(1, 116, 5):
        v.rect(x, 116, x + 2, 119, LGREY)
    for y in range(106, 121):
        pr.hline(0, 150, y, band(120))
    pr.hline(0, 150, 121, 0)
    # a box of wheels nobody wanted
    v.rect(10, 72, 40, 96, BROWN)
    v.frame(10, 72, 40, 96, BLACK)
    text(v, 13, 76, "SQUARE", BLACK)
    text(v, 13, 82, "WHEELS", BLACK)
    for x in (14, 24, 32):
        v.rect(x, 88, x + 5, 93, DGREY)
        v.frame(x, 88, x + 5, 93, BLACK)
    board(v, 46, 72, "HANDS OFF", LRED)
    board(v, 46, 84, "WHILE RUNNING", LRED)
    return p


def pic54():
    p = interior(5400, left=True)
    v = p.vis
    # half-built droids on drive units along a line
    v.rect(0, 92, 159, 99, BLACK)
    v.rect(0, 93, 159, 96, DGREY)
    g = DROID
    for x in range(20, 150, 30):
        v.rect(x, 66, x + 12, 82, WHITE)
        v.frame(x, 66, x + 12, 82, BLACK)
        v.rect(x + 3, 69, x + 9, 71, BROWN)
        v.rect(x + 2, 83, x + 10, 91, DGREY)
        v.frame(x + 2, 83, x + 10, 91, BLACK)
        v.px(x + 6, 87, YELLOW)
    board(v, 30, 30, "DRIVE LINE 2", YELLOW)
    board(v, 30, 44, "WHEELS: SEE STORAGE", WHITE)
    # a quality control robot at a desk, with a stamp
    def qc_droid(d):
        d.rect(112, 98, 124, 115, WHITE)
        d.frame(112, 98, 124, 115, BLACK)
        d.rect(114, 101, 122, 106, BLACK)
        d.px(116, 103, LCYAN)
        d.px(120, 103, LCYAN)
        d.px(118, 96, LRED)
        d.vline(118, 97, 97, BLACK)
        d.rect(130, 112, 134, 115, LRED)
    desk(p, 96, 140, 116, 130, DGREY, extra=qc_droid)
    return p


def pic55():
    p = interior(5500, left=True)
    v, pr = p.vis, p.pri
    # the rack of flat batteries behind a grille
    v.rect(16, 30, 92, 96, BLACK)
    for y in range(34, 94, 10):
        for x in range(20, 90, 9):
            v.rect(x, y, x + 6, y + 7, DGREY)
            v.rect(x, y, x + 6, y + 1, BROWN)
            v.px(x + 3, y + 4, LRED)
    for x in range(16, 93, 4):
        v.vline(x, 30, 96, LGREY)
    v.frame(16, 30, 92, 96, LGREY)
    board(v, 22, 22, "FLAT - RECYCLE", LRED)
    # the test bench
    v.rect(104, 52, 150, 96, LGREY)
    v.frame(104, 52, 150, 96, BLACK)
    text(v, 108, 56, "TEST BAY", BLACK)
    v.rect(118, 66, 134, 90, BLACK)
    v.rect(121, 72, 131, 88, DGREY)
    v.rect(121, 72, 131, 74, BROWN)
    v.rect(124, 77, 128, 78, LCYAN)
    v.rect(110, 64, 114, 70, BLACK)     # the lamp housing (lamp: view 82 loop 2)
    for x0 in (115, 136):
        v.line(x0, 66, x0 + 2, 90, YELLOW)
    hazard(v, 104, 150, 97, 99)
    board(v, 98, 32, "HIGH VOLTAGE", BLACK, YELLOW)
    board(v, 96, 42, "WAIT FOR GREEN", BLACK, YELLOW)
    desk(p, 100, 154, 106, 116, DGREY)
    return p


def pic56():
    p = interior(5600, right=True)
    v = p.vis
    # a wall of monitors
    for row in range(3):
        for col in range(5):
            x0, y0 = 14 + col * 24, 26 + row * 18
            v.rect(x0, y0, x0 + 20, y0 + 14, BLACK)
            v.frame(x0 - 1, y0 - 1, x0 + 21, y0 + 15, LGREY)
            if (row + col) % 2:
                # a guard robot on the screen
                v.rect(x0 + 8, y0 + 3, x0 + 12, y0 + 6, LGREEN)
                v.rect(x0 + 6, y0 + 7, x0 + 14, y0 + 13, LGREEN)
            else:
                v.hline(x0 + 2, x0 + 18, y0 + 10, LGREEN)
                v.vline(x0 + 6, y0 + 3, y0 + 10, LGREEN)
                v.vline(x0 + 14, y0 + 5, y0 + 10, LGREEN)
    # the console with the keypad
    def keypad(d):
        d.rect(56, 104, 74, 110, BLACK)
        for x in range(58, 73, 4):
            d.px(x, 106, LGREEN)
            d.px(x, 108, LGREEN)
        d.rect(78, 104, 90, 110, LGREY)
        d.frame(78, 104, 90, 110, BLACK)
        text(d, 80, 105, "SEC", BLACK)
    desk(p, 30, 100, 110, 124, DGREY, extra=keypad)
    board(v, 14, 82, "SECURITY", YELLOW)
    chair(p, 110, 120, LRED)
    return p


GUARD_X = (22, 52, 82, 112)    # where the guard robots stand in their alcoves


def pic57():
    p = interior(5700, left=True)
    v = p.vis
    for x in GUARD_X:
        v.rect(x - 4, 34, x + 20, 99, BLACK)
        v.rect(x - 2, 36, x + 18, 99, DGREY)
        hazard(v, x - 4, x + 20, 32, 33)
        v.rect(x + 4, 38, x + 12, 40, LGREEN)       # charging light
    board(v, 30, 24, "GUARD UNITS - CHARGING", YELLOW)
    # the key hook on the right wall
    v.rect(138, 70, 150, 82, BROWN)
    v.frame(138, 70, 150, 82, BLACK)
    v.px(144, 73, LGREY)
    text(v, 136, 62, "KEYS", WHITE)
    return p


def pic58():
    p = interior(5800, left=True)
    v, pr = p.vis, p.pri
    # the machine
    v.rect(36, 26, 120, 104, LGREY)
    v.frame(36, 26, 120, 104, BLACK)
    hazard(v, 37, 119, 27, 29)
    text(v, 54, 33, "ARM ASSEMBLY", BLACK)
    # the window where the arm grows (view 82 loop 3)
    v.rect(62, 42, 94, 86, BLACK)
    v.rect(64, 44, 92, 84, DGREY)
    v.frame(64, 44, 92, 84, LCYAN)
    for x in range(66, 92, 6):
        v.vline(x, 45, 83, LGREY)
    # the chute
    v.rect(66, 90, 90, 104, BLACK)
    v.rect(68, 92, 88, 104, DGREY)
    for x in (40, 104):
        v.rect(x, 40, x + 12, 96, DGREY)
        v.frame(x, 40, x + 12, 96, BLACK)
        for y in range(44, 94, 6):
            v.hline(x + 2, x + 10, y, BLACK)
    solid_box(p, 36, 120, 96, WALK_TOP - 1)
    # the control panel
    v.rect(128, 58, 152, 100, DGREY)
    v.frame(128, 58, 152, 100, BLACK)
    for i, (lab, c) in enumerate((("START", LGREEN), ("STOP", LRED), ("RESET", YELLOW))):
        y = 62 + i * 12
        v.rect(131, y, 137, y + 6, c)
        v.frame(131, y, 137, y + 6, BLACK)
        text(v, 131, y + 7, lab, WHITE)
    for y in range(58, 101):
        pr.hline(128, 152, y, 4)
    return p


def pic59():
    """The hunter's den: a dark room, the big monitor."""
    p = Picture()
    v, pr = p.vis, p.pri
    v.rect(0, 0, 159, 167, BLACK)
    for x in range(0, 160, 16):
        v.vline(x, 0, 120, DGREY)
    v.rect(0, 121, 159, 167, DGREY)
    v.hline(0, 159, 121, BLACK)
    for x in range(0, 160, 8):
        v.line(80 + (x - 80) // 4, 122, x, 167, BLACK)
    # the monitor
    v.rect(28, 12, 132, 92, LGREY)
    v.frame(28, 12, 132, 92, BLACK)
    v.rect(32, 16, 128, 88, BLACK)
    # Stanley's own face, as the security camera saw him: his head and
    # shoulders from the sprite, blown up three times
    from stanley import FRONT_TOP, UNIFORM
    for j, row in enumerate(FRONT_TOP[:13]):
        for i, ch in enumerate(row):
            if ch in UNIFORM:
                v.rect(36 + i * 3, 22 + j * 3, 38 + i * 3, 24 + j * 3, UNIFORM[ch])
    for y in range(18, 87, 3):
        for x in range(33, 68):
            if v.a[y, x] == BLACK and (x + y) % 2:
                v.px(x, y, GREEN)                 # scan lines
    text(v, 37, 66, "CAM 4", LGREEN)
    text(v, 70, 28, "IDENTITY:", LGREEN)
    text(v, 70, 35, "STANLEY DRIFT", LGREEN)
    text(v, 70, 46, "CRIME:", LGREEN)
    text(v, 70, 53, "INDUSTRIAL", LGREEN)
    text(v, 70, 59, "THEFT", LGREEN)
    text(v, 70, 70, "STATUS:", LGREEN)
    text(v, 70, 77, "WANTED", LRED)
    # a desk in front of the monitor
    v.rect(10, 100, 150, 106, DGREY)
    v.frame(10, 100, 150, 106, BLACK)
    v.rect(16, 107, 20, 130, DGREY)
    v.rect(140, 107, 144, 130, DGREY)
    # a weapon rack on the right, one hook empty
    v.rect(140, 20, 156, 90, DGREY)
    v.frame(140, 20, 156, 90, BLACK)
    for y in (30, 50, 70):
        v.hline(142, 154, y, LGREY)
    v.line(144, 52, 152, 66, LGREY)
    v.line(144, 72, 152, 86, LGREY)
    for y in range(100, 168):
        pr.hline(0, 159, y, band(y))
    return p


def ridge(rnd, y0, amp, towers, x0=0, x1=159):
    """A skyline of junk: a gently rolling top edge per x, with a few thin
    towers, cranes and chimneys sticking up."""
    import math
    ph1, ph2 = rnd.random() * 6, rnd.random() * 6
    top = {}
    for x in range(x0, x1 + 1):
        top[x] = round(y0 + amp * math.sin(x / 13 + ph1) + amp * 0.5 * math.sin(x / 5 + ph2))
    for _ in range(towers):
        x, w, h = rnd.randint(x0, x1 - 4), rnd.randint(1, 3), rnd.randint(4, 12)
        for xx in range(x, min(x1 + 1, x + w)):
            top[xx] = top[x] - h
        if rnd.random() < 0.35:                          # a crane arm
            for xx in range(x, min(x1 + 1, x + 9)):
                top[xx] = min(top[xx], top[x] - h + 1) if xx > x + w else top[xx]
    return top


def pic61():
    """High up on a junk tower; seen from behind, the hunter looks out over
    the hazy junk lands, the factory small in the distance (after the
    author's reference: a lone figure on an outcrop at sunset)."""
    p = Picture()
    v, pr = p.vis, p.pri
    rnd = random.Random(6161)
    # the sky: dark red-brown at the top, glowing yellow-white low down
    for y in range(0, 90):
        t = y / 84
        if t < 0.3:
            c1, c2, d = BROWN, LRED, t / 0.3 * 0.5
        elif t < 0.7:
            c1, c2, d = LRED, YELLOW, (t - 0.3) / 0.4 * 0.75
        else:
            c1, c2, d = YELLOW, WHITE, min(0.5, (t - 0.7) / 0.3 * 0.5)
        level = round(d * 4) / 4
        for x in range(160):
            v.px(x, y, c2 if dith(x, y, level) else c1)
    # one big low sun
    v.ellipse(96, 62, 13, 21, YELLOW)
    v.ellipse(96, 62, 11, 18, WHITE)
    # far junk mountains in the haze
    top = ridge(rnd, 70, 3, 9)
    for x in range(160):
        for y in range(top[x], 90):
            v.px(x, y, YELLOW if dith(x, y, 0.25) else LRED)
    # the valley floor, hazy and bright
    for y in range(80, 168):
        d = 0.5 if y < 96 else 0.25
        for x in range(160):
            if y >= top[x] + 8 or y >= 90:
                v.px(x, y, LRED if dith(x, y, d) else YELLOW)
    # the factory, small and grey in the haze
    for x in range(100, 136):
        for y in range(88, 97):
            v.px(x, y, DGREY if dith(x, y, 0.75) else LRED)
    for x in range(100, 136, 6):
        v.poly([(x, 88), (x + 4, 85), (x + 4, 88)], DGREY)
    for cx in (104, 128):
        v.rect(cx, 79, cx + 1, 88, DGREY)
        for i in range(7):
            v.px(cx + i // 2, 78 - i, LGREY if i % 2 else DGREY)
    v.rect(116, 92, 120, 97, BLACK)
    for x in range(92, 146, 2):
        v.px(x, 98, DGREY)
    v.hline(92, 146, 99, DGREY)
    # nearer mesas of junk, left and right, darker and sharper
    for x0, x1, y0, amp in ((0, 70, 100, 4), (112, 159, 106, 3)):
        t = ridge(rnd, y0, amp, 3, x0, x1)
        for x in range(x0, x1 + 1):
            fade = 0 if x0 == 0 else 0
            for y in range(t[x], 168):
                v.px(x, y, BROWN if not dith(x, y, 0.25) or y > t[x] + 6 else LRED)
            v.px(x, t[x], YELLOW)
    # a tall dark junk pillar on the right, framing the view
    rx = [(159, 167), (148, 167), (144, 130), (147, 100), (143, 70), (148, 44), (159, 36)]
    v.poly(rx, BLACK)
    for (x0, y0), (x1, y1) in zip(rx[1:-1], rx[2:]):
        v.line(x0, y0, x1, y1, LRED)
    for _ in range(10):
        x, y = rnd.randint(150, 157), rnd.randint(46, 160)
        if v.a[y, x] == BLACK:
            v.rect(x, y, x + 2, y + 1, rnd.choice((DGREY, BROWN)))
    # the outcrop in front: a dark mass of junk with a flat top where the
    # hunter stands, lit along its edge by the sun
    out = [(0, 167), (0, 132), (20, 128), (36, 130), (44, 124), (84, 124),
           (92, 132), (114, 138), (126, 150), (130, 167)]
    v.poly(out, BLACK)
    for (x0, y0), (x1, y1) in zip(out[1:-1], out[2:-1]):
        v.line(x0, y0, x1, y1, YELLOW if 40 < x0 < 100 else LRED)
    for _ in range(26):
        x, y = rnd.randint(4, 120), rnd.randint(130, 160)
        if v.a[y, x] == BLACK and v.a[y - 2, x] == BLACK and v.a[y + 3, x] == BLACK:
            w, h = rnd.randint(3, 8), rnd.randint(1, 2)
            v.rect(x, y, x + w, y + h, rnd.choice((DGREY, DGREY, BROWN)))
            v.hline(x, x + w, y, rnd.choice((LGREY, BROWN)))
    v.hline(46, 82, 125, DGREY)
    # dry grass along the bottom
    for x in range(0, 160, 2):
        h = rnd.randint(2, 6)
        v.line(x, 167, x + rnd.choice((-1, 0, 1)), 167 - h,
               rnd.choice((BROWN, YELLOW, BROWN, DGREY)))
    for y in range(0, 168):
        pr.hline(0, 159, y, 4)
    return p


# ---------------------------------------------------------------------------
# Views
# ---------------------------------------------------------------------------

HUNTER = {"k": BLACK, "d": DGREY, "g": LGREY, "R": LRED, "r": RED, "y": YELLOW}


def hunter_side(binoc=False, step=None):
    """The hunter facing right: black armour, a long coat, a helmet with
    a red visor slit; binoculars raised or in his hand."""
    g = G(15, 37)
    # coat behind him
    g.rect(2, 10, 5, 31, "k")
    g.rect(2, 12, 2, 30, "d")
    # helmet
    g.box(4, 0, 10, 8, "d")
    g.rect(5, 1, 9, 1, "g")
    g.rect(8, 4, 10, 4, "R")
    g.rect(7, 4, 7, 4, "r")
    g.px(3, 2, "k")
    g.px(3, 3, "k")
    g.rect(6, 9, 8, 9, "k")
    # torso
    g.box(3, 10, 10, 22, "k")
    g.rect(6, 12, 9, 15, "d")
    g.rect(4, 11, 4, 20, "d")
    g.rect(4, 19, 9, 19, "g")
    g.px(8, 19, "y")
    # legs
    if step is None:
        legs = ((4, 0), (7, 0))
    else:
        legs = ((4 - step, 0), (7 + step, 0))
    for lx, _ in legs:
        g.rect(lx, 23, lx + 2, 33, "k")
        g.rect(lx, 24, lx, 32, "d")
        g.rect(lx, 34, lx + 3, 36, "d")
        g.rect(lx, 36, lx + 3, 36, "k")
    # arm
    if binoc:
        g.rect(10, 6, 11, 11, "k")
        g.box(10, 2, 14, 6, "g")
        g.rect(13, 3, 13, 5, "d")
    else:
        g.rect(9, 11, 10, 20, "k")
        g.rect(10, 12, 10, 19, "d")
        g.rect(9, 21, 11, 22, "g")
    return g.rows()


def hunter_back(gun=False):
    g = G(15, 37)
    g.box(4, 0, 10, 8, "d")
    g.rect(5, 1, 9, 1, "g")
    g.rect(6, 9, 8, 9, "k")
    g.rect(1, 10, 13, 31, "k")
    g.rect(1, 10, 1, 31, "d")
    g.rect(13, 10, 13, 31, "d")
    g.rect(7, 12, 7, 28, "d")
    g.rect(2, 20, 12, 20, "g")
    for lx in (3, 8):
        g.rect(lx, 32, lx + 3, 34, "k")
        g.rect(lx, 35, lx + 3, 36, "d")
    if gun:
        for i in range(16):
            g.px(2 + i * 11 // 15, 26 - i, "g")
            g.px(3 + i * 11 // 15, 26 - i, "k")
        g.rect(12, 9, 14, 11, "d")
    return g.rows()


def view80():
    right = [Cel(hunter_side(True), HUNTER), Cel(hunter_side(False), HUNTER)]
    back = [Cel(hunter_back(), HUNTER), Cel(hunter_back(True), HUNTER)]
    walk = [Cel(hunter_side(False, 0), HUNTER).mirrored(),
            Cel(hunter_side(False, 1), HUNTER).mirrored()]
    return [right, back, walk]


ROBOT = {"k": BLACK, "d": DGREY, "g": LGREY, "R": LRED, "y": YELLOW, "w": WHITE, "Y": YELLOW}


def patrol(turn=0):
    """The patrol robot facing right: a squat body on tracks, a dome head
    with one red eye, a searchlight on top."""
    g = G(17, 20)
    g.rect(6, 0, 9, 1, "k")
    g.rect(7, 0, 8, 0, "y")
    g.box(4, 2, 12, 7, "d")
    g.rect(10, 4, 11, 5, "R")
    g.box(2, 8, 14, 15, "g")
    g.rect(4, 10, 8, 10, "k")
    g.rect(4, 12, 8, 12, "k")
    g.rect(14, 10, 15, 11, "k")
    g.box(1, 15, 15, 19, "k")
    for x in range(2 + turn, 15, 3):
        g.px(x, 17, "d")
    return g.rows()


def beam():
    """The searchlight's cone, mostly see-through."""
    w, h = 27, 56
    rows = []
    for y in range(h):
        half = 1 + y * 12 // h
        r = ["."] * w
        for x in range(w):
            d = abs(x - w // 2)
            if d == half or d == half - 1:
                r[x] = "y" if (y % 2 == 0) else "."
            elif d < half and y % 4 == 2 and (x + y) % 5 == 0:
                r[x] = "y"
        rows.append("".join(r))
    return rows


def guard(eyes="d"):
    g = G(15, 32)
    g.box(4, 0, 10, 7, "g")
    g.rect(5, 3, 9, 4, "k")
    g.rect(5, 3, 6, 3, eyes)
    g.rect(8, 3, 9, 3, eyes)
    g.rect(6, 8, 8, 8, "k")
    g.box(1, 9, 13, 19, "g")
    g.rect(4, 11, 10, 16, "d")
    g.rect(6, 13, 8, 14, eyes if eyes == "R" else "k")
    for x in (0, 13):
        g.rect(x, 10, x + 1, 22, "d")
        g.rect(x, 23, x + 1, 24, "k")
    g.box(3, 20, 11, 23, "d")
    for lx in (3, 8):
        g.rect(lx, 24, lx + 3, 29, "g")
        g.rect(lx, 24, lx, 29, "k")
        g.rect(lx + 3, 24, lx + 3, 29, "k")
        g.rect(lx - 1, 30, lx + 3, 31, "k")
    return g.rows()


def view81():
    r = [Cel(patrol(0), ROBOT), Cel(patrol(1), ROBOT)]
    return [r, [c.mirrored() for c in r], [Cel(beam(), ROBOT)],
            [Cel(guard("d"), ROBOT)], [Cel(guard("R"), ROBOT)]]


MACH = dict(DROID, **{"y": YELLOW, "G": LGREEN, "r": LRED, "Y": YELLOW})


def overhead_arm(down=False):
    """Trolley on the rail, a rod and a claw; down = reaching the floor,
    claw closed."""
    rod = 100 if down else 40
    g = G(13, rod + 14)
    g.box(1, 0, 11, 5, "d")
    g.px(3, 2, "y")
    g.px(9, 2, "y")
    g.rect(5, 6, 7, rod, "g")
    g.rect(5, 6, 5, rod, "k")
    g.rect(7, 6, 7, rod, "k")
    g.box(2, rod + 1, 10, rod + 5, "o")
    if down:
        g.rect(3, rod + 6, 4, rod + 12, "d")
        g.rect(8, rod + 6, 9, rod + 12, "d")
        g.rect(4, rod + 12, 8, rod + 13, "k")
    else:
        g.rect(1, rod + 6, 2, rod + 12, "d")
        g.rect(10, rod + 6, 11, rod + 12, "d")
        g.px(0, rod + 13, "k")
        g.px(12, rod + 13, "k")
    return g.rows()


def belt_wheel():
    g = G(10, 10)
    droid_wheel(g, 4, 5, 0, side=True)
    return g.rows()


def lamp(c):
    return [".kkk.", "k" + c * 3 + "k", "k" + c * 3 + "k", ".kkk."]


def arm_stage(k):
    """The arm in the assembly machine, grown k fifths of the way."""
    g = G(14, 36)
    g.rect(4, 0, 9, 1, "k")
    g.rect(5, 2, 8, 3, "d")
    parts = [(lambda: (g.box(4, 4, 9, 9, "o"))),
             (lambda: (g.box(5, 10, 8, 17, "g"), g.rect(6, 11, 6, 16, "d"))),
             (lambda: (g.box(4, 18, 9, 21, "c"))),
             (lambda: (g.box(5, 22, 8, 29, "g"), g.rect(6, 23, 6, 28, "d"))),
             (lambda: (g.rect(3, 30, 4, 34, "d"), g.rect(9, 30, 10, 34, "d"),
                       g.rect(4, 30, 9, 30, "d"), g.px(3, 35, "k"), g.px(10, 35, "k")))]
    for i in range(k):
        parts[i]()
    return g.rows()


def display(n):
    g = G(15, 9)
    s = "0" if n == 0 else f"-{n}"
    x = 5 if n == 0 else 1
    for i, ch in enumerate(s):
        for j, row in enumerate(BIG[ch]):
            for k, px in enumerate(row):
                if px == "#":
                    g.px(x + i * 7 + k, 1 + j, "r")
    for y in range(9):
        for xx in range(15):
            if g.a[y][xx] == ".":
                g.a[y][xx] = "k"
    return g.rows()


def view82():
    return [[Cel(overhead_arm(False), MACH), Cel(overhead_arm(True), MACH)],
            [Cel(belt_wheel(), MACH)],
            [Cel(lamp(c), MACH) for c in ("r", "y", "G", "d")],
            [Cel(arm_stage(k), MACH) for k in range(6)],
            [Cel(display(n), MACH) for n in range(6)],
            [Cel(panel_label(i), MACH) for i in range(6)],
            [Cel(lift_rail(k), MACH) for k in range(3)],
            [Cel(lift_slab(), MACH)]]


def build(out_dir, preview_dir=None):
    pics = {48: pic48(), 50: pic50(), 51: pic51(), 52: pic52(), 53: pic53(),
            54: pic54(), 55: pic55(), 56: pic56(), 57: pic57(), 58: pic58(),
            59: pic59(), 61: pic61()}
    for level in range(1, 6):
        pics[170 + level] = pic_lobby(level)
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    for n, fn in ((80, view80), (81, view81), (82, view82)):
        loops = fn()
        open(f"{out_dir}/view/{n}.agiview", "wb").write(build_view(loops))
        if preview_dir:
            preview_cels([c for l in loops for c in l], f"{preview_dir}/view{n}.png", scale=4)
