# -*- coding: utf-8 -*-
"""NISOC presentation decks — Persian + English, oil-industry theme."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Oil / NISOC theme: deep navy + crude-gold accent
INK = RGBColor(0x08, 0x12, 0x20)
NAVY = RGBColor(0x0E, 0x1F, 0x35)
SLATE = RGBColor(0x14, 0x2B, 0x45)
GOLD = RGBColor(0xC4, 0x92, 0x12)
GOLD_SOFT = RGBColor(0xE8, 0xC0, 0x4A)
AMBER = RGBColor(0xE0, 0x9A, 0x2B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
OFF = RGBColor(0xF3, 0xF1, 0xEC)  # warm sand, oil-field paper feel
CARD = RGBColor(0xFF, 0xFC, 0xF7)
DARK = RGBColor(0x18, 0x24, 0x33)
MUTED = RGBColor(0x5E, 0x6C, 0x7A)
LINE = RGBColor(0xD9, 0xD2, 0xC4)
CODE_BG = RGBColor(0x0E, 0x1F, 0x35)
CODE_FG = RGBColor(0xE8, 0xED, 0xF3)

FONT_FA = "Tahoma"
FONT_EN = "Georgia"
FONT_BODY_EN = "Calibri"
FONT_CODE = "Consolas"
SW, SH = Inches(13.333), Inches(7.5)


def fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()


def run(p, text, size=18, bold=False, color=DARK, font=FONT_FA):
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    r.font.name = font
    return r


def rtl(p, align=PP_ALIGN.RIGHT):
    p.alignment = align
    pPr = p._p.get_or_add_pPr()
    pPr.set("rtl", "1")


def bg(slide, color=OFF):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    fill(sh, color)
    sp = slide.shapes._spTree
    el = sh._element
    sp.remove(el)
    sp.insert(2, el)


def oil_texture(slide):
    """Subtle layered bands suggesting strata / pipeline."""
    for i, (y, h, c) in enumerate([
        (0, 0.08, GOLD),
        (7.42, 0.08, GOLD),
    ]):
        sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(y), SW, Inches(h))
        fill(sh, c)


def rail(slide, side="right"):
    x = Inches(13.19) if side == "right" else 0
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, 0, Inches(0.14), SH)
    fill(sh, GOLD)


class ThemeDeck:
    def __init__(self, lang="fa"):
        self.lang = lang
        self.fa = lang == "fa"
        self.font = FONT_FA if self.fa else FONT_BODY_EN
        self.title_font = FONT_FA if self.fa else FONT_EN
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = SW, SH
        self.page = 0
        self.total = 1
        self._pending = []

    def _n(self):
        self.page += 1
        return self.page

    def _align(self, p, center=False):
        if self.fa:
            rtl(p, PP_ALIGN.CENTER if center else PP_ALIGN.RIGHT)
        else:
            p.alignment = PP_ALIGN.CENTER if center else PP_ALIGN.LEFT

    def footer(self, slide, page):
        rule = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(6.95), Inches(11.9), Inches(0.015)
        )
        fill(rule, LINE)
        label = (
            "NISOC  |  شرکت ملی مناطق نفت‌خیز جنوب"
            if self.fa
            else "NISOC  |  National Iranian South Oil Company"
        )
        box = slide.shapes.add_textbox(Inches(0.7), Inches(7.05), Inches(9.5), Inches(0.3))
        p = box.text_frame.paragraphs[0]
        self._align(p)
        run(p, label, size=11, color=MUTED, font=self.font)
        num = slide.shapes.add_textbox(Inches(11.0), Inches(7.05), Inches(1.6), Inches(0.3))
        p = num.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if not self.fa else PP_ALIGN.LEFT
        run(p, f"{page}  /  {self.total}", size=11, color=MUTED, font=self.font)

    def heading(self, slide, title, kicker=None):
        if kicker:
            kb = slide.shapes.add_textbox(Inches(0.7), Inches(0.28), Inches(11.8), Inches(0.3))
            p = kb.text_frame.paragraphs[0]
            self._align(p)
            run(p, kicker, size=12, bold=True, color=GOLD, font=self.font)
        box = slide.shapes.add_textbox(Inches(0.7), Inches(0.55), Inches(11.8), Inches(0.7))
        p = box.text_frame.paragraphs[0]
        self._align(p)
        run(p, title, size=28, bold=True, color=INK, font=self.title_font)
        x = Inches(11.9) if self.fa else Inches(0.7)
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(1.2), Inches(0.7), Inches(0.07))
        fill(bar, GOLD)

    def bullets(self, slide, items, left=0.7, top=1.45, width=11.8, height=4.8, size=18):
        box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        tf = box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            self._align(p)
            p.space_after = Pt(11)
            text = item["text"] if isinstance(item, dict) else item
            bold = item.get("bold", False) if isinstance(item, dict) else False
            bullet = "•  " if self.fa else "●   "
            run(p, bullet + text, size=size, bold=bold, color=DARK, font=self.font)

    def code_block(self, slide, code, left=0.7, top=3.85, width=11.9, height=2.65, size=12):
        sh = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
        )
        sh.adjustments[0] = 0.06
        fill(sh, CODE_BG)
        ax = Inches(left + width - 0.08) if self.fa else Inches(left)
        accent = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, ax, Inches(top), Inches(0.08), Inches(height)
        )
        fill(accent, GOLD)
        box = slide.shapes.add_textbox(
            Inches(left + 0.25), Inches(top + 0.15), Inches(width - 0.45), Inches(height - 0.28)
        )
        tf = box.text_frame
        tf.word_wrap = True
        for i, line in enumerate(code.strip("\n").split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.LEFT
            p.space_after = Pt(1)
            run(p, line, size=size, color=CODE_FG, font=FONT_CODE)

    def card(self, slide, x, y, w, h, title, body, number=None):
        sh = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
        )
        sh.adjustments[0] = 0.08
        fill(sh, CARD)
        sh.line.fill.solid()
        sh.line.color.rgb = LINE
        sh.line.width = Pt(1)
        # gold top accent on cards
        top_bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.06)
        )
        fill(top_bar, GOLD)
        top = y + 0.22
        if number is not None:
            nb = slide.shapes.add_textbox(Inches(x + 0.25), Inches(top), Inches(w - 0.4), Inches(0.3))
            p = nb.text_frame.paragraphs[0]
            self._align(p)
            run(p, f"{number:02d}", size=13, bold=True, color=GOLD, font=self.font)
            top += 0.28
        tb = slide.shapes.add_textbox(Inches(x + 0.25), Inches(top), Inches(w - 0.45), Inches(0.4))
        p = tb.text_frame.paragraphs[0]
        self._align(p)
        run(p, title, size=16, bold=True, color=INK, font=self.title_font)
        bb = slide.shapes.add_textbox(
            Inches(x + 0.25), Inches(top + 0.38), Inches(w - 0.45), Inches(h - (top - y) - 0.55)
        )
        tf = bb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self._align(p)
        run(p, body, size=13, color=MUTED, font=self.font)

    def title_slide(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        oil_texture(s)

        # Left brand column
        panel = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(4.6), SH)
        fill(panel, NAVY)
        # diagonal-ish gold strip
        g1 = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), 0, Inches(0.12), SH)
        fill(g1, GOLD)
        # subtle second strip
        g2 = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.7), Inches(1.5), Inches(0.04), Inches(4.5))
        fill(g2, AMBER)

        # Logo block
        mark = s.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.45), Inches(1.7), Inches(1.6), Inches(1.6)
        )
        mark.adjustments[0] = 0.16
        fill(mark, GOLD)
        mt = s.shapes.add_textbox(Inches(1.45), Inches(2.1), Inches(1.6), Inches(0.9))
        p = mt.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run(p, "NISOC", size=18, bold=True, color=INK, font=FONT_EN)

        brand = s.shapes.add_textbox(Inches(0.45), Inches(3.55), Inches(3.7), Inches(2.6))
        tf = brand.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        if self.fa:
            run(p, "شرکت ملی", size=16, color=GOLD_SOFT, font=FONT_FA)
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            run(p2, "مناطق نفت‌خیز جنوب", size=18, bold=True, color=WHITE, font=FONT_FA)
            p3 = tf.add_paragraph()
            p3.alignment = PP_ALIGN.CENTER
            p3.space_before = Pt(10)
            run(p3, "National Iranian South Oil Company", size=11, color=RGBColor(0x9A, 0xB0, 0xC4), font=FONT_EN)
        else:
            run(p, "National Iranian", size=16, color=GOLD_SOFT, font=FONT_EN)
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            run(p2, "South Oil Company", size=20, bold=True, color=WHITE, font=FONT_EN)
            p3 = tf.add_paragraph()
            p3.alignment = PP_ALIGN.CENTER
            p3.space_before = Pt(10)
            run(p3, "شرکت ملی مناطق نفت‌خیز جنوب", size=12, color=RGBColor(0x9A, 0xB0, 0xC4), font=FONT_FA)

        # Main title area — NISOC first
        box = s.shapes.add_textbox(Inches(5.2), Inches(1.9), Inches(7.5), Inches(4.2))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self._align(p)
        run(p, "ارائه برای NISOC" if self.fa else "Prepared for NISOC", size=14, bold=True, color=GOLD_SOFT, font=self.font)

        p2 = tf.add_paragraph()
        self._align(p2)
        p2.space_before = Pt(10)
        run(
            p2,
            "استعلام مکانی دارایی‌های نفت و گاز" if self.fa else "Spatial Inquiry of Oil & Gas Assets",
            size=32,
            bold=True,
            color=WHITE,
            font=self.title_font,
        )

        p3 = tf.add_paragraph()
        self._align(p3)
        p3.space_before = Pt(14)
        run(
            p3,
            "داستان کاربری عملیاتی HSE روی نقشه Geobox" if self.fa else "An HSE operational user story on the Geobox map",
            size=17,
            color=RGBColor(0xB5, 0xC5, 0xD4),
            font=self.font,
        )

        # Bottom flow chips area
        flow = s.shapes.add_textbox(Inches(5.2), Inches(5.5), Inches(7.5), Inches(0.9))
        p = flow.text_frame.paragraphs[0]
        self._align(p)
        run(
            p,
            "نقطه حادثه   →   شعاع ایمنی   →   چاه / خط لوله / تأسیسات" if self.fa
            else "Incident point   →   Safety radius   →   Well / Pipeline / Facility",
            size=14,
            color=GOLD_SOFT,
            font=self.font,
        )

        foot = s.shapes.add_textbox(Inches(5.2), Inches(6.55), Inches(7.5), Inches(0.35))
        p = foot.text_frame.paragraphs[0]
        self._align(p)
        run(
            p,
            "نسخه نمایشی عملیاتی  ·  Geobox GL" if self.fa else "Operational demo  ·  Geobox GL",
            size=12,
            color=MUTED,
            font=self.font,
        )

    def section(self, num, title, blurb):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, NAVY)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        # small NISOC badge
        badge = s.shapes.add_textbox(Inches(0.9), Inches(1.5), Inches(11.3), Inches(0.35))
        p = badge.text_frame.paragraphs[0]
        self._align(p)
        run(p, "NISOC", size=12, bold=True, color=GOLD, font=FONT_EN)

        n = s.shapes.add_textbox(Inches(0.9), Inches(2.15), Inches(11.3), Inches(0.4))
        p = n.text_frame.paragraphs[0]
        self._align(p)
        run(p, (f"بخش {num}" if self.fa else f"PART  {num}"), size=14, bold=True, color=GOLD_SOFT, font=self.font)
        t = s.shapes.add_textbox(Inches(0.9), Inches(2.65), Inches(11.3), Inches(1.2))
        p = t.text_frame.paragraphs[0]
        self._align(p)
        run(p, title, size=34, bold=True, color=WHITE, font=self.title_font)
        b = s.shapes.add_textbox(Inches(0.9), Inches(4.05), Inches(11), Inches(0.7))
        p = b.text_frame.paragraphs[0]
        self._align(p)
        run(p, blurb, size=18, color=RGBColor(0xB8, 0xC8, 0xD6), font=self.font)

    def slide(self, title, items, kicker=None, code=None, code_top=3.85, size=18, code_size=12):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        self.heading(s, title, kicker)
        if code:
            self.bullets(s, items, top=1.4, height=max(0.7, code_top - 1.5), size=size)
            self.code_block(s, code, top=code_top, height=6.85 - code_top, size=code_size)
        else:
            self.bullets(s, items, size=size)
        self._pending.append((s, page))

    def agenda(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        self.heading(
            s,
            "فهرست مطالب" if self.fa else "Agenda",
            "ارائه ویژه NISOC" if self.fa else "NISOC briefing",
        )
        if self.fa:
            items = [
                (1, "چالش عملیاتی", "یافتن سریع دارایی‌های در معرض خطر"),
                (2, "داستان کاربری", "کارشناس HSE و نقطه حادثه"),
                (3, "راه‌حل مکانی", "بافر ایمنی + استعلام INTERSECTS"),
                (4, "دموی نقشه NISOC", "nisoc-minimap با Geobox GL"),
            ]
            pos = [(6.8, 1.5), (0.7, 1.5), (6.8, 4.15), (0.7, 4.15)]
        else:
            items = [
                (1, "Operational challenge", "Find at-risk assets fast"),
                (2, "User story", "HSE officer & incident point"),
                (3, "Spatial solution", "Safety buffer + INTERSECTS"),
                (4, "NISOC map demo", "nisoc-minimap on Geobox GL"),
            ]
            pos = [(0.7, 1.5), (6.8, 1.5), (0.7, 4.15), (6.8, 4.15)]
        for (n, t, b), (x, y) in zip(items, pos):
            self.card(s, x, y, 5.8, 2.3, t, b, number=n)
        self._pending.append((s, page))

    def closing(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        box = s.shapes.add_textbox(Inches(0.9), Inches(1.5), Inches(11.2), Inches(4.8))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self._align(p)
        run(p, "NISOC", size=16, bold=True, color=GOLD, font=FONT_EN)
        p1 = tf.add_paragraph()
        self._align(p1)
        p1.space_before = Pt(8)
        run(
            p1,
            "جمع‌بندی" if self.fa else "Takeaways",
            size=34,
            bold=True,
            color=WHITE,
            font=self.title_font,
        )
        lines_fa = [
            "",
            "استعلام مکانی، تصمیم HSE را سریع‌تر و دقیق‌تر می‌کند",
            "نقطه حادثه + شعاع ایمنی = محدوده عملیاتی",
            "INTERSECTS دارایی‌های هم‌پوشان را بدون برش هندسه برمی‌گرداند",
            "دموی آماده: presentations/nisoc-minimap",
            "",
            "پرسش و پاسخ",
        ]
        lines_en = [
            "",
            "Spatial inquiry speeds up HSE decisions",
            "Incident point + safety radius = operational AOI",
            "INTERSECTS returns assets without clipping geometry",
            "Demo ready: presentations/nisoc-minimap",
            "",
            "Questions?",
        ]
        for line in (lines_fa if self.fa else lines_en):
            p2 = tf.add_paragraph()
            self._align(p2)
            p2.space_after = Pt(5)
            is_q = line in ("پرسش و پاسخ", "Questions?")
            color = GOLD_SOFT if is_q else RGBColor(0xB8, 0xC8, 0xD6)
            size = 22 if is_q else 17
            run(p2, line, size=size, bold=is_q, color=color, font=self.font)

    def finish(self, path):
        self.total = self.page
        for s, page in self._pending:
            self.footer(s, page)
        self.prs.save(path)
        print(path)
        print(f"slides: {self.total}")


def content_fa(d: ThemeDeck):
    d.section("۰۱", "چالش عملیاتی", "در لحظه حادثه، کدام دارایی‌های NISOC در خطرند؟")
    d.slide("چرا استعلام مکانی برای NISOC؟", [
        "شبکه گسترده چاه، خط لوله، تأسیسات و واحدهای بهره‌برداری",
        "در رویداد ایمنی، زمان تصمیم‌گیری حیاتی است",
        "نقشه کاغذی یا جستجوی دستی کند و خطاپذیر است",
        "نیاز به پاسخ سریع: «در شعاع X متر چه دارایی‌هایی هست؟»",
    ], kicker="زمینه کسب‌وکار NISOC", size=18)
    d.slide("دارایی‌های کلیدی روی نقشه", [
        "چاه‌های تولیدی و تزریقی (نقطه)",
        "خطوط لوله انتقال و جمع‌آوری (خط)",
        "تأسیسات سطح‌الارضی و واحدهای بهره‌برداری",
        "محدوده‌های میدان و حریم‌های ایمنی",
    ], kicker="لایه‌های عملیاتی", size=19)

    d.section("۰۲", "داستان کاربری", "از گزارش نشتی تا لیست دارایی‌های در معرض")
    d.slide("Persona: کارشناس HSE در NISOC", [
        "نقش: مسئول ایمنی واحد بهره‌برداری",
        "هدف: شناسایی سریع دارایی‌های نزدیک نقطه حادثه",
        "محدودیت: باید در چند دقیقه پاسخ عملیاتی بدهد",
        "خروجی: لایه نتیجه + پیش‌نمایش روی نقشه",
    ], kicker="کاربر", size=19)
    d.slide("سناریو گام‌به‌گام", [
        "۱) گزارش نشتی احتمالی روی خط انتقال دریافت می‌شود",
        "۲) کارشناس نقطه حادثه را روی نقشه علامت می‌زند",
        "۳) شعاع ایمنی ۱۰۰۰ متر تنظیم می‌شود",
        "۴) لایه‌های چاه / خط لوله / تأسیسات انتخاب می‌شوند",
        "۵) استعلام اجرا و دارایی‌های هم‌پوشان نمایش داده می‌شوند",
    ], kicker="User journey", size=17)
    d.slide("ارزش برای NISOC", [
        "کاهش زمان واکنش در رویدادهای ایمنی",
        "تصمیم مبتنی بر داده مکانی به‌روز",
        "ثبت نتیجه استعلام به‌عنوان لایه قابل اشتراک",
        "یکپارچگی با نقشه عملیاتی Geobox",
    ], kicker="Business value", size=19)

    d.section("۰۳", "راه‌حل مکانی", "بافر ایمنی + کوئری INTERSECTS")
    d.slide("منطق مکانی استعلام", [
        "نقطه حادثه → بافر دایره‌ای با شعاع ایمنی",
        "یا محدوده میدان به‌صورت چندضلعی",
        "سپس تقاطع مکانی با لایه‌های دارایی",
        "هندسه اصلی دارایی حفظ می‌شود (نه برش)",
    ], kicker="مفهوم", size=19)
    d.slide("کوئری هسته استعلام", [
        "همان قرارداد executeQuery در Geobox",
        "layer = دارایی‌ها · intersect = محدوده ایمنی",
    ], kicker="SQL", code="""SELECT layer.geom, layer.*
FROM layer
JOIN intersect
  ON INTERSECTS(layer.geom, intersect.geom);""", code_top=3.25, size=17, code_size=14)
    d.slide("بافر ایمنی برای نقطه حادثه", [
        "قبل از استعلام، نقطه به محدوده پلیگونی تبدیل می‌شود",
    ], kicker="ST_Buffer", code="""SELECT layer.*,
  (ST_Buffer((ST_Transform(geom, 4326))::geography, distance))::geometry
FROM layer;
-- distance مثلاً 1000 متر""", code_top=3.3, size=17, code_size=13)
    d.slide("جریان فنی", [
        "ساخت لایه موقت محدوده (AOI)",
        "بافر برای نقطه حادثه",
        "executeQuery با INTERSECTS",
        "saveQueryAsLayer برای ذخیره نتیجه عملیاتی",
    ], kicker="Pipeline", size=19)

    d.section("۰۴", "دموی نقشه NISOC", "presentations/nisoc-minimap")
    d.slide("چه چیزی برای NISOC آماده شده؟", [
        "مینی‌اپ فارسی RTL با هویت بصری نفتی NISOC",
        "نسخه انگلیسی برای ارائه بین‌واحدی",
        "نقطه حادثه / محدوده میدان + شعاع ایمنی",
        "پیش‌نمایش و ذخیره لایه نتیجه",
    ], kicker="تحویل", size=18)
    d.slide("نحوه اجرا", [
        "مسیر پروژه در presentations/nisoc-minimap",
        "صفحه فارسی: index.html",
        "صفحه انگلیسی: index.en.html",
    ], kicker="Demo", code="""cd d:\\geo\\presentations\\nisoc-minimap
npx serve .

# http://localhost:3000/index.html""", code_top=3.25, size=17, code_size=13)
    d.slide("مسیر دمو در جلسه NISOC", [
        "نقشه را باز کنید و لایه‌های دارایی را تیک بزنید",
        "حالت «نقطه حادثه» را انتخاب و روی نقشه کلیک کنید",
        "شعاع ایمنی را ۱۰۰۰ متر بگذارید",
        "اجرای استعلام عملیاتی را بزنید و نتیجه را نشان دهید",
    ], kicker="Live demo", size=18)
    d.slide("گام‌های بعدی پیشنهادی برای NISOC", [
        "اتصال به لایه‌های واقعی چاه و خط لوله",
        "قالب گزارش خودکار برای اتاق کنترل",
        "اعلان به واحدهای بهره‌برداری همسایه",
        "داشبورد KPI رویدادهای ایمنی مکانی",
    ], kicker="Roadmap", size=18)


def content_en(d: ThemeDeck):
    d.section("01", "Operational challenge", "When an incident hits, which NISOC assets are at risk?")
    d.slide("Why spatial inquiry for NISOC?", [
        "Wide network of wells, pipelines, facilities, and production units",
        "In safety events, decision time is critical",
        "Paper maps or manual lookup are slow and error-prone",
        "Need a fast answer: “What assets are inside X meters?”",
    ], kicker="NISOC business context", size=18)
    d.slide("Key assets on the map", [
        "Producing and injection wells (points)",
        "Transfer and gathering pipelines (lines)",
        "Surface facilities and production units",
        "Field boundaries and safety buffers",
    ], kicker="Operational layers", size=19)

    d.section("02", "User story", "From a leak report to the at-risk asset list")
    d.slide("Persona: HSE officer at NISOC", [
        "Role: safety lead in a production unit",
        "Goal: quickly identify assets near an incident point",
        "Constraint: operational answer within minutes",
        "Output: result layer + map preview",
    ], kicker="User", size=19)
    d.slide("Scenario step by step", [
        "1) Possible leak reported on a transfer line",
        "2) Officer marks the incident point on the map",
        "3) Safety radius set to 1000 meters",
        "4) Well / pipeline / facility layers selected",
        "5) Inquiry runs and intersecting assets appear",
    ], kicker="User journey", size=17)
    d.slide("Value for NISOC", [
        "Faster response in safety events",
        "Decisions based on live spatial data",
        "Shareable result layer for the ops team",
        "Fits the Geobox operational map stack",
    ], kicker="Business value", size=19)

    d.section("03", "Spatial solution", "Safety buffer + INTERSECTS query")
    d.slide("Spatial logic", [
        "Incident point → circular safety buffer",
        "Or a field area as a polygon",
        "Then spatial intersect against asset layers",
        "Original asset geometry is preserved (not clipped)",
    ], kicker="Concept", size=19)
    d.slide("Core inquiry SQL", [
        "Same Geobox executeQuery contract",
        "layer = assets · intersect = safety AOI",
    ], kicker="SQL", code="""SELECT layer.geom, layer.*
FROM layer
JOIN intersect
  ON INTERSECTS(layer.geom, intersect.geom);""", code_top=3.25, size=17, code_size=14)
    d.slide("Safety buffer for incident point", [
        "Point becomes a polygon AOI before inquiry",
    ], kicker="ST_Buffer", code="""SELECT layer.*,
  (ST_Buffer((ST_Transform(geom, 4326))::geography, distance))::geometry
FROM layer;
-- distance e.g. 1000 meters""", code_top=3.3, size=17, code_size=13)
    d.slide("Technical flow", [
        "Create temporary AOI layer",
        "Buffer for incident point",
        "executeQuery with INTERSECTS",
        "saveQueryAsLayer for operational result",
    ], kicker="Pipeline", size=19)

    d.section("04", "NISOC map demo", "presentations/nisoc-minimap")
    d.slide("What is ready for NISOC?", [
        "Persian RTL mini-app with oil-industry branding",
        "English version for cross-team briefing",
        "Incident point / field area + safety radius",
        "Preview + optional save of result layer",
    ], kicker="Delivery", size=18)
    d.slide("How to run", [
        "Project path: presentations/nisoc-minimap",
        "Persian: index.html",
        "English: index.en.html",
    ], kicker="Demo", code="""cd d:\\geo\\presentations\\nisoc-minimap
npx serve .

# http://localhost:3000/index.html""", code_top=3.25, size=17, code_size=13)
    d.slide("Live demo path for NISOC", [
        "Open the map and tick asset layers",
        "Choose Incident point and click the map",
        "Set safety radius to 1000 m",
        "Run operational inquiry and show the result",
    ], kicker="Live demo", size=18)
    d.slide("Suggested next steps for NISOC", [
        "Connect real well and pipeline layers",
        "Auto report template for the control room",
        "Notify neighboring production units",
        "KPI dashboard for spatial safety events",
    ], kicker="Roadmap", size=18)


def build_one(lang, path):
    d = ThemeDeck(lang=lang)
    d.title_slide()
    d.agenda()
    if lang == "fa":
        content_fa(d)
    else:
        content_en(d)
    d.closing()
    d.finish(path)


def build():
    build_one("fa", r"d:\geo\presentations\NISOC-Asset-Inquiry.pptx")
    build_one("en", r"d:\geo\presentations\NISOC-Asset-Inquiry-EN.pptx")


if __name__ == "__main__":
    build()
