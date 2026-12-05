# -*- coding: utf-8 -*-
"""NISOC-branded Geobox Server JS SDK deck (English).

Same visual system as NISOC-SQL-PostgreSQL-EN.pptx.
Topic: geobox.min.js — upload GeoJSON → publish vector → edit → delete.
Companion code: presentations/geobox-server-js/flow/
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
        label = "NISOC  |  Geobox Server JS  ·  GeoJSON lifecycle"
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
            "آپلود GeoJSON، انتشار لایه و ویرایش عارضه" if self.fa
            else "Upload GeoJSON, publish a vector layer, edit & delete features",
            size=16,
            color=RGBColor(0xB5, 0xC5, 0xD4),
            font=self.font,
        )
        flow = s.shapes.add_textbox(Inches(5.2), Inches(5.5), Inches(7.5), Inches(0.9))
        p = flow.text_frame.paragraphs[0]
        self._align(p)
        run(
            p,
            "uploadFile  →  publishFile  →  updateFeature  →  deleteFeature",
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
            else "Four parts — from SDK overview to a runnable code folder.",
        )
        items = [
            (1, "SDK overview", "What geobox.js is and where it sits"),
            (2, "Install & Server", "CDN, token, Geobox.Server, Map"),
            (3, "GeoJSON lifecycle", "Upload → publish → edit → delete"),
            (4, "Code folder", "flow/*.js + sample cities.geojson"),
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
            "Lifecycle at a glance",
            "Flow",
            "Same path geobox-client uses via its geoboxServer layer and map store.",
        )
        steps = [
            (1, "Upload", "uploadFile → file uuid"),
            (2, "Publish", "publishFile → vector task"),
            (3, "Edit", "updateFeature / props"),
            (4, "Delete", "deleteFeature → cleanup"),
        ]
        x = 0.7
        for i, (num, title, body) in enumerate(steps):
            self.card(s, x, 2.05, 2.7, 3.5, title, body, number=num)
            if i < len(steps) - 1:
                arr = s.shapes.add_textbox(Inches(x + 2.75), Inches(3.5), Inches(0.45), Inches(0.4))
                p = arr.text_frame.paragraphs[0]
                p.alignment = PP_ALIGN.CENTER
                run(p, "→", size=22, bold=True, color=GOLD, font=FONT_EN)
            x += 3.15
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
            "One Geobox.Server instance powers upload, publish, and feature edits",
            "publishFile is a task — poll getTaskStatus until SUCCESS",
            "Edit with updateFeature* · delete with deleteFeature",
            "Code: presentations/geobox-server-js/flow/",
            "",
            "Questions?",
        ]
        lines_fa = [
            "",
            "یک نمونه Geobox.Server برای آپلود، انتشار و ویرایش کافی است",
            "publishFile تسک است — تا SUCCESS وضعیت را چک کنید",
            "ویرایش با updateFeature* · حذف با deleteFeature",
            "کد: presentations/geobox-server-js/flow/",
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
        "geobox.js talks to Geobox Server — maps, vectors, files, and tasks.",
    )
    d.slide(
        "What is Geobox Web API?",
        [
            "JavaScript library: geobox.min.js (no hard dependency on other libs)",
            "Access Geobox web services from the browser or a bundler",
            "Create layers & maps, upload files, process and update features",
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
            "Storage, vector, tiles, tasks",
            "Portal token / API key auth",
        ],
        "Client code",
        [
            "Geobox.Server — JS SDK over that API",
            "geobox-gl — MapLibre map UI",
            "geobox-client: geoboxServer + map store",
        ],
        kicker="Architecture",
        desc="Training mini-apps and geobox-client share the same Server object pattern.",
    )
    d.slide(
        "SDK surface for this course",
        [
            "Files — uploadFile, publishFile, getFileInfo",
            "Vectors — getVectorLayer / getVector, createVectorLayer",
            "Features — getFeatures, updateFeature*, deleteFeature",
            "Tasks — getTask, getTaskStatus (publish is async)",
            "Maps — getMap + geoboxgl.Map.openMap / addVectorLayer",
        ],
        kicker="Modules",
        size=16,
    )

    # ---- Part 02 Install ----
    d.section(
        "02",
        "Install & Server",
        "Load the library, set a token, create Geobox.Server.",
    )
    d.slide(
        "Quick install (CDN)",
        [
            "Get a portal access token or API key first",
            "Load CSS + geobox.min.js (+ geobox-gl if you need a map)",
        ],
        kicker="Setup",
        desc="From Quick installation in the Geobox JS docs.",
        code="""<link rel="stylesheet" href="https://api.geobox.ir/libs/geobox-gl/geobox-gl.min.css">
<script src="https://api.geobox.ir/libs/geobox-js/geobox.min.js"></script>
<script src="https://api.geobox.ir/libs/geobox-gl/geobox-gl.min.js"></script>
<div id="map"></div>""",
        code_size=13,
    )
    d.slide(
        "Create Geobox.Server",
        [
            "origin points at your Geobox API host",
            "accessToken (or apikey) authenticates every call",
        ],
        kicker="Auth",
        desc="One Server instance is shared across upload, publish, and feature edits — same idea as the geobox-client store.",
        code="""const server = new Geobox.Server({
  origin: 'https://api.geobox.ir'
});
server.accessToken = '<your access token here>';
// server.apikey = '<your api key here>';""",
        code_size=14,
    )
    d.slide(
        "Optional: open a map",
        [
            "Constructor alone is empty — getMap + openMap load saved layers",
            "Later: map.addVectorLayer(publishedLayer, paint)",
        ],
        kicker="geoboxgl.Map",
        code="""const map = new geoboxgl.Map('map', server, userId, {
  theme: 'light',
  controls: ['basemaps', 'legend', 'zoom_controls']
});
const mapObj = await server.getMap(mapId);
await map.openMap(mapObj);""",
        code_size=13,
    )

    # ---- Part 03 Lifecycle ----
    d.section(
        "03",
        "GeoJSON lifecycle",
        "Upload a GeoJSON, publish it as a vector layer, then edit and delete features.",
    )
    d.flow_diagram()

    d.slide(
        "Step 1 — Upload GeoJSON",
        [
            "Build FormData with the binary file",
            "uploadFile returns metadata including uuid",
        ],
        kicker="uploadFile",
        desc="Docs: Files → uploadFile",
        code="""const formData = new FormData();
formData.append('file', geojsonFile);       // File / Blob
formData.append('scan_archive', false);

const uploaded = await server.uploadFile(formData);
const fileUuid = uploaded.uuid;""",
        code_size=14,
    )
    d.slide(
        "Step 2 — Publish as vector layer",
        [
            "publish_as: 'vector' + layer_name + geometry type + SRID",
            "Returns a background task — do not treat it as the layer yet",
        ],
        kicker="publishFile",
        desc="Docs: Files → publishFile",
        code="""const fd = new FormData();
fd.append('publish_as', 'vector');
fd.append('layer_name', 'cities_demo');
fd.append('input_srid', 4326);
fd.append('input_geom_type', 'POINT');
fd.append('input_layer', 'cities');
fd.append('file_encoding', 'utf-8');

const task = await server.publishFile(fileUuid, fd);""",
        code_size=13,
    )
    d.slide(
        "Step 2b — Wait for the publish task",
        [
            "States: PENDING · PROGRESS · SUCCESS · FAILURE · ABORTED",
            "On SUCCESS, resolve the new vector layer uuid",
        ],
        kicker="Tasks",
        desc="Docs: Tasks → getTaskStatus / getTask",
        code="""async function waitForTask(server, taskUuid) {
  for (;;) {
    const { state } = await server.getTaskStatus(taskUuid);
    if (state === 'SUCCESS') return server.getTask(taskUuid);
    if (state === 'FAILURE' || state === 'ABORTED') {
      throw new Error(state);
    }
    await new Promise(r => setTimeout(r, 1500));
  }
}""",
        code_size=13,
    )
    d.slide(
        "Step 2c — Load the vector layer",
        [
            "Docs API: server.getVectorLayer(uuid)",
            "geobox-client / minimap often call server.getVector(uuid)",
            "Then optionally map.addVectorLayer(vectorLayer, paint)",
        ],
        kicker="getVectorLayer",
        code="""const vectorLayer = await server.getVectorLayer(layerUuid);
// or: const vectorLayer = await server.getVector(layerUuid);

await map.addVectorLayer(vectorLayer, {
  type: 'circle',
  paint: { 'circle-color': '#c49212', 'circle-radius': 6 }
});""",
        code_size=13,
    )
    d.slide(
        "Step 3 — Edit a feature",
        [
            "getFeature / getFeatures to find an id",
            "updateFeature · updateFeatureProps · updateFeatureGeometry",
        ],
        kicker="updateFeature*",
        desc="Server-side edits (same methods on vector layer / view objects).",
        code="""const features = await vectorLayer.getFeatures({
  f: 'json', out_srid: 4326, limit: 10
});
const id = features.features[0].id;

await vectorLayer.updateFeatureProps(id, {
  name: 'Tehran (edited)',
  population: 9001000
});""",
        code_size=13,
    )
    d.slide(
        "Step 3b — Edit on the map UI",
        [
            "After the layer is on geoboxgl.Map, use feature-layer helpers",
            "beginEditFeature → user edits → saveEditFeature",
        ],
        kicker="MapLibre feature tools",
        desc="Docs: Working with features → Edit feature",
        code="""const layers = map.getFeatureLayers();
const layer = layers['cities_demo'];

layer.beginEditFeature(10);
// ... user moves geometry / attributes ...
await layer.saveEditFeature(10);""",
        code_size=14,
    )
    d.slide(
        "Step 4 — Delete a feature",
        [
            "deleteFeature(id) — null/empty message means success",
            "deleteFeatures([id, id]) for batch delete",
        ],
        kicker="deleteFeature",
        code="""const result = await vectorLayer.deleteFeature(10);
if (result) throw new Error(result);   // failure message

// batch:
await vectorLayer.deleteFeatures([10, 20]);

// map UI path:
// map.getFeatureLayers()['cities_demo'].deleteFeature(10);""",
        code_size=13,
    )
    d.slide(
        "Complete flow (one function)",
        [
            "See presentations/geobox-server-js/flow/complete-flow.js",
        ],
        kicker="Putting it together",
        desc="Upload → publish (wait) → edit props → delete — with optional map.addVectorLayer.",
        code="""const uploaded = await server.uploadFile(uploadFd);
const task = await server.publishFile(uploaded.uuid, publishFd);
const done = await waitForTask(server, task.uuid);
const layer = await server.getVectorLayer(layerUuid);

await layer.updateFeatureProps(featureId, { name: 'Edited' });
await layer.deleteFeature(featureId);""",
        code_size=13,
    )

    # ---- Part 04 Code folder ----
    d.section(
        "04",
        "Code folder",
        "Runnable snippets live under presentations/geobox-server-js/.",
    )
    d.cards2(
        "Folder layout",
        "Sample + entry",
        [
            "sample-data/cities.geojson",
            "flow/complete-flow.js — full lifecycle",
            "README.md — how to regenerate the deck",
        ],
        "Step modules",
        [
            "01-setup-server.js",
            "02-upload-geojson.js",
            "03-publish-vector-layer.js",
            "04-edit-feature.js",
            "05-delete-feature.js",
        ],
        kicker="presentations/geobox-server-js",
        desc="One idea per file — same style as one idea per SQL slide.",
    )
    d.slide(
        "How this maps to geobox-client",
        [
            "geoboxServer layer — owns the shared Geobox.Server instance",
            "map store — holds geoboxgl.Map / openMap state",
            "Feature actions call the same vector.updateFeature / deleteFeature APIs",
            "nisoc-minimap uses createVectorLayer + getVector + createFeature the same way",
        ],
        kicker="Client patterns",
        size=16,
    )
    d.slide(
        "Reference links",
        [
            "Category: /docs-category/geobox-api-for-javascript/",
            "Files: /docs/files/files/  (uploadFile, publishFile)",
            "Vectors: /docs/vector/working-with-vectorlayer/",
            "Features: /docs/view/working-with-view/  (update / delete)",
            "Tasks: /docs/tasks/tasks/",
            "Map edit UI: /docs/working-with-features/edit-features/",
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
