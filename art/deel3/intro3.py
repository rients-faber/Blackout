"""GGW 3's intro: pics 2-4 and their views.

pic 2  the cockpit of the Rust in Peace (art/rip_cockpit.py, draft 2):
       out of warp, the radio picks up the distress signal; view 2 = the
       radio's red lamp, blinking.
pic 3  the RETURN TO SENDER in space (art/postship.py, draft 1) with an
       airlock on her belly; view 3 = the Rust in Peace coming in (GGW 2's
       view 48), view 4 = the dish antenna's red light.
pic 4  the docking, close up: a stretch of the freighter's belly runs
       across the whole screen, airlock 3 halfway along it; view 5 loop 0 =
       the Rust in Peace (half size) docking underneath, loop 1 = the
       docking tube growing up to the hatch.
"""

import random

from agi import *
import postship
import rip_cockpit
from postship import text

NEW_INTRO = True           # v0.33: rip_cut (pics 2, 16), intro4 (pics 3, 4, 102)
HATCH = (100, 98)          # airlock 3 on the close-up (centre)
HULL_B = 112               # the bottom of the belly on the close-up
if NEW_INTRO:
    HULL_B = 113           # the tube reaches the hatch of airlock 3 (intro4)
TUBE_X, TUBE_Y = 96, 133   # the tube object (bottom left)
RIP_X, RIP_Y = 72, 153     # the docked Rust in Peace (bottom left)


GLASS_PTS = [(rip_cockpit.SCREEN_X, rip_cockpit.WY1), (rip_cockpit.WX2, rip_cockpit.WY1),
             (rip_cockpit.WX2, 92), (rip_cockpit.SCREEN_X + 22, 92)]


def glass_mask():
    """1 where the windscreen's glass is (the frame, strut and glints are 0):
    objects with priority 4 show only there (the warp streaks, the
    freighter growing ahead)."""
    m = Layer(0)
    m.poly(GLASS_PTS, 1)
    sx, y1 = rip_cockpit.SCREEN_X, rip_cockpit.WY1
    for a, b in (((sx, y1), (sx + 22, 92)), ((sx - 1, y1), (sx + 21, 92)),
                 ((sx + 1, y1), (sx + 23, 92)),
                 ((sx + 14, y1), (sx + 28, 92)), ((sx + 20, y1 + 6), (sx + 26, y1 + 20)),
                 ((sx + 30, y1 + 4), (sx + 34, y1 + 12))):
        m.line(a[0], a[1], b[0], b[1], 0)
    m.hline(sx + 22, rip_cockpit.WX2, 92, 0)
    return m


def cockpit_pic():
    """Plum and Binny are in the picture; Stanley is ego (he turns, walks
    to the windscreen). Everything has priority 15 except the glass (4)."""
    import droid
    import plum
    p = Picture()
    rip_cockpit.draw(p.vis)
    binny = droid.front()
    p.vis.sprite(46, rip_cockpit.FLOOR + 5 - len(binny) + 1, binny, droid.CMAP)
    side = plum.SIDE_FRAMES[0]
    p.vis.sprite(104, 104 - len(side) + 1, side, plum.CMAP)
    p.pri.rect(0, 0, 159, 167, 15)
    m = glass_mask()
    p.pri.a[m.a == 1] = 4
    return p


def freighter_pic():
    p = Picture()
    v = p.vis
    postship.draw(v)
    # airlock 3 on her belly, where the Rust in Peace will dock
    x1, y1 = 92, postship.HULL_BOT - 12
    v.rect(x1, y1, x1 + 8, y1 + 9, BLACK)
    for y in range(y1 + 1, y1 + 9):
        for x in range(x1 + 1, x1 + 8):
            v.px(x, y, YELLOW if ((x * 2 + y) // 3) % 2 else BLACK)
    v.rect(x1 + 2, y1 + 2, x1 + 6, y1 + 7, LGREY)
    v.px(x1 + 4, y1 + 4, LRED)
    return p


def big_text(v, x, y, s, c):
    """The tiny font at twice the size."""
    lay = Layer(255)
    w = text(lay, 0, 0, s, c)
    for yy in range(5):
        for xx in range(w):
            if lay.a[yy, xx] != 255:
                v.rect(x + xx * 2, y + yy * 2, x + xx * 2 + 1, y + yy * 2 + 1, c)


def dock_pic():
    """The docking, close up: a stretch of the freighter's belly runs across
    the whole screen (as on pic 3: the red name band, the white slogan band,
    the dark grey belly with RETURN TO SENDER), airlock 3 halfway along it;
    the Rust in Peace docks underneath, the tube goes up to the hatch."""
    rnd = random.Random(404)
    p = Picture()
    v = p.vis
    v.rect(0, 0, 159, 167, BLACK)
    for _ in range(90):
        v.px(rnd.randrange(160), rnd.randrange(168), rnd.choice((WHITE, LGREY, DGREY, DGREY)))
    top, bot = 4, HULL_B
    v.rect(0, top, 159, bot, LGREY)
    for x in range(8, 160, 30):                        # plating
        v.vline(x, top, 78, DGREY)
    v.rect(0, 10, 159, 30, RED)                        # the name band
    v.hline(0, 159, 10, LRED)
    v.hline(0, 159, 31, BLACK)
    big_text(v, -6, 16, "POSTAL SERVIC", YELLOW)
    for x, y in ((24, 13), (70, 27), (118, 12), (140, 26)):   # flaking
        v.rect(x, y, x + 2, y + 1, LGREY)
    v.rect(0, 44, 159, 58, WHITE)                      # the slogan band
    big_text(v, -14, 47, "DELIVER. EVENTU", BLACK)
    v.rect(0, 79, 159, bot, DGREY)                     # the belly
    v.hline(0, 159, 79, BLACK)
    big_text(v, 2, 84, "TO SEN", LGREY)
    for x, y0, n in ((20, 34, 8), (52, 60, 12), (128, 34, 7), (150, 62, 10)):   # rust
        for k in range(n):
            if v.a[y0 + k, x] == LGREY:
                v.px(x, y0 + k, BROWN)
    v.hline(0, 159, top, BLACK)
    v.hline(0, 159, bot, BLACK)
    # airlock 3 on the belly, halfway along: a hatch in a hazard frame
    cx, cy = HATCH
    x1, y1, x2, y2 = cx - 12, cy - 12, cx + 12, cy + 12
    v.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, BLACK)
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            v.px(x, y, YELLOW if ((x * 2 + y) // 4) % 2 else BLACK)
    v.rect(x1 + 4, y1 + 4, x2 - 4, y2 - 4, BLACK)
    v.rect(x1 + 5, y1 + 5, x2 - 5, y2 - 5, LGREY)
    v.hline(x1 + 5, x2 - 5, cy, DGREY)
    v.rect(cx - 1, y1 + 7, cx + 1, y1 + 8, LRED)
    text(v, x2 + 4, y1 + 2, "AIRLOCK", WHITE)
    text(v, x2 + 4, y1 + 9, "3", YELLOW)
    # bits of post drifting past
    for x, y in ((12, 140), (40, 120), (130, 150), (150, 124)):
        v.rect(x, y, x + 3, y + 2, WHITE)
        v.px(x + 1, y + 1, LGREY)
    return p


# ---------------------------------------------------------------------------

def layer_cel(draw, w, h):
    lay = Layer(255)
    draw(lay)
    a = lay.a[:h, :w]
    cel = Cel.__new__(Cel)
    cel.pix = [[None if c == 255 else int(c) for c in row] for row in a]
    cel.w, cel.h = w, h
    return cel


def view_radio_lamp():
    """View 2: the radio's lamp, lit / dark."""
    on = layer_cel(lambda l: l.rect(0, 0, 2, 2, LRED), 3, 3)
    off = layer_cel(lambda l: l.rect(0, 0, 2, 2, RED), 3, 3)
    return build_view([[on, off]], "Radio lamp")


def view_antenna():
    """View 4: the dish's red light, on (with a ring) and off."""
    def on(l):
        l.rect(2, 2, 3, 2, LRED)
        for x, y in ((1, 1), (4, 1), (1, 3), (4, 3), (0, 2), (5, 2)):
            l.px(x, y, RED)
    on_ = layer_cel(on, 6, 5)
    off = layer_cel(lambda l: l.rect(2, 2, 3, 2, DGREY), 6, 5)
    return build_view([[on_, off]], "Antenna")


def rip_half():
    """The Rust in Peace at half size, nose to the left (GGW 2's rip_full)."""
    import fuzzbol
    from ploxx_rooms import rip_full
    lay = fuzzbol._layer()
    rip_full(lay)
    pix = {}
    for y in range(70, 136, 2):
        for x in range(20, 142, 2):
            c = lay.a[y, x]
            if c != fuzzbol.TRANS:
                pix[((x - 20) // 2, (y - 70) // 2)] = int(c)
    w = max(x for x, y in pix) + 1
    h = max(y for x, y in pix) + 1

    def d(l):
        for (x, y), c in pix.items():
            l.px(x, y, c)
    return layer_cel(d, w, h)


def view_dock():
    """View 5: 0 the Rust in Peace, 1 the docking tube growing up from her
    roof to the hatch (5 cels; AGI anchors cels at the bottom)."""
    tube = []
    full = TUBE_Y - HULL_B
    for h in (4, 8, 12, 16, full):
        def d(l, h=h):
            l.rect(0, 0, 8, h - 1, BLACK)
            for y in range(1, h - 1):
                l.hline(1, 7, y, BROWN if (y // 2) % 2 else DGREY)
            l.vline(1, 1, h - 2, YELLOW if h == full else LGREY)
        tube.append(layer_cel(d, 9, h))
    rip = rip_half()
    if NEW_INTRO:
        rip = rip.mirrored()        # nose to the right, as on pic 3
    return build_view([[rip], tube], "Docking")


def view_film():
    """View 16, the intro's film effects:
    0 warp streaks in the windscreen (36x58 at (112,91), shrinking to stars),
    1 the RETURN TO SENDER growing ahead (30x24 at (118,72)),
    2 a speech bubble (7x6), 3 the scanner blip (7x3 at (131,101))."""
    rnd = random.Random(77)
    streaks = [(rnd.randrange(0, 36), rnd.randrange(1, 57), rnd.choice((WHITE, LCYAN, LGREY)))
               for _ in range(22)]
    warp = []
    for n in (30, 18, 9, 3, 1):
        def d(l, n=n):
            for x, y, c in streaks:
                l.hline(max(0, x - n), x, y, c)
        warp.append(layer_cel(d, 36, 58))
    # the freighter, from pic 3, at shrinking sizes
    big = Layer(BLACK)
    postship.draw(big)
    region = big.a[5:117, 0:152]
    grow = []
    for k in (30, 19, 13, 9, 7, 5):
        h, w = region.shape[0] // k, region.shape[1] // k

        def d(l, k=k, h=h, w=w):
            ox, oy = (30 - w) // 2, (24 - h) // 2
            for j in range(h):
                for i in range(w):
                    blk = region[j * k:(j + 1) * k, i * k:(i + 1) * k]
                    if (blk != BLACK).mean() > 0.5:
                        c = blk[k // 2, k // 2]
                        if c == BLACK:
                            c = DGREY
                        l.px(ox + i, oy + j, int(c))
        grow.append(layer_cel(d, 30, 24))

    def bubble(dots):
        def d(l):
            l.rect(1, 0, 5, 4, WHITE)
            l.rect(0, 1, 6, 3, WHITE)
            l.rect(2, 5, 3, 5, WHITE)
            if dots:
                for x in (1, 3, 5):
                    l.px(x, 2, BLACK)
        return layer_cel(d, 7, 6)

    def blip(on):
        def d(l):
            l.rect(0, 0, 6, 2, BLACK)
            l.hline(0, 6, 1, GREEN)
            if on:
                l.rect(2, 0, 4, 2, LGREEN)
                l.px(3, 1, WHITE)
        return layer_cel(d, 7, 3)
    import intro4
    return build_view([warp, grow, [bubble(True), bubble(False)], [blip(True), blip(False)],
                       intro4.flash_cels()], "Intro film")


def build(out_dir, preview_dir=None):
    pics = ((2, cockpit_pic()), (3, freighter_pic()), (4, dock_pic()))
    if NEW_INTRO:
        import intro4
        import rip_cut
        pics = ((2, rip_cut.nose_pic()), (3, intro4.freighter_pic()), (4, intro4.dock_pic()),
                (102, intro4.warp_exit_pic()))
    for n, p in pics:
        p.save(f"{out_dir}/pic/{n}.agipic")
        if preview_dir:
            p.preview(f"{preview_dir}/pic{n}.png", scale=2)
    import fuzzbol
    views = {2: view_radio_lamp(), 3: build_view(fuzzbol.view48(), "Rust in Peace"),
             4: view_antenna(), 5: view_dock(), 16: view_film()}
    for n, data in views.items():
        with open(f"{out_dir}/view/{n}.agiview", "wb") as f:
            f.write(data)
