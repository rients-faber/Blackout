"""GGW 3 v0.5 (round 6): the RETURN TO SENDER as a cut-away ship, two decks
per screen, after the author's references (a cut-away with storeys and a
lift in the middle; a modern corridor in cream and orange with octagonal
frames; a cream double door between orange blocks) and, for the mail
rooms, his own mock-up (a small octagonal room in the dark) in the colours
of his teal reference, with black pipes and cables in the foreground.

Pics: 6 the stern (stop on the left), 7 the middle (the lift), 9 the bow
(stop on the right); 8 BLISTERVALE, 10 PLOXX, 11 GIBBONIA.
Views: 13 the lift doors, 14 the shutter with the wedged postbot,
15 small things (0 the crowbar on the tool wall, 1 COURIER 4471's tag).

Layout of a deck screen (160 x 168):
  y 0..7      space with stars
  y 8..11     the hull's top plating
  y 12..70    deck 1 (upper): ceiling 12..19 with a chamfer, wall 20..61,
              floor 62..70 (Stanley walks with his feet on y 64..69)
  y 71..90    the deck slab between: plating, pipes, an orange stripe
  y 91..149   deck 2 (lower): ceiling 91..98, wall 99..140, floor 141..149
              (feet on y 143..148)
  y 150..153  the hull's belly plating
  y 154..167  space
Each deck is a third of the screen: low ceilings, cosy walkways.
"""

import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]

from agi import *                                   # noqa: E402
from postship import text                           # noqa: E402

DECK1, DECK2 = 12, 91          # ceiling tops
DECK_H = 59                    # ceiling top .. floor bottom
CEIL, CHAMFER = 6, 2           # ceiling depth, chamfer rows
FLOOR = 9                      # floor depth


def wall_top(d):
    return d + CEIL + CHAMFER


def floor_top(d):
    return d + DECK_H - FLOOR


def floor_bot(d):
    return d + DECK_H - 1


def text_w(s):
    return len(s) * 4 - 1


# ---------------------------------------------------------------------------

def space(v, rnd):
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(40):
        y = rnd.choice((rnd.randrange(0, 8), rnd.randrange(155, 168)))
        v.px(rnd.randrange(160), y, rnd.choice((WHITE, LGREY, DGREY)))


def hull(v):
    """The plating above, between and below the decks."""
    for y1, y2 in ((8, 11), (71, 90), (150, 153)):
        v.rect(0, y1, 159, y2, DGREY)
        v.hline(0, 159, y1, LGREY)
        v.hline(0, 159, y2, BLACK)
    # the slab between: a pipe, a orange service stripe, rivets
    v.rect(0, 75, 159, 77, LGREY)                   # a pipe
    v.hline(0, 159, 77, BLACK)
    for x in range(10, 160, 40):
        v.rect(x, 74, x + 2, 78, BROWN)             # its clamps
    v.rect(0, 82, 159, 84, BROWN)                   # orange stripe
    v.hline(0, 159, 82, YELLOW)
    for x in range(4, 160, 8):
        v.px(x, 88, BLACK)
    import decks3
    if decks3.ON:
        decks3.dress_hull(v)


def deck(v, d, rnd):
    """Ceiling, chamfer, cream wall, dark floor of the deck whose ceiling
    starts at row d."""
    wt, ft, fb = wall_top(d), floor_top(d), floor_bot(d)
    v.rect(0, d, 159, d + CEIL - 1, LGREY)          # the low ceiling
    for x in range(6, 160, 26):                     # light panels
        v.rect(x, d + 2, x + 11, d + 3, WHITE)
        v.hline(x, x + 11, d + 4, DGREY)
    v.hline(0, 159, d + CEIL, DGREY)                # the chamfer: a slanted
    v.hline(0, 159, d + CEIL + 1, LGREY)            # panel between ceiling
    for x in range(0, 160, 3):                      # and wall
        v.px(x, d + CEIL + 1, DGREY)
        v.px(x + 1, d + CEIL, LGREY)
    v.rect(0, wt, 159, ft - 1, WHITE)               # cream wall
    for x in range(0, 160, 20):
        v.vline(x, wt + 1, ft - 6, LGREY)           # panel seams
    v.hline(0, 159, wt + 16, LGREY)
    v.rect(0, ft - 5, 159, ft - 1, LGREY)           # skirting with vents
    for x in range(3, 160, 6):
        v.hline(x, x + 2, ft - 3, DGREY)
    v.rect(0, ft, 159, fb, DGREY)                   # the floor
    v.hline(0, 159, ft, BLACK)
    v.hline(0, 159, ft + 4, LGREY)
    for x in range(8, 160, 16):
        v.px(x, ft + 2, LGREY)
        v.px(x + 8, ft + 6, LGREY)
    import decks3
    if decks3.ON:
        decks3.dress_deck(v, d)


def frame(v, x, d):
    """An orange octagonal frame round the corridor, 4 wide, with its
    slanted corner at the ceiling."""
    wt, ft = wall_top(d), floor_top(d)
    top = d + CEIL
    v.rect(x, top + 6, x + 3, ft, BROWN)
    v.vline(x + 3, top + 6, ft, YELLOW)
    v.vline(x, top + 6, ft, BLACK)
    for k in range(7):                              # the slanted corners
        v.hline(x + k, x + 4 + k, top + 6 - k, BROWN)
        v.px(x + 4 + k, top + 6 - k, YELLOW)
        v.px(x + k, top + 6 - k, BLACK)
    v.rect(x + 1, ft - 12, x + 2, ft - 10, YELLOW)  # a yellow marker
    v.px(x + 1, wt + 6, LRED)                       # a status light


def mail_door(v, x1, d, label, c1=BROWN, c2=YELLOW):
    """A cream double door between orange blocks with a sign over it."""
    wt, ft = wall_top(d), floor_top(d)
    x2 = x1 + 21
    v.rect(x1 - 4, wt + 8, x1 - 1, ft - 1, c1)      # orange blocks
    v.rect(x2 + 1, wt + 8, x2 + 4, ft - 1, c1)
    for yy in range(wt + 10, ft - 2, 7):
        v.hline(x1 - 4, x1 - 1, yy, c2)
        v.hline(x2 + 1, x2 + 4, yy, c2)
    v.rect(x1 - 1, wt + 5, x2 + 1, ft - 1, BLACK)
    import decks3
    if decks3.ON:
        decks3.door_leaves(v, x1, d, c1)
    else:
        for xx, w in ((x1, 9), (x1 + 11, 9)):
            v.rect(xx, wt + 6, xx + w, ft - 1, LGREY)
            v.line(xx + 1, wt + 7, xx + w - 1, ft - 3, WHITE)
            v.line(xx + w - 1, wt + 7, xx + 1, ft - 3, WHITE)
            v.frame(xx, wt + 6, xx + w, ft - 1, DGREY)
        v.vline(x1 + 10, wt + 6, ft - 1, BLACK)
    tw = text_w(label)
    cx = (x1 + x2) // 2
    v.rect(cx - tw // 2 - 2, d + CEIL - 1, cx + tw // 2 + 2, wt + 3, BLACK)
    text(v, cx - tw // 2, d + CEIL, label, YELLOW)


def lift(v, x1, x2, open_top=False):
    """The lift: a shaft through both decks and the slab, a door on each
    deck with an arrow lamp over it."""
    # the shaft where it crosses the slab: dark with rails
    v.rect(x1, 71, x2, 90, BLACK)
    v.vline(x1 + 2, 71, 90, LGREY)
    v.vline(x2 - 2, 71, 90, LGREY)
    for y in range(73, 90, 4):
        v.hline(x1 + 3, x2 - 3, y, DGREY)
    for d, arrow in ((DECK1, "v"), (DECK2, "^")):
        wt, ft = wall_top(d), floor_top(d)
        v.rect(x1 - 3, wt - 1, x2 + 3, ft - 1, BROWN)  # orange surround
        v.vline(x1 - 3, wt, ft - 1, BLACK)
        v.vline(x2 + 3, wt, ft - 1, BLACK)
        v.vline(x1 - 1, wt + 8, ft - 1, YELLOW)
        v.vline(x2 + 1, wt + 8, ft - 1, YELLOW)
        v.rect(x1, wt + 5, x2, ft - 1, BLACK)       # the cabin, seen inside
        v.rect(x1 + 1, wt + 6, x2 - 1, ft - 1, DGREY)
        v.rect(x1 + 4, wt + 6, x2 - 4, wt + 7, LCYAN)   # its ceiling light
        v.hline(x1 + 1, x2 - 1, ft - 16, LGREY)          # a handrail
        v.hline(x1 + 1, x2 - 1, ft - 15, BLACK)
        for x in (x1 + 6, x2 - 6):                       # back wall seams
            v.vline(x, wt + 9, ft - 17, BLACK)
        v.rect(x2 - 4, ft - 26, x2 - 2, ft - 22, BLACK)  # the button panel
        v.px(x2 - 3, ft - 25, LGREEN)
        v.px(x2 - 3, ft - 23, LRED)
        mid = (x1 + x2) // 2
        v.rect(mid - 3, wt, mid + 3, wt + 3, BLACK)       # the arrow lamp
        if arrow == "^":
            v.hline(mid - 1, mid + 1, wt + 2, LGREEN)
            v.px(mid, wt + 1, LGREEN)
        else:
            v.hline(mid - 1, mid + 1, wt + 1, LRED)
            v.px(mid, wt + 2, LRED)


def lift_leaves(l, x1, x2, top, bot, shut):
    """The lift's steel doors, shut 0 (open) .. 3 (closed), on layer l."""
    mid = (x1 + x2) // 2
    w = (mid - x1) * shut // 3                         # how far each leaf is out
    l.vline(x1, top, bot, BLACK)
    l.vline(x2, top, bot, BLACK)
    if w <= 0:
        l.vline(x1 + 1, top + 1, bot, LGREY)
        l.vline(x2 - 1, top + 1, bot, LGREY)
        return
    l.rect(x1 + 1, top + 1, x1 + w, bot, LGREY)
    l.rect(x2 - w, top + 1, x2 - 1, bot, LGREY)
    l.vline(x1 + 2, top + 2, bot - 1, WHITE)
    l.vline(x2 - w + 1, top + 2, bot - 1, WHITE)
    l.vline(x1 + w, top + 1, bot, BLACK)
    l.vline(x2 - w, top + 1, bot, BLACK)


def bulkhead(v, side):
    """The end of the ship: the decks stop at a rounded bulkhead; beyond it
    there is only space. side 'L' or 'R'."""
    for d in (DECK1, DECK2):
        wt, ft, fb = wall_top(d), floor_top(d), floor_bot(d)
        xs = range(0, 8) if side == "L" else range(152, 160)
        for i, x in enumerate(xs):
            k = i if side == "R" else 7 - i         # how far into the curve
            v.vline(x, d, fb, DGREY)
            v.vline(x, d, d + k // 2, BLACK)
            v.vline(x, fb - k // 2, fb, BLACK)
        edge = 8 if side == "L" else 151
        v.vline(edge, d + 2, fb - 2, BLACK)
        v.rect(edge + (1 if side == "L" else -4), wt, edge + (4 if side == "L" else -1), ft - 1, BROWN)
        v.vline(edge + (4 if side == "L" else -4), wt, ft - 1, YELLOW)
    # the hull rounds off at the end too
    for y1, y2 in ((8, 11), (71, 90), (150, 153)):
        for i in range(4):
            x = i if side == "L" else 159 - i
            v.vline(x, y1, y1 + 3 - i, BLACK)
            v.vline(x, y2 - 3 + i, y2, BLACK)


def window(v, x1, x2, d, rnd):
    import decks3
    if decks3.ON:
        return decks3.window(v, x1, x2, d, rnd)
    wt, ft = wall_top(d), floor_top(d)
    y1, y2 = wt + 6, ft - 10
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    v.rect(x1, y1, x2, y2, LBLUE)
    v.rect(x1 + 1, y1 + 1, x2 - 1, y2 - 1, BLACK)
    for _ in range(6):
        v.px(rnd.randrange(x1 + 2, x2 - 1), rnd.randrange(y1 + 2, y2 - 1), WHITE)
    for k in range(3):                              # chamfered corners
        v.px(x1 + 1 + k, y1 + 1 + (2 - k), LBLUE)


def tool_wall(v, x1, x2, d, crowbar=True):
    """A pegboard with tools: a crowbar, a wrench, a hammer, pliers."""
    wt, ft = wall_top(d), floor_top(d)
    y1, y2 = wt + 6, ft - 9
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    v.rect(x1, y1, x2, y2, DGREY)
    for y in range(y1 + 2, y2, 3):
        for x in range(x1 + 2, x2, 3):
            v.px(x, y, BLACK)
    text(v, x1 + 2, y1 + 1, "TOOLS", YELLOW)
    if crowbar:
        cx = x1 + 5                                 # a red crowbar
        v.vline(cx, y1 + 8, y2 - 3, LRED)
        v.vline(cx + 1, y1 + 8, y2 - 3, RED)
        v.hline(cx - 2, cx, y1 + 8, LRED)
        v.px(cx - 2, y1 + 9, LRED)
        v.hline(cx + 1, cx + 3, y2 - 3, RED)
    wx = x1 + 11                                    # a wrench
    v.vline(wx, y1 + 10, y2 - 4, LGREY)
    v.rect(wx - 1, y1 + 8, wx + 1, y1 + 9, LGREY)
    v.px(wx, y1 + 8, DGREY)
    hx = x1 + 17                                    # a hammer
    v.vline(hx, y1 + 10, y2 - 3, BROWN)
    v.rect(hx - 2, y1 + 8, hx + 2, y1 + 9, LGREY)
    px_ = x1 + 23                                   # pliers
    v.line(px_ - 1, y1 + 8, px_, y2 - 4, YELLOW)
    v.line(px_ + 2, y1 + 8, px_ + 1, y2 - 4, YELLOW)


def fallen_bot(v, x, d, pose=1):
    import gps
    gps.postbot(v, x, floor_top(d) + 6, pose, env=False)


def stanley(v, x, d):
    import stanley as st
    v.sprite(x, floor_top(d) + 6 - len(st.FRONT) + 1, st.FRONT, st.UNIFORM)


def octagon(cx, cy, rx, ry, c):
    return [(cx - rx + c, cy - ry), (cx + rx - c, cy - ry), (cx + rx, cy - ry + c),
            (cx + rx, cy + ry - c), (cx + rx - c, cy + ry), (cx - rx + c, cy + ry),
            (cx - rx, cy + ry - c), (cx - rx, cy - ry + c)]


def porthole(v, cx, cy, rnd):
    """An octagonal porthole in a grey rim, onto space (after the author's
    teal reference)."""
    v.poly(octagon(cx, cy, 8, 13, 3), BLACK)
    v.poly(octagon(cx, cy, 7, 12, 3), LGREY)
    v.poly(octagon(cx, cy, 5, 9, 2), DGREY)
    v.poly(octagon(cx, cy, 4, 8, 2), BLACK)
    for _ in range(5):
        v.px(cx + rnd.randrange(-3, 4), cy + rnd.randrange(-6, 7), rnd.choice((WHITE, LGREY, LBLUE)))
    v.line(cx - 2, cy - 6, cx - 3, cy - 3, LCYAN)          # a glint
    v.px(cx + 6, cy + 9, LGREEN)                           # a little lamp




# ---------------------------------------------------------------------------
# the deck screens
# ---------------------------------------------------------------------------

LIFT = (76, 96)                 # the lift (room 7), doorway x range
SHUT_X = 140                    # the shutter's view, bottom-left x (room 7)
CROWBAR = (19, 129)             # view 15 loop 0, bottom-left (room 6)
TAG = (52, 67)                  # view 15 loop 1, bottom-left (room 7)


def walkways(p, left_stop=False, right_stop=False):
    """Control: Stanley walks on the floor strips only (feet 64..69 above,
    143..148 below); a stop at the ends of the ship."""
    for d in (DECK1, DECK2):
        ft, fb = floor_top(d), floor_bot(d)
        p.pri.hline(0, 159, ft + 1, 0)
        p.pri.hline(0, 159, fb, 0)
        if left_stop:
            p.pri.vline(9, ft + 1, fb, 0)
        if right_stop:
            p.pri.vline(150, ft + 1, fb, 0)


def solid(p, lay, base, pri=None):
    """Copy a layer's pixels into the picture with the priority of the row
    it stands on (or pri)."""
    m = lay.a != 255
    p.vis.a[m] = lay.a[m]
    p.pri.a[m] = band(base) if pri is None else pri


def footprint(p, lay, base, top, bot=None):
    """A priority-0 block under a thing on the floor: the columns its lowest
    rows cover, rows top..bot (default base). Stanley can't stand on it."""
    rows = lay.a[max(0, base - 3):base + 1] != 255
    cols = rows.any(axis=0).nonzero()[0]
    if len(cols):
        p.pri.a[top:(base if bot is None else bot) + 1,
                cols.min() - 1:cols.max() + 2] = 0


def band_top(y):
    """The first row with the same priority band as y: a footprint from
    there to the base means Stanley is never drawn over the thing while
    standing behind it."""
    b = band(y)
    return 0 if b == 4 else 48 + 12 * (b - 5)


def deck_bot(p, lay, d):
    """Postbots lying on a deck: the walkway is one priority band deep, so
    they get the band above it (Stanley walks BEHIND them) and a footprint
    over the front half of the walkway (he can't walk over or in front)."""
    base = floor_top(d) + 6
    solid(p, lay, base, band(base) + 1)
    footprint(p, lay, base, base - 1, floor_bot(d) - 1)


def shutter_frame(v, x, d):
    """The header of a bulkhead shutter across the corridor (x = its left)."""
    wt, ft = wall_top(d), floor_top(d)
    v.rect(x, d + CEIL - 1, x + 12, wt + 5, BLACK)
    v.rect(x + 1, d + CEIL, x + 11, wt + 4, BROWN)
    for xx in range(x + 1, x + 12, 3):                # hazard teeth
        v.px(xx, wt + 4, YELLOW)
    v.hline(x + 1, x + 11, d + CEIL, YELLOW)
    v.rect(x + 1, ft - 2, x + 11, ft, BLACK)          # the threshold
    v.hline(x + 2, x + 10, ft - 1, YELLOW)


def screen_base(seed):
    rnd = random.Random(seed)
    p = Picture()
    v = p.vis
    space(v, rnd)
    hull(v)
    for d in (DECK1, DECK2):
        deck(v, d, rnd)
    return p, v, rnd


def letters(v, rnd, x1, x2, n):
    for d in (DECK1, DECK2):
        ft = floor_top(d)
        for _ in range(n):
            x, y = rnd.randrange(x1, x2), rnd.randrange(ft + 2, ft + 7)
            v.rect(x, y, x + 2, y + 1, WHITE)
            v.px(x + 1, y + 1, LGREY)


def stern():
    """Room 6: the stern (stop on the left). Deck 1: airlock 3 (to room 5),
    a window, BLISTERVALE. Deck 2: the tool wall (the crowbar is view 15),
    a fallen postbot, a window, PLOXX."""
    import decks3
    decks3.CURRENT[0] = 6
    p, v, rnd = screen_base(606)
    for x in (10, 52, 104, 146):
        for d in (DECK1, DECK2):
            frame(v, x, d)
    wt, ft = wall_top(DECK1), floor_top(DECK1)
    v.rect(18, wt + 5, 42, ft - 1, BLACK)           # airlock 3: hazard door, open
    for y in range(wt + 6, ft - 1):
        for x in range(19, 42):
            v.px(x, y, YELLOW if ((x * 2 + y) // 4) % 2 else BLACK)
    v.rect(22, wt + 9, 38, ft - 1, BLACK)           # the open doorway
    v.rect(24, wt + 12, 36, ft - 1, DGREY)          # the airlock beyond
    v.rect(26, ft - 6, 30, ft - 1, BROWN)           # a parcel in there
    v.hline(26, 30, ft - 4, YELLOW)
    v.rect(15, DECK1 + CEIL - 1, 45, wt + 3, BLACK)
    text(v, 17, DECK1 + CEIL, "AIRLOCK 3", YELLOW)
    window(v, 60, 96, DECK1, rnd)
    mail_door(v, 116, DECK1, "BLISTERVALE")
    tool_wall(v, 16, 44, DECK2, crowbar=False)
    window(v, 60, 96, DECK2, rnd)
    mail_door(v, 116, DECK2, "PLOXX", RED, LRED)
    bulkhead(v, "L")
    letters(v, rnd, 12, 150, 4)
    if decks3.ON:
        decks3.extras(6, v)
    lay = Layer(255)
    fallen_bot(lay, 48, DECK2, 3)
    deck_bot(p, lay, DECK2)
    walkways(p, left_stop=True)
    return p


def middle():
    """Room 7: the middle with the lift. Deck 1: GIBBONIA, COURIER 4471 (its
    tag is view 15 loop 1), the lift, the shutter to the bow (view 14).
    Deck 2: a window, the lift, SORTING (sealed); on to the bow."""
    import decks3
    decks3.CURRENT[0] = 7
    p, v, rnd = screen_base(607)
    for x in (2, 52, 104):
        for d in (DECK1, DECK2):
            frame(v, x, d)
    frame(v, 154, DECK2)
    mail_door(v, 18, DECK1, "GIBBONIA", MAGENTA, LMAGENTA)
    lift(v, *LIFT)
    window(v, 114, 136, DECK1, rnd)
    shutter_frame(v, 146, DECK1)
    window(v, 18, 44, DECK2, rnd)
    mail_door(v, 118, DECK2, "SORTING", BLUE, LBLUE)
    v.rect(120, 116, 138, 122, BLACK)               # SEALED across the door
    text(v, 120, 117, "SEALED", LRED)
    letters(v, rnd, 4, 140, 4)
    if decks3.ON:
        decks3.extras(7, v)
    lay = Layer(255)
    fallen_bot(lay, 50, DECK1, 1)                   # COURIER 4471
    deck_bot(p, lay, DECK1)
    walkways(p)
    return p


def bow():
    """Room 9: the bow (stop on the right). Deck 1: the shutter (open, from
    this side), a window, CONTROL. Deck 2: the charging alcoves with
    flat postbots, a window."""
    import decks3
    decks3.CURRENT[0] = 9
    p, v, rnd = screen_base(609)
    for x in (40, 92):
        for d in (DECK1, DECK2):
            frame(v, x, d)
    shutter_frame(v, 0, DECK1)
    v.rect(1, wall_top(DECK1) + 5, 11, wall_top(DECK1) + 7, LGREY)   # the shutter, up
    v.hline(1, 11, wall_top(DECK1) + 7, BLACK)
    window(v, 50, 84, DECK1, rnd)
    mail_door(v, 112, DECK1, "CONTROL", RED, LRED)
    # the charging alcoves
    wt, ft = wall_top(DECK2), floor_top(DECK2)
    v.rect(10, DECK2 + CEIL - 1, 36, wt + 3, BLACK)
    text(v, 12, DECK2 + CEIL, "CHARGE", YELLOW)
    for k, x in enumerate((12, 26)):
        v.rect(x - 1, wt + 5, x + 12, ft - 1, BLACK)
        v.rect(x, wt + 6, x + 11, ft - 1, DGREY)
        v.rect(x + 3, wt + 8, x + 8, wt + 10, BLACK)  # the plug
        v.px(x + 5, wt + 9, LRED)
    for x in (100, 118):
        v.rect(x - 1, wt + 5, x + 12, ft - 1, BLACK)
        v.rect(x, wt + 6, x + 11, ft - 1, DGREY)
        v.rect(x + 3, wt + 8, x + 8, wt + 10, BLACK)
        v.px(x + 5, wt + 9, LRED)
    window(v, 52, 82, DECK2, rnd)
    v.rect(98, DECK2 + CEIL - 1, 132, wt + 3, BLACK)
    text(v, 100, DECK2 + CEIL, "CHARGE", YELLOW)
    bulkhead(v, "R")
    if decks3.ON:
        decks3.extras(9, v)
    lay = Layer(255)
    for x, pose in ((11, 0), (25, 0), (99, 0), (117, 2)):
        fallen_bot(lay, x, DECK2, pose)
    letters(v, rnd, 4, 146, 3)
    deck_bot(p, lay, DECK2)
    walkways(p, right_stop=True)
    return p


# ---------------------------------------------------------------------------
# the views
# ---------------------------------------------------------------------------

def _cel(lay, w, h):
    a = lay.a[:h, :w]
    c = Cel.__new__(Cel)
    c.pix = [[None if q == 255 else int(q) for q in row] for row in a]
    c.w, c.h = w, h
    return c


def view_lift():
    """View 13: the lift doors, cel 0 open .. 3 shut (both decks)."""
    x1, x2 = LIFT
    h = floor_top(DECK1) - 1 - (wall_top(DECK1) + 5) + 1
    cels = []
    for shut in range(4):
        lay = Layer(255)
        lift_leaves(lay, 0, x2 - x1, 0, h - 1, shut)
        cels.append(_cel(lay, x2 - x1 + 1, h))
    return build_view([cels], "Lift doors")


def view_shutter():
    """View 14 (room 7): loop 0 the shutter banging on the wedged postbot
    (down on it / lifted a little), loop 1 the shutter up."""
    import gps
    h = floor_top(DECK1) + 6 - (wall_top(DECK1) + 6) + 1    # 26..68
    loops = []
    cels = []
    for lift_ in (0, 5):
        lay = Layer(255)
        gps.postbot(lay, 1, h - 1, 1, env=False)
        bot = 23 - lift_
        lay.rect(5, 0, 15, bot, BLACK)
        lay.rect(6, 0, 14, bot - 1, LGREY)
        lay.vline(7, 0, bot - 2, WHITE)
        for y in range(4, bot - 4, 6):
            lay.hline(6, 14, y, DGREY)
        for y in range(bot - 3, bot):
            for x in range(6, 15):
                lay.px(x, y, YELLOW if (x + y) % 3 else BLACK)
        cels.append(_cel(lay, 24, h))
    loops.append(cels)
    lay = Layer(255)
    lay.rect(5, 0, 15, 3, BLACK)
    lay.rect(6, 0, 14, 2, LGREY)
    loops.append([_cel(lay, 24, h)])
    return build_view(loops, "Shutter")


def view_things():
    """View 15: 0 the red crowbar on the tool wall, 1 COURIER 4471's tag."""
    lay = Layer(255)
    lay.vline(2, 0, 16, LRED)
    lay.vline(3, 0, 16, RED)
    lay.hline(0, 2, 0, LRED)
    lay.px(0, 1, LRED)
    lay.hline(3, 5, 16, RED)
    crow = _cel(lay, 6, 17)
    lay = Layer(255)
    lay.rect(0, 0, 2, 1, YELLOW)
    lay.px(1, 1, BROWN)
    tag = _cel(lay, 3, 2)
    return build_view([[crow], [tag]], "Crowbar and tag")


# ---------------------------------------------------------------------------
# the mail rooms
# ---------------------------------------------------------------------------

MAIL = {
    8: ("BLISTERVALE", BROWN, YELLOW),
    10: ("PLOXX", RED, LRED),
    11: ("GIBBONIA", MAGENTA, LMAGENTA),
}


def _cable(fg, x1, y1, x2, y2, sag, w=1):
    """A cable hanging between two points."""
    n = max(abs(x2 - x1), abs(y2 - y1) + abs(sag) * 2, 1)
    for k in range(n + 1):
        t = k / n
        x = round(x1 + (x2 - x1) * t)
        y = round(y1 + (y2 - y1) * t + sag * 4 * t * (1 - t))
        fg.rect(x, y, x, y + w - 1, BLACK)


def fg_blistervale(fg):
    """Two pipes down the left with a valve wheel, a fan housing in the
    top right corner, cables sagging across the ceiling, a crate."""
    fg.rect(0, 0, 159, 15, BLACK)                      # the top of the frame
    for x in (18, 25):
        fg.rect(x, 0, x + 3, 167, BLACK)
        for y in (40, 86, 132):
            fg.rect(x - 1, y, x + 5, y + 2, BLACK)
    fg.rect(32, 63, 36, 65, BLACK)                     # a cross-pipe with a wheel
    fg.ellipse(40, 64, 4, 6, BLACK)
    fg.ellipse(130, 22, 13, 13, BLACK)                 # a fan housing
    fg.rect(130, 9, 159, 34, BLACK)
    _cable(fg, 32, 15, 78, 15, 10, 2)
    _cable(fg, 66, 15, 122, 15, 7)
    _cable(fg, 96, 15, 124, 24, 6)
    fg.poly([(0, 167), (0, 155), (40, 158), (120, 160), (159, 154), (159, 167)], BLACK)
    fg.rect(118, 146, 138, 160, BLACK)                 # a crate on the ledge
    fg.poly([(116, 146), (120, 142), (140, 142), (138, 146)], BLACK)


def fg_ploxx(fg):
    """A big duct along the ceiling bending down on the right, a ladder up
    the left, a lamp hanging on its cable."""
    fg.rect(0, 0, 159, 13, BLACK)
    fg.rect(92, 13, 159, 21, BLACK)                    # a fat duct along the top
    fg.poly([(118, 21), (159, 21), (159, 40), (136, 40), (136, 30), (118, 26)], BLACK)
    fg.rect(128, 40, 159, 167, BLACK)                  # down the right side
    for y in range(48, 160, 18):
        fg.rect(125, y, 128, y + 3, BLACK)             # its flanges
    fg.rect(20, 0, 22, 167, BLACK)                     # a ladder
    fg.rect(31, 0, 33, 167, BLACK)
    for y in range(6, 167, 9):
        fg.rect(22, y, 31, y + 1, BLACK)
    fg.vline(62, 13, 30, BLACK)                        # a lamp on a cable
    fg.poly([(56, 36), (68, 36), (65, 30), (59, 30)], BLACK)
    fg.poly([(0, 167), (0, 158), (60, 162), (100, 162), (159, 158), (159, 167)], BLACK)


def fg_gibbonia(fg):
    """Thick cables from the top left corner, a pipe with gauges on the
    right, a grille on the ledge in front."""
    fg.poly([(0, 0), (70, 0), (48, 18), (0, 40)], BLACK)
    _cable(fg, 44, 16, 24, 100, -8, 3)
    _cable(fg, 54, 12, 36, 70, -5, 2)
    _cable(fg, 30, 24, 22, 150, -12, 2)
    fg.rect(21, 98, 28, 106, BLACK)                    # a plug on the end
    fg.rect(126, 0, 131, 167, BLACK)                   # a pipe on the right
    for y in (44, 94):                                 # gauges
        fg.ellipse(124, y, 5, 6, BLACK)
    fg.rect(131, 120, 159, 125, BLACK)                 # a branch off
    fg.poly([(0, 167), (0, 157), (24, 157), (32, 162), (128, 162), (136, 157),
             (159, 157), (159, 167)], BLACK)
    for x in range(36, 125, 6):                        # a grille on the ledge
        fg.rect(x, 157, x + 1, 162, BLACK)
    fg.hline(36, 126, 157, BLACK)


def mail_room(room):
    """A mail room (the author's mock-up and his teal reference): a small
    octagonal box in the dark; teal walls, a light cyan floor with a
    hazard stripe, grey octagonal portholes, the courier's guide in the
    middle of the back wall with the planet's name under it, pigeonholes
    in the side walls, and black pipes and cables in the foreground.
    Stanley comes in at the bottom and leaves that way."""
    name, dark, light = MAIL[room]
    rnd = random.Random(900 + room)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    ox1, oy1, ox2, oy2, oc = 18, 14, 141, 163, 10
    bx1, by1, bx2, by2 = 40, 28, 119, 122                  # the back wall
    v.poly(octagon((ox1 + ox2) // 2, (oy1 + oy2) // 2, (ox2 - ox1) // 2, (oy2 - oy1) // 2, oc), CYAN)
    v.poly([(ox1 + oc, oy1), (ox2 - oc, oy1), (bx2, by1), (bx1, by1)], DGREY)   # ceiling
    v.poly([(ox1 + oc, oy1 + 1), (ox2 - oc, oy1 + 1), (ox2 - oc - 2, oy1 + 3),
            (ox1 + oc + 2, oy1 + 3)], LGREY)
    for x in (52, 72, 92):                                 # ceiling lights
        v.rect(x, 19, x + 12, 20, LCYAN)
    v.poly([(ox1, by2 + 18), (bx1, by2), (bx2, by2), (ox2, by2 + 18),
            (ox2, oy2 - oc), (ox2 - oc, oy2), (ox1 + oc, oy2), (ox1, oy2 - oc)], LCYAN)  # floor
    import post3
    if not post3.ON:
        seams = Layer(255)
        for k in range(1, 5):
            seams.hline(0, 159, by2 + k * k * 2 + 2, CYAN)
        for x in range(-40, 200, 22):
            seams.line(round(80 + (x - 80) * 0.45), by2, x, oy2, CYAN)
        m = (seams.a != 255) & (v.a == LCYAN)
        v.a[m] = CYAN
    # side walls with pigeonholes in perspective
    v.poly([(ox1, oy1 + oc), (ox1 + oc, oy1), (bx1, by1), (bx1, by2), (ox1, by2 + 18)], CYAN)
    v.poly([(ox2, oy1 + oc), (ox2 - oc, oy1), (bx2, by1), (bx2, by2), (ox2, by2 + 18)], CYAN)
    v.line(ox1 + oc, oy1, bx1, by1, BLACK)
    v.line(ox2 - oc, oy1, bx2, by1, BLACK)
    v.line(ox1, by2 + 18, bx1, by2, BLACK)
    v.line(ox2, by2 + 18, bx2, by2, BLACK)
    full = 0.0 if room == 11 else 0.7
    for side in (0, 1):
        for row in range(6):
            for col in range(3):
                x = ox1 + 3 + col * 6 if side == 0 else bx2 + 3 + col * 6
                sh = (2 - col) * 2 if side == 0 else col * 2
                y = 34 + row * 13 - sh
                v.rect(x, y, x + 4, y + 9, BLACK)
                r = rnd.random()
                c = DGREY
                if r < full:
                    c = WHITE if r < full * 0.75 else (YELLOW if room == 8 else light)
                v.rect(x + 1, y + 3, x + 3, y + 8, c)
    # the back wall
    v.rect(bx1, by1, bx2, by2, CYAN)
    for x in (bx1, bx2):
        v.vline(x, by1, by2, BLACK)
    v.hline(bx1, bx2, by1, BLACK)
    v.rect(bx1 + 3, by1 + 4, bx2 - 3, by2 - 8, BLACK)
    v.rect(bx1 + 4, by1 + 5, bx2 - 4, by2 - 9, CYAN)
    v.rect(bx1, by2 - 5, bx2, by2, DGREY)                  # skirting
    v.hline(bx1, bx2, by2 - 5, BLACK)
    for x in range(bx1 + 3, bx2 - 2, 5):
        v.hline(x, x + 2, by2 - 3, BLACK)
    porthole(v, bx1 + 11, 56, rnd)
    porthole(v, bx2 - 11, 56, rnd)
    import gps
    old = gps.GUIDE
    gps.GUIDE = (61, 36, 98, 98)
    gps.guide(v, room, dark, light)
    gps.GUIDE = old
    tw = text_w(name)
    v.rect(80 - tw // 2 - 3, 102, 80 + tw // 2 + 3, 110, BLACK)
    v.rect(80 - tw // 2 - 2, 103, 80 + tw // 2 + 2, 109, dark)
    text(v, 80 - tw // 2, 104, name, WHITE)
    for y in range(by2 + 5, by2 + 8):                      # hazard stripe
        for x in range(bx1 - 4, bx2 + 5):
            v.px(x, y, YELLOW if ((x + y) // 3) % 2 else BLACK)
    if post3.ON:
        post3.mail(v, room, ox1, bx1, bx2)
    for y in range(by2 + 1, 168):                          # floor priorities
        p.pri.hline(0, 159, y, band(y))
    # mail sacks (solid)
    sacks = ((34, 146), (46, 152), (122, 148), (112, 156))
    if room == 11:
        sacks = ((34, 146), (122, 148), (46, 152))          # the outgoing post
    for x, y in sacks:
        lay = Layer(255)
        lay.poly([(x - 3, y - 12), (x + 3, y - 12), (x + 6, y - 4), (x + 5, y),
                  (x - 5, y), (x - 6, y - 4)], BLACK)
        lay.poly([(x - 2, y - 11), (x + 2, y - 11), (x + 5, y - 4), (x + 4, y - 1),
                  (x - 4, y - 1), (x - 5, y - 4)], LGREY)
        lay.hline(x - 1, x + 1, y - 13, dark)
        text(lay, x - 3, y - 8, "GPS", DGREY)
        solid(p, lay, y)
        footprint(p, lay, y, band_top(y))
    if room == 8:                     # SUPERVISOR 1, buried in postcards
        lay = Layer(255)
        gps.postbot(lay, 84, 140, 1, env=False)
        lay.rect(87, 119, 95, 121, RED)          # its peaked cap
        lay.hline(85, 97, 122, BLACK)
        lay.px(91, 118, LRED)
        lay.rect(92, 136, 93, 137, LRED)         # the red tag
        for x, y in ((80, 138), (84, 141), (96, 140), (101, 139), (78, 141),
                     (89, 141), (98, 142)):
            lay.rect(x, y, x + 3, y + 1, WHITE)  # postcards on top of it
            lay.px(x + 1, y + 1, YELLOW)
        solid(p, lay, 140)
        footprint(p, lay, 140, band_top(140))
    # control: the floor only
    p.pri.hline(bx1, bx2, by2 + 1, 0)
    p.pri.line(bx1, by2 + 1, ox1 + 1, by2 + 19, 0)
    p.pri.line(bx2, by2 + 1, ox2 - 1, by2 + 19, 0)
    p.pri.vline(ox1 + 1, by2 + 19, 167, 0)
    p.pri.vline(ox2 - 1, by2 + 19, 167, 0)
    # the black foreground, in front of everything (priority 15): each
    # room its own pipes and cables
    fg = Layer(255)
    FOREGROUND[room](fg)
    m = fg.a != 255
    p.vis.a[m] = BLACK
    p.pri.a[m & (p.pri.a != 0)] = 15
    return p




# ---------------------------------------------------------------------------
# the airlock (room 5) and the control room (room 12) as rooms in the
# dark, like the mail rooms (round 7: "ook aanpassen")
# ---------------------------------------------------------------------------

def box(p, ox1, ox2, bx1, bx2, wall, side, floor, seam, ceil=DGREY,
        ceil_hi=LGREY, light=LCYAN, inset=True):
    """An octagonal room in the dark: ceiling, side walls, back wall and
    floor; floor priorities and control lines. Returns the back wall."""
    v = p.vis
    oy1, oy2, oc = 14, 163, 10
    by1, by2 = 28, 122
    v.rect(0, 0, 159, 167, BLACK)
    v.poly(octagon((ox1 + ox2) // 2, (oy1 + oy2) // 2, (ox2 - ox1) // 2,
                   (oy2 - oy1) // 2, oc), side)
    v.poly([(ox1 + oc, oy1), (ox2 - oc, oy1), (bx2, by1), (bx1, by1)], ceil)
    v.poly([(ox1 + oc, oy1 + 1), (ox2 - oc, oy1 + 1), (ox2 - oc - 2, oy1 + 3),
            (ox1 + oc + 2, oy1 + 3)], ceil_hi)
    for x in range(bx1 + 12, bx2 - 12, 20):
        v.rect(x, 19, x + 12, 20, light)
    v.poly([(ox1, by2 + 18), (bx1, by2), (bx2, by2), (ox2, by2 + 18),
            (ox2, oy2 - oc), (ox2 - oc, oy2), (ox1 + oc, oy2), (ox1, oy2 - oc)], floor)
    import post3
    if post3.ON:
        post3.box_floor(v, floor, seam, bx1, bx2,
                        [x + 6 for x in range(bx1 + 12, bx2 - 12, 20)])
    else:
        seams = Layer(255)
        for k in range(1, 5):
            seams.hline(0, 159, by2 + k * k * 2 + 2, seam)
        for x in range(-40, 200, 22):
            seams.line(round(80 + (x - 80) * 0.45), by2, x, oy2, seam)
        m = (seams.a != 255) & (v.a == floor)
        v.a[m] = seam
    v.line(ox1 + oc, oy1, bx1, by1, BLACK)
    v.line(ox2 - oc, oy1, bx2, by1, BLACK)
    v.line(ox1, by2 + 18, bx1, by2, BLACK)
    v.line(ox2, by2 + 18, bx2, by2, BLACK)
    v.rect(bx1, by1, bx2, by2, wall)
    for x in (bx1, bx2):
        v.vline(x, by1, by2, BLACK)
    v.hline(bx1, bx2, by1, BLACK)
    if inset:
        v.rect(bx1 + 3, by1 + 4, bx2 - 3, by2 - 8, BLACK)
        v.rect(bx1 + 4, by1 + 5, bx2 - 4, by2 - 9, wall)
    v.rect(bx1, by2 - 5, bx2, by2, DGREY)                  # skirting
    v.hline(bx1, bx2, by2 - 5, BLACK)
    for x in range(bx1 + 3, bx2 - 2, 5):
        v.hline(x, x + 2, by2 - 3, BLACK)
    for y in range(by2 + 1, 168):
        p.pri.hline(0, 159, y, band(y))
    return bx1, by1, bx2, by2


def box_control(p, ox1, ox2, bx1, bx2):
    """Control lines round the floor of a box room (draw these last)."""
    by2 = 122
    p.pri.hline(bx1, bx2, by2 + 1, 0)
    p.pri.line(bx1, by2 + 1, ox1 + 1, by2 + 19, 0)
    p.pri.line(bx2, by2 + 1, ox2 - 1, by2 + 19, 0)
    p.pri.vline(ox1 + 1, by2 + 19, 167, 0)
    p.pri.vline(ox2 - 1, by2 + 19, 167, 0)


def foreground(p, fg):
    m = fg.a != 255
    p.vis.a[m] = BLACK
    p.pri.a[m & (p.pri.a != 0)] = 15


AIR_LEAVES = (95, 74, 110, 121)     # view 6: the inner door's leaves
AIR_PANEL = (76, 100)               # view 7: the broken panel, bottom-left
AIR_HATCH = (29, 78)                # the round outer hatch in the left wall


def air_room():
    """Room 5, airlock 3: cream walls and orange trim, the house colours
    on the back wall (yellow letters on a red band), the inner door to the
    decks with the kicked panel beside it, the round outer hatch to the
    tube in the left wall, parcels, a slumped courier with its card."""
    import gps
    rnd = random.Random(505)
    p = Picture()
    v = p.vis
    ox1, ox2 = 18, 141
    bx1, by1, bx2, by2 = box(p, ox1, ox2, 40, 119, WHITE, LGREY, LGREY, DGREY,
                             light=YELLOW)
    import post3
    if post3.ON:
        post3.air(v)
    # orange trim where the walls meet
    for x in (bx1 - 1, bx2 + 1):
        v.vline(x, by1, by2, BROWN)
    # the house colours: GALACTIC / POSTAL SERVICE, yellow on red
    v.rect(43, 32, 116, 49, BLACK)
    v.rect(44, 33, 115, 48, RED)
    v.hline(44, 115, 33, LRED)
    text(v, 80 - text_w("GALACTIC") // 2, 34, "GALACTIC", YELLOW)
    text(v, 80 - text_w("POSTAL SERVICE") // 2, 41, "POSTAL SERVICE", YELLOW)
    # the notice
    v.rect(42, 53, 96, 68, BLACK)
    v.rect(43, 54, 95, 67, DGREY)
    text(v, 45, 55, "AIRLOCK 3", LCYAN)
    text(v, 45, 61, "MIND THE GAP", WHITE)
    # the winged envelope
    ex, ey = 104, 57
    v.rect(ex, ey, ex + 10, ey + 6, YELLOW)
    v.frame(ex, ey, ex + 10, ey + 6, RED)
    v.line(ex, ey, ex + 5, ey + 3, RED)
    v.line(ex + 10, ey, ex + 5, ey + 3, RED)
    for i in range(3):
        v.hline(ex - 5 + i, ex - 1, ey + 1 + i * 2, RED)
        v.hline(ex + 11, ex + 15 - i, ey + 1 + i * 2, RED)
    # the inner door: a hazard frame, the decks beyond (leaves: view 6)
    lx1, ly1, lx2, ly2 = AIR_LEAVES
    v.rect(lx1 - 5, ly1 - 5, lx2 + 5, ly2, BLACK)
    for y in range(ly1 - 4, ly2 + 1):
        for x in range(lx1 - 4, lx2 + 5):
            v.px(x, y, YELLOW if ((x * 2 + y) // 4) % 2 else BLACK)
    v.rect(lx1 - 1, ly1 - 1, lx2 + 1, ly2, BLACK)
    v.rect(lx1, ly1, lx2, ly2, WHITE)                     # the deck beyond
    v.rect(lx1, ly1, lx2, ly1 + 3, LGREY)
    v.rect(lx1 + 5, ly1 + 4, lx1 + 7, ly2 - 6, BROWN)     # an orange frame
    v.vline(lx1 + 7, ly1 + 4, ly2 - 6, YELLOW)
    v.rect(lx1, ly2 - 5, lx2, ly2, DGREY)
    # the panel's hole (the panel itself is view 7)
    px_, py_ = AIR_PANEL
    v.rect(px_ - 1, py_ - 17, px_ + 11, py_ + 1, BLACK)
    # parcels against the back wall
    gps.parcels(v, rnd, 42, 72, 102, by2 + 1)
    # the round outer hatch in the left wall, open to the tube
    import post3
    if post3.ON:
        post3.air_hatch(v)
    else:
        cx, cy = AIR_HATCH
        v.ellipse(cx, cy, 9, 22, BLACK)
        gps.hazard_ellipse(v, cx, cy, 8, 21)
        v.ellipse(cx, cy, 6, 16, BLACK)
        v.ellipse(cx, cy, 5, 15, DGREY)
        for i, (rx, ry) in enumerate(((4, 13), (3, 10), (3, 8), (2, 6), (2, 4))):
            v.ellipse(cx + i // 2, cy, rx, ry, BROWN if i % 2 == 0 else DGREY)
        v.px(cx + 2, cy - 1, LGREY)                       # the Rust in Peace's light
    # a vent and a warning light in the right wall
    for y in range(60, 92, 4):
        v.line(124, y, 136, y + 6, DGREY)
    v.ellipse(130, 46, 3, 4, BLACK)
    v.ellipse(130, 46, 2, 3, LRED)
    # hazard stripes on the floor in front of the inner door
    for y in range(by2 + 3, by2 + 6):
        for x in range(lx1 - 6, lx2 + 7):
            v.px(x, y, YELLOW if ((x + y) // 3) % 2 else BLACK)
    # the slumped courier by the hatch, still holding out its card
    lay = Layer(255)
    gps.postbot(lay, 40, 150, 0, env=False)
    lay.rect(51, 142, 55, 145, WHITE)                     # SORRY WE MISSED YOU
    lay.frame(51, 142, 55, 145, LRED)
    solid(p, lay, 150)
    footprint(p, lay, 150, 144)
    box_control(p, ox1, ox2, bx1, bx2)
    # the black foreground: a girder, a hook on a chain, a ledge
    fg = Layer(255)
    fg.rect(0, 0, 159, 12, BLACK)
    fg.poly([(96, 12), (159, 12), (159, 30), (150, 30), (150, 20), (110, 20)], BLACK)
    fg.rect(132, 20, 140, 167, BLACK)                     # an I-beam on the right
    for y in range(30, 160, 14):
        fg.rect(129, y, 132, y + 2, BLACK)
    fg.vline(34, 12, 36, BLACK)                           # a chain with a hook
    for y in range(14, 36, 3):
        fg.px(33, y, BLACK)
        fg.px(35, y + 1, BLACK)
    fg.ellipse(34, 40, 3, 4, BLACK)
    fg.ellipse(34, 40, 1, 2, 255)
    fg.rect(32, 36, 34, 37, 255)
    fg.poly([(0, 167), (0, 156), (24, 158), (36, 162), (126, 162), (140, 156),
             (159, 156), (159, 167)], BLACK)
    foreground(p, fg)
    return p


CTL_SCREEN = (78, 60)               # view 12 loops 0-2, bottom-left
CTL_HATCH = (90, 111)               # view 12 loop 3, bottom-left
CTL_LAMPS = (36, 56)                # view 12 loop 4, bottom-left


def ctl_room():
    """Room 12, the control room, after the mail rooms: a bigger teal room
    in the dark, red emergency lights; the charging rack with three flat
    postbots on the back wall, the console with its big screen and the
    PWR hatch (the meteorite came through the ceiling and the hatch), the
    DATA port, the chart of ROUTE 9 on the right wall."""
    import gps
    rnd = random.Random(1212)
    p = Picture()
    v = p.vis
    ox1, ox2 = 6, 153
    bx1, by1, bx2, by2 = box(p, ox1, ox2, 30, 129, CYAN, CYAN, LCYAN, CYAN,
                             light=LRED, inset=False)
    # panel seams on the back wall
    for x in range(bx1 + 20, bx2, 20):
        v.vline(x, by1 + 1, by2 - 6, BLACK)
    v.hline(bx1, bx2, by1 + 10, BLACK)
    # the charging rack: three alcoves, a flat postbot in each
    rx1, rx2 = 31, 71
    v.rect(rx1, 44, rx2, by2 - 1, BLACK)
    v.rect(rx1 + 1, 45, rx2 - 1, by2 - 2, BLUE)
    text(v, rx1 + 3, 47, "CHARGE", YELLOW)
    for i in range(3):
        ax = rx1 + 1 + i * 13
        v.rect(ax + 1, 58, ax + 11, by2 - 3, BLACK)
        v.rect(ax + 4, 54, ax + 6, 56, DGREY)             # its lamp (dark)
    lay = Layer(255)
    for i in range(3):
        gps.postbot(lay, rx1 + 1 + i * 13, by2 - 3, 0, env=False)
    m = lay.a != 255
    v.a[m] = lay.a[m]
    # the big screen on a stalk (its text is view 12)
    sx1, sy2 = CTL_SCREEN
    sx2, sy1 = sx1 + 46, sy2 - 24
    v.rect(sx1 - 3, sy1 - 3, sx2 + 3, sy2 + 3, BLACK)
    v.rect(sx1 - 2, sy1 - 2, sx2 + 2, sy2 + 2, LGREY)
    v.rect(sx1, sy1, sx2, sy2, BLACK)
    v.rect(sx1 + 20, sy2 + 3, sx1 + 26, 80, BLACK)
    # the console
    dx1, dx2 = 74, 128
    v.poly([(dx1, 88), (dx1 + 6, 80), (dx2 - 6, 80), (dx2, 88)], LGREY)
    v.line(dx1, 88, dx1 + 6, 80, BLACK)
    v.line(dx2, 88, dx2 - 6, 80, BLACK)
    v.hline(dx1 + 6, dx2 - 6, 80, BLACK)
    v.rect(dx1, 88, dx2, by2, BLACK)
    v.rect(dx1 + 1, 89, dx2 - 1, by2 - 1, LGREY)
    v.rect(dx1 + 2, 96, dx2 - 2, by2 - 2, DGREY)
    for i, c in enumerate((LRED, YELLOW, LGREEN, LRED, LCYAN, YELLOW)):
        v.rect(dx1 + 8 + i * 7, 83, dx1 + 9 + i * 7, 84, c)   # buttons
    v.rect(dx1 + 8, 85, dx1 + 22, 87, BLACK)                  # a keyboard
    for x in range(dx1 + 9, dx1 + 22, 2):
        v.px(x, 86, LGREY)
    v.rect(112, 89, 120, 91, BLACK)                           # the DATA port
    v.px(113, 90, LGREEN)
    text(v, 109, 98, "DATA", LCYAN)
    # the PWR hatch with its scorched hole (open: view 12 loop 3)
    hx, hy2 = CTL_HATCH
    hy = hy2 - 11
    v.rect(hx - 1, hy - 1, hx + 17, hy + 12, BLACK)
    v.rect(hx, hy, hx + 16, hy + 11, LGREY)
    v.hline(hx, hx + 16, hy, WHITE)
    for bx, by in ((hx + 1, hy + 1), (hx + 15, hy + 1), (hx + 1, hy + 10), (hx + 15, hy + 10)):
        v.px(bx, by, DGREY)
    text(v, hx + 3, hy + 3, "PWR", RED)
    v.rect(hx + 10, hy + 8, hx + 12, hy + 9, BROWN)
    v.px(hx + 11, hy + 8, BLACK)
    v.px(hx + 9, hy + 9, BROWN)
    # ... and the same little hole in the ceiling above it
    v.rect(hx + 8, 25, hx + 10, 26, BLACK)
    v.px(hx + 7, 24, LGREY)
    # the chart of ROUTE 9 on the right wall, in perspective
    q = [(bx2 + 4, by1 + 18), (ox2 - 4, by1 + 8), (ox2 - 4, by1 + 70), (bx2 + 4, by1 + 66)]
    v.poly([(x + d, y + e) for (x, y), (d, e) in zip(q, ((-1, -1), (1, -1), (1, 1), (-1, 1)))], BLACK)
    v.poly(q, BLUE)
    chart = Layer(255)
    for _ in range(14):
        chart.px(rnd.randrange(bx2 + 6, ox2 - 5), rnd.randrange(by1 + 20, by1 + 64), WHITE)
    pts = [(bx2 + 7, by1 + 58), (bx2 + 11, by1 + 46), (bx2 + 9, by1 + 36),
           (bx2 + 15, by1 + 28), (ox2 - 8, by1 + 20)]
    for (ax, ay), (bx_, by_) in zip(pts, pts[1:]):
        n = max(abs(bx_ - ax), abs(by_ - ay))
        for k in range(0, n, 2):
            chart.px(ax + (bx_ - ax) * k // n, ay + (by_ - ay) * k // n, YELLOW)
    for ax, ay in pts:
        chart.rect(ax, ay, ax + 1, ay + 1, LRED)
    chart.rect(pts[-1][0] - 1, pts[-1][1] - 1, pts[-1][0] + 1, pts[-1][1] + 1, LMAGENTA)
    m = (chart.a != 255) & (v.a == BLUE)
    v.a[m] = chart.a[m]
    # red emergency lamps on the left wall
    for y in (40, 70):
        v.ellipse(18, y, 3, 4, BLACK)
        v.ellipse(18, y, 2, 3, LRED)
    import post3
    if post3.ON:
        post3.ctl(v)
    box_control(p, ox1, ox2, bx1, bx2)
    # the black foreground: a bundle of cables down the right, a hanging
    # monitor arm on the left, a railing along the front
    fg = Layer(255)
    fg.rect(0, 0, 159, 12, BLACK)
    fg.poly([(0, 12), (30, 12), (14, 22), (0, 30)], BLACK)
    fg.rect(20, 12, 23, 36, BLACK)                          # the monitor arm
    fg.rect(12, 36, 30, 48, BLACK)                          # its monitor
    for k, (x, sag) in enumerate(((112, 10), (120, 14), (128, 8))):
        _cable(fg, x, 12, 146, 40 + k * 6, sag, 2)
    fg.rect(146, 30, 152, 167, BLACK)                       # cables down the right
    fg.rect(143, 60, 155, 66, BLACK)                        # a clamp
    fg.poly([(0, 167), (0, 158), (159, 158), (159, 167)], BLACK)
    fg.hline(0, 159, 152, BLACK)                            # a railing
    for x in range(10, 160, 30):
        fg.rect(x, 152, x + 1, 158, BLACK)
    foreground(p, fg)
    return p


def view_air_door():
    """View 6: the inner door's leaves, closed -> open (5 cels)."""
    lx1, ly1, lx2, ly2 = AIR_LEAVES
    w, h = lx2 - lx1 + 1, ly2 - ly1 + 1
    cels = []
    for k in range(5):
        lay = Layer(255)
        mid = w // 2
        lw = max(1, mid - k * 2)
        lay.rect(0, 0, lw - 1, h - 1, LGREY)
        lay.rect(w - lw, 0, w - 1, h - 1, LGREY)
        lay.vline(lw - 1, 0, h - 1, BLACK)
        lay.vline(w - lw, 0, h - 1, BLACK)
        if lw > 2:
            lay.rect(0, 14, lw - 2, 21, BROWN)
            lay.rect(w - lw + 1, 14, w - 1, 21, BROWN)
        if k == 0:
            text(lay, mid - text_w("E-908") // 2 + 1, 16, "E-908", BLACK)
        cels.append(_cel(lay, w, h))
    return build_view([cels], "Inner door")



FOREGROUND = {8: fg_blistervale, 10: fg_ploxx, 11: fg_gibbonia}


def build(out_dir, preview_dir=None):
    pics = {5: air_room(), 6: stern(), 7: middle(), 9: bow(), 12: ctl_room()}
    for r in MAIL:
        pics[r] = mail_room(r)
    for n, p in pics.items():
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    views = {6: view_air_door(), 13: view_lift(), 14: view_shutter(), 15: view_things()}
    for n, data in views.items():
        with open(f"{out_dir}/view/{n}.agiview", "wb") as f:
            f.write(data)
