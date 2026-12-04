# -*- coding: utf-8 -*-
"""Short NISOC Nearest Assets presentation — FA + EN, oil theme."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

INK = RGBColor(0x08, 0x12, 0x20)
NAVY = RGBColor(0x0E, 0x1F, 0x35)
GOLD = RGBColor(0xC4, 0x92, 0x12)
GOLD_SOFT = RGBColor(0xE8, 0xC0, 0x4A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
OFF = RGBColor(0xF3, 0xF1, 0xEC)
DARK = RGBColor(0x18, 0x24, 0x33)
MUTED = RGBColor(0x5E, 0x6C, 0x7A)
LINE = RGBColor(0xD9, 0xD2, 0xC4)
CODE_BG = RGBColor(0x0E, 0x1F, 0x35)
CODE_FG = RGBColor(0xE8, 0xED, 0xF3)
CARD = RGBColor(0xFF, 0xFC, 0xF7)

FONT_FA = "Tahoma"
FONT_EN = "Georgia"
FONT_BODY = "Calibri"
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
    p._p.get_or_add_pPr().set("rtl", "1")


def bg(slide, color=OFF):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    fill(sh, color)
    sp = slide.shapes._spTree
    el = sh._element
    sp.remove(el)
    sp.insert(2, el)


def bands(slide):
    for y in (0, 7.42):
        sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(y), SW, Inches(0.08))
        fill(sh, GOLD)


class Deck:
    def __init__(self, lang="fa"):
        self.lang = lang
        self.fa = lang == "fa"
        self.font = FONT_FA if self.fa else FONT_BODY
        self.title_font = FONT_FA if self.fa else FONT_EN
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = SW, SH
        self.page = 0
        self.total = 1
        self._pending = []

    def _n(self):
        self.page += 1
        return self.page

    def align(self, p, center=False):
        if self.fa:
            rtl(p, PP_ALIGN.CENTER if center else PP_ALIGN.RIGHT)
        else:
            p.alignment = PP_ALIGN.CENTER if center else PP_ALIGN.LEFT

    def footer(self, slide, page):
        rule = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(6.95), Inches(11.9), Inches(0.015)
        )
        fill(rule, LINE)
        box = slide.shapes.add_textbox(Inches(0.7), Inches(7.05), Inches(9.5), Inches(0.3))
        p = box.text_frame.paragraphs[0]
        self.align(p)
        run(
            p,
            "NISOC  |  شرکت ملی مناطق نفت‌خیز جنوب" if self.fa else "NISOC  |  National Iranian South Oil Company",
            size=11,
            color=MUTED,
            font=self.font,
        )
        num = slide.shapes.add_textbox(Inches(11.0), Inches(7.05), Inches(1.6), Inches(0.3))
        p = num.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if self.fa else PP_ALIGN.RIGHT
        run(p, f"{page}  /  {self.total}", size=11, color=MUTED, font=self.font)

    def heading(self, slide, title, kicker=None):
        if kicker:
            kb = slide.shapes.add_textbox(Inches(0.7), Inches(0.28), Inches(11.8), Inches(0.3))
            p = kb.text_frame.paragraphs[0]
            self.align(p)
            run(p, kicker, size=12, bold=True, color=GOLD, font=self.font)
        box = slide.shapes.add_textbox(Inches(0.7), Inches(0.55), Inches(11.8), Inches(0.65))
        p = box.text_frame.paragraphs[0]
        self.align(p)
        run(p, title, size=28, bold=True, color=INK, font=self.title_font)
        x = Inches(11.9) if self.fa else Inches(0.7)
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(1.2), Inches(0.7), Inches(0.07))
        fill(bar, GOLD)

    def bullets(self, slide, items, top=1.45, size=18):
        box = slide.shapes.add_textbox(Inches(0.7), Inches(top), Inches(11.8), Inches(4.8))
        tf = box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            self.align(p)
            p.space_after = Pt(11)
            run(p, ("•  " if self.fa else "●   ") + item, size=size, color=DARK, font=self.font)

    def code(self, slide, code, top=3.7, height=2.7, size=12):
        sh = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.7), Inches(top), Inches(11.9), Inches(height)
        )
        sh.adjustments[0] = 0.06
        fill(sh, CODE_BG)
        ax = Inches(0.7 + 11.9 - 0.08) if self.fa else Inches(0.7)
        accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, ax, Inches(top), Inches(0.08), Inches(height))
        fill(accent, GOLD)
        box = slide.shapes.add_textbox(Inches(0.95), Inches(top + 0.15), Inches(11.4), Inches(height - 0.28))
        tf = box.text_frame
        tf.word_wrap = True
        for i, line in enumerate(code.strip("\n").split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.LEFT
            p.space_after = Pt(1)
            run(p, line, size=size, color=CODE_FG, font=FONT_CODE)

    def title(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        bands(s)
        panel = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(4.6), SH)
        fill(panel, NAVY)
        g = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), 0, Inches(0.12), SH)
        fill(g, GOLD)

        mark = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.45), Inches(1.8), Inches(1.6), Inches(1.6))
        mark.adjustments[0] = 0.16
        fill(mark, GOLD)
        mt = s.shapes.add_textbox(Inches(1.45), Inches(2.2), Inches(1.6), Inches(0.9))
        p = mt.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run(p, "NISOC", size=18, bold=True, color=INK, font=FONT_EN)

        brand = s.shapes.add_textbox(Inches(0.4), Inches(3.7), Inches(3.8), Inches(2.2))
        tf = brand.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        if self.fa:
            run(p, "شرکت ملی مناطق نفت‌خیز جنوب", size=15, bold=True, color=WHITE, font=FONT_FA)
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            run(p2, "National Iranian South Oil Company", size=11, color=RGBColor(0x9A, 0xB0, 0xC4), font=FONT_EN)
        else:
            run(p, "National Iranian South Oil Company", size=15, bold=True, color=WHITE, font=FONT_EN)
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            run(p2, "شرکت ملی مناطق نفت‌خیز جنوب", size=12, color=RGBColor(0x9A, 0xB0, 0xC4), font=FONT_FA)

        box = s.shapes.add_textbox(Inches(5.2), Inches(2.0), Inches(7.5), Inches(4.0))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self.align(p)
        run(p, "ارائه برای NISOC" if self.fa else "Prepared for NISOC", size=14, bold=True, color=GOLD_SOFT, font=self.font)
        p2 = tf.add_paragraph()
        self.align(p2)
        p2.space_before = Pt(12)
        run(
            p2,
            "نزدیک‌ترین دارایی‌ها به محل پیشنهادی" if self.fa else "Nearest Assets to a Proposed Site",
            size=30,
            bold=True,
            color=WHITE,
            font=self.title_font,
        )
        p3 = tf.add_paragraph()
        self.align(p3)
        p3.space_before = Pt(14)
        run(
            p3,
            "داستان کاربری برنامه‌ریزی حفر چاه / جانمایی تأسیسات" if self.fa else "Well-site planning / facility siting user story",
            size=16,
            color=RGBColor(0xB5, 0xC5, 0xD4),
            font=self.font,
        )
        p4 = tf.add_paragraph()
        self.align(p4)
        p4.space_before = Pt(18)
        run(
            p4,
            "محل پیشنهادی  →  شعاع جستجو  →  رتبه‌بندی فاصله" if self.fa else "Proposed site  →  Search radius  →  Rank by distance",
            size=14,
            color=GOLD_SOFT,
            font=self.font,
        )

    def slide(self, title, items, kicker=None, code=None, code_top=3.7, size=18):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        bands(s)
        rail = s.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(13.19) if self.fa else 0,
            0,
            Inches(0.14),
            SH,
        )
        fill(rail, GOLD)
        self.heading(s, title, kicker)
        if code:
            self.bullets(s, items, top=1.4, size=size)
            # trim bullets area visually by placing code lower
            self.code(s, code, top=code_top)
        else:
            self.bullets(s, items, size=size)
        self._pending.append((s, page))

    def closing(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        bands(s)
        box = s.shapes.add_textbox(Inches(0.9), Inches(1.8), Inches(11.2), Inches(4.5))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self.align(p)
        run(p, "NISOC", size=16, bold=True, color=GOLD, font=FONT_EN)
        p1 = tf.add_paragraph()
        self.align(p1)
        run(p1, "جمع‌بندی" if self.fa else "Takeaways", size=32, bold=True, color=WHITE, font=self.title_font)
        lines_fa = [
            "",
            "این داستان با استعلام حادثه فرق دارد: رتبه‌بندی فاصله",
            "محل پیشنهادی + شعاع = ارزیابی جانمایی",
            "ST_DWithin + ST_Distance ابزار تصمیم برنامه‌ریزی است",
            "دمو: presentations/nisoc-nearest-assets",
            "",
            "پرسش و پاسخ",
        ]
        lines_en = [
            "",
            "Different from incident inquiry: distance ranking",
            "Proposed site + radius = siting clearance",
            "ST_DWithin + ST_Distance support planning decisions",
            "Demo: presentations/nisoc-nearest-assets",
            "",
            "Questions?",
        ]
        for line in lines_fa if self.fa else lines_en:
            p2 = tf.add_paragraph()
            self.align(p2)
            is_q = line in ("پرسش و پاسخ", "Questions?")
            run(p2, line, size=22 if is_q else 17, bold=is_q, color=GOLD_SOFT if is_q else RGBColor(0xB8, 0xC8, 0xD6), font=self.font)

    def finish(self, path):
        self.total = self.page
        for s, page in self._pending:
            self.footer(s, page)
        self.prs.save(path)
        print(path, self.total)


def build_fa():
    d = Deck("fa")
    d.title()
    d.slide("چرا این داستان جدا از استعلام است؟", [
        "استعلام حادثه: دارایی‌های داخل محدوده ایمنی (INTERSECTS)",
        "این اپ: نزدیک‌ترین دارایی‌ها به یک محل پیشنهادی (فاصله)",
        "کاربر هدف: مهندس برنامه‌ریزی / جانمایی — نه فقط HSE",
        "خروجی کلیدی: لیست مرتب‌شده بر اساس متر",
    ], kicker="تمایز محصول")
    d.slide("داستان کاربری", [
        "Persona: مهندس برنامه‌ریزی حفر چاه جدید",
        "هدف: فهمیدن فاصله تا چاه‌ها، خطوط لوله و تأسیسات موجود",
        "اقدام: کلیک محل پیشنهادی + شعاع جستجو + اجرای جستجو",
        "نتیجه: رتبه‌بندی فاصله برای تصمیم جانمایی",
    ], kicker="User story")
    d.slide("منطق مکانی", [
        "لایه موقت نقطه = محل پیشنهادی (site)",
        "ST_DWithin دارایی‌های داخل شعاع را فیلتر می‌کند",
        "ST_Distance فاصله متری را محاسبه و مرتب می‌کند",
    ], kicker="SQL", code="""SELECT layer.geom, layer.*,
  ST_Distance(layer.geom::geography, site.geom::geography) AS distance_m
FROM layer
JOIN site ON ST_DWithin(layer.geom::geography, site.geom::geography, radius)
ORDER BY distance_m
LIMIT 20;""", code_top=3.35)
    d.slide("دموی آماده", [
        "مسیر: presentations/nisoc-nearest-assets",
        "فارسی: index.html  ·  انگلیسی: index.en.html",
        "اجرا: npx serve .",
        "روی نقشه کلیک کنید → شعاع ۲۰۰۰ م → یافتن نزدیک‌ترین‌ها",
    ], kicker="Demo", code="""cd d:\\geo\\presentations\\nisoc-nearest-assets
npx serve .

# http://localhost:3000/index.html""", code_top=3.4)
    d.closing()
    d.finish(r"d:\geo\presentations\NISOC-Nearest-Assets.pptx")


def build_en():
    d = Deck("en")
    d.title()
    d.slide("Why a second story?", [
        "Incident inquiry: assets inside a safety AOI (INTERSECTS)",
        "This app: nearest assets to a proposed site (distance rank)",
        "Target user: planning / siting engineer — not only HSE",
        "Key output: distance-sorted asset list",
    ], kicker="Product distinction")
    d.slide("User story", [
        "Persona: planning engineer for a new well site",
        "Goal: understand distance to existing wells, lines, facilities",
        "Action: click proposed site + set radius + run search",
        "Outcome: ranked distances for siting decisions",
    ], kicker="User story")
    d.slide("Spatial logic", [
        "Temporary point layer = proposed site",
        "ST_DWithin filters assets inside the radius",
        "ST_Distance computes meters and sorts results",
    ], kicker="SQL", code="""SELECT layer.geom, layer.*,
  ST_Distance(layer.geom::geography, site.geom::geography) AS distance_m
FROM layer
JOIN site ON ST_DWithin(layer.geom::geography, site.geom::geography, radius)
ORDER BY distance_m
LIMIT 20;""", code_top=3.35)
    d.slide("Ready demo", [
        "Path: presentations/nisoc-nearest-assets",
        "Persian: index.html  ·  English: index.en.html",
        "Run: npx serve .",
        "Click map → radius 2000 m → Find nearest assets",
    ], kicker="Demo", code="""cd d:\\geo\\presentations\\nisoc-nearest-assets
npx serve .

# http://localhost:3000/index.en.html""", code_top=3.4)
    d.closing()
    d.finish(r"d:\geo\presentations\NISOC-Nearest-Assets-EN.pptx")


if __name__ == "__main__":
    build_fa()
    build_en()
