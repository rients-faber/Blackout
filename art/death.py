"""VIEW 85: the picture shown beside the message when Mitchell dies (logic
94: object o15 at (6,66), the text beside it). Sober: evening, the dark
city without a single light, Mitchell's backpack left on the ground and
Murphy sitting beside it, waiting. 34 x 46, one cel."""

from agi import *                                    # noqa: F401,F403
import heroes

W_, H_ = 34, 46

PACK = [                   # the backpack, standing on the ground
    "...kkkk....",
    "..knnnnk...",
    ".knnnnnnk..",
    "knnnnnnnnk.",
    "knyyyyyynk.",
    "knnnnnnnnk.",
    "kndddddnnkk",
    "kndnnndnnnk",
    "kndddddnnnk",
    "knnnnnnnnk.",
    ".kkkkkkkk..",
]


def portrait():
    g = heroes.Fig(W_, H_)
    for y in range(H_):
        for x in range(W_):
            edge = x in (0, W_ - 1) or y in (0, H_ - 1)
            inner = x in (1, W_ - 2) or y in (1, H_ - 2)
            if edge:
                ch = "k"
            elif inner:
                ch = "d"
            elif y < 30:
                ch = "b"                             # the evening sky
            else:
                ch = "l"                             # the pavement
            g.a[y][x] = ch
    # the city against the evening sky: not one light
    sky = [(2, 20, 4), (7, 14, 3), (11, 22, 2), (14, 17, 4), (19, 23, 3),
           (23, 12, 3), (27, 19, 2), (30, 24, 2)]
    for x0, top, w in sky:
        for y in range(top, 30):
            for x in range(x0, min(W_ - 2, x0 + w)):
                g.a[y][x] = "k"
    for x, y in ((5, 6), (16, 5), (27, 7), (20, 9), (9, 10), (30, 13)):
        g.a[y][x] = "l"                              # stars: the only lights
    for x in range(2, W_ - 2):                       # the kerb
        g.a[30][x] = "k"
    for x in range(4, 30):                           # their shadow
        g.a[41][x] = "d"
    for j, row in enumerate(PACK):
        for i, ch in enumerate(row):
            if ch != ".":
                g.a[30 + j][4 + i] = ch
    dog = heroes.murphy_poses()[0][0]
    inv = {v: k for k, v in heroes.CMAP.items() if k != "k"}
    inv[BLACK] = "k"
    for j, row in enumerate(dog.pix):
        for i, p in enumerate(row):
            if p is not None:
                g.a[41 - dog.h + j][18 + i] = inv[p]
    return g.rows()


def build(out_dir, preview_dir=None):
    loops = [[Cel(portrait(), heroes.CMAP)]]
    open(f"{out_dir}/view/85.agiview", "wb").write(build_view(loops))
    if preview_dir:
        preview_cels(loops[0], f"{preview_dir}/view85.png", scale=8)
