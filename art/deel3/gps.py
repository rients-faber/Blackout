"""GGW 3: inside the RETURN TO SENDER, the lost freighter of the GALACTIC
POSTAL SERVICE ("We always deliver. Eventually.").

After the author's reference pictures (4-12-2026):
- deck E (room 6): a white sci-fi corridor, angled white pillars with
  orange bumpers at their feet, windows to space with a yellow railing, a
  ceiling with cyan light slots, doors with black/white hazard stripes and
  an orange band with the door number (E-908...);
- deck F (room 9): the warmer corridor, orange frames, a double door and
  machine cabinets;
- the couriers: little blue postbots, a round head with big eyes (one
  smaller than the other), a half-sphere bottom, thin arms, an envelope.
  They flew about the ship once. Now they lie where they fell.

Pics: 5 the airlock, 6 deck E, 7 SNORBAX, 8 BLISTERVALE, 9 deck F,
10 PLOXX, 11 GIBBONIA (Plum's planet: the author may rename it).
Views: 6 the airlock's inner door, 7 the broken panel, 8 postbots,
9 deck E's double door, 10 sparks.
"""

import random

from agi import *
from postship import text

CEIL_B, WALL_B = 26, 118            # ceiling's lower edge, wall/floor line
PILLARS = (0, 32, 64, 96, 128)      # left x of each pillar (6 wide)
BAYS = [(p + 6, p + 31) for p in PILLARS]       # five bays of 26 px
DOOR_TOP = 70


def text_w(s):
    return sum(6 if ch in "WM" else 4 for ch in s.upper()) - 1


def stars(v, rnd, x1, y1, x2, y2, n):
    for _ in range(n):
        v.px(rnd.randint(x1, x2), rnd.randint(y1, y2),
             rnd.choice((WHITE, LGREY, DGREY, DGREY)))


# ---------------------------------------------------------------------------
# the postbots
# ---------------------------------------------------------------------------

def postbot(v, x, y, pose=0, env=True):
    """A broken courier robot, its bottom-left corner at (x, y), about 13
    wide and 24 high. pose 0: sits slumped; 1: on its side; 2: on its
    back, bottom up; 3: face down, one arm up with an envelope (still
    delivering); 4: squeezed thin (wedged in a door)."""
    if pose == 0:
        cx, cy = x + 6, y - 14
        _bottom(v, cx, y - 5)
        _head(v, cx, cy, eyes="down")
        v.line(cx - 5, cy + 3, cx - 8, y, DGREY)              # arms on the floor
        v.line(cx + 5, cy + 3, cx + 9, y, DGREY)
        if env:
            _envelope(v, cx + 8, y - 3)
    elif pose == 1:
        cx, cy = x + 6, y - 9
        v.ellipse(cx + 7, cy, 3, 4, BLACK)                    # bottom to the side
        v.ellipse(cx + 7, cy, 2, 3, LGREY)
        v.vline(cx + 8, cy - 2, cy + 2, DGREY)
        _head(v, cx, cy, eyes="side")
        v.line(cx - 2, cy - 8, cx - 6, cy - 12, DGREY)         # an arm up
        v.line(cx + 2, y, cx + 9, y, DGREY)
        if env:
            _envelope(v, cx - 11, y - 2)
    elif pose == 2:
        cx, cy = x + 6, y - 9
        _bottom(v, cx, cy - 9, up=True)
        _head(v, cx, cy, eyes="shut")
        v.line(cx - 5, cy - 2, cx - 9, cy - 9, DGREY)          # arms in the air
        v.line(cx + 5, cy - 2, cx + 8, cy - 10, DGREY)
    elif pose == 3:
        cx, cy = x + 6, y - 9
        v.ellipse(cx + 7, cy, 3, 4, BLACK)
        v.ellipse(cx + 7, cy, 2, 3, LGREY)
        _head(v, cx, cy, eyes=None)                            # face down
        v.line(cx - 2, cy - 7, cx - 4, cy - 18, DGREY)          # one arm up...
        _envelope(v, cx - 7, cy - 21)                           # ...still delivering
    elif pose == 4:
        cx, cy = x + 4, y - 12
        v.ellipse(cx, cy, 3, 12, BLACK)                         # squeezed thin
        v.ellipse(cx, cy, 2, 11, BLUE)
        v.vline(cx - 1, cy - 8, cy - 4, LBLUE)
        v.rect(cx - 1, cy - 2, cx, cy - 1, LGREY)               # the big eye
        v.px(cx + 1, cy + 1, LGREY)                             # the small one
        v.line(cx + 2, cy + 4, cx + 4, y, DGREY)


def _head(v, cx, cy, eyes="down"):
    v.ellipse(cx, cy, 5, 9, BLACK)
    v.ellipse(cx, cy, 4, 8, BLUE)
    v.vline(cx - 3, cy - 4, cy - 2, LBLUE)                      # the shine
    v.hline(cx - 2, cx - 1, cy - 6, LBLUE)
    v.px(cx - 3, cy - 5, LBLUE)
    if eyes == "down":           # big eye left, small eye right, both dead
        v.rect(cx - 3, cy - 1, cx - 1, cy + 2, WHITE)
        v.hline(cx - 3, cx - 1, cy - 1, BLUE)                 # heavy lids
        v.vline(cx - 2, cy + 1, cy + 2, BLACK)
        v.rect(cx + 1, cy + 1, cx + 2, cy + 2, WHITE)
        v.px(cx + 2, cy + 2, BLACK)
    elif eyes == "side":
        v.rect(cx - 2, cy - 3, cx, cy, WHITE)
        v.vline(cx, cy - 1, cy, BLACK)
        v.rect(cx + 2, cy - 2, cx + 3, cy - 1, WHITE)
        v.px(cx + 3, cy - 1, BLACK)
    elif eyes == "shut":
        v.hline(cx - 3, cx - 1, cy + 2, BLACK)
        v.hline(cx + 1, cx + 2, cy + 2, BLACK)


def _bottom(v, cx, cy, up=False):
    v.ellipse(cx, cy, 4, 4, BLACK)
    v.ellipse(cx, cy, 3, 3, LGREY)
    v.hline(cx - 3, cx + 3, cy + 1 if up else cy - 1, DGREY)
    v.px(cx, cy - 4 if up else cy + 4, BLACK)


def _envelope(v, x, y):
    v.rect(x, y, x + 5, y + 3, WHITE)
    v.frame(x, y, x + 5, y + 3, LGREY)
    v.line(x, y, x + 2, y + 2, LGREY)
    v.line(x + 5, y, x + 3, y + 2, LGREY)


def layer_cel(draw, w, h):
    """Draw on a transparent canvas and crop it to a Cel."""
    lay = Layer(255)
    draw(lay)
    a = lay.a[:h, :w]
    cel = Cel.__new__(Cel)
    cel.pix = [[None if c == 255 else int(c) for c in row] for row in a]
    cel.w, cel.h = w, h
    return cel


def view_postbots():
    """View 8: loop k = pose k (the corridor's movable bots)."""
    loops = []
    for pose in range(5):
        loops.append([layer_cel(lambda l, p=pose: postbot(l, 10, 27, p), 32, 28)])
    return build_view(loops, "Postbots")


def stamp_bot(p, x, y, pose, env=True):
    """A postbot drawn into a picture: its own pixels get its priority, a
    priority-0 footprint keeps Stanley out of it."""
    lay = Layer(255)
    postbot(lay, x, y, pose, env)
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    p.pri.a[m] = band(y)
    p.pri.hline(x + 1, x + 12, y, 0)


# ---------------------------------------------------------------------------
# the corridors
# ---------------------------------------------------------------------------

E_STYLE = dict(wall=WHITE, shade=LGREY, ceil=LGREY, slot=LCYAN, slot2=CYAN,
               floor=LGREY, seam=DGREY, frame=BLACK, bump=BROWN, plate=DGREY,
               plate_txt=LCYAN)
F_STYLE = dict(wall=LGREY, shade=DGREY, ceil=DGREY, slot=YELLOW, slot2=BROWN,
               floor=DGREY, seam=BLACK, frame=BROWN, bump=BROWN, plate=BROWN,
               plate_txt=YELLOW)


def ceiling(v, st):
    v.rect(0, 0, 159, CEIL_B, st["ceil"])
    for p in PILLARS + (160,):                      # beams, in perspective
        c = p + 3
        v.line(c, CEIL_B, round(80 + (c - 80) * 1.7), 0, st["seam"])
    for x1, x2 in BAYS:                             # the light slots
        for y1, y2, inset in ((15, 18, 5), (5, 8, 2)):
            v.rect(x1 + inset, y1, x2 - inset, y2, st["slot2"])
            v.rect(x1 + inset + 1, y1 + 1, x2 - inset - 1, y2 - 1, st["slot"])
            v.hline(x1 + inset + 2, x2 - inset - 2, y1 + 1, WHITE)
    v.rect(0, CEIL_B - 2, 159, CEIL_B - 1, st["shade"])
    v.hline(0, 159, CEIL_B, BLACK)


def floor(v, st):
    v.rect(0, WALL_B, 159, 167, st["floor"])
    for p in PILLARS + (160,):
        c = p + 3
        v.line(c, WALL_B, round(80 + (c - 80) * 2.4), 167, st["seam"])
    for y in (126, 138, 154):
        v.hline(0, 159, y, st["seam"])
    if st is E_STYLE:
        v.hline(0, 159, WALL_B + 2, WHITE)
    else:                                          # a worn orange walkway
        v.rect(0, 140, 159, 147, BROWN)
        v.hline(0, 159, 140, BLACK)
        v.hline(0, 159, 147, BLACK)
    v.hline(0, 159, WALL_B, BLACK)


def pillar(v, x, st):
    """An angled pillar: braces slant into the ceiling and the floor."""
    w, s = st["wall"], st["shade"]
    pts = [(x - 3, CEIL_B + 1), (x + 8, CEIL_B + 1), (x + 5, CEIL_B + 12),
           (x + 5, WALL_B - 12), (x + 8, WALL_B - 1), (x - 3, WALL_B - 1),
           (x, WALL_B - 12), (x, CEIL_B + 12)]
    v.poly(pts, w)
    v.rect(x + 3, CEIL_B + 12, x + 5, WALL_B - 12, s)              # its side
    v.poly([(x + 5, CEIL_B + 12), (x + 8, CEIL_B + 1), (x + 6, CEIL_B + 1),
            (x + 3, CEIL_B + 12)], s)
    v.poly([(x + 5, WALL_B - 12), (x + 8, WALL_B - 1), (x + 6, WALL_B - 1),
            (x + 3, WALL_B - 12)], s)
    for i in range(len(pts)):
        v.line(*pts[i], *pts[(i + 1) % len(pts)], BLACK)
    if st is F_STYLE:
        v.vline(x + 1, CEIL_B + 12, WALL_B - 12, BROWN)
        v.vline(x + 2, CEIL_B + 12, WALL_B - 12, BROWN)
    # the orange bumper at its foot
    v.rect(x - 4, WALL_B - 5, x + 9, WALL_B, BLACK)
    v.rect(x - 3, WALL_B - 4, x + 8, WALL_B - 1, st["bump"])
    v.hline(x - 3, x + 8, WALL_B - 4, YELLOW if st is E_STYLE else LRED)


def wall_bay(v, x1, x2, st):
    v.rect(x1, CEIL_B + 1, x2, WALL_B - 1, st["wall"])
    v.hline(x1, x2, CEIL_B + 8, st["shade"])
    v.hline(x1, x2, WALL_B - 7, st["shade"])
    if st is F_STYLE:                              # orange frames on the panels
        v.frame(x1 + 2, CEIL_B + 10, x2 - 2, WALL_B - 9, BROWN)
        v.frame(x1 + 3, CEIL_B + 11, x2 - 3, WALL_B - 10, BROWN)


def window(v, x1, x2, rnd, st):
    wx1, wx2, wy1, wy2 = x1 + 3, x2 - 3, CEIL_B + 14, 94
    v.rect(wx1 - 1, wy1 - 1, wx2 + 1, wy2 + 1, BLACK)
    v.rect(wx1, wy1, wx2, wy2, BLACK)
    stars(v, rnd, wx1 + 1, wy1 + 1, wx2 - 1, wy2 - 1, 9)
    v.frame(wx1 - 2, wy1 - 2, wx2 + 2, wy2 + 2, st["shade"])
    v.line(wx1 + 3, wy1 + 2, wx1 + 7, wy1 + 9, DGREY)          # a glint
    # the yellow railing in front of it
    for y in (99, 100):
        v.hline(x1, x2, y, YELLOW)
    v.hline(x1, x2, 101, BROWN)
    for x in range(x1 + 2, x2, 8):
        v.vline(x, 102, WALL_B - 6, YELLOW)
        v.px(x + 1, 102, BROWN)


def hazard(v, x1, y1, x2, y2, c1=BLACK, c2=WHITE):
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            v.px(x, y, c1 if ((x * 2 + y) // 4) % 2 else c2)


def door(v, x1, x2, label, sign, st, leaves=True):
    """A sliding door with a hazard-striped frame, an orange band with its
    number, and a plate with the planet above."""
    fx1, fx2 = x1 + 2, x2 - 2
    hazard(v, fx1, DOOR_TOP - 3, fx2, WALL_B - 1)
    v.frame(fx1 - 1, DOOR_TOP - 4, fx2 + 1, WALL_B, BLACK)
    dx1, dx2 = fx1 + 3, fx2 - 3
    v.rect(dx1 - 1, DOOR_TOP, dx2 + 1, WALL_B - 1, BLACK)
    if leaves:
        door_leaves(v, dx1, dx2, label, st)
    door_band(v, fx1, fx2, label)
    # the card slot beside it
    v.rect(x2 - 1, 88, x2, 92, DGREY)
    v.px(x2 - 1, 89, LGREEN if sign else LRED)


def door_sign(v, x1, x2, sign, st):
    """The plate with the planet above a door (drawn after the pillars)."""
    raise_ = 0
    if sign and sign.startswith("^"):          # a plate hung higher up
        sign, raise_ = sign[1:], 10
    if sign:
        lines = sign.split("/")
        tw = max(text_w(s) for s in lines)
        cx = min((x1 + x2) // 2, 156 - tw // 2)
        sy = DOOR_TOP - 8 - 7 * len(lines) - raise_
        v.rect(cx - tw // 2 - 3, sy - 2, cx - tw // 2 + tw + 2, sy + 7 * len(lines) - 1, BLACK)
        v.rect(cx - tw // 2 - 2, sy - 1, cx - tw // 2 + tw + 1, sy + 7 * len(lines) - 2, st["plate"])
        for i, s in enumerate(lines):
            text(v, cx - text_w(s) // 2, sy + 7 * i, s, st["plate_txt"])


def door_leaves(v, dx1, dx2, label, st):
    v.rect(dx1, DOOR_TOP, dx2, WALL_B - 1, LGREY)
    mid = (dx1 + dx2) // 2
    v.vline(mid, DOOR_TOP, WALL_B - 1, BLACK)
    v.vline(mid + 1, DOOR_TOP, WALL_B - 1, DGREY)
    v.vline(dx1, DOOR_TOP, WALL_B - 1, WHITE)
    v.rect(dx1 + 2, DOOR_TOP + 3, mid - 2, DOOR_TOP + 6, DGREY)
    v.rect(mid + 3, DOOR_TOP + 3, dx2 - 2, DOOR_TOP + 6, DGREY)


def door_band(v, x1, x2, label):
    """The orange band across door and frame, with the door's number."""
    v.rect(x1, 84, x2, 91, BROWN)
    v.hline(x1, x2, 84, YELLOW)
    v.hline(x1, x2, 91, BLACK)
    text(v, (x1 + x2) // 2 - text_w(label) // 2 + 1, 86, label, BLACK)


def cabinet(v, x1, x2, rnd):
    """Machine cabinets against the wall (deck F)."""
    for cx1, cx2, top in ((x1, (x1 + x2) // 2 - 1, 64), ((x1 + x2) // 2 + 1, x2, 78)):
        v.rect(cx1, top, cx2, WALL_B - 1, BLACK)
        v.rect(cx1 + 1, top + 1, cx2 - 1, WALL_B - 2, DGREY)
        v.rect(cx1 + 2, top + 3, cx2 - 2, top + 8, BLACK)
        for i, c in enumerate((LGREEN, LRED, YELLOW, LGREEN)):
            if cx1 + 3 + i * 3 < cx2 - 2:
                v.px(cx1 + 3 + i * 3, top + 5, c if rnd.random() < 0.6 else DGREY)
        for y in range(top + 12, WALL_B - 4, 3):
            v.hline(cx1 + 3, cx2 - 3, y, BLACK)
        v.rect(cx1 + 2, WALL_B - 5, cx2 - 2, WALL_B - 3, BROWN)


def double_door(v, x1, x2, label, open_=False):
    """Deck F's big double door, orange frame. Open: the other deck shows."""
    v.rect(x1 + 1, DOOR_TOP - 12, x2 - 1, WALL_B - 1, BLACK)
    v.rect(x1 + 2, DOOR_TOP - 11, x2 - 2, WALL_B - 1, BROWN)
    v.rect(x1 + 4, DOOR_TOP - 9, x2 - 4, WALL_B - 1, BLACK)
    hazard(v, x1 + 2, DOOR_TOP - 11, x2 - 2, DOOR_TOP - 8, BLACK, YELLOW)
    dx1, dx2 = x1 + 5, x2 - 5
    if open_:
        doorway(v, dx1, dx2, DOOR_TOP - 8)
    else:
        double_leaves(v, dx1, dx2, DOOR_TOP - 8, gap=0)


def double_label(v, x1, x2, label):
    tw = text_w(label)
    cx = (x1 + x2) // 2
    v.rect(cx - tw // 2 - 3, DOOR_TOP - 24, cx - tw // 2 + tw + 2, DOOR_TOP - 16, BLACK)
    v.rect(cx - tw // 2 - 2, DOOR_TOP - 23, cx - tw // 2 + tw + 1, DOOR_TOP - 17, BROWN)
    text(v, cx - tw // 2, DOOR_TOP - 22, label, YELLOW)


def doorway(v, dx1, dx2, top):
    """Looking through an open door into the next corridor: light, a floor."""
    v.rect(dx1, top, dx2, WALL_B - 1, LGREY)
    v.rect(dx1, top, dx2, top + 5, DGREY)
    v.rect(dx1 + 3, top + 2, dx2 - 3, top + 3, YELLOW)
    v.rect(dx1, WALL_B - 12, dx2, WALL_B - 1, DGREY)
    v.line(dx1, WALL_B - 1, dx1 + 4, WALL_B - 12, BLACK)
    v.line(dx2, WALL_B - 1, dx2 - 4, WALL_B - 12, BLACK)
    v.vline(dx1 + 4, top + 6, WALL_B - 12, BROWN)
    v.vline(dx2 - 4, top + 6, WALL_B - 12, BROWN)


def double_leaves(v, dx1, dx2, top, gap=0):
    mid = (dx1 + dx2) // 2
    for a, b in ((dx1, mid - gap // 2), (mid + 1 + (gap + 1) // 2, dx2)):
        if b < a:
            continue
        v.rect(a, top, b, WALL_B - 1, LGREY)
        v.vline(a, top, WALL_B - 1, WHITE)
        v.vline(b, top, WALL_B - 1, BLACK)
        v.rect(a + 1, 82, b - 1, 87, BROWN)
        v.hline(a + 1, b - 1, 82, YELLOW)
    if gap:
        v.rect(mid - gap // 2 + 1, top, mid + (gap + 1) // 2, WALL_B - 1, BLACK)


def corridor_pri(p):
    for y in range(WALL_B + 1, 168):
        p.pri.hline(0, 159, y, band(y))
    p.pri.hline(0, 159, WALL_B + 4, 0)     # the wall: Stanley's feet stay below
    p.pri.hline(0, 159, 165, 0)            # the front


def corridor(bays, st, seed):
    """bays: five tuples ('window'|'door'|'cabinet'|'double'|'doorway', ...)."""
    rnd = random.Random(seed)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, st["wall"])
    ceiling(v, st)
    floor(v, st)
    for (x1, x2), bay in zip(BAYS, bays):
        wall_bay(v, x1, x2, st)
        kind = bay[0]
        if kind == "window":
            window(v, x1, x2, rnd, st)
        elif kind == "door":
            door(v, x1, x2, bay[1], bay[2], st, leaves=bay[3] if len(bay) > 3 else True)
        elif kind == "cabinet":
            cabinet(v, x1 + 1, x2 - 1, rnd)
        elif kind == "double":
            double_door(v, x1, x2, bay[1], open_=bay[2])
    for x in PILLARS:
        pillar(v, x, st)
    for (x1, x2), bay in zip(BAYS, bays):
        if bay[0] == "door":
            door_sign(v, x1, x2, bay[2], st)
        if bay[0] == "double":
            double_label(v, x1, x2, bay[1])
    corridor_pri(p)
    return p


def deck_e():
    """Room 6: the airlock door E-908 (left), SNORBAX E-910, a window,
    BLISTERVALE E-912, the jammed double door to deck F (right). The double
    door's leaves and the bot wedged in them are objects (views 9, 8)."""
    p = corridor([("door", "E-908", "AIRLOCK"),
                  ("door", "E-910", "SNORBAX"),
                  ("window",),
                  ("door", "E-912", "BLISTER/VALE"),
                  ("double", "DECK F", True)], E_STYLE, 606)
    v = p.vis
    # broken couriers lying about (the one with the tag is in the middle)
    stamp_bot(p, 104, 160, 2)
    stamp_bot(p, 76, 128, 1)                 # COURIER 4471, the tag round its neck
    p.vis.rect(78, 126, 80, 127, YELLOW)
    stamp_bot(p, 18, 150, 3)
    # letters scattered on the floor
    rnd = random.Random(66)
    for _ in range(9):
        x, y = rnd.randrange(4, 154), rnd.randrange(124, 162)
        if v.a[y, x] in (LGREY, WHITE, DGREY):
            v.rect(x, y, x + 2, y + 1, WHITE)
            v.px(x + 1, y + 1, LGREY)
    corridor_pri_fix(p)
    return p


def corridor_pri_fix(p):
    p.pri.hline(0, 159, WALL_B + 4, 0)
    p.pri.hline(0, 159, 165, 0)


def deck_f():
    """Room 9: back through the double door (left), cabinets, PLOXX F-214,
    cabinets, GIBBONIA F-219 at the end."""
    p = corridor([("double", "DECK E", True),
                  ("cabinet",),
                  ("door", "F-214", "PLOXX"),
                  ("door", "F-217", "^CONTROL"),
                  ("door", "F-219", "GIBBONIA")], F_STYLE, 909)
    stamp_bot(p, 60, 140, 0)
    stamp_bot(p, 88, 160, 2)
    stamp_bot(p, 140, 156, 1)
    corridor_pri_fix(p)
    return p


# ---------------------------------------------------------------------------
# the airlock (room 5)
# ---------------------------------------------------------------------------

AIR_DOOR = (128, 154)          # bay of the inner door
PANEL_X, PANEL_Y = 113, 96     # the broken panel (object, bottom-left)


def airlock():
    rnd = random.Random(505)
    p = Picture()
    v = p.vis
    st = E_STYLE
    v.rect(0, 0, 159, 167, WHITE)
    ceiling(v, st)
    floor(v, st)
    for x1, x2 in ((6, 31), (38, 63), (70, 95), (102, 127)):
        wall_bay(v, x1, x2, st)
    wall_bay(v, *AIR_DOOR, st)
    # the outer hatch on the left: round, hazard ring, open to the tube
    cx, cy = 22, 84
    v.ellipse(cx, cy, 15, 28, BLACK)
    hazard_ellipse(v, cx, cy, 14, 27)
    v.ellipse(cx, cy, 10, 21, BLACK)
    v.ellipse(cx, cy, 9, 20, DGREY)
    for i, (rx, ry) in enumerate(((8, 18), (6, 14), (5, 11), (4, 8), (3, 6))):
        v.ellipse(cx + i, cy, rx, ry, BROWN if i % 2 == 0 else DGREY)  # the tube's rings
    v.ellipse(cx + 5, cy, 2, 4, BLACK)
    v.px(cx + 5, cy - 1, LGREY)                       # the Rust in Peace's hatch light
    v.rect(cx - 16, cy - 2, cx - 14, cy + 2, DGREY)    # a hinge
    # the house colours: red band, yellow letters, the winged envelope
    v.rect(6, 31, 117, 41, RED)
    v.hline(6, 117, 31, LRED)
    v.hline(6, 117, 42, BLACK)
    text(v, 12, 34, "GALACTIC POSTAL SERVICE", YELLOW)
    ex, ey = 78, 48
    v.rect(ex, ey, ex + 10, ey + 6, YELLOW)
    v.frame(ex, ey, ex + 10, ey + 6, RED)
    v.line(ex, ey, ex + 5, ey + 3, RED)
    v.line(ex + 10, ey, ex + 5, ey + 3, RED)
    for i in range(3):
        v.hline(ex - 5 + i, ex - 1, ey + 1 + i * 2, RED)
        v.hline(ex + 11, ex + 15 - i, ey + 1 + i * 2, RED)
    # a notice: THANK YOU FOR CHOOSING G.P.S.
    v.rect(50, 62, 110, 76, DGREY)
    v.frame(49, 61, 111, 77, BLACK)
    text(v, 53, 64, "AIRLOCK 3", LCYAN)
    text(v, 53, 70, "MIND THE GAP", WHITE)
    # the inner door: frame here, the leaves are view 6
    x1, x2 = AIR_DOOR
    hazard(v, x1 + 2, DOOR_TOP - 3, x2 - 2, WALL_B - 1)
    v.frame(x1 + 1, DOOR_TOP - 4, x2 - 1, WALL_B, BLACK)
    doorway(v, x1 + 5, x2 - 5, DOOR_TOP)
    v.rect(x1 + 2, DOOR_TOP - 10, x2 - 2, DOOR_TOP - 5, BLACK)
    text(v, x1 + 3, DOOR_TOP - 10, "DECK E", LCYAN)
    # the panel's hole in the wall (the panel itself is view 7)
    v.rect(PANEL_X - 1, PANEL_Y - 17, PANEL_X + 11, PANEL_Y + 1, BLACK)
    # parcels piled by the wall, a mail sack
    parcels(v, rnd, 40, 104, 70, WALL_B + 2)
    v.ellipse(96, 112, 6, 7, BLACK)
    v.ellipse(96, 112, 5, 6, LGREY)
    v.rect(94, 104, 98, 105, BROWN)
    text(v, 93, 111, "GPS", DGREY)
    pillar(v, 122, st)
    pillar(v, 155, st)
    for y in range(WALL_B + 1, 168):
        p.pri.hline(0, 159, y, band(y))
    # the broken courier by the hatch, still holding out its card
    stamp_bot(p, 40, 136, 0, env=False)
    v.rect(51, 128, 55, 131, WHITE)                    # SORRY WE MISSED YOU
    v.frame(51, 128, 55, 131, LRED)
    p.pri.hline(0, 159, WALL_B + 4, 0)
    p.pri.vline(42, WALL_B + 4, 165, 0)                # the hatch side
    p.pri.hline(0, 159, 165, 0)
    p.pri.vline(159, WALL_B + 4, 165, 0)
    return p


def hazard_ellipse(v, cx, cy, rx, ry):
    for y in range(cy - ry, cy + ry + 1):
        dy = (y - cy) / ry
        dx = rx * max(0, 1 - dy * dy) ** 0.5
        for x in range(round(cx - dx), round(cx + dx) + 1):
            v.px(x, y, BLACK if ((x * 2 + y) // 4) % 2 else YELLOW)


def parcels(v, rnd, x1, x2, ytop, ybot):
    """A heap of brown parcels with string, a few letters on top."""
    x = x1
    while x < x2:
        w, h = rnd.choice(((7, 5), (9, 6), (6, 4), (8, 7)))
        y = ybot - h
        for k in range(rnd.choice((1, 2, 2, 3))):
            if y - h < ytop:
                break
            c = rnd.choice((BROWN, BROWN, YELLOW, LGREY))
            v.rect(x, y - h, x + w, y, BLACK)
            v.rect(x + 1, y - h + 1, x + w - 1, y - 1, c)
            v.vline(x + w // 2, y - h + 1, y - 1, WHITE if c != LGREY else DGREY)
            v.hline(x + 1, x + w - 1, y - h // 2, WHITE if c != LGREY else DGREY)
            y -= h + 1
        x += w + rnd.choice((0, 1, 2))


# ---------------------------------------------------------------------------
# a mail room: one planet each
# ---------------------------------------------------------------------------

ROOMS = {
    7: ("SNORBAX", GREEN, LGREEN),
    8: ("BLISTERVALE", BROWN, YELLOW),
    10: ("PLOXX", RED, LRED),
    11: ("GIBBONIA", MAGENTA, LMAGENTA),
}


GUIDE = (60, 44, 100, 106)        # the courier's guide on the back wall


def inhabitant(v, room, cx, base):
    """The typical inhabitant on a mail room's courier's guide."""
    if room == 7:                     # a Snorbaxian: very ordinary, like Stanley
        import stanley
        cm = dict(stanley.UNIFORM, g=BLUE, p=BLUE, P=LBLUE)
        v.sprite(cx - 5, base - len(stanley.FRONT) + 1, stanley.FRONT, cm)
        v.rect(cx + 6, base - 16, cx + 8, base - 13, WHITE)   # with a coffee
        v.px(cx + 9, base - 15, WHITE)
    elif room == 11:                  # a Gibbonian: Plum's very likeness
        import plum
        f = plum.front_frame("stand")
        v.sprite(cx - 5, base - len(f) + 1, f, plum.CMAP)
    elif room == 8:                   # a Blistervaler (round 23: head, body, webbed feet)
        import flight3
        flight3.frog(v, cx, base, 0)
    else:                             # a Ploxxian: four hands, one eye
        v.ellipse(cx, base - 9, 6, 10, BLACK)
        v.ellipse(cx, base - 9, 5, 9, RED)
        v.vline(cx, base - 24, base - 19, BLACK)              # eye stalk
        v.ellipse(cx, base - 26, 2, 3, BLACK)
        v.rect(cx - 1, base - 27, cx + 1, base - 25, WHITE)
        v.px(cx, base - 26, BLACK)
        for k, y in ((0, base - 14), (1, base - 9)):
            v.line(cx - 6, y, cx - 10, y - 3 + k * 5, BLACK)
            v.line(cx + 6, y, cx + 10, y - 3 + k * 5, BLACK)
            v.px(cx - 11, y - 3 + k * 5, LRED)
            v.px(cx + 11, y - 3 + k * 5, LRED)
        v.hline(cx - 4, cx + 4, base - 6, BLACK)              # a sly grin
        v.vline(cx - 3, base, base, BLACK)
        v.vline(cx + 3, base, base, BLACK)


def guide(v, room, dark, light):
    """A framed COURIER'S GUIDE: who lives there, so the couriers know they
    are on the right planet."""
    x1, y1, x2, y2 = GUIDE
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    v.rect(x1, y1, x2, y2, WHITE)
    v.rect(x1, y1, x2, y1 + 8, dark)
    tw = text_w("GUIDE")
    text(v, (x1 + x2) // 2 - tw // 2 + 1, y1 + 2, "GUIDE", WHITE)
    v.rect(x1 + 3, y1 + 11, x2 - 3, y1 + 46, BLACK)
    v.rect(x1 + 4, y1 + 12, x2 - 4, y1 + 45, LCYAN)
    v.rect(x1 + 4, y1 + 40, x2 - 4, y1 + 45, light)          # the ground
    inhabitant(v, room, (x1 + x2) // 2, y1 + 43)
    for k, w in enumerate((30, 26, 22)):                     # the small print
        v.hline(x1 + 5, x1 + 5 + w, y1 + 50 + k * 3, DGREY)


def mailroom(room):
    name, dark, light = ROOMS[room]
    rnd = random.Random(room * 77)
    p = Picture()
    v = p.vis
    st = E_STYLE
    v.rect(0, 0, 159, 167, WHITE)
    ceiling(v, st)
    # the back wall: pigeonholes from wall to wall
    top, bot = 44, 112
    v.rect(0, CEIL_B + 1, 159, WALL_B, LGREY)
    v.rect(6, top, 153, bot, BLACK)
    for y in range(top + 1, bot - 6, 8):
        for x in range(7, 146, 10):
            v.rect(x, y, x + 8, y + 6, DGREY)
            r = rnd.random()
            if room == 11:                                 # all delivered
                r = 0.95
            if r < 0.6:                                    # stuffed with letters
                v.rect(x + 1, y + 2, x + 7, y + 6, WHITE)
                v.hline(x + 1, x + 7, y + 4, LGREY)
            elif r < 0.8:                                  # a small parcel
                v.rect(x + 2, y + 3, x + 6, y + 6, BROWN)
                v.vline(x + 4, y + 3, y + 6, YELLOW)
    for x in range(6, 154, 10):
        v.vline(x, top, bot, BLACK)
    guide(v, room, dark, light)
    # the planet's name on a big sign, in its colours
    tw = text_w(name)
    v.rect(80 - tw // 2 - 5, 30, 80 + tw // 2 + 5, 40, BLACK)
    v.rect(80 - tw // 2 - 4, 31, 80 + tw // 2 + 4, 39, dark)
    v.hline(80 - tw // 2 - 4, 80 + tw // 2 + 4, 31, light)
    text(v, 80 - tw // 2, 33, name, WHITE)
    # a little globe on each side of the sign
    for gx in (80 - tw // 2 - 12, 80 + tw // 2 + 12):
        v.ellipse(gx, 35, 3, 5, BLACK)
        v.ellipse(gx, 35, 2, 4, light)
        v.hline(gx - 2, gx + 2, 35, dark)
    # the floor
    v.rect(0, WALL_B + 1, 159, 167, LGREY)
    v.hline(0, 159, WALL_B, BLACK)
    for x in range(-40, 200, 20):
        v.line(round(80 + (x - 80) * 0.5), WALL_B, x, 167, DGREY)
    for y in (128, 146):
        v.hline(0, 159, y, DGREY)
    for y in range(WALL_B + 1, 168):
        p.pri.hline(0, 159, y, band(y))
    # heaps of parcels and sacks left and right: solid
    heap(p, rnd, 0, 34, 140, dark, light)
    heap(p, rnd, 126, 159, 140, dark, light)
    heap(p, rnd, 20, 52, 122, dark, light)
    heap(p, rnd, 112, 140, 122, dark, light)
    if room == 8:                     # SUPERVISOR 1, buried in postcards
        stamp_bot(p, 58, 150, 1, env=False)
        v.rect(61, 129, 69, 131, RED)            # its peaked cap
        v.hline(59, 71, 132, BLACK)
        v.px(65, 128, LRED)
        v.rect(66, 146, 67, 147, LRED)           # the red tag
        for x, y in ((54, 148), (58, 151), (70, 150), (75, 149), (52, 151),
                     (63, 151), (72, 152)):
            v.rect(x, y, x + 3, y + 1, WHITE)    # postcards on top of it
            v.px(x + 1, y + 1, YELLOW)
    p.pri.hline(0, 159, WALL_B + 4, 0)
    return p


def heap(p, rnd, x1, x2, base, dark, light):
    """Sacks and parcels piled up, standing on row `base`."""
    lay = Layer(255)
    x = x1
    while x < x2 - 4:
        if rnd.random() < 0.45:                            # a mail sack
            w = 8
            c = x + 4
            lay.poly([(c - 2, base - 14), (c + 2, base - 14), (c + 5, base - 6),
                      (c + 4, base), (c - 4, base), (c - 5, base - 6)], BLACK)
            lay.poly([(c - 1, base - 13), (c + 1, base - 13), (c + 4, base - 6),
                      (c + 3, base - 1), (c - 3, base - 1), (c - 4, base - 6)], LGREY)
            lay.hline(c - 1, c + 1, base - 15, dark)       # tied at the neck
            lay.px(c, base - 16, dark)
            text(lay, c - 3, base - 8, "GPS", DGREY)
        else:
            w, h = rnd.choice(((7, 5), (9, 6), (6, 4)))
            y = base
            for k in range(rnd.choice((1, 2, 3))):
                c = rnd.choice((BROWN, BROWN, YELLOW, dark))
                lay.rect(x, y - h, x + w, y, BLACK)
                lay.rect(x + 1, y - h + 1, x + w - 1, y - 1, c)
                lay.vline(x + w // 2, y - h + 1, y - 1, WHITE)
                y -= h + 1
        x += w + 1
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    p.pri.a[m] = band(base)
    p.pri.rect(x1 + 1, base - 3, x2 - 1, base, 0)


# ---------------------------------------------------------------------------
# views
# ---------------------------------------------------------------------------

def view_air_door():
    """View 6: the inner door's leaves, closed -> open (4 cels)."""
    x1, x2 = AIR_DOOR
    dx1, dx2 = x1 + 5, x2 - 5
    w, h = dx2 - dx1 + 1, WALL_B - DOOR_TOP
    cels = []
    for k in range(5):
        def draw(l, k=k):
            l.rect(0, 0, w - 1, h - 1, 255)
            mid = w // 2
            lw = max(1, mid - k * 3)
            l.rect(0, 0, lw - 1, h - 1, LGREY)
            l.rect(w - lw, 0, w - 1, h - 1, LGREY)
            l.vline(lw - 1, 0, h - 1, BLACK)
            l.vline(w - lw, 0, h - 1, BLACK)
            l.rect(0, 84 - DOOR_TOP, lw - 2, 91 - DOOR_TOP, BROWN)
            l.rect(w - lw + 1, 84 - DOOR_TOP, w - 1, 91 - DOOR_TOP, BROWN)
            if k == 0:
                text(l, mid - text_w("E-908") // 2 + 1, 86 - DOOR_TOP, "E-908", BLACK)
        cels.append(layer_cel(draw, w, h))
    return build_view([cels], "Inner door")


def view_panel():
    """View 7: the broken panel: 0 shut (cracked, OUT OF ORDER), 1 open with
    five loose wires, 2 red and yellow twisted together."""
    w, h = 11, 17
    wires = (RED, BLUE, YELLOW, GREEN, WHITE)

    def box(l):
        l.rect(0, 0, w - 1, h - 1, BLACK)
        l.rect(1, 1, w - 2, h - 2, DGREY)

    def shut(l):
        box(l)
        l.rect(1, 1, w - 2, h - 2, LGREY)
        l.line(2, 3, 6, 9, BLACK)                     # a crack (a kick)
        l.line(6, 9, 5, 13, BLACK)
        l.rect(3, 11, 8, 13, YELLOW)                  # OUT OF ORDER
        l.hline(4, 7, 12, BLACK)
        l.px(9, 2, DGREY)                             # only one screw left
        l.px(1, h - 3, BLACK)

    def open_(l, joined=False):
        box(l)
        l.rect(2, 2, w - 3, 4, BLACK)                 # the terminal strip, torn out
        for i, c in enumerate(wires):
            x = 1 + i * 2
            if joined and c in (RED, YELLOW):
                continue
            l.vline(x, 3, 10 + (i % 2) * 2, c)
            l.px(x + (1 if i % 2 else -1) if 0 < x < w - 1 else x, 11 + (i % 2) * 2, c)
        if joined:
            l.line(1, 3, 3, 9, RED)                   # red and yellow, twisted
            l.line(5, 3, 3, 9, YELLOW)
            l.px(3, 10, RED)
            l.px(3, 11, YELLOW)
            l.px(4, 10, WHITE)
        l.rect(2, h - 4, w - 3, h - 3, BLACK)
    cels = [layer_cel(shut, w, h), layer_cel(open_, w, h),
            layer_cel(lambda l: open_(l, True), w, h)]
    return build_view([cels], "Panel")


def view_double_door():
    """View 9 (room 6): the double door to deck F: 0 the leaves banging on
    the wedged postbot (two cels: shut on it / a little open), 1 wide open."""
    x1, x2 = BAYS[4]
    dx1, dx2 = x1 + 5, x2 - 5
    top = DOOR_TOP - 8
    w, h = dx2 - dx1 + 1, WALL_B - top
    cels = []
    for gap in (3, 6):
        def draw(l, gap=gap):
            double_leaves(l, 0, w - 1, 0 - (WALL_B - h - top) + 0, gap)
        lay = Layer(255)
        double_leaves(lay, 0, w - 1, 0, gap)
        # double_leaves draws down to WALL_B - 1; crop the top h rows
        a = lay.a[0:h, 0:w]
        c = Cel.__new__(Cel)
        c.pix = [[None if q == 255 else int(q) for q in row] for row in a]
        c.w, c.h = w, h
        cels.append(c)
    lay = Layer(255)
    doorway(lay, 0, w - 1, 0)
    a = lay.a[0:h, 0:w]
    c = Cel.__new__(Cel)
    c.pix = [[None if q == 255 else int(q) for q in row] for row in a]
    c.w, c.h = w, h
    return build_view([cels, [c]], "Double door")


def view_sparks():
    """View 10: sparks from the wires (3 cels) and a bigger flash."""
    def spark(l, k):
        pts = [((3, 0), (3, 6)), ((0, 3), (6, 3)), ((1, 1), (5, 5)), ((5, 1), (1, 5))]
        for i, (a, b) in enumerate(pts):
            if (i + k) % 3 != 2:
                l.line(*a, *b, YELLOW if i % 2 else WHITE)
        l.px(3, 3, WHITE)
    cels = [layer_cel(lambda l, k=k: spark(l, k), 7, 7) for k in range(3)]
    return build_view([cels], "Sparks")


# ---------------------------------------------------------------------------
# the control room (room 12), behind F-217 on deck F
# ---------------------------------------------------------------------------

SCREEN = (56, 44, 102, 68)        # the big screen (view 12 loops 0-2 on it)
SLOT = (72, 98)                   # the service hatch on the console (open: loop 3)
RACK = (6, 46)                    # the charging rack, x range


def control_room():
    """The ship's control room: red emergency light, the main console with
    its big screen (an object), the service hatch over the power relay
    (a meteorite the size of a coffee bean came through the ceiling and
    the hatch and stuck in the relay),
    a charging rack with three flat postbots on the left, the route chart
    on the right. Exit: the bottom edge."""
    rnd = random.Random(1212)
    p = Picture()
    v = p.vis
    st = dict(E_STYLE, slot=LRED, slot2=RED, wall=LGREY, shade=DGREY)
    v.rect(0, 0, 159, 167, LGREY)
    ceiling(v, st)
    v.rect(0, CEIL_B + 1, 159, WALL_B, DGREY)
    for x in range(0, 160, 20):
        v.vline(x, CEIL_B + 1, WALL_B, BLACK)
    v.hline(0, 159, CEIL_B + 10, BLACK)
    # the floor
    v.rect(0, WALL_B + 1, 159, 167, LGREY)
    v.hline(0, 159, WALL_B, BLACK)
    for x in range(-40, 200, 20):
        v.line(round(80 + (x - 80) * 0.5), WALL_B, x, 167, DGREY)
    for y in (128, 146):
        v.hline(0, 159, y, DGREY)
    for y in range(WALL_B + 1, 168):
        p.pri.hline(0, 159, y, band(y))
    # the charging rack: three alcoves, a flat postbot in each
    x1, x2 = RACK
    v.rect(x1, 50, x2, WALL_B, BLACK)
    v.rect(x1 + 1, 51, x2 - 1, WALL_B - 1, BLUE)
    for i in range(3):
        ax = x1 + 2 + i * 13
        v.rect(ax, 58, ax + 10, WALL_B - 2, BLACK)
        v.rect(ax + 4, 54, ax + 6, 56, DGREY)              # its lamp (dark)
    text(v, x1 + 3, 44, "CHARGE", YELLOW)
    lay = Layer(255)
    for i in range(3):
        postbot(lay, x1 + 1 + i * 13, WALL_B - 2, 0, env=False)
    m = lay.a != 255
    v.a[m] = lay.a[m]
    # the route chart on the right
    cx1, cy1, cx2, cy2 = 114, 40, 154, 104
    v.rect(cx1 - 1, cy1 - 1, cx2 + 1, cy2 + 1, BLACK)
    v.rect(cx1, cy1, cx2, cy2, BLUE)
    stars(v, rnd, cx1 + 1, cy1 + 8, cx2 - 1, cy2 - 1, 22)
    text(v, cx1 + 4, cy1 + 2, "ROUTE 9", YELLOW)
    pts = [(cx1 + 5, cy2 - 6), (cx1 + 14, cy2 - 20), (cx1 + 10, cy1 + 34),
           (cx1 + 24, cy1 + 24), (cx1 + 33, cy1 + 14)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = max(abs(bx - ax), abs(by - ay))
        for k in range(0, n, 3):
            v.px(ax + (bx - ax) * k // n, ay + (by - ay) * k // n, YELLOW)
    for ax, ay in pts:
        v.rect(ax - 1, ay, ax + 1, ay + 1, LRED)
    v.ellipse(pts[-1][0], pts[-1][1], 2, 3, LMAGENTA)      # the last stop
    # the main console: a desk under the big screen
    sx1, sy1, sx2, sy2 = SCREEN
    v.rect(sx1 - 3, sy1 - 3, sx2 + 3, sy2 + 3, BLACK)
    v.rect(sx1 - 2, sy1 - 2, sx2 + 2, sy2 + 2, LGREY)
    v.rect(sx1, sy1, sx2, sy2, BLACK)
    v.rect(sx1 + 20, sy2 + 3, sx1 + 26, 84, BLACK)          # its stalk
    v.poly([(46, 92), (52, 84), (108, 84), (114, 92)], LGREY)   # the desk top
    v.line(46, 92, 52, 84, BLACK)
    v.line(114, 92, 108, 84, BLACK)
    v.hline(52, 108, 84, BLACK)
    v.rect(46, 92, 114, WALL_B, BLACK)
    v.rect(47, 93, 113, WALL_B - 1, LGREY)
    v.rect(48, 100, 112, WALL_B - 2, DGREY)
    for i, c in enumerate((LRED, YELLOW, LGREEN, LRED, LCYAN, YELLOW, LRED)):
        v.rect(55 + i * 8, 87, 57 + i * 8, 88, c)            # buttons
    v.rect(56, 89, 70, 91, BLACK)                            # a keyboard
    for x in range(57, 70, 2):
        v.px(x, 90, LGREY)
    # the service hatch over the power relay, with a little scorched hole
    hx, hy = SLOT
    v.rect(hx - 1, hy - 1, hx + 17, hy + 12, BLACK)
    v.rect(hx, hy, hx + 16, hy + 11, LGREY)
    v.hline(hx, hx + 16, hy, WHITE)
    for bx, by in ((hx + 1, hy + 1), (hx + 15, hy + 1), (hx + 1, hy + 10), (hx + 15, hy + 10)):
        v.px(bx, by, DGREY)                                  # screws
    text(v, hx + 3, hy + 3, "PWR", RED)
    v.rect(hx + 10, hy + 8, hx + 12, hy + 9, BROWN)          # scorch
    v.px(hx + 11, hy + 8, BLACK)                             # the hole
    v.px(hx + 9, hy + 9, BROWN)
    # ... and the same little hole in the ceiling above it
    v.rect(78, CEIL_B - 3, 80, CEIL_B - 2, BLACK)
    v.px(77, CEIL_B - 4, DGREY)
    v.px(81, CEIL_B - 1, DGREY)
    v.rect(96, 89, 104, 91, BLACK)                           # the data port
    v.px(97, 90, LGREEN)
    text(v, 92, 94, "DATA", LCYAN)
    # the console and the rack are solid
    p.pri.a[CEIL_B + 1:WALL_B + 1, :] = 4
    p.pri.hline(0, 159, WALL_B + 4, 0)
    return p


def view_screen():
    """View 12: 0 POWER FAULT / WAITING FOR COURIERS (2 cels), 1 RELAY
    CLEAR, 2 ALL SYSTEMS GO / NEXT STOP BLISTERVALE (2 cels), 3 the service
    hatch open (0 with the meteorite in the relay, 1 without), 4 the rack's
    lamps lit."""
    sx1, sy1, sx2, sy2 = SCREEN
    w, h = sx2 - sx1 + 1, sy2 - sy1 + 1

    def screen(lines, c):
        def d(l):
            l.rect(0, 0, w - 1, h - 1, BLACK)
            for i, t in enumerate(lines):
                text(l, (w - text_w(t)) // 2, 4 + i * 8, t, c)
        return layer_cel(d, w, h)
    loop0 = [screen(["POWER FAULT", "NO CHARGE"], LRED), screen(["WAITING FOR", "COURIERS"], LRED)]
    loop1 = [screen(["RELAY", "CLEAR"], YELLOW)]
    loop2 = [screen(["ALL SYSTEMS", "GO"], LGREEN), screen(["NEXT STOP", "BLISTERVALE"], LGREEN)]

    def hatch(l, bean):
        l.rect(0, 0, 16, 11, BLACK)                          # the open hole
        l.rect(2, 2, 14, 9, DGREY)
        l.rect(4, 4, 12, 7, BROWN)                           # the relay, burnt
        l.hline(4, 12, 4, RED)
        l.vline(8, 2, 3, YELLOW)
        if bean:                                             # a meteorite the
            l.rect(7, 5, 9, 6, BLACK)                        # size of a bean
            l.px(8, 5, LGREY)
            l.px(10, 5, YELLOW)
    loop3 = [layer_cel(lambda l: hatch(l, True), 17, 12),
             layer_cel(lambda l: hatch(l, False), 17, 12)]

    def lamps(l):
        for i in range(3):
            l.rect(i * 13, 0, i * 13 + 2, 2, LGREEN)
    loop4 = [layer_cel(lamps, 29, 3)]
    return build_view([loop0, loop1, loop2, loop3, loop4], "Control screen")


def flybot(v, x, y, k=0, env=False):
    """COURIER 4471 awake and flying: lit eyes, a cyan glow underneath."""
    cx, cy = x + 6, y - 18
    _bottom(v, cx, cy + 9)
    v.ellipse(cx, cy, 5, 9, BLACK)
    v.ellipse(cx, cy, 4, 8, BLUE)
    v.vline(cx - 3, cy - 4, cy - 2, LBLUE)
    v.hline(cx - 2, cx - 1, cy - 6, LBLUE)
    v.rect(cx - 3, cy - 2, cx - 1, cy + 1, WHITE)          # big eye
    v.vline(cx - 1, cy - 1, cy, BLACK)
    v.rect(cx + 1, cy - 1, cx + 2, cy + 1, WHITE)          # small eye
    v.px(cx + 2, cy, BLACK)
    v.vline(cx, cy - 12, cy - 9, DGREY)                    # antenna, lit
    v.px(cx, cy - 13, LRED if k == 0 else YELLOW)
    v.line(cx - 5, cy + 2, cx - 8, cy + 6 - k, DGREY)       # arms out
    v.line(cx + 5, cy + 2, cx + 8, cy + 6 - k, DGREY)
    if env:
        _envelope(v, cx + 6, cy + 4 - k)
    g = 3 if k == 0 else 2                                 # the thruster glow
    for i in range(g):
        v.hline(cx - 2 + i, cx + 2 - i, cy + 14 + i, LCYAN if i < g - 1 else CYAN)


def view_flybot():
    """View 11: COURIER 4471 flying: 0 hovering (2 cels), 1 with a letter."""
    loops = []
    for env in (False, True):
        loops.append([layer_cel(lambda l, k=k, e=env: flybot(l, 6, 32, k, e), 26, 32)
                      for k in (0, 1)])
    return build_view(loops, "Courier 4471")


def build(out_dir, preview_dir=None):
    pics = {}                  # 5-12: art/decks.py (v0.5, v0.6)
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    views = {7: view_panel(), 8: view_postbots(),
             9: view_double_door(), 10: view_sparks(), 11: view_flybot(),
             12: view_screen()}
    for n, data in views.items():
        with open(f"{out_dir}/view/{n}.agiview", "wb") as f:
            f.write(data)
