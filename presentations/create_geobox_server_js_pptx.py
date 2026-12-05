# -*- coding: utf-8 -*-
"""NISOC-branded Geobox Server JS SDK deck (English).

Same visual system as NISOC-SQL-PostgreSQL-EN.pptx.
Topic: Geobox.Server — get vector by UUID → edit feature → delete feature.
Companion code: presentations/geobox-server-js/index.js (node index.js).
"""

from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

INK = RGBColor(0x08, 0x12, 0x20)
NAVY = RGBColor(0x0E, 0x1F, 0x35)
GOLD = RGBColor(0xC4, 0x92, 0x12)
GOLD_SOFT = RGBColor(0xE8, 0xC0, 0x4A)
AMBER = RGBColor(0xE0, 0x9A, 0x2B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
OFF = RGBColor(0xF3, 0xF1, 0xEC)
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
OUT = Path(__file__).resolve().parent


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
    for y, h, c in ((0, 0.06, GOLD), (7.44, 0.06, GOLD)):
        sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(y), SW, Inches(h))
        fill(sh, c)


def rail(slide, side="left"):
    x = Inches(13.19) if side == "right" else 0
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, 0, Inches(0.14), SH)
    fill(sh, GOLD)


class ThemeDeck:
    def __init__(self, lang="en"):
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
        label = "NISOC  |  Geobox Server JS  ·  Get · Edit · Delete"
        box = slide.shapes.add_textbox(Inches(0.7), Inches(7.05), Inches(9.5), Inches(0.3))
        p = box.text_frame.paragraphs[0]
        self._align(p)
        run(p, label, size=11, color=MUTED, font=self.font)
        num = slide.shapes.add_textbox(Inches(11.0), Inches(7.05), Inches(1.6), Inches(0.3))
        p = num.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT if not self.fa else PP_ALIGN.LEFT
        run(p, f"{page}  /  {self.total}", size=11, color=MUTED, font=self.font)

    def heading(self, slide, title, kicker=None, desc=None):
        top = 0.28
        if kicker:
            kb = slide.shapes.add_textbox(Inches(0.7), Inches(top), Inches(11.8), Inches(0.28))
            p = kb.text_frame.paragraphs[0]
            self._align(p)
            run(p, kicker, size=12, bold=True, color=GOLD, font=self.font)
            top = 0.52
        box = slide.shapes.add_textbox(Inches(0.7), Inches(top), Inches(11.8), Inches(0.55))
        p = box.text_frame.paragraphs[0]
        self._align(p)
        run(p, title, size=26, bold=True, color=INK, font=self.title_font)
        bar_y = top + 0.58
        x = Inches(11.9) if self.fa else Inches(0.7)
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(bar_y), Inches(0.7), Inches(0.06))
        fill(bar, GOLD)
        content_top = bar_y + 0.22
        if desc:
            db = slide.shapes.add_textbox(Inches(0.7), Inches(content_top), Inches(11.8), Inches(0.55))
            tf = db.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            self._align(p)
            run(p, desc, size=15, color=MUTED, font=self.font)
            content_top += 0.55
        return content_top

    def bullets(self, slide, items, left=0.7, top=1.45, width=11.8, height=4.8, size=17):
        box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        tf = box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            self._align(p)
            p.space_after = Pt(10)
            text = item["text"] if isinstance(item, dict) else item
            bold = item.get("bold", False) if isinstance(item, dict) else False
            bullet = "•  " if self.fa else "●   "
            run(p, bullet + text, size=size, bold=bold, color=DARK, font=self.font)

    def code_block(self, slide, code, left=0.7, top=3.85, width=11.9, height=2.65, size=12):
        sh = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
        )
        sh.adjustments[0] = 0.05
        fill(sh, CODE_BG)
        ax = Inches(left + width - 0.08) if self.fa else Inches(left)
        accent = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, ax, Inches(top), Inches(0.08), Inches(height)
        )
        fill(accent, GOLD)
        box = slide.shapes.add_textbox(
            Inches(left + 0.25), Inches(top + 0.14), Inches(width - 0.45), Inches(height - 0.26)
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
        sh.adjustments[0] = 0.07
        fill(sh, CARD)
        sh.line.fill.solid()
        sh.line.color.rgb = LINE
        sh.line.width = Pt(1)
        top_bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.05)
        )
        fill(top_bar, GOLD)
        top = y + 0.22
        if number is not None:
            nb = slide.shapes.add_textbox(Inches(x + 0.28), Inches(top), Inches(w - 0.5), Inches(0.28))
            p = nb.text_frame.paragraphs[0]
            self._align(p)
            run(p, f"{number:02d}", size=13, bold=True, color=GOLD, font=self.font)
            top += 0.28
        tb = slide.shapes.add_textbox(Inches(x + 0.28), Inches(top), Inches(w - 0.5), Inches(0.38))
        p = tb.text_frame.paragraphs[0]
        self._align(p)
        run(p, title, size=16, bold=True, color=INK, font=self.title_font)
        bb = slide.shapes.add_textbox(
            Inches(x + 0.28), Inches(top + 0.4), Inches(w - 0.5), Inches(h - (top - y) - 0.55)
        )
        tf = bb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self._align(p)
        run(p, body, size=13, color=MUTED, font=self.font)

    def cards2(self, title, left_title, left_items, right_title, right_items, kicker=None, desc=None):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        content_top = self.heading(s, title, kicker, desc)
        card_top = max(content_top + 0.05, 1.55)
        card_h = 6.7 - card_top
        for x, t, items in ((0.7, left_title, left_items), (6.8, right_title, right_items)):
            sh = s.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(card_top), Inches(5.8), Inches(card_h)
            )
            sh.adjustments[0] = 0.05
            fill(sh, CARD)
            sh.line.color.rgb = LINE
            sh.line.width = Pt(1)
            top_bar = s.shapes.add_shape(
                MSO_SHAPE.RECTANGLE, Inches(x), Inches(card_top), Inches(5.8), Inches(0.05)
            )
            fill(top_bar, GOLD)
            lt = s.shapes.add_textbox(Inches(x + 0.3), Inches(card_top + 0.22), Inches(5.2), Inches(0.35))
            p = lt.text_frame.paragraphs[0]
            self._align(p)
            run(p, t, size=16, bold=True, color=GOLD, font=self.title_font)
            self.bullets(
                s, items, left=x + 0.3, top=card_top + 0.7, width=5.2, height=card_h - 1.0, size=15
            )
        self._pending.append((s, page))

    def title_slide(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        oil_texture(s)
        panel = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(4.6), SH)
        fill(panel, NAVY)
        g1 = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), 0, Inches(0.12), SH)
        fill(g1, GOLD)
        g2 = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.7), Inches(1.5), Inches(0.04), Inches(4.5))
        fill(g2, AMBER)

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
            "Geobox Server JS SDK" if not self.fa else "کیت توسعه Geobox Server JS",
            size=30,
            bold=True,
            color=WHITE,
            font=self.title_font,
        )
        p3 = tf.add_paragraph()
        self._align(p3)
        p3.space_before = Pt(14)
        run(
            p3,
            "گرفتن لایه برداری با UUID، ویرایش و حذف عارضه" if self.fa
            else "Get a vector layer by UUID, then edit and delete features",
            size=16,
            color=RGBColor(0xB5, 0xC5, 0xD4),
            font=self.font,
        )
        flow = s.shapes.add_textbox(Inches(5.2), Inches(5.5), Inches(7.5), Inches(0.9))
        p = flow.text_frame.paragraphs[0]
        self._align(p)
        run(
            p,
            "getVectorLayer  →  updateFeatureProps  →  deleteFeature",
            size=13,
            color=GOLD_SOFT,
            font=FONT_CODE,
        )
        foot = s.shapes.add_textbox(Inches(5.2), Inches(6.55), Inches(7.5), Inches(0.35))
        p = foot.text_frame.paragraphs[0]
        self._align(p)
        run(
            p,
            "دوره آموزشی عملیاتی  ·  Geobox" if self.fa else "Operational training course  ·  Geobox",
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
        b = s.shapes.add_textbox(Inches(0.9), Inches(4.05), Inches(11), Inches(1.2))
        tf = b.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self._align(p)
        run(p, blurb, size=18, color=RGBColor(0xB8, 0xC8, 0xD6), font=self.font)

    def slide(self, title, items=None, kicker=None, desc=None, code=None, code_top=None, size=17, code_size=12):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        content_top = self.heading(s, title, kicker, desc)
        items = items or []
        if code:
            if code_top is None:
                code_top = min(4.2, content_top + 0.15 + max(0.55, 0.42 * max(1, len(items))))
            bullet_h = max(0.5, code_top - content_top - 0.1)
            if items:
                self.bullets(s, items, top=content_top + 0.05, height=bullet_h, size=size)
            self.code_block(s, code, top=code_top, height=6.85 - code_top, size=code_size)
        else:
            if items:
                self.bullets(s, items, top=content_top + 0.1, size=size)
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
            "ارائه ویژه NISOC" if self.fa else "NISOC training",
            "چهار بخش — از معرفی SDK تا پوشه کد قابل اجرا." if self.fa
            else "Four parts — from SDK overview to one Node script.",
        )
        items = [
            (1, "SDK overview", "What geobox.js is and where it sits"),
            (2, "Install & Server", "Geobox.Server + accessToken"),
            (3, "Feature flow", "Get layer → edit → delete"),
            (4, "Runnable file", "node index.js"),
        ]
        pos = [(0.7, 1.95), (6.8, 1.95), (0.7, 4.35), (6.8, 4.35)]
        for (n, t, b), (x, y) in zip(items, pos):
            self.card(s, x, y, 5.8, 2.15, t, b, number=n)
        self._pending.append((s, page))

    def flow_diagram(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        self.heading(
            s,
            "Feature flow at a glance",
            "Flow",
            "Use an existing portal layer — get it by UUID, then edit or delete features.",
        )
        steps = [
            (1, "Get layer", "getVectorLayer(uuid)"),
            (2, "Edit", "updateFeatureProps"),
            (3, "Delete", "deleteFeature(id)"),
        ]
        x = 1.4
        for i, (num, title, body) in enumerate(steps):
            self.card(s, x, 2.05, 3.2, 3.5, title, body, number=num)
            if i < len(steps) - 1:
                arr = s.shapes.add_textbox(Inches(x + 3.25), Inches(3.5), Inches(0.45), Inches(0.4))
                p = arr.text_frame.paragraphs[0]
                p.alignment = PP_ALIGN.CENTER
                run(p, "→", size=22, bold=True, color=GOLD, font=FONT_EN)
            x += 3.7
        self._pending.append((s, page))

    def closing(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        box = s.shapes.add_textbox(Inches(0.9), Inches(1.35), Inches(11.2), Inches(5.0))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self._align(p)
        run(p, "NISOC", size=16, bold=True, color=GOLD, font=FONT_EN)
        p1 = tf.add_paragraph()
        self._align(p1)
        p1.space_before = Pt(8)
        run(p1, "جمع‌بندی" if self.fa else "Takeaways", size=34, bold=True, color=WHITE, font=self.title_font)
        lines_en = [
            "",
            "Hardcode Geobox.Server + accessToken in index.js",
            "getVectorLayer(uuid) loads an existing portal layer",
            "Edit with updateFeatureProps · delete with deleteFeature",
            "Run: cd presentations/geobox-server-js && node index.js",
            "",
            "Questions?",
        ]
        lines_fa = [
            "",
            "Geobox.Server و accessToken را در index.js هاردکد کنید",
            "getVectorLayer(uuid) لایه موجود پورتال را می‌گیرد",
            "ویرایش با updateFeatureProps · حذف با deleteFeature",
            "اجرا: cd presentations/geobox-server-js && node index.js",
            "",
            "پرسش و پاسخ",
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
        self.prs.save(str(path))
        print(path)
        print(f"slides: {self.total}")


def content_en(d: ThemeDeck):
    # ---- Part 01 Overview ----
    d.section(
        "01",
        "SDK overview",
        "geobox.js talks to Geobox Server — vectors and feature editing for this lesson.",
    )
    d.slide(
        "What is Geobox Web API?",
        [
            "JavaScript library: geobox.min.js (no hard dependency on other libs)",
            "Same Geobox.Server object used by geobox-client’s geoboxServer store",
            "This lesson: load a vector layer and edit / delete its features",
        ],
        kicker="Introduction",
        desc="Official description from the Geobox developer docs.",
        size=16,
    )
    d.cards2(
        "Where it sits in the stack",
        "Platform",
        [
            "Geobox Server — cloud GIS core",
            "Vector layers already published in portal",
            "Portal token / API key auth",
        ],
        "Client code",
        [
            "Geobox.Server — JS SDK over that API",
            "geobox-client: geoboxServer store",
            "This lesson: node index.js",
        ],
        kicker="Architecture",
        desc="Training scripts and geobox-client share the same Server object pattern.",
    )
    d.slide(
        "SDK surface for this course",
        [
            "Vectors — getVectorLayer",
            "Features — getFeatures, updateFeatureProps, deleteFeature",
            "Auth — accessToken on Geobox.Server",
        ],
        kicker="Modules",
        size=16,
    )

    # ---- Part 02 Install ----
    d.section(
        "02",
        "Install & Server",
        "Load geobox.min.js and hardcode Geobox.Server — same as geoboxServer store.",
    )
    d.slide(
        "Run with Node",
        [
            "No npm install — Node 18+ fetch + local geobox.min.js",
            "Working directory: presentations/geobox-server-js",
        ],
        kicker="Setup",
        desc="One command runs the full get → edit → delete flow.",
        code="""cd presentations/geobox-server-js
node index.js""",
        code_size=16,
    )
    d.slide(
        "Hardcoded Geobox.Server",
        [
            "No config.js — put origin + accessToken in the script",
            "Same pattern as geobox-client geoboxServer store",
            "Refresh the token when it expires",
        ],
        kicker="Auth",
        desc="Same Server instance is reused for get layer, edit, and delete.",
        code="""const server = new Geobox.Server({
  origin: 'https://api.geobox.ir'
});
server.accessToken = '<your access token here>';""",
        code_size=14,
    )

    # ---- Part 03 Feature flow ----
    d.section(
        "03",
        "Feature flow",
        "Get an existing vector layer by UUID, then edit and delete a feature.",
    )
    d.flow_diagram()

    d.slide(
        "Step 1 — Get vector layer by UUID",
        [
            "Copy the layer uuid from the Geobox portal",
            "server.getVectorLayer(uuid) — same as geoboxServer store",
        ],
        kicker="getVectorLayer",
        desc="Docs: Vectors → getVectorLayer",
        code="""const LAYER_UUID = '<vector-layer-uuid>';

const vectorLayer =
  await server.getVectorLayer(LAYER_UUID);""",
        code_size=14,
    )
    d.slide(
        "Step 2 — List features",
        [
            "getFeatures returns GeoJSON (or a wrapper with .features)",
            "Use the first feature id for edit / delete demos",
        ],
        kicker="getFeatures",
        code="""const collection = await vectorLayer.getFeatures({
  f: 'json',
  out_srid: 4326,
  limit: 10
});
const features = collection.features || collection.data.features;
const featureId = features[0].id;""",
        code_size=13,
    )
    d.slide(
        "Step 3 — Edit a feature",
        [
            "updateFeatureProps — attributes only",
            "updateFeature — full GeoJSON replace",
            "updateFeatureGeometry — geometry only",
        ],
        kicker="updateFeatureProps",
        desc="Server-side edits on the vector layer object.",
        code="""await vectorLayer.updateFeatureProps(featureId, {
  name: 'Edited name'
});

// or full feature:
// await vectorLayer.updateFeature(featureId, {
//   type: 'Feature',
//   geometry: { type: 'Point', coordinates: [51.41, 35.70] },
//   properties: { name: 'Edited name' }
// });""",
        code_size=12,
    )
    d.slide(
        "Step 4 — Delete a feature",
        [
            "deleteFeature(id) — null/empty message means success",
            "deleteFeatures([id, id]) for batch delete",
        ],
        kicker="deleteFeature",
        code="""const result = await vectorLayer.deleteFeature(featureId);
if (result) throw new Error(result);

// batch:
// await vectorLayer.deleteFeatures([10, 20]);""",
        code_size=14,
    )
    d.slide(
        "Complete flow in index.js",
        [
            "See presentations/geobox-server-js/index.js",
        ],
        kicker="Putting it together",
        desc="Get layer → edit props → delete — no upload or publish.",
        code="""const layer = await server.getVectorLayer(LAYER_UUID);
const { features } = await layer.getFeatures({ f: 'json', limit: 10 });
const id = features[0].id;

await layer.updateFeatureProps(id, { name: 'Edited' });
await layer.deleteFeature(id);""",
        code_size=13,
    )

    # ---- Part 04 Code folder ----
    d.section(
        "04",
        "Runnable file",
        "Everything lives in presentations/geobox-server-js/index.js.",
    )
    d.cards2(
        "Folder layout",
        "Entry",
        [
            "index.js — run with node index.js",
            "geobox.min.js — Geobox.Server SDK",
            "README.md — how to run & regenerate deck",
        ],
        "SDK calls used",
        [
            "new Geobox.Server({ origin })",
            "server.getVectorLayer(uuid)",
            "updateFeatureProps / deleteFeature",
        ],
        kicker="presentations/geobox-server-js",
        desc="Same Server object pattern as geobox-client geoboxServer store.",
    )
    d.slide(
        "How this maps to geobox-client",
        [
            "geoboxServer store — owns the shared Geobox.Server instance",
            "map store — holds geoboxgl.Map when you need the map UI",
            "Feature actions call the same updateFeature / deleteFeature APIs",
        ],
        kicker="Client patterns",
        size=16,
    )
    d.slide(
        "Reference links",
        [
            "Category: /docs-category/geobox-api-for-javascript/",
            "Vectors: /docs/vector/working-with-vectorlayer/",
            "Features: /docs/view/working-with-view/  (update / delete)",
            "Quick install: /docs/geobox-api-for-javascript/quick-installation/",
        ],
        kicker="en.geobox.ir/developers",
        size=15,
    )


def main():
    d = ThemeDeck(lang="en")
    d.title_slide()
    d.agenda()
    content_en(d)
    d.closing()
    d.finish(OUT / "Geobox-Server-JS-SDK.pptx")


if __name__ == "__main__":
    main()
