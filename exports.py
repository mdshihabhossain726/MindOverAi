"""PDF and poster exports for MindOverAI. Needs: pip install reportlab pillow"""
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image as RLImage, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from toolkit_data import POSTERS, TOOLKIT

INK, SAGE = colors.HexColor("#10303a"), colors.HexColor("#2b8a7e")
DIRS = [Path("C:/Windows/Fonts"), Path("/Library/Fonts"), Path("/usr/share/fonts/truetype/dejavu")]
PAIRS = [("Nirmala.ttf", "NirmalaB.ttf"), ("segoeui.ttf", "segoeuib.ttf"), ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf"), ("arial.ttf", "arialbd.ttf")]


def _fonts():
    for reg, bold in PAIRS:
        for d in DIRS:
            if (d / reg).exists() and (d / bold).exists():
                return str(d / reg), str(d / bold)
    return None, None


REG, BOLD = _fonts()
if REG:
    pdfmetrics.registerFont(TTFont("MOA", REG))
    pdfmetrics.registerFont(TTFont("MOA-B", BOLD))
FN, FB = ("MOA", "MOA-B") if REG else ("Helvetica", "Helvetica-Bold")


def _st(name, size, bold=False, color=colors.HexColor("#1d2b2f"), lead=None, after=6, **kw):
    return ParagraphStyle(name, fontName=FB if bold else FN, fontSize=size, leading=lead or size * 1.45,
                          textColor=color, spaceAfter=after, **kw)


S = dict(title=_st("t", 30, True, INK, after=10), sub=_st("s", 14, False, colors.HexColor("#5b6e72"), after=14),
         h1=_st("h1", 22, True, INK, after=12), h2=_st("h2", 14, True, SAGE, after=3, spaceBefore=10),
         p=_st("p", 11.5, after=6), small=_st("sm", 9.5, False, colors.HexColor("#5b6e72")))


def _p(text, style):
    return Paragraph(escape(text).replace("\n", "<br/>"), S[style])


def _footer(c, doc):
    c.saveState()
    c.setFont(FN, 8.5)
    c.setFillColor(colors.HexColor("#5b6e72"))
    c.drawString(2 * cm, 1.2 * cm, "MindOverAI - peer education, not therapy or professional advice")
    c.drawRightString(A4[0] - 2 * cm, 1.2 * cm, str(doc.page))
    c.restoreState()


def _build(path, title, flow):
    SimpleDocTemplate(str(path), pagesize=A4, leftMargin=2.2 * cm, rightMargin=2.2 * cm, topMargin=2.2 * cm,
                      bottomMargin=2 * cm, title=title, author="MindOverAI").build(flow, onFirstPage=_footer, onLaterPages=_footer)


def _bar():
    t = Table([[""]], colWidths=[2 * cm], rowHeights=[4])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), SAGE)]))
    t.hAlign = "LEFT"
    return t


def evidence_pdf(path, entries, evdir):
    f = [_p("Evidence notes", "title"), _bar(), Spacer(1, 8), _p("Private record kept on the user's own device.", "sub")]
    for e in entries:
        f.append(_p(f"{e.get('p') or 'Platform not set'}   {e.get('d', '')}", "h2"))
        if e.get("n"):
            f.append(_p(e["n"], "p"))
        for name in e.get("img", []):
            try:
                w, h = Image.open(evdir / name).size
                k = min(12 * cm / w, 9 * cm / h)
                f += [RLImage(str(evdir / name), w * k, h * k, hAlign="LEFT"), Spacer(1, 6)]
            except Exception:
                f.append(_p(f"[image not found: {name}]", "small"))
    _build(path, "Evidence notes", f)


def toolkit_pdf(path, help_rows):
    f = [Spacer(1, 6 * cm), _p("MindOverAI", "title"), _bar(), Spacer(1, 8),
         _p("Psychosocial toolkit", "h1"),
         _p("For young people facing deepfake abuse and cyberbullying in Bangladesh.", "sub"),
         _p("This toolkit is peer education. It is not therapy, diagnosis or professional advice. If you are in danger, call 999.", "p"),
         PageBreak(), _p("Contents", "h1")]
    f += [_p(t, "p") for t, _ in TOOLKIT]
    for title, subs in TOOLKIT:
        f += [PageBreak(), _p(title, "h1"), _bar(), Spacer(1, 10)]
        for h, tx in subs:
            if h:
                f.append(_p(h, "h2"))
            f.append(_p(tx, "p"))
    f.append(_p("Verify every number with the official source before use.", "small"))
    _build(path, "MindOverAI toolkit", f)


def pamphlet_pdf(path, help_rows):
    f = [_p("You are not alone", "title"), _bar(), Spacer(1, 8), _p("What to do after an online shock", "sub"),
         _p("1. Pause. Stop scrolling. Breathe out slowly.\n2. Notice. Name what happened and how you feel.\n3. Choose one step: tell someone you trust, save evidence, report, or call for help.", "p"),
         _p("It is never your fault.", "h1"), _p("Do not pay, do not reply to threats, and do not forward the image. Save the link and date.", "p"), _p("Help numbers", "h1")]
    for name, num, _ in help_rows[:6]:
        f.append(_p(f"{name}:  {num}", "p"))
    _build(path, "Quick-help pamphlet", f)


def _pil(size, bold):
    p = BOLD if bold else REG
    return ImageFont.truetype(p, size) if p else ImageFont.load_default()


def _wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def poster_png(path, head, body, foot, bg):
    W, H = 1080, 1500
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    hf, bf, ff, sf = _pil(100, True), _pil(46, False), _pil(52, True), _pil(36, False)
    y = 170
    for ln in _wrap(d, head, hf, W - 200):
        d.text((100, y), ln, font=hf, fill="white")
        y += 124
    d.rectangle([100, y + 20, 260, y + 30], fill="#f0b429")
    y += 90
    for ln in _wrap(d, body, bf, W - 200):
        d.text((100, y), ln, font=bf, fill="white")
        y += 68
    d.rounded_rectangle([100, H - 330, W - 100, H - 130], radius=30, fill="white")
    d.text((140, H - 300), foot[0], font=ff, fill=bg)
    d.text((140, H - 220), foot[1], font=sf, fill="#33464a")
    d.text((100, H - 90), "MindOverAI", font=sf, fill="white")
    im.save(path)


def save_posters(folder):
    folder = Path(folder)
    for i, ((h, b, f), bg) in enumerate(zip(POSTERS, ["#1f6d63", "#2d5f86", "#7a3b6b"]), 1):
        poster_png(folder / f"MindOverAI-poster-{i}.png", h, b, f, bg)
    return len(POSTERS)
