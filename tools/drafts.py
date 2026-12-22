"""Draft pictures for the author's review, before they go into the game.

Switches the draft flags on (city.JUNGLE etc.), builds the pictures and
writes previews to drafts/: drafts/pic16.png etc., and drafts/compare.png
with the current picture (left) next to the draft (right).

    python3 tools/drafts.py [numbers]   (e.g. 17 18 24: only those)
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(ROOT, "art"), os.path.join(ROOT, "art", "deel1"),
                os.path.join(ROOT, "art", "deel2")]

from PIL import Image, ImageDraw   # noqa: E402

# Import the room modules to draft here and switch on their draft flags,
# e.g.:  import room5_bar; room5_bar.NEW_LOOK = True

# (number in the author's PDF, picture number, builder)
import haggle2   # noqa: E402

DRAFTS = [
    (139, 139, haggle2.space_pic),
    (140, 140, haggle2.dock_pic),
    (141, 141, haggle2.market_pic),
    (142, 142, haggle2.hall_pic),
]


def main():
    out = os.path.join(ROOT, "drafts")
    os.makedirs(out, exist_ok=True)
    rows = []
    only = [int(a) for a in sys.argv[1:]]
    for num, pic, fn in DRAFTS:
        if only and num not in only:
            continue
        p = fn()
        path = f"{out}/pic{pic}.png"
        p.preview(path, scale=2, with_pri=False)
        new = Image.open(path).convert("RGB")
        oldp = os.path.join(ROOT, f"preview/pic{pic}.png")
        old = Image.open(oldp).convert("RGB")
        w, h = old.size
        if w > h * 2.5:
            old = old.crop((0, 0, (w - 8) // 2, h))
        old = old.resize(new.size)
        rows.append((num, pic, old, new))
    W, H = rows[0][3].size
    sheet = Image.new("RGB", (2 * W + 30, len(rows) * (H + 30) + 10), "white")
    d = ImageDraw.Draw(sheet)
    for i, (num, pic, old, new) in enumerate(rows):
        y = 10 + i * (H + 30)
        d.text((10, y), f"{num}: oud (pic {pic})", fill="black")
        d.text((W + 20, y), f"{num}: nieuw", fill="black")
        sheet.paste(old, (10, y + 14))
        sheet.paste(new, (W + 20, y + 14))
    sheet.save(f"{out}/compare.png")
    print("drafts written to", out)


if __name__ == "__main__":
    main()
