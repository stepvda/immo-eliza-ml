# -*- coding: utf-8 -*-
"""Build the Immo Eliza explainer PowerPoint from deck.py + assets/."""
import os
import importlib.util
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_AUTO_SIZE
from pptx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT_PPTX = "/Users/nstephane/Dev/AI_Data_Science_training/immo-eliza-ml/reports/Immo_Eliza_ML_Explained.pptx"

# load deck.py
spec = importlib.util.spec_from_file_location("deck", os.path.join(HERE, "deck.py"))
deck = importlib.util.module_from_spec(spec); spec.loader.exec_module(deck)
SLIDES = deck.SLIDES; T = deck.THEME; BRAND = deck.BRAND

FONT = "Helvetica Neue"
FONT_BOLD = "Helvetica Neue"


def C(hexstr):
    return RGBColor.from_string(hexstr.lstrip("#"))


BG = C(T["bg"]); PANEL = C(T["panel"]); PANEL2 = C(T["panel2"])
INK = C(T["ink"]); MUTED = C(T["muted"]); ACCENT = C(T["accent"])
ACCENT2 = C(T["accent2"]); GOOD = C(T["good"]); WARN = C(T["warn"]); LINE = C(T["line"])

SW, SH = Inches(13.333), Inches(7.5)
prs = Presentation()
prs.slide_width = SW; prs.slide_height = SH
BLANK = prs.slide_layouts[6]

ML = Inches(0.72)   # left margin
MR = Inches(0.72)   # right margin
CW = SW - ML - MR   # content width


def no_line(shape):
    shape.line.fill.background()


def solid(shape, color):
    shape.fill.solid(); shape.fill.fore_color.rgb = color


def add_bg(slide):
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    solid(r, BG); no_line(r); r.shadow.inherit = False
    return r


def rrect(slide, x, y, w, h, fill=None, line=None, lw=1.25, rad=0.08):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    sh.shadow.inherit = False
    try:
        sh.adjustments[0] = rad
    except Exception:
        pass
    if fill is None:
        sh.fill.background()
    else:
        solid(sh, fill)
    if line is None:
        no_line(sh)
    else:
        sh.line.color.rgb = line; sh.line.width = Pt(lw)
    return sh


def rect(slide, x, y, w, h, fill=None, line=None, lw=1.0):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    sh.shadow.inherit = False
    if fill is None:
        sh.fill.background()
    else:
        solid(sh, fill)
    if line is None:
        no_line(sh)
    else:
        sh.line.color.rgb = line; sh.line.width = Pt(lw)
    return sh


def _set_run(r, text, size, color, bold, italic=False, font=FONT, spacing=None):
    r.text = text
    r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
    r.font.name = font; r.font.color.rgb = color
    if spacing is not None:
        rPr = r._r.get_or_add_rPr(); rPr.set("spc", str(int(spacing)))


def textbox(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT,
            wrap=True):
    """paras: list of dicts: {runs:[(text,size,color,bold,italic,font,spacing)],
       space_before, space_after, line_spacing, align}"""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = p.get("align", align)
        if p.get("space_before") is not None:
            para.space_before = Pt(p["space_before"])
        if p.get("space_after") is not None:
            para.space_after = Pt(p["space_after"])
        if p.get("line_spacing") is not None:
            para.line_spacing = p["line_spacing"]
        for rr in p["runs"]:
            run = para.add_run()
            text, size, color, bold = rr[0], rr[1], rr[2], rr[3]
            italic = rr[4] if len(rr) > 4 else False
            font = rr[5] if len(rr) > 5 else FONT
            spacing = rr[6] if len(rr) > 6 else None
            _set_run(run, text, size, color, bold, italic, font, spacing)
    return tb


def eyebrow(slide, text, y=Inches(0.5)):
    # accent tick + eyebrow text
    tick = rect(slide, ML, y + Inches(0.02), Inches(0.32), Inches(0.055), fill=ACCENT)
    textbox(slide, ML + Inches(0.44), y - Inches(0.05), CW - Inches(0.44), Inches(0.35),
            [{"runs": [(text, 11.5, ACCENT, True, False, FONT, 260)]}],
            anchor=MSO_ANCHOR.MIDDLE)


def title(slide, text, y=Inches(0.92), size=30, color=INK, w=None, h=Inches(1.15)):
    lines = text.split("\n")
    paras = []
    for i, ln in enumerate(lines):
        paras.append({"runs": [(ln, size, color, True)], "line_spacing": 1.02,
                      "space_before": 0, "space_after": 0})
    textbox(slide, ML, y, w or CW, h, paras, anchor=MSO_ANCHOR.TOP)


def footer(slide, idx):
    textbox(slide, ML, SH - Inches(0.42), CW - Inches(1.2), Inches(0.3),
            [{"runs": [(BRAND, 8, MUTED, False)]}], anchor=MSO_ANCHOR.MIDDLE)
    textbox(slide, SW - MR - Inches(1.2), SH - Inches(0.42), Inches(1.2), Inches(0.3),
            [{"runs": [(f"{idx:02d}", 8, MUTED, True)]}],
            anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)


def keyidea(slide, text, label="KEY IDEA", color=ACCENT, bottom=Inches(7.02)):
    # auto-size height by estimated line count; anchor the BOTTOM so text grows up
    approx_cpl = 108
    nlines = max(1, -(-len(text) // approx_cpl))  # ceil
    h = Inches(0.62 + 0.28 * (nlines - 1))
    y = bottom - h
    rrect(slide, ML, y, CW, h, fill=PANEL, rad=0.12)
    rect(slide, ML, y, Inches(0.07), h, fill=color)
    textbox(slide, ML + Inches(0.32), y, CW - Inches(0.62), h,
            [{"runs": [(label + "   ", 11, color, True, False, FONT, 120),
                       (text, 13, INK, False)], "line_spacing": 1.05}],
            anchor=MSO_ANCHOR.MIDDLE)


def blocks_paras(items, htsize=14.5, btsize=12, hcolor=INK, first_sb=0):
    """Turn [(head, body), ...] into paragraphs with an accent bullet."""
    paras = []
    for i, (h, b) in enumerate(items):
        paras.append({
            "runs": [("▪  ", htsize, ACCENT, True), (h, htsize, hcolor, True)],
            "space_before": first_sb if i == 0 else 13, "space_after": 3,
            "line_spacing": 1.03,
        })
        paras.append({
            "runs": [(b, btsize, MUTED, False)],
            "space_before": 0, "space_after": 0, "line_spacing": 1.06,
        })
    return paras


def place_image(slide, path, box_x, box_y, box_w, box_h, align="center"):
    im = Image.open(path); iw, ih = im.size
    ar = iw / ih
    bw, bh = box_w, box_h
    if bw / bh > ar:      # box wider than image → fit height
        h = bh; w = int(bh * ar)
    else:
        w = bw; h = int(bw / ar)
    x = box_x + (box_w - w) // 2
    y = box_y + (box_h - h) // 2
    slide.shapes.add_picture(path, x, y, width=w, height=h)


# --------------------------------------------------------------------------- #
# Slide kinds
# --------------------------------------------------------------------------- #
def build_title(slide, s, idx, closing=False):
    add_bg(slide)
    # decorative side band
    rect(slide, 0, 0, Inches(0.16), SH, fill=ACCENT)
    rect(slide, Inches(0.16), 0, Inches(0.04), SH, fill=ACCENT2)
    y = Inches(1.5)
    textbox(slide, ML, y, CW, Inches(0.4),
            [{"runs": [(s["eyebrow"], 12.5, ACCENT, True, False, FONT, 300)]}])
    title(slide, s["title"], y=Inches(2.1), size=44, w=CW, h=Inches(2.2))
    textbox(slide, ML, Inches(4.35), Inches(9.6), Inches(1.2),
            [{"runs": [(s["subtitle"], 15.5, MUTED, False)], "line_spacing": 1.18}])
    # chips
    chips = s.get("chips", [])
    if chips:
        cw = Inches(2.72); gap = Inches(0.28); x = ML
        cy = Inches(5.75); ch = Inches(1.05)
        for num, lab in chips:
            rrect(slide, x, cy, cw, ch, fill=PANEL, line=LINE, lw=1.0, rad=0.14)
            textbox(slide, x + Inches(0.22), cy + Inches(0.12), cw - Inches(0.4), Inches(0.5),
                    [{"runs": [(num, 24, ACCENT, True)]}], anchor=MSO_ANCHOR.MIDDLE)
            textbox(slide, x + Inches(0.22), cy + Inches(0.58), cw - Inches(0.4), Inches(0.4),
                    [{"runs": [(lab, 10.5, MUTED, False)]}], anchor=MSO_ANCHOR.MIDDLE)
            x += cw + gap
    textbox(slide, ML, SH - Inches(0.5), CW, Inches(0.3),
            [{"runs": [(BRAND, 8.5, MUTED, False, False, FONT, 120)]}])


def build_content(slide, s, idx):
    add_bg(slide)
    eyebrow(slide, s["eyebrow"])
    title(slide, s["title"], size=27)
    has_img = "image" in s
    body_top = Inches(2.05)
    body_bot = Inches(6.34) if s.get("keyidea") else Inches(6.9)
    body_h = body_bot - body_top

    if has_img and ("bullets" in s or "two_col" in s):
        # text left, image right
        text_w = Inches(6.35)
        img_x = ML + text_w + Inches(0.3)
        img_w = SW - MR - img_x
        items = s.get("bullets") or (s["two_col"]["left"] + s["two_col"]["right"])
        textbox(slide, ML, body_top, text_w, body_h, blocks_paras(items),
                anchor=MSO_ANCHOR.TOP)
        place_image(slide, os.path.join(ASSETS, s["image"]), img_x, body_top,
                    img_w, body_h)
    elif "two_col" in s:
        colw = (CW - Inches(0.6)) / 2
        textbox(slide, ML, body_top, colw, body_h, blocks_paras(s["two_col"]["left"]))
        textbox(slide, ML + colw + Inches(0.6), body_top, colw, body_h,
                blocks_paras(s["two_col"]["right"]))
    elif "bullets" in s:
        textbox(slide, ML, body_top, CW, body_h, blocks_paras(s["bullets"], htsize=15.5, btsize=12.5))
    elif has_img:
        place_image(slide, os.path.join(ASSETS, s["image"]), ML, body_top, CW, body_h)

    if s.get("keyidea"):
        keyidea(slide, s["keyidea"])
    footer(slide, idx)


def build_image_full(slide, s, idx):
    add_bg(slide)
    eyebrow(slide, s["eyebrow"])
    title(slide, s["title"], size=27)
    body_top = Inches(1.95)
    body_bot = Inches(6.34) if s.get("keyidea") else Inches(6.95)
    place_image(slide, os.path.join(ASSETS, s["image"]), ML, body_top, CW, body_bot - body_top)
    if s.get("keyidea"):
        keyidea(slide, s["keyidea"])
    footer(slide, idx)


def build_table(slide, s, idx):
    add_bg(slide)
    eyebrow(slide, s["eyebrow"])
    title(slide, s["title"], size=27)
    tbl_spec = s["table"]
    header = tbl_spec["header"]; rows = tbl_spec["rows"]
    ncol = len(header); nrow = len(rows) + 1
    top = Inches(2.1)
    row_h = 0.56 if ncol == 2 else 0.9
    tbl_h = Inches(row_h * nrow)
    gt = slide.shapes.add_table(nrow, ncol, ML, top, CW, tbl_h).table
    # column widths
    if ncol == 2:
        gt.columns[0].width = Inches(8.4); gt.columns[1].width = CW - Inches(8.4)
    elif ncol == 4:
        widths = [Inches(1.7), Inches(1.1), Inches(3.5), CW - Inches(6.3)]
        for i, wd in enumerate(widths):
            gt.columns[i].width = wd
    # kill default styling
    tblPr = gt._tbl.tblPr
    tblPr.set("firstRow", "0"); tblPr.set("bandRow", "0")
    for r in range(nrow):
        for c in range(ncol):
            cell = gt.cell(r, c)
            cell.margin_left = Inches(0.16); cell.margin_right = Inches(0.12)
            cell.margin_top = Inches(0.08); cell.margin_bottom = Inches(0.08)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            if r == 0:
                cell.fill.solid(); cell.fill.fore_color.rgb = PANEL2
                txt = header[c]; color = ACCENT; bold = True; size = 12.5
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = PANEL if (r % 2 == 1) else BG
                txt = rows[r - 1][c]
                bold = (c == ncol - 1) or (ncol == 2 and c == 1)
                color = INK if bold else MUTED
                size = 12.5 if ncol == 2 else 11.5
            tf = cell.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT if (c == ncol-1 and ncol==2) else PP_ALIGN.LEFT
            run = p.add_run(); _set_run(run, str(txt), size, color, bold)
    # set row heights
    for r in range(nrow):
        gt.rows[r].height = Inches(row_h)
    if s.get("keyidea"):
        keyidea(slide, s["keyidea"])
    footer(slide, idx)


def build_closing(slide, s, idx):
    build_title(slide, s, idx, closing=True)


BUILDERS = {
    "title": build_title, "content": build_content, "table": build_table,
    "image_full": build_image_full, "closing": build_closing,
}


def main():
    for i, s in enumerate(SLIDES, 1):
        slide = prs.slides.add_slide(BLANK)
        BUILDERS[s["kind"]](slide, s, i)
        # speaker notes = narration
        if s.get("narration"):
            slide.notes_slide.notes_text_frame.text = s["narration"]
    os.makedirs(os.path.dirname(OUT_PPTX), exist_ok=True)
    prs.save(OUT_PPTX)
    print("Saved", OUT_PPTX, "·", len(SLIDES), "slides")


if __name__ == "__main__":
    main()
