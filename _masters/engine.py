# -*- coding: utf-8 -*-
"""Masters Class deck engine (python-pptx). All text is Dari, right-to-left.
Slide specs are tuples; see build_lesson()."""
import copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

W, H = 13.333, 7.5
FONT, FONT_H, FONT_M = "Vazirmatn", "Vazirmatn Black", "Vazirmatn Medium"

C = dict(bg="070D1A", card="0F1A2D", card2="15233B", line="24344F", text="EAF0F8", muted="98A6BB",
         orange="FA9939", gold="F6C453", teal="2BC4A8", red="F2545B", blue="4C8DFF", navy="060C17", white="FFFFFF")
PARTS = {1: ("بخش اول · آمادگی و استراتژی", "orange"),
         2: ("بخش دوم · اجرای حرفه‌ای", "teal"),
         3: ("بخش سوم · حرفه‌ای شدن", "gold")}
FA_DIG = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n):
    return str(n).translate(FA_DIG)


def rgb(k):
    return RGBColor.from_string(C.get(k, k))


# ------------------------------------------------------------------ low-level helpers
def _set_alpha(fill_elm_parent, alpha):
    """alpha 0..100 on the solidFill of a shape's spPr."""
    sf = fill_elm_parent.find(qn("a:solidFill"))
    if sf is None:
        return
    clr = sf[0]
    a = etree.SubElement(clr, qn("a:alpha"))
    a.set("val", str(int(alpha * 1000)))


def box(sl, x, y, w, h, fill=None, line=None, lw=1, shape=MSO_SHAPE.RECTANGLE, alpha=None, radius=None):
    s = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill)
        if alpha is not None:
            _set_alpha(s._element.spPr, alpha)
    else:
        s.fill.background()
    if line:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(lw)
    else:
        s.line.fill.background()
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    s.shadow.inherit = False
    s.text_frame.text = ""
    return s


def _run_fmt(r, size, color, bold, font):
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = rgb(color)
    rPr = r._r.get_or_add_rPr()
    rPr.set("lang", "fa-IR")
    rPr.set("altLang", "en-US")
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", font)


import re as _re
_LTR = _re.compile(r"(\b[A-Z]\+|[+−\-]?\d[\d.,]*\s?R\b|[+−]\d[\d.,٫]*%?|[+−][۰-۹][۰-۹٫]*R?)")
_ARABIC = _re.compile(r"[\u0600-\u06FF]")


def bidi(t):
    """wrap signed numbers / R values in LTR embedding so '+2R' does not turn into '2R+' in RTL text."""
    return _LTR.sub(lambda m: "\u202A" + m.group(1) + "\u202C", t)


def text(sl, x, y, w, h, paras, size=20, color="text", bold=False, font=FONT, align="r", anchor="t",
         spacing=1.15, space_after=6, shape=None):
    """paras: str | list of str | list of (str, dict(size,color,bold,font)). '**x**' marks bold-accent spans."""
    tb = shape or sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, "margin_" + side, Inches(0.04))
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    if isinstance(paras, str):
        paras = [paras]
    first = True
    for p_ in paras:
        opt = {}
        if isinstance(p_, tuple):
            p_, opt = p_
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = {"r": PP_ALIGN.RIGHT, "c": PP_ALIGN.CENTER, "l": PP_ALIGN.LEFT}[opt.get("align", align)]
        p.line_spacing = spacing
        p.space_after = Pt(opt.get("after", space_after))
        if opt.get("ltr") or not _ARABIC.search(p_):
            p._p.get_or_add_pPr().set("rtl", "0")
        else:
            p._p.get_or_add_pPr().set("rtl", "1")
        sz, col, bd, fn = opt.get("size", size), opt.get("color", color), opt.get("bold", bold), opt.get("font", font)
        if _ARABIC.search(p_):
            p_ = bidi(p_)
        parts = p_.split("**")
        for i, seg in enumerate(parts):
            if not seg:
                continue
            r = p.add_run()
            r.text = seg
            if i % 2:   # accent span
                _run_fmt(r, sz, opt.get("accent", "orange"), True, fn)
            else:
                _run_fmt(r, sz, col, bd, fn)
    return tb


def link(shape, target_slide):
    shape.click_action.target_slide = target_slide


def arrow(sl, x1, y1, x2, y2, color="muted", w=1.75, head=True, dash=False):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    if dash:
        d = etree.SubElement(ln, qn("a:prstDash"))
        d.set("val", "dash")
    if head:
        t = etree.SubElement(ln, qn("a:tailEnd"))
        t.set("type", "triangle")
        t.set("w", "med")
        t.set("h", "med")
    return c


# ------------------------------------------------------------------ deck
class Deck:
    def __init__(self, meta):
        self.meta = meta
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = Inches(W), Inches(H)
        self.layout = self.prs.slide_layouts[6]
        self.acc = PARTS[meta.get("part", 1)][1]
        self.slides = []
        self.pending_links = []   # (shape, slide_index)

    def new(self, chrome=True):
        sl = self.prs.slides.add_slide(self.layout)
        bg = sl.background.fill
        bg.solid()
        bg.fore_color.rgb = rgb("bg")
        self.slides.append(sl)
        if chrome:
            self.chrome(sl)
        return sl

    def chrome(self, sl):
        m, a = self.meta, self.acc
        # decorative ring, bottom-left
        box(sl, -1.6, 4.6, 4.2, 4.2, line=a, lw=2, shape=MSO_SHAPE.OVAL)
        box(sl, -1.0, 5.2, 3.0, 3.0, fill=a, shape=MSO_SHAPE.OVAL, alpha=6)
        # top label pill (right)
        lab = "مستر کلاس · درس %s" % fa("%02d" % m["n"]) if m["n"] else "مستر کلاس"
        p = box(sl, W - 3.35, 0.32, 2.85, 0.42, fill="card2", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
        text(sl, 0, 0, 0, 0, [(lab, dict(size=12, color=a, bold=True, align="c"))], shape=p, anchor="m")
        # brand bottom-left
        text(sl, 0.5, H - 0.55, 3.2, 0.35, [("مکتب فارکس  ·  Forex School", dict(size=10.5, color="muted", align="l"))])

    def footer(self):
        """progress bar + page numbers, after all slides exist."""
        n = len(self.slides)
        for i, sl in enumerate(self.slides):
            if i == 0:
                continue
            box(sl, 0, H - 0.07, W, 0.07, fill="card2")
            fw = W * (i + 1) / n
            box(sl, W - fw, H - 0.07, fw, 0.07, fill=self.acc)
            text(sl, W - 1.5, H - 0.55, 1.0, 0.35, [("%s / %s" % (fa(i + 1), fa(n)), dict(size=10.5, color="muted", align="r"))])

    def title(self, sl, t, sub=None):
        text(sl, 0.7, 0.85, W - 1.4, 0.8, [(t, dict(size=30, font=FONT_H, color="text"))])
        box(sl, W - 0.7 - 1.1, 1.62, 1.1, 0.07, fill=self.acc)
        if sub:
            text(sl, 0.7, 1.75, W - 1.4, 0.5, [(sub, dict(size=15, color="muted"))])

    def save(self, path):
        for shp, idx in self.pending_links:
            link(shp, self.slides[idx])
        self.footer()
        self.prs.save(path)


# ------------------------------------------------------------------ slide builders
def s_cover(d):
    m = d.meta
    sl = d.new(chrome=False)
    a = d.acc
    # big decorative rings
    box(sl, -2.2, -1.8, 7.2, 7.2, line=a, lw=2.5, shape=MSO_SHAPE.OVAL)
    box(sl, -1.2, -0.8, 5.2, 5.2, line="line", lw=1.25, shape=MSO_SHAPE.OVAL)
    box(sl, -0.4, 4.4, 4.6, 4.6, fill=a, shape=MSO_SHAPE.OVAL, alpha=8)
    # lesson number in ring
    text(sl, 0.2, 0.9, 3.6, 0.5, [("درس" if m["n"] else "دوره", dict(size=20, color="muted", align="c"))])
    text(sl, 0.2, 1.35, 3.6, 1.9, [(fa("%02d" % m["n"]) if m["n"] else "★", dict(size=110, font=FONT_H, color=a, align="c"))])
    # part chip
    part = m.get("chip") or PARTS[m.get("part", 1)][0]
    p = box(sl, W - 4.6, 0.7, 4.0, 0.5, fill="card2", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    text(sl, 0, 0, 0, 0, [(part, dict(size=14, color=a, bold=True, align="c"))], shape=p, anchor="m")
    text(sl, 4.6, 1.55, W - 5.2, 0.6, [("MASTERS CLASS  ·  مستر کلاس", dict(size=16, color="gold", bold=True))])
    text(sl, 4.6, 2.15, W - 5.2, 2.4, [(m["title"], dict(size=44, font=FONT_H, color="text", spacing=1.05))], anchor="t")
    text(sl, 4.6, 4.45, W - 5.2, 1.2, [(m["sub"], dict(size=20, color="muted"))])
    box(sl, W - 0.6 - 2.2, 5.75, 2.2, 0.08, fill=a)
    text(sl, 4.6, 6.0, W - 5.2, 0.5, [("مکتب فارکس  ·  forexschool.store", dict(size=14, color="muted"))])
    if m.get("time"):
        text(sl, 0.5, 6.65, 4, 0.4, [("⏱  " + m["time"], dict(size=13, color="muted", align="l"))])
    return sl


def s_goals(d, title, items):
    sl = d.new()
    d.title(sl, title)
    n = len(items)
    top, gap = 2.15, 0.12
    hh = min(1.05, (H - 0.8 - top - gap * (n - 1)) / n)
    for i, it in enumerate(items):
        y = top + i * (hh + gap)
        box(sl, 1.2, y, W - 2.4, hh, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
        c = box(sl, W - 1.2 - 0.85, y + (hh - 0.6) / 2, 0.6, 0.6, fill=d.acc, shape=MSO_SHAPE.OVAL)
        text(sl, 0, 0, 0, 0, [(fa(i + 1), dict(size=18, color="navy", bold=True, align="c"))], shape=c, anchor="m")
        text(sl, 1.5, y, W - 4.0, hh, [(it, dict(size=19))], anchor="m")
    return sl


def s_links(d, title, items, note=None):
    """items: (course chip, lesson name, how it connects)"""
    sl = d.new()
    d.title(sl, title, "این درس روی پایهٔ این درس‌ها ساخته شده — اگر لازم است، پیش از کلاس آن‌ها را مرور کنید.")
    n = len(items)
    cw, gap = (W - 1.4 - 0.3 * (n - 1)) / n, 0.3
    for i, (chip, name, why) in enumerate(items):
        x = W - 0.7 - (i + 1) * cw - i * gap
        box(sl, x, 2.6, cw, 3.45, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, line="line")
        col = "teal" if "پایه" in chip else "blue"
        p = box(sl, x + cw - 0.25 - 2.3, 2.85, 2.3, 0.42, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, alpha=22)
        text(sl, 0, 0, 0, 0, [(chip, dict(size=12.5, color=col, bold=True, align="c"))], shape=p, anchor="m")
        text(sl, x + 0.25, 3.45, cw - 0.5, 0.9, [(name, dict(size=22, bold=True))])
        text(sl, x + 0.25, 4.3, cw - 0.5, 1.7, [(why, dict(size=17, color="muted", spacing=1.2))])
    if note:
        text(sl, 0.7, 6.25, W - 1.4, 0.5, [(note, dict(size=14, color="gold"))])
    return sl


def s_section(d, num, title, sub=""):
    sl = d.new()
    text(sl, 0.7, 1.7, W - 1.4, 1.6, [(fa(num), dict(size=96, font=FONT_H, color=d.acc, align="r"))])
    text(sl, 0.7, 3.45, W - 1.4, 1.1, [(title, dict(size=40, font=FONT_H))])
    if sub:
        text(sl, 0.7, 4.5, W - 1.4, 1.0, [(sub, dict(size=19, color="muted"))])
    box(sl, W - 0.7 - 1.6, 3.3, 1.6, 0.08, fill=d.acc)
    return sl


def s_cards(d, title, cards, sub=None, cols=None, tone=None):
    """cards: (head, body[, colorkey])"""
    sl = d.new()
    d.title(sl, title, sub)
    n = len(cards)
    cols = cols or (n if n <= 4 else (3 if n in (5, 6) else 4))
    rows = (n + cols - 1) // cols
    top = 2.35 if sub else 2.1
    gap = 0.28
    cw = (W - 1.4 - gap * (cols - 1)) / cols
    ch = (H - 0.85 - top - gap * (rows - 1)) / rows
    bsz = (18 if cols <= 2 else 17 if cols == 3 else 15.5) if ch > 2.6 else (15.5 if cols <= 3 else 14.5)
    for i, cd in enumerate(cards):
        head, body = cd[0], cd[1]
        col = cd[2] if len(cd) > 2 else (tone or d.acc)
        r, c = divmod(i, cols)
        x = W - 0.7 - (c + 1) * cw - c * gap
        y = top + r * (ch + gap)
        box(sl, x, y, cw, ch, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07, line="line")
        box(sl, x + cw - 0.12 - 0.05, y + 0.3, 0.06, 0.55, fill=col)
        text(sl, x + 0.25, y + 0.22, cw - 0.55, 0.75, [(head, dict(size=18 if cols <= 3 else 16.5, bold=True, color=col))], anchor="m")
        text(sl, x + 0.25, y + 1.0, cw - 0.5, ch - 1.15, [(body, dict(size=bsz, color="text", spacing=1.2))])
    return sl


def s_steps(d, title, steps, sub=None):
    sl = d.new()
    d.title(sl, title, sub)
    n = len(steps)
    gap = 0.42
    cw = (W - 1.4 - gap * (n - 1)) / n
    top = 2.55
    ch = 3.85
    for i, (head, body) in enumerate(steps):
        x = W - 0.7 - (i + 1) * cw - i * gap
        box(sl, x, top, cw, ch, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, line="line")
        c = box(sl, x + cw / 2 - 0.36, top - 0.36, 0.72, 0.72, fill=d.acc, shape=MSO_SHAPE.OVAL)
        text(sl, 0, 0, 0, 0, [(fa(i + 1), dict(size=20, color="navy", font=FONT_H, align="c"))], shape=c, anchor="m")
        text(sl, x + 0.18, top + 0.5, cw - 0.36, 0.9, [(head, dict(size=17 if n <= 4 else 15.5, bold=True, color=d.acc, align="c"))], anchor="m")
        text(sl, x + 0.2, top + 1.45, cw - 0.4, ch - 1.55, [(body, dict(size=14.5 if n <= 4 else 13.5, align="c", spacing=1.2))])
        if i < n - 1:
            arrow(sl, x - 0.04, top + ch / 2, x - gap + 0.06, top + ch / 2, color=d.acc, w=2.25)
    return sl


def s_table(d, title, head, rows, sub=None, widths=None, ltr_cols=()):
    sl = d.new()
    d.title(sl, title, sub)
    top = 2.35 if sub else 2.15
    nr, nc = len(rows) + 1, len(head)
    avail = H - 0.85 - top
    rh = min(0.78, avail / nr)
    tw = W - 1.4
    widths = widths or [1] * nc
    tot = sum(widths)
    ws = [tw * w_ / tot for w_ in widths]
    fs = 16 if rh >= 0.65 else 15 if rh >= 0.5 else 13.5
    # RTL: column 0 at the right
    for ri, row in enumerate([head] + rows):
        y = top + ri * rh
        if ri == 0:
            box(sl, 0.7, y, tw, rh, fill="card2", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
        else:
            box(sl, 0.7, y + rh - 0.01, tw, 0.012, fill="line")
            if ri % 2 == 0:
                box(sl, 0.7, y, tw, rh, fill="card", alpha=55)
        xr = W - 0.7
        for ci, cell in enumerate(row):
            x = xr - ws[ci]
            opt = dict(size=fs, color=(d.acc if ri == 0 else ("text" if ci == 0 else "muted")), bold=(ri == 0 or ci == 0), align="r")
            if ci in ltr_cols and ri > 0:
                opt.update(align="c")
            text(sl, x + 0.15, y, ws[ci] - 0.3, rh, [(cell, opt)], anchor="m", spacing=1.05)
            xr = x
    return sl


def s_cmp(d, title, good, bad, sub=None):
    sl = d.new()
    d.title(sl, title, sub)
    top = 2.35 if sub else 2.15
    cw = (W - 1.4 - 0.35) / 2
    for i, (t_, items, col, mark) in enumerate([(good[0], good[1], "teal", "✓"), (bad[0], bad[1], "red", "✕")]):
        x = W - 0.7 - (i + 1) * cw - i * 0.35
        hh = H - 0.85 - top
        box(sl, x, top, cw, hh, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05, line=col, lw=1.25)
        box(sl, x, top, cw, 0.75, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, alpha=18)
        text(sl, x + 0.3, top, cw - 0.6, 0.75, [(mark + "  " + t_, dict(size=20, bold=True, color=col))], anchor="m")
        n = len(items)
        ih = min(1.0, (hh - 1.0) / n)
        for j, it in enumerate(items):
            y = top + 0.95 + j * ih
            box(sl, x + cw - 0.45, y + 0.16, 0.16, 0.16, fill=col, shape=MSO_SHAPE.OVAL)
            text(sl, x + 0.3, y, cw - 0.9, ih, [(it, dict(size=15.5, spacing=1.15))])
    return sl


def s_big(d, title, stats, note=None, sub=None):
    sl = d.new()
    d.title(sl, title, sub)
    n = len(stats)
    gap = 0.35
    cw = (W - 1.4 - gap * (n - 1)) / n
    for i, (big, label) in enumerate(stats):
        x = W - 0.7 - (i + 1) * cw - i * gap
        box(sl, x, 2.5, cw, 2.75, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, line="line")
        text(sl, x + 0.1, 2.65, cw - 0.2, 1.35, [(big, dict(size=48 if len(big) < 7 else 36, font=FONT_H, color=d.acc, align="c"))], anchor="m")
        text(sl, x + 0.2, 4.0, cw - 0.4, 1.15, [(label, dict(size=15, color="muted", align="c"))])
    if note:
        b = box(sl, 0.7, 5.55, W - 1.4, 1.0, fill="gold", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, alpha=12)
        text(sl, 1.0, 5.55, W - 2.0, 1.0, [("💡  " + note, dict(size=16, color="gold"))], anchor="m")
    return sl


def s_formula(d, title, formula, lines, note=None, sub=None):
    sl = d.new()
    d.title(sl, title, sub)
    top = 2.35 if sub else 2.2
    box(sl, 0.7, top, W - 1.4, 1.2, fill=d.acc, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, alpha=14)
    box(sl, 0.7, top, W - 1.4, 1.2, line=d.acc, lw=1.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(sl, 1.0, top, W - 2.0, 1.2, [(formula, dict(size=24, font=FONT_H, color=d.acc, align="c"))], anchor="m")
    y = top + 1.45
    hh = H - 0.85 - y - (1.0 if note else 0)
    box(sl, 0.7, y, W - 1.4, hh, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    text(sl, 1.1, y + 0.2, W - 2.2, hh - 0.3, [(l, dict(size=17, spacing=1.2)) for l in lines])
    if note:
        text(sl, 0.9, H - 1.65, W - 1.8, 0.8, [("💡  " + note, dict(size=15.5, color="gold"))], anchor="m")
    return sl


def s_rule(d, label, body, who=None):
    sl = d.new()
    box(sl, 1.4, 1.6, W - 2.8, 4.2, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, line=d.acc, lw=1.5)
    p = box(sl, W / 2 - 1.6, 1.35, 3.2, 0.55, fill=d.acc, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    text(sl, 0, 0, 0, 0, [(label, dict(size=16, color="navy", bold=True, align="c"))], shape=p, anchor="m")
    text(sl, 2.0, 2.1, W - 4.0, 3.2, [(body, dict(size=30, font=FONT_H, align="c", spacing=1.25))], anchor="m")
    if who:
        text(sl, 2.0, 5.15, W - 4.0, 0.5, [(who, dict(size=15, color="muted", align="c"))])
    return sl


def s_bullets(d, title, items, sub=None, side=None):
    """simple list; side = ('note' text) shown in an accent panel on the left."""
    sl = d.new()
    d.title(sl, title, sub)
    top = 2.35 if sub else 2.2
    tw = W - 1.4 - (4.3 if side else 0)
    n = len(items)
    ih = min(1.0, (H - 0.9 - top) / n)
    for i, it in enumerate(items):
        y = top + i * ih
        box(sl, W - 0.7 - 0.22, y + 0.17, 0.16, 0.16, fill=d.acc, shape=MSO_SHAPE.OVAL)
        text(sl, W - 0.7 - tw, y, tw - 0.45, ih, [(it, dict(size=18, spacing=1.15))])
    if side:
        box(sl, 0.7, top, 3.9, H - 0.9 - top, fill=d.acc, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06, alpha=12)
        text(sl, 0.95, top + 0.25, 3.4, H - 1.4 - top, [(side[0], dict(size=17, bold=True, color=d.acc)), (side[1], dict(size=15.5, spacing=1.2))])
    return sl


def s_check(d, title, items, sub=None, label="چک‌لیست"):
    sl = d.new()
    d.title(sl, title, sub)
    top = 2.35 if sub else 2.15
    n = len(items)
    cols = 2 if n > 5 else 1
    per = (n + cols - 1) // cols
    gap = 0.3
    cw = (W - 1.4 - gap * (cols - 1)) / cols
    ih = min(0.95, (H - 0.9 - top) / per)
    for i, it in enumerate(items):
        c, r = divmod(i, per)
        x = W - 0.7 - (c + 1) * cw - c * gap
        y = top + r * ih
        box(sl, x, y, cw, ih - 0.12, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
        box(sl, x + cw - 0.62, y + (ih - 0.12) / 2 - 0.17, 0.34, 0.34, line=d.acc, lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
        text(sl, x + 0.2, y, cw - 1.0, ih - 0.12, [(it, dict(size=16 if cols == 2 else 18))], anchor="m")
    return sl


def s_quiz(d, q, options, correct, explain, title="سناریو · شما تصمیم بگیرید"):
    """two slides: question (every option clickable → answer) and answer."""
    qs = d.new()
    d.title(qs, title)
    text(qs, 0.7, 2.05, W - 1.4, 1.3, [(q, dict(size=20, spacing=1.2))])
    n = len(options)
    top = 3.45
    oh = min(0.78, (H - 1.65 - top) / n)
    letters = "الف ب ج د".split()
    opt_shapes = []
    for i, o in enumerate(options):
        y = top + i * (oh + 0.08)
        b = box(qs, 1.2, y, W - 2.4, oh, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3, line="line")
        text(qs, 0, 0, 0, 0, [("%s)  %s" % (letters[i], o), dict(size=17))], shape=b, anchor="m")
        b.text_frame.margin_right = Inches(0.35)
        opt_shapes.append(b)
    btn = box(qs, W / 2 - 1.5, H - 1.25, 3.0, 0.55, fill=d.acc, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    text(qs, 0, 0, 0, 0, [("نمایش پاسخ  ←", dict(size=16, color="navy", bold=True, align="c"))], shape=btn, anchor="m")
    ai = len(d.slides)  # index of answer slide
    for s in opt_shapes + [btn]:
        d.pending_links.append((s, ai))
    a_ = d.new()
    d.title(a_, "پاسخ و توضیح")
    for i, o in enumerate(options):
        y = 2.1 + i * 0.62
        ok = i == correct
        b = box(a_, 1.2, y, W - 2.4, 0.54, fill=("teal" if ok else "card"), shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3,
                alpha=(22 if ok else None), line=("teal" if ok else None), lw=1.5)
        text(a_, 0, 0, 0, 0, [(("✓  " if ok else "") + "%s)  %s" % (letters[i], o), dict(size=15, color=("teal" if ok else "muted"), bold=ok))], shape=b, anchor="m")
        b.text_frame.margin_right = Inches(0.35)
    y = 2.1 + n * 0.62 + 0.15
    box(a_, 1.2, y, W - 2.4, H - 0.95 - y, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    text(a_, 1.5, y + 0.12, W - 3.0, H - 1.15 - y, [(explain, dict(size=16.5, spacing=1.2))], anchor="m")
    back = box(a_, 0.7, 0.95, 1.9, 0.45, fill="card2", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    text(a_, 0, 0, 0, 0, [("→  بازگشت به سؤال", dict(size=12, color="muted", align="c"))], shape=back, anchor="m")
    d.pending_links.append((back, ai - 1))
    return qs


def s_exercise(d, title, steps, deliverable):
    sl = d.new()
    d.title(sl, title, "تمرین عملی پیش از درس بعدی")
    n = len(steps)
    top = 2.4
    ih = min(0.82, (H - 2.15 - top) / n)
    for i, st in enumerate(steps):
        y = top + i * ih
        c = box(sl, W - 0.7 - 0.5, y + (ih - 0.46) / 2, 0.46, 0.46, line=d.acc, lw=1.75, shape=MSO_SHAPE.OVAL)
        text(sl, 0, 0, 0, 0, [(fa(i + 1), dict(size=14, color=d.acc, bold=True, align="c"))], shape=c, anchor="m")
        text(sl, 0.7, y, W - 2.1, ih, [(st, dict(size=17))], anchor="m")
    y = H - 1.75
    box(sl, 0.7, y, W - 1.4, 0.95, fill="gold", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, alpha=12)
    text(sl, 1.0, y, W - 2.0, 0.95, [("📦  تحویلی شما: " + deliverable, dict(size=16, color="gold", bold=True))], anchor="m")
    return sl


def s_chart(d, title, spec, bullets, sub=None):
    """spec: dict(candles=[(o,h,l,c)], zones=[(lo,hi,colorkey,label,start_idx)], lines=[(price,colorkey,label,dash)],
    marks=[(idx, price, label, colorkey)])  — chart on the left, bullets on the right."""
    sl = d.new()
    d.title(sl, title, sub)
    top = 2.3 if sub else 2.15
    cx, cy, cw, ch = 0.7, top, 7.4, H - 0.9 - top
    box(sl, cx, cy, cw, ch, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04, line="line")
    draw_candles(sl, spec, cx + 0.25, cy + 0.3, cw - 0.5, ch - 0.6)
    bx = cx + cw + 0.35
    bw = W - 0.7 - bx
    n = len(bullets)
    ih = (H - 0.9 - top) / max(n, 1)
    for i, b in enumerate(bullets):
        y = top + i * ih
        box(sl, W - 0.7 - 0.2, y + 0.15, 0.15, 0.15, fill=d.acc, shape=MSO_SHAPE.OVAL)
        text(sl, bx, y, bw - 0.4, ih, [(b, dict(size=15.5, spacing=1.15))])
    return sl


def draw_candles(sl, spec, x, y, w, h):
    cs = spec["candles"]
    prices = [p for c in cs for p in c[1:3]] + [z[0] for z in spec.get("zones", [])] + [z[1] for z in spec.get("zones", [])] \
        + [l[0] for l in spec.get("lines", [])]
    lo, hi = min(prices), max(prices)
    pad = (hi - lo) * 0.08
    lo, hi = lo - pad, hi + pad
    py = lambda p: y + h * (1 - (p - lo) / (hi - lo))
    n = len(cs)
    step = w / n
    bw = step * 0.62
    for z in spec.get("zones", []):
        zlo, zhi, col, label = z[:4]
        start = z[4] if len(z) > 4 else 0
        zx = x + start * step
        box(sl, zx, py(zhi), x + w - zx, py(zlo) - py(zhi), fill=col, alpha=20)
        if label:
            text(sl, zx + 0.05, py(zhi) - 0.32 if z[5:6] != ("below",) else py(zlo), x + w - zx - 0.1, 0.32,
                 [(label, dict(size=11, color=col, bold=True, align="r"))])
    for ln in spec.get("lines", []):
        p, col, label = ln[:3]
        dash = ln[3] if len(ln) > 3 else True
        arrow(sl, x, py(p), x + w, py(p), color=col, w=1.25, head=False, dash=dash)
        if label:
            text(sl, x + 0.05, py(p) - 0.3, 3.4, 0.3, [(label, dict(size=11, color=col, bold=True, align="l"))])
    for i, (o, hh, l, c) in enumerate(cs):
        cx = x + i * step + step / 2
        col = "teal" if c >= o else "red"
        box(sl, cx - 0.008, py(hh), 0.016, max(py(l) - py(hh), 0.01), fill=col)
        top_, bot = py(max(o, c)), py(min(o, c))
        box(sl, cx - bw / 2, top_, bw, max(bot - top_, 0.02), fill=col)
    for m in spec.get("marks", []):
        idx, p, label, col = m[:4]
        mx = x + idx * step + step / 2
        up = p >= (cs[idx][1] + cs[idx][2]) / 2
        if len(m) > 4:
            up = m[4] == "above"
        ty = py(p) - 0.62 if up else py(p) + 0.12
        bx_ = min(max(mx - 0.9, x - 0.15), x + w - 1.65)
        b = box(sl, bx_, ty, 1.8, 0.46, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.4)
        text(sl, 0, 0, 0, 0, [(label, dict(size=11, color="navy", bold=True, align="c"))], shape=b, anchor="m")
        if up:
            arrow(sl, mx, ty + 0.46, mx, py(p) - 0.03, color=col, w=1.5)
        else:
            arrow(sl, mx, ty, mx, py(p) + 0.03, color=col, w=1.5)


def path_to_candles(path, seed=7, noise=0.18):
    """path: list of closes; makes OHLC with wicks. Deterministic."""
    import random
    rnd = random.Random(seed)
    out = []
    prev = path[0]
    for c in path:
        o = prev
        body = abs(c - o) or 0.2
        hi = max(o, c) + rnd.uniform(0.1, 0.6) * (body * noise + 0.25)
        lo = min(o, c) - rnd.uniform(0.1, 0.6) * (body * noise + 0.25)
        out.append((o, hi, lo, c))
        prev = c
    return out


def s_summary(d, takeaways, nxt):
    sl = d.new()
    d.title(sl, "جمع‌بندی درس")
    n = len(takeaways)
    top = 2.1
    ih = min(0.9, (H - 2.35 - top) / n)
    for i, t_ in enumerate(takeaways):
        y = top + i * ih
        text(sl, W - 0.7 - 0.6, y, 0.5, ih, [("✓", dict(size=20, color="teal", bold=True, align="c"))], anchor="m")
        text(sl, 0.7, y, W - 2.0, ih, [(t_, dict(size=18))], anchor="m")
    y = H - 2.05
    box(sl, 0.7, y, W - 1.4, 1.15, fill="card2", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2, line=d.acc)
    text(sl, 1.0, y, W - 2.0, 1.15, [("درس بعدی  ←  " + nxt, dict(size=18, bold=True, color=d.acc))], anchor="m")
    return sl


def s_parts(d, title, parts, sub=None):
    """parts: (label, title, [lesson titles], colorkey, target_slide_index) — tiles clickable."""
    sl = d.new()
    d.title(sl, title, sub)
    n = len(parts)
    gap = 0.35
    cw = (W - 1.4 - gap * (n - 1)) / n
    top = 2.45
    ch = H - 0.95 - top
    for i, (lab, t_, items, col, target) in enumerate(parts):
        x = W - 0.7 - (i + 1) * cw - i * gap
        b = box(sl, x, top, cw, ch, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06, line=col, lw=1.5)
        box(sl, x, top, cw, 0.1, fill=col)
        text(sl, x + 0.3, top + 0.3, cw - 0.6, 0.45, [(lab, dict(size=14, color=col, bold=True))])
        text(sl, x + 0.3, top + 0.75, cw - 0.6, 0.65, [(t_, dict(size=22, font=FONT_H))])
        text(sl, x + 0.3, top + 1.55, cw - 0.6, ch - 2.2, [("•  " + it, dict(size=14.5, after=4)) for it in items])
        btn = box(sl, x + cw / 2 - 1.0, top + ch - 0.6, 2.0, 0.42, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
        text(sl, 0, 0, 0, 0, [("جزئیات  ←", dict(size=12.5, color="navy", bold=True, align="c"))], shape=btn, anchor="m")
        for s_ in (b, btn):
            d.pending_links.append((s_, target))
    return sl


def s_lessons(d, title, lessons, col, back=None):
    """lessons: (num, title, outcome) — 4 cards; optional back-link to slide index."""
    sl = d.new()
    d.title(sl, title)
    gap = 0.28
    cw = (W - 1.4 - gap) / 2
    ch = (H - 0.95 - 2.1 - gap) / 2
    for i, (num, t_, o) in enumerate(lessons):
        r, c = divmod(i, 2)
        x = W - 0.7 - (c + 1) * cw - c * gap
        y = 2.1 + r * (ch + gap)
        box(sl, x, y, cw, ch, fill="card", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, line="line")
        text(sl, x + cw - 1.45, y, 1.2, ch, [(fa("%02d" % num), dict(size=40, font=FONT_H, color=col, align="c"))], anchor="m")
        text(sl, x + 0.3, y + 0.2, cw - 1.9, 0.85, [(t_, dict(size=17.5, bold=True, spacing=1.05))], anchor="m")
        text(sl, x + 0.3, y + 1.1, cw - 1.9, ch - 1.15, [(o, dict(size=14, color="muted", spacing=1.15))])
    if back is not None:
        bb = box(sl, 0.7, 0.95, 2.1, 0.45, fill="card2", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
        text(sl, 0, 0, 0, 0, [("→  بازگشت به بخش‌ها", dict(size=12, color="muted", align="c"))], shape=bb, anchor="m")
        d.pending_links.append((bb, back))
    return sl


BUILDERS = dict(parts=s_parts, lessons=s_lessons, goals=s_goals, links=s_links, section=s_section, cards=s_cards, steps=s_steps, table=s_table, cmp=s_cmp,
                big=s_big, formula=s_formula, rule=s_rule, bullets=s_bullets, check=s_check, quiz=s_quiz,
                exercise=s_exercise, chart=s_chart, summary=s_summary)


def build_lesson(lesson, path):
    d = Deck(lesson)
    s_cover(d)
    for spec in lesson["slides"]:
        kind, args = spec[0], spec[1:]
        kw = {}
        if args and isinstance(args[-1], dict) and kind not in ("chart",):
            kw = args[-1]
            args = args[:-1]
        BUILDERS[kind](d, *args, **kw)
    d.save(path)
    return len(d.slides)
