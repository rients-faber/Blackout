"""GGW 3, round 23: the landing on BLISTERVALE, the frogs in hiding.

Pic 133: the swamp of pic 35 with every Blistervaler hidden: eyes peep
over the lily pads and out of the reeds, dark hut windows with eyes,
blowpipes poking out of the reeds at the landing pad.
View 27:
 0 GRANNY RIBBET talking (2 cels), 1 Granny hopping (2 cels), 2 a
 blowpipe dart flying left, 3 a dart flying right, 4 a hero lying flat
 (the ambush: Stanley, Plum, Binny = cels 0-2), 5 the SCARLET THUNDER
 from the front at the heroes' scale (80x47, on the pad).
The heroes themselves walk out in their own views (1/25, 60, 74, 11).
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tools"), HERE,
                os.path.join(HERE, "deel1"), os.path.join(HERE, "deel2")]
from agi import *                                    # noqa: E402

# where things stand on pic 133/35 (bottom-left corners for position())
FOOT = {"stanley": (59, 162), "plum": (72, 162), "binny": (84, 162), "pidge": (66, 150)}
GRANNY_AT = (100, 160)       # where she stops (on the lily pad), facing the heroes
SHIP_AT = (40, 129)          # view 27 loop 5 on the pad


def half(cel):
    """A Cel at half size: each 2x2 block takes its commonest colour when
    at least two of its pixels are drawn (black outlines win ties)."""
    w, h = (cel.w + 1) // 2, (cel.h + 1) // 2
    pix = []
    for j in range(h):
        row = []
        for i in range(w):
            vals = [cel.pix[y][x] for y in (2 * j, 2 * j + 1) for x in (2 * i, 2 * i + 1)
                    if y < cel.h and x < cel.w and cel.pix[y][x] is not None]
            if len(vals) < 2:
                row.append(None)
                continue
            best = max(set(vals), key=lambda c: (vals.count(c), c != BLACK and 0 or 1))
            row.append(best)
        pix.append(row)
    c = Cel.__new__(Cel)
    c.pix, c.w, c.h = pix, w, h
    return c


def lay_cel(draw, w, h):
    lay = Layer(255)
    draw(lay)
    a = lay.a[:h, :w]
    c = Cel.__new__(Cel)
    c.pix = [[None if v == 255 else int(v) for v in row] for row in a]
    c.w, c.h = w, h
    return c


def granny(v, cx, base, mouth=False, hop=0):
    """GRANNY RIBBET: the eldest Blistervaler (flight3.frog's body), heavy
    eyelids, a lilac shawl round her shoulders, a crooked walking stick."""
    import flight3
    b = base - hop
    if flight3.NEW_BLV:
        import blister3
        blister3.alien(v, cx, b, 0, mouth, lids=True)
        v.line(cx - 10, base, cx - 9, b - 16, BROWN)                # a twisted stick
        v.px(cx - 10, b - 17, BROWN)
        v.px(cx - 11, b - 18, LMAGENTA)                             # a glowing bead on it
        v.line(cx - 8, b - 13, cx - 9, b - 14, LGREEN)              # her hand on it
        v.poly([(cx - 6, b - 13), (cx + 6, b - 13), (cx + 3, b - 7), (cx - 3, b - 7)], BLACK)
        v.poly([(cx - 5, b - 13), (cx + 5, b - 13), (cx + 2, b - 8), (cx - 2, b - 8)], MAGENTA)
        v.px(cx, b - 9, LMAGENTA)
        v.px(cx - 3, b - 12, LMAGENTA)
        v.px(cx + 3, b - 12, LMAGENTA)
        for wx, wy in ((cx - 2, b - 29), (cx + 3, b - 28), (cx + 4, b - 25)):
            v.px(wx, wy, GREEN)                                      # age spots
        return
    flight3.frog(v, cx, b, 0, GREEN, mouth, lids=True)
    v.line(cx - 9, base, cx - 9, b - 13, BROWN)                     # the stick, in her hand
    v.hline(cx - 10, cx - 8, b - 13, BROWN)
    v.poly([(cx - 5, b - 15), (cx + 5, b - 15), (cx + 2, b - 9), (cx - 2, b - 9)], BLACK)
    v.poly([(cx - 4, b - 15), (cx + 4, b - 15), (cx + 1, b - 10), (cx - 1, b - 10)], MAGENTA)
    v.px(cx, b - 11, LMAGENTA)
    for wx, wy in ((cx - 2, b - 19), (cx + 3, b - 18)):
        v.px(wx, wy, DGREY)                                          # warts


def peeping_eyes(v, x, y, look=0):
    """Two frog eyes just above something (water, a pad, a reed bed)."""
    import flight3
    if flight3.NEW_BLV:
        import blister3
        return blister3.peeping(v, x, y, look)
    for ex in (x - 3, x + 3):
        v.ellipse(ex, y, 2, 2, BLACK)
        v.ellipse(ex, y, 1, 1, LGREEN)
        v.px(ex + look, y, BLACK)


def hidden_pic():
    """Pic 133: pic 35 without the frogs, every one of them in hiding."""
    import flight3
    p = flight3.swamp_pic(frogs=False)
    v = p.vis
    # eyes over the lily pads' far edges and out of the water
    for x, y, lk in ((20, 132, 1), (124, 94, 0), (36, 98, 1), (138, 128, -1),
                     (36, 156, 1), (8, 110, 1), (150, 106, -1)):
        peeping_eyes(v, x, y, lk)
    # the huts: windows dark, eyes in them
    if flight3.NEW_BLV:
        for hx, hy, r in flight3.HUTS35:
            cy = hy - r + 2
            for wx, wy in ((hx - r // 2, cy + 1), (hx + r // 2 - 1, cy - 4)):
                v.ellipse(wx, wy, 1, 2, BLACK)
                v.px(wx, wy, MAGENTA)
    for hx, hy in (() if flight3.NEW_BLV else ((18, 70), (138, 68))):
        for wx in (hx - 4, hx + 5):
            v.ellipse(wx, hy - 6, 2, 3, BLACK)
            v.px(wx - 1, hy - 6, YELLOW)
            v.px(wx + 1, hy - 6, YELLOW)
    # blowpipes poking out of the reeds, aimed at the pad
    for x0, y0, x1, y1 in ((22, 124, 32, 120), (18, 132, 30, 129), (138, 122, 128, 118),
                           (142, 130, 131, 127)):
        v.line(x0, y0, x1, y1, BLACK)
        v.line(x0, y0 + 1, x1, y1 + 1, BROWN)
    # and eyes among the reeds behind them
    for x, y, lk in ((14, 126, 1), (146, 124, -1), (10, 140, 1), (150, 142, -1)):
        peeping_eyes(v, x, y, lk)
    return p


def medium_ship():
    """The SCARLET THUNDER from the front at a scale that suits the heroes
    on the pad (sands.red_ship at 1/2: about 80x47)."""
    import numpy as np
    import sands
    big = Layer(255)
    sands.red_ship(big, 80, 120)
    a = big.a
    k = 2

    def d(l):
        for j in range(0, 125, k):
            for i in range(0, 160, k):
                blk = a[j:j + k, i:i + k]
                if (blk != 255).mean() >= 0.5:
                    vals = blk[blk != 255]
                    l.px(i // k, j // k, int(np.bincount(vals).argmax()))
    import bruise
    cels, _ = bruise.cel_of([d])
    return cels[0]


def view_swamp():
    import flight3
    import droid
    import plum
    import stanley
    st = Cel(stanley.FRONT, stanley.UNIFORM)
    pl = Cel(plum.front_frame("stand"), plum.CMAP)
    bi = Cel(droid.front(), droid.CMAP)
    gh = 37 if flight3.NEW_BLV else 27
    gr = [lay_cel(lambda l, m=m: granny(l, 12, gh - 1, m), 24, gh) for m in (False, True)]
    hop = [lay_cel(lambda l, h=h: granny(l, 12, gh - 1, False, h), 24, gh) for h in (0, 3)]
    dart_l = lay_cel(lambda l: (l.hline(0, 1, 0, WHITE), l.hline(2, 6, 0, BROWN), l.px(7, 0, LRED)), 8, 1)
    dart_r = dart_l.mirrored()

    def flat(c):
        """Lying down: the cel turned a quarter (rows become columns)."""
        r = Cel.__new__(Cel)
        r.w, r.h = c.h, c.w
        r.pix = [[c.pix[c.h - 1 - x][y] for x in range(c.h)] for y in range(c.w)]
        return r
    return build_view([gr, hop, [dart_l], [dart_r], [flat(st), flat(pl), flat(bi)],
                       [medium_ship()]], "Blistervale")


def build(out_dir, preview_dir=None):
    p = hidden_pic()
    p.save(f"{out_dir}/pic/133.agipic")
    if preview_dir:
        p.preview(f"{preview_dir}/pic133.png", scale=2)
    with open(f"{out_dir}/view/27.agiview", "wb") as f:
        f.write(view_swamp())


if __name__ == "__main__":
    from PIL import Image
    import flight3
    import droid
    import plum
    import stanley
    out = os.path.join(HERE, "..", "drafts")
    a = hidden_pic().vis.a.copy()
    b = flight3.swamp_pic().vis.a.copy()

    def paste(arr, c, x, y):
        for j, row in enumerate(c.pix):
            for i, px in enumerate(row):
                if px is not None and 0 <= y - c.h + 1 + j < 168 and 0 <= x + i < 160:
                    arr[y - c.h + 1 + j, x + i] = px
    ship = medium_ship()
    paste(a, ship, *SHIP_AT)
    paste(b, ship, *SHIP_AT)
    lay = Layer(255)
    granny(lay, GRANNY_AT[0] + 12, GRANNY_AT[1], True)
    b[lay.a != 255] = lay.a[lay.a != 255]
    for c, k in ((Cel(stanley.FRONT, stanley.UNIFORM), "stanley"),
                 (Cel(plum.front_frame("stand"), plum.CMAP), "plum"),
                 (Cel(droid.front(), droid.CMAP), "binny")):
        paste(b, c, *FOOT[k])
    ims = [render(a, 3), render(b, 3)]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * 2 + 8, h), (40, 40, 40))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * (w + 8), 0))
    sheet.save(os.path.join(out, "v0.17_hidden.png"))
