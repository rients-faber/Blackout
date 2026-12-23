"""The story of BLACKOUT as a PDF for the author (in Dutch): the tale day by
day, every picture of the game numbered in game order, and a gallery of all
figures and vehicles. The text and the lists are in tools/story_data.py; the
pictures are ScummVM screenshots (tools/story_shots/) or drawn from src/ by
tools/story_scenes.py (run ./build.sh first).
usage: python3 tools/make_story_pdf.py OUT.pdf VERSION"""
import io
import os
import sys

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (CondPageBreak, Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import story_scenes as S                            # noqa: E402
from story_data import CAST, CHAPTERS, FIELDS, PARTS  # noqa: E402

FONTS = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Sans", FONTS + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("SansB", FONTS + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="SansB")

INK = colors.HexColor("#1b1b2a")
RED = colors.HexColor("#b3202a")
BODY = ParagraphStyle("body", fontName="Sans", fontSize=10.5, leading=15.5, textColor=INK,
                      spaceAfter=7)
LEAD = ParagraphStyle("lead", parent=BODY, fontName="Sans", fontSize=11, leading=16,
                      textColor=colors.HexColor("#444455"))
H1 = ParagraphStyle("h1", fontName="SansB", fontSize=20, leading=25, textColor=RED,
                    spaceBefore=4, spaceAfter=3)
KICK = ParagraphStyle("kick", fontName="SansB", fontSize=8.5, leading=11,
                      textColor=colors.HexColor("#777788"), spaceAfter=0)
CAP = ParagraphStyle("cap", fontName="Sans", fontSize=8, leading=10.5,
                     textColor=colors.HexColor("#555566"), alignment=TA_CENTER)
NAME = ParagraphStyle("name", fontName="SansB", fontSize=10.5, leading=14, textColor=INK)
DESC = ParagraphStyle("desc", fontName="Sans", fontSize=9.2, leading=13, textColor=INK)
TITLE = ParagraphStyle("title", fontName="SansB", fontSize=30, leading=36, textColor=RED,
                       alignment=TA_CENTER)
SUB = ParagraphStyle("sub", fontName="Sans", fontSize=13, leading=19, textColor=INK,
                     alignment=TA_CENTER)

PAGE_W = A4[0] - 36 * mm                            # the text column
COL = (PAGE_W - 6 * mm) / 2                         # a picture in a two-column grid


def flow(im, width):
    buf = io.BytesIO()
    im.save(buf, "PNG")
    buf.seek(0)
    return Image(buf, width=width, height=width * im.height / im.width)


FIELD = {f[0]: (n, f) for n, f in enumerate(FIELDS, 1)}
SIZE = (960, 605)                                   # as story_scenes.scene(scale=3)


def picture(key):
    """The picture of one field: its screenshot, or drawn from src/."""
    pic = FIELD[key][1][2]
    shot = os.path.join(HERE, "story_shots", key + ".png")
    if not os.path.exists(shot):
        return S.scene(pic, scale=3)
    im = PILImage.open(shot).convert("RGB")
    return im.resize((960, 720) if key == "title" else SIZE, PILImage.NEAREST)


def cell(key, long=False):
    n, (_, room, pic, _, title, caption) = FIELD[key]
    out = [flow(picture(key), COL), Spacer(1, 1.5 * mm)]
    if long:
        out += [Paragraph(f"<b>{n}. {title}</b>", CAP), Paragraph(caption, CAP),
                Paragraph(f"<font color='#999999'>kamer {room} · plaatje {pic}</font>", CAP)]
    else:
        out += [Paragraph(f"{n}. {title}", CAP)]
    return out


def grid(keys, long=False):
    rows = []
    for i in range(0, len(keys), 2):
        pair = [cell(k, long) for k in keys[i:i + 2]]
        if len(pair) == 1:
            pair.append("")
        rows.append(pair)
    t = Table(rows, colWidths=[COL + 3 * mm, COL + 3 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 1.5 * mm),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 1.5 * mm),
                           ("TOPPADDING", (0, 0), (-1, -1), 1.5 * mm),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5 * mm)]))
    return t


def chapter(kicker, title, lead, blocks):
    """blocks: strings (paragraphs) and lists of field keys (a picture row)."""
    out = [CondPageBreak(120 * mm),                 # a chapter runs on if there is room
           Paragraph(kicker, KICK), Paragraph(title, H1), Paragraph(lead, LEAD)]
    for b in blocks:
        out.append(Paragraph(b, BODY) if isinstance(b, str) else grid(b))
    out.append(Spacer(1, 7 * mm))
    return out


def fields():
    out = [Paragraph("ALLE BEELDEN", KICK), Paragraph("De speelvelden", H1),
           Paragraph(f"Alle {len(FIELDS)} beelden van het spel, genummerd in de volgorde van het "
                     "spel. Noem bij een opmerking het nummer.", LEAD)]
    for p, name in enumerate(PARTS):
        keys = [f[0] for f in FIELDS if f[3] == p]
        head = Paragraph(name.upper(), ParagraphStyle("g", parent=KICK, textColor=RED,
                                                      spaceBefore=8, spaceAfter=4))
        out += [CondPageBreak(75 * mm), head, grid(keys, long=True)]
    return out


def art(c):
    """A gallery picture as a transparent image at 2 screen pixels a column."""
    if c[0] == "pic":
        _, n, x0, y0, x1, y1 = c
        im = S.scene(n, scale=1).convert("RGBA")
        return im.crop((x0 * 2, round(y0 * 1.2), x1 * 2, round(y1 * 1.2)))
    im = S.cel_image(*c, scale=1)
    return im.crop(im.getbbox())


def sprites(cels, box_w=54 * mm, box_h=30 * mm):
    """The cels side by side on a dark card, as large as fits."""
    ims = [art(c) for c in cels]
    gap = 6
    w = sum(i.width for i in ims) + gap * (len(ims) - 1)
    h = max(i.height for i in ims)
    cw, ch = int(box_w / mm * 8), int(box_h / mm * 8)
    k = min((cw - 16) / w, (ch - 16) / h, 6)
    k = int(k) if k >= 1 else k
    card = PILImage.new("RGB", (cw, ch), (38, 38, 60))
    x = (cw - w * k) / 2
    for im in ims:
        big = im.resize((round(im.width * k), round(im.height * k)), PILImage.NEAREST)
        card.paste(big, (round(x), round((ch + h * k) / 2 - big.height)), big)
        x += big.width + gap * k
    return flow(card, box_w)


def cast():
    out = [Paragraph("GALERIJ", KICK), Paragraph("Figuren en voertuigen", H1),
           Paragraph("Zoals ze in het spel getekend zijn.", LEAD)]
    for group, people in CAST:
        rows = [[sprites(cels), [Paragraph(name, NAME), Paragraph(desc, DESC)]]
                for name, desc, cels in people]
        t = Table(rows, colWidths=[58 * mm, PAGE_W - 58 * mm])
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 0),
                               ("TOPPADDING", (0, 0), (-1, -1), 1.5 * mm),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5 * mm),
                               ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#ccccd6"))]))
        head = Paragraph(group.upper(), ParagraphStyle("g", parent=KICK, textColor=RED,
                                                      spaceBefore=9, spaceAfter=3))
        if len(people) < 5:
            out.append(KeepTogether([head, t]))
        else:
            out += [CondPageBreak(75 * mm), head, t]
    return out


def main():
    out_path = sys.argv[1]
    version = sys.argv[2] if len(sys.argv) > 2 else ""
    used = [k for c in CHAPTERS for b in c[3] if isinstance(b, list) for k in b]
    assert all(k in FIELD for k in used), [k for k in used if k not in FIELD]
    doc = SimpleDocTemplate(out_path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=16 * mm, bottomMargin=16 * mm,
                            title="BLACKOUT: het verhaal",
                            author="Rients")

    def footer(canvas, d):
        canvas.setFont("Sans", 7.5)
        canvas.setFillColor(colors.HexColor("#888899"))
        canvas.drawString(18 * mm, 9 * mm, "BLACKOUT · het verhaal"
                          + (f" · spelversie {version}" if version else ""))
        canvas.drawRightString(A4[0] - 18 * mm, 9 * mm, str(d.page))

    story = [Spacer(1, 6 * mm), flow(picture("title"), PAGE_W),
             Spacer(1, 8 * mm), Paragraph("Het verhaal", TITLE), Spacer(1, 3 * mm),
             Paragraph("BLACKOUT<br/>met Mitchell en Murphy", SUB),
             Spacer(1, 6 * mm),
             Paragraph("Het verhaal van begin tot eind, alle speelvelden, alle figuren en "
                       "voertuigen.", SUB),
             Spacer(1, 10 * mm),
             Paragraph("<font color='#b3202a'><b>LET OP: SPOILERS.</b></font> Dit boekje verklapt "
                       "het hele spel, ook hoe de puzzels aflopen en beide eindes.", SUB),
             PageBreak()]
    for c in CHAPTERS:
        story += chapter(*c)
    story += [PageBreak()] + fields()
    story += [PageBreak()] + cast()
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(out_path)


if __name__ == "__main__":
    main()
