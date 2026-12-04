# -*- coding: utf-8 -*-
"""NISOC-branded HTML / CSS / JavaScript + Geobox GL course decks (FA + EN).
Richer foundational web concepts, then map Inquiry demos for NISOC.
"""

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
    for y, h, c in ((0, 0.08, GOLD), (7.42, 0.08, GOLD)):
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
        label = "NISOC  |  HTML · CSS · JavaScript · Geobox GL"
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
        run(p, title, size=26, bold=True, color=INK, font=self.title_font)
        x = Inches(11.9) if self.fa else Inches(0.7)
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(1.2), Inches(0.7), Inches(0.07))
        fill(bar, GOLD)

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
        top_bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.06)
        )
        fill(top_bar, GOLD)
        top = y + 0.18
        if number is not None:
            nb = slide.shapes.add_textbox(Inches(x + 0.2), Inches(top), Inches(w - 0.35), Inches(0.28))
            p = nb.text_frame.paragraphs[0]
            self._align(p)
            run(p, f"{number:02d}", size=12, bold=True, color=GOLD, font=self.font)
            top += 0.26
        tb = slide.shapes.add_textbox(Inches(x + 0.2), Inches(top), Inches(w - 0.4), Inches(0.36))
        p = tb.text_frame.paragraphs[0]
        self._align(p)
        run(p, title, size=14, bold=True, color=INK, font=self.title_font)
        bb = slide.shapes.add_textbox(
            Inches(x + 0.2), Inches(top + 0.34), Inches(w - 0.4), Inches(h - (top - y) - 0.5)
        )
        tf = bb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self._align(p)
        run(p, body, size=12, color=MUTED, font=self.font)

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

        box = s.shapes.add_textbox(Inches(5.2), Inches(1.7), Inches(7.5), Inches(4.5))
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
            "HTML، CSS، JavaScript\nو نقشه Geobox" if self.fa else "HTML, CSS, JavaScript\n& Geobox Maps",
            size=30,
            bold=True,
            color=WHITE,
            font=self.title_font,
        )
        p3 = tf.add_paragraph()
        self._align(p3)
        p3.space_before = Pt(12)
        run(
            p3,
            "از مفاهیم وب تا مینی‌اپ‌های عملیاتی استعلام دارایی‌ها" if self.fa
            else "From web fundamentals to operational asset inquiry mini-apps",
            size=15,
            color=RGBColor(0xB5, 0xC5, 0xD4),
            font=self.font,
        )
        flow = s.shapes.add_textbox(Inches(5.2), Inches(5.55), Inches(7.5), Inches(0.9))
        p = flow.text_frame.paragraphs[0]
        self._align(p)
        run(
            p,
            "HTML  →  CSS  →  JS  →  Geobox GL  →  Inquiry" if not self.fa
            else "HTML  →  CSS  →  JS  →  Geobox GL  →  استعلام",
            size=13,
            color=GOLD_SOFT,
            font=self.font,
        )
        foot = s.shapes.add_textbox(Inches(5.2), Inches(6.55), Inches(7.5), Inches(0.35))
        p = foot.text_frame.paragraphs[0]
        self._align(p)
        run(p, "دوره آموزشی عملیاتی  ·  Geobox GL" if self.fa else "Operational training  ·  Geobox GL", size=12, color=MUTED, font=self.font)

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
        b = s.shapes.add_textbox(Inches(0.9), Inches(4.05), Inches(11), Inches(0.7))
        p = b.text_frame.paragraphs[0]
        self._align(p)
        run(p, blurb, size=18, color=RGBColor(0xB8, 0xC8, 0xD6), font=self.font)

    def slide(self, title, items, kicker=None, code=None, code_top=3.85, size=17, code_size=12):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        self.heading(s, title, kicker)
        if code:
            self.bullets(s, items, top=1.38, height=max(0.65, code_top - 1.48), size=size)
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
            "ارائه ویژه NISOC" if self.fa else "NISOC training",
        )
        if self.fa:
            items = [
                (1, "HTML", "ساختار صفحه، معنایی، فرم‌ها"),
                (2, "CSS", "سلکتور، باکس، Flex، Grid، واکنش‌گرا"),
                (3, "JavaScript", "متغیر، DOM، رویداد، async"),
                (4, "Geobox GL", "Server + Map SDK"),
                (5, "مینی‌اپ NISOC", "استعلام و نزدیک‌ترین دارایی‌ها"),
            ]
        else:
            items = [
                (1, "HTML", "Structure, semantics, forms"),
                (2, "CSS", "Selectors, box, Flex, Grid, responsive"),
                (3, "JavaScript", "Vars, DOM, events, async"),
                (4, "Geobox GL", "Server + Map SDK"),
                (5, "NISOC mini-apps", "Inquiry & nearest assets"),
            ]
        # 3 on top, 2 on bottom
        pos = [(0.7, 1.4), (4.7, 1.4), (8.7, 1.4), (2.7, 4.15), (6.7, 4.15)]
        for (n, t, b), (x, y) in zip(items, pos):
            self.card(s, x, y, 3.7, 2.4, t, b, number=n)
        self._pending.append((s, page))

    def closing(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        box = s.shapes.add_textbox(Inches(0.9), Inches(1.4), Inches(11.2), Inches(5.0))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        self._align(p)
        run(p, "NISOC", size=16, bold=True, color=GOLD, font=FONT_EN)
        p1 = tf.add_paragraph()
        self._align(p1)
        p1.space_before = Pt(8)
        run(p1, "جمع‌بندی" if self.fa else "Takeaways", size=32, bold=True, color=WHITE, font=self.title_font)
        lines_fa = [
            "",
            "HTML ساختار · CSS ظاهر و چیدمان · JS رفتار و API",
            "Flex/Grid پنل و نقشه را کنار هم نگه می‌دارند",
            "async/await ترتیب استعلام را امن می‌کند",
            "دموها: nisoc-minimap و nisoc-nearest-assets",
            "",
            "پرسش و پاسخ",
        ]
        lines_en = [
            "",
            "HTML structures · CSS lays out · JS drives API calls",
            "Flex/Grid hold panel + map side by side",
            "async/await keeps Inquiry steps in safe order",
            "Demos: nisoc-minimap and nisoc-nearest-assets",
            "",
            "Questions?",
        ]
        for line in (lines_fa if self.fa else lines_en):
            p2 = tf.add_paragraph()
            self._align(p2)
            p2.space_after = Pt(5)
            is_q = line in ("پرسش و پاسخ", "Questions?")
            color = GOLD_SOFT if is_q else RGBColor(0xB8, 0xC8, 0xD6)
            size = 22 if is_q else 16
            run(p2, line, size=size, bold=is_q, color=color, font=self.font)

    def finish(self, path):
        self.total = self.page
        for s, page in self._pending:
            self.footer(s, page)
        self.prs.save(path)
        print(path)
        print(f"slides: {self.total}")


# ---------- English content (rich) ----------
def content_en(d: ThemeDeck):
    # ===== HTML =====
    d.section("01", "HTML", "The structure of every web page")

    d.slide("What is HTML?", [
        "HyperText Markup Language — the skeleton of a page",
        "Tags describe meaning: headings, paragraphs, forms, maps hosts",
        "Browser reads HTML → paints with CSS → runs JavaScript",
        "For NISOC apps: panel markup + a #map container",
    ], kicker="Basics", size=18)

    d.slide("How a browser builds a page", [
        "Parse HTML → DOM tree",
        "Load CSS → CSSOM → render tree",
        "Layout (geometry) → paint → composite",
        "JS can change the DOM anytime after load",
    ], kicker="Mental model", size=18)

    d.slide("Document skeleton", [
        "Every page needs doctype, html, head, and body",
    ], kicker="Boilerplate", code="""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>NISOC Asset Inquiry</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <!-- visible content -->
</body>
</html>""", code_top=2.9, size=15, code_size=12)

    d.slide("Elements, tags, attributes", [
        "Element = opening tag + content + closing tag",
        "Attributes add metadata: id, class, href, type, value",
        "Void elements have no close tag: <img>, <input>, <br>, <meta>",
    ], kicker="Syntax", code="""<button id="run" class="primary" type="button">
  Run Inquiry
</button>
<input id="radius" type="number" value="500" min="0" />
<img src="logo.png" alt="NISOC" width="120" />""", code_top=3.2, size=16, code_size=13)

    d.slide("Semantic HTML", [
        "Prefer meaning over generic div soup",
        "header, nav, main, aside, section, footer, article",
        "Helps accessibility, SEO, and maintainability",
        "Map apps: <aside> for tools · <main> or #map for canvas",
    ], kicker="Meaning", size=18)

    d.slide("Headings, text, links, lists", [
        "One h1 per view · nest h2–h6 for hierarchy",
        "a[href] for navigation · ul/ol/li for checklists",
    ], kicker="Content", code="""<h1>Asset Inquiry</h1>
<p>Select layers, set radius, run spatial query.</p>
<a href="index.en.html">English</a>
<ul id="layer-list">
  <li><label><input type="checkbox" /> Wells</label></li>
</ul>""", code_top=3.15, size=16, code_size=13)

    d.slide("Forms & controls", [
        "Forms collect user input for Inquiry parameters",
        "label + input pairing improves usability",
        "button type=button avoids accidental page submit",
    ], kicker="UI inputs", code="""<form id="inquiry-form">
  <label for="radius">Safety radius (m)</label>
  <input id="radius" name="radius" type="number" value="500" />
  <select id="mode">
    <option value="point">Point AOI</option>
    <option value="polygon">Polygon AOI</option>
  </select>
  <button type="button" id="run-inquiry">Run</button>
</form>""", code_top=3.05, size=15, code_size=12)

    d.slide("IDs, classes, data-*", [
        "id — unique hook for JS getElementById",
        "class — reusable styling hooks",
        "data-* — store small app state in markup",
    ], kicker="Hooks", code="""<div id="map" class="map-host"></div>
<button class="btn primary" data-layer="wells">Wells</button>
<!-- JS: el.dataset.layer  →  "wells" -->""", code_top=3.25, size=17, code_size=13)

    d.slide("Accessibility basics", [
        "Always set lang on <html> (en or fa)",
        "Meaningful alt text on images",
        "Associate labels with inputs via for / id",
        "Keyboard: buttons and inputs must be reachable",
    ], kicker="a11y", size=18)

    d.slide("NISOC mini-app HTML shell", [
        "Full-page map + floating / side Inquiry panel",
    ], kicker="Markup goal", code="""<div id="app">
  <aside id="panel">
    <h1>NISOC Inquiry</h1>
    <div id="layer-list"></div>
    <label for="radius">Radius (m)</label>
    <input id="radius" type="number" value="500" />
    <button id="draw-aoi" type="button">Draw AOI</button>
    <button id="run-inquiry" type="button">Run Inquiry</button>
    <p id="status" role="status"></p>
  </aside>
  <div id="map"></div>
</div>""", code_top=2.85, size=14, code_size=11)

    # ===== CSS =====
    d.section("02", "CSS", "Look, layout, and responsive UI")

    d.slide("What is CSS?", [
        "Cascading Style Sheets — visual rules for HTML",
        "Selector targets elements; properties set appearance",
        "Cascade + specificity decide which rule wins",
        "For maps: #map fills viewport; panel floats or docks",
    ], kicker="Basics", size=18)

    d.slide("Ways to apply CSS", [
        "External file (best): <link rel=\"stylesheet\" href=\"styles.css\">",
        "Internal <style> in head — quick demos only",
        "Inline style=\"…\" — avoid for maintainability",
    ], kicker="Where styles live", size=18)

    d.slide("Selectors", [
        "element · .class · #id · descendant · child · pseudo",
    ], kicker="Targeting", code="""#map { height: 100%; }
.panel { width: 320px; }
button.primary { background: #c49212; }
#panel button { margin-top: 8px; }
button:hover { filter: brightness(1.08); }
input:focus { outline: 2px solid #c49212; }""", code_top=3.15, size=16, code_size=13)

    d.slide("Specificity & cascade", [
        "Inline > #id > .class > element",
        "Later rule wins when specificity is equal",
        "!important is a last resort — prefer clearer selectors",
    ], kicker="Who wins?", code="""/* specificity */
button        { color: #182433; }   /* 0,0,1 */
.primary      { color: #fff; }      /* 0,1,0 */
#run-inquiry  { color: #fff; }      /* 1,0,0 */""", code_top=3.25, size=17, code_size=13)

    d.slide("Colors, fonts, units", [
        "Colors: hex, rgb(), hsl() · prefer CSS variables",
        "Fonts: family, size, weight, line-height",
        "Units: px, %, rem, em, vh, vw",
    ], kicker="Visual tokens", code=""":root {
  --ink: #081220;
  --gold: #c49212;
  --panel: #0e1f35;
  --sand: #f3f1ec;
}
body {
  font-family: Tahoma, Calibri, sans-serif;
  font-size: 16px;
  color: var(--ink);
  background: var(--sand);
}""", code_top=3.1, size=15, code_size=12)

    d.slide("Box model", [
        "content → padding → border → margin",
        "Use box-sizing: border-box for predictable widths",
    ], kicker="Layout math", code="""* { box-sizing: border-box; }
.card {
  width: 320px;
  padding: 16px;
  border: 1px solid #d9d2c4;
  margin: 12px;
}""", code_top=3.25, size=17, code_size=13)

    d.slide("Display & positioning", [
        "display: block | inline | inline-block | none | flex | grid",
        "position: static | relative | absolute | fixed | sticky",
        "z-index stacks panels above the map canvas",
    ], kicker="Flow control", size=18)

    d.slide("Flexbox — app shell", [
        "Side panel + map row · map grows to fill remaining space",
    ], kicker="Primary layout", code="""html, body, #app { height: 100%; margin: 0; }
#app { display: flex; }
#panel {
  width: 320px; padding: 16px;
  background: var(--panel); color: #fff;
  overflow: auto; z-index: 2;
}
#map { flex: 1; min-width: 0; height: 100%; }""", code_top=3.1, size=15, code_size=12)

    d.slide("Flex alignment cheatsheet", [
        "justify-content — main axis · align-items — cross axis",
        "gap replaces margin hacks between children",
        "flex: 1 lets #map eat leftover width",
    ], kicker="Flex tools", code=""".toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.grow { flex: 1; }""", code_top=3.3, size=16, code_size=13)

    d.slide("CSS Grid — two-dimensional layout", [
        "Great for dashboards and result cards",
        "Define rows/columns once; place items explicitly",
    ], kicker="Grid", code=""".results {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
.results .full { grid-column: 1 / -1; }""", code_top=3.25, size=17, code_size=13)

    d.slide("Panel polish for NISOC UI", [
        "Readable form spacing · gold primary action",
    ], kicker="UI", code="""#panel label { display: block; margin-top: 12px; font-size: 12px; }
#panel input, #panel select {
  width: 100%; padding: 8px; margin-top: 4px;
  border: 1px solid #2a3f55; background: #142b45; color: #fff;
}
#run-inquiry {
  width: 100%; margin-top: 16px; padding: 10px;
  background: var(--gold); color: #081220; border: 0; cursor: pointer;
}""", code_top=3.05, size=14, code_size=11)

    d.slide("Transitions & hover feedback", [
        "Motion should confirm interaction — not distract",
    ], kicker="Micro-interaction", code="""button {
  transition: background 160ms ease, transform 120ms ease;
}
button:hover { transform: translateY(-1px); }
button:active { transform: translateY(0); }""", code_top=3.3, size=17, code_size=13)

    d.slide("Responsive & mobile", [
        "viewport meta is required",
        "Media queries adjust panel width / stack on small screens",
        "Maps: keep #map at least 50vh tall on phones",
    ], kicker="Breakpoints", code="""@media (max-width: 768px) {
  #app { flex-direction: column; }
  #panel { width: 100%; max-height: 42vh; }
  #map { height: 58vh; }
}""", code_top=3.25, size=16, code_size=13)

    d.slide("RTL for Persian UI", [
        "html[lang=fa] { direction: rtl; }",
        "Logical properties: margin-inline-start instead of margin-left",
        "Flex still works — main-start flips with direction",
    ], kicker="Persian", code="""html[lang="fa"] { direction: rtl; }
#panel { text-align: right; }
/* prefer logical props */
.status { margin-inline-start: 8px; }""", code_top=3.25, size=16, code_size=13)

    # ===== JavaScript =====
    d.section("03", "JavaScript", "Behavior, DOM, and async APIs")

    d.slide("What is JavaScript?", [
        "Language of the browser — responds to clicks, talks to APIs",
        "Reads and writes the DOM (HTML tree)",
        "async/await for Geobox server requests",
        "Runs after HTML parse (or at module load)",
    ], kicker="Basics", size=18)

    d.slide("Script loading", [
        "Put <script src=\"app.js\"> before </body> or use defer",
        "type=\"module\" enables import/export",
        "Order matters: geobox.min.js → geobox-gl.js → app.js",
    ], kicker="Load order", code="""<script src="https://api.geobox.ir/libs/geobox-js/geobox.min.js"></script>
<script src="geobox-gl.js"></script>
<script src="config.js"></script>
<script src="app.js" defer></script>""", code_top=3.25, size=16, code_size=12)

    d.slide("Variables & types", [
        "const by default · let when reassigning · avoid var",
        "Primitives: string, number, boolean, null, undefined",
        "Objects & arrays are reference types",
    ], kicker="Syntax", code="""const mapId = 'xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx';
let radius = 500;
const layers = ['wells', 'pipelines'];
const ready = true;
const feature = {
  type: 'Feature',
  geometry: { type: 'Point', coordinates: [48.68, 31.32] }
};""", code_top=3.1, size=15, code_size=12)

    d.slide("Operators & conditionals", [
        "=== strict equality · && || ! · ternary · if / else",
    ], kicker="Control flow", code="""if (aoiFeature == null) {
  setStatus('Draw AOI first');
} else if (aoiFeature.geometry.type === 'Point' && radius <= 0) {
  setStatus('Radius required for point AOI');
} else {
  await runInquiry(radius);
}

const label = radius > 0 ? `${radius} m` : 'No buffer';""", code_top=3.1, size=15, code_size=12)

    d.slide("Arrays & objects", [
        "Map over selected layers · destructure config fields",
    ], kicker="Data structures", code="""const selected = layers.filter((l) => l.checked);
const names = selected.map((l) => l.name);
const { origin, accessToken, mapId } = CONFIG;

for (const layer of selected) {
  await inquireLayer(layer.uuid, aoiUuid);
}""", code_top=3.2, size=16, code_size=13)

    d.slide("Functions", [
        "Named · arrow · async — pick by readability",
    ], kicker="Reuse", code="""function setStatus(msg) {
  document.getElementById('status').textContent = msg;
}
const meters = (n) => Number(n) || 0;

async function loadMap() {
  const mapObj = await server.getMap(mapId);
  await map.openMap(mapObj);
}""", code_top=3.15, size=16, code_size=13)

    d.slide("DOM selection & update", [
        "querySelector / getElementById · textContent · classList",
    ], kicker="DOM", code="""const runBtn = document.getElementById('run-inquiry');
const list = document.querySelector('#layer-list');

list.innerHTML = '';
layers.forEach((layer) => {
  const row = document.createElement('label');
  row.textContent = layer.name;
  list.appendChild(row);
});""", code_top=3.2, size=16, code_size=12)

    d.slide("Events", [
        "addEventListener · click, change, input, keydown",
        "event.preventDefault() for forms",
        "One handler → call async Inquiry pipeline",
    ], kicker="Interaction", code="""runBtn.addEventListener('click', async () => {
  const radius = meters(radiusInput.value);
  setStatus('Running inquiry…');
  try {
    await runInquiry(radius);
  } catch (err) {
    setStatus(err.message || 'Inquiry failed');
  }
});""", code_top=3.15, size=15, code_size=12)

    d.slide("Promises & async / await", [
        "Server calls return Promises — await them in order",
        "try / catch for user-visible errors",
        "Never fire buffer before AOI layer exists",
    ], kicker="Async", code="""async function runInquiry(radius) {
  const aoi = await createAoiLayer(drawnFeature);
  if (radius > 0) {
    await bufferAoi(aoi.uuid, radius);
  }
  await inquireLayer(targetLayerUuid, aoi.uuid);
  setStatus('Done');
}""", code_top=3.15, size=15, code_size=12)

    d.slide("JSON & API payloads", [
        "executeQuery body and GeoJSON features are plain objects",
        "JSON.stringify for raw HTTP · Geobox helpers take objects",
    ], kicker="Data interchange", code="""const payload = {
  sql: 'SELECT layer.geom, layer.* FROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)',
  params: [
    { name: 'layer', type: 'Layer', value: layerUuid },
    { name: 'intersect', type: 'Layer', value: aoiUuid }
  ]
};""", code_top=3.2, size=14, code_size=11)

    d.slide("Errors & defensive UI", [
        "Guard missing AOI / empty layer selection",
        "Show status text — never silent failure",
        "console.error for developers; setStatus for operators",
    ], kicker="Reliability", size=18)

    d.slide("Modules & config", [
        "Keep secrets out of slides — put tokens in config.js",
        "CONFIG object: origin, mapId, accessToken, userId",
    ], kicker="Project hygiene", code="""// config.js
const CONFIG = {
  origin: 'https://api.geobox.ir',
  mapId: 'YOUR_MAP_UUID',
  userId: 'YOUR_USER_ID',
  accessToken: 'YOUR_ACCESS_TOKEN'
};""", code_top=3.25, size=16, code_size=13)

    # ===== Geobox GL =====
    d.section("04", "Geobox GL SDK", "Put the NISOC map in the browser")

    d.slide("Two libraries", [
        "geobox.min.js — Geobox.Server (API: maps, layers, executeQuery)",
        "geobox-gl.js + geobox-gl.css — geoboxgl.Map (map UI)",
        "Both are required for Inquiry mini-apps",
    ], kicker="Architecture", size=18)

    d.slide("Use the build files", [
        "Build the SDK, then copy assets into your mini-app folder",
    ], kicker="examples/basic pattern", code="""# from geobox-gl-js root
npm run start
# or: npm run dev

copy build\\dev\\geobox-gl.js presentations\\nisoc-minimap\\
copy build\\dev\\geobox-gl.css presentations\\nisoc-minimap\\

npx serve presentations/nisoc-minimap""", code_top=3.15, size=16, code_size=12)

    d.slide("HTML assets", [
        "CSS + Geobox JS + Geobox GL + a map div",
    ], kicker="Shell", code="""<link rel="stylesheet" href="geobox-gl.css" />
<script src="https://api.geobox.ir/libs/geobox-js/geobox.min.js"></script>
<script src="geobox-gl.js"></script>
<div id="map"></div>""", code_top=3.25, size=17, code_size=13)

    d.slide("Connect Geobox.Server", [
        "origin + accessToken (refresh when expired)",
    ], kicker="Auth", code="""const server = new Geobox.Server({
  origin: CONFIG.origin
});
server.accessToken = CONFIG.accessToken;
// alternative: server.apikey = 'YOUR_API_KEY';""", code_top=3.25, size=17, code_size=13)

    d.slide("Create geoboxgl.Map", [
        "container · server · userId · options",
    ], kicker="Constructor", code="""const map = new geoboxgl.Map('map', server, CONFIG.userId, {
  theme: 'dark',
  lang: 'fa',
  radius: 2,
  controls: ['basemaps', 'legend', 'zoom_controls', 'compass'],
  settingsControl: false,
  appearanceControl: false,
});""", code_top=3.2, size=16, code_size=12)

    d.slide("Load a saved map", [
        "Constructor alone is an empty shell — call openMap",
    ], kicker="openMap", code="""async function initMap() {
  const mapObj = await server.getMap(CONFIG.mapId);
  await map.openMap(mapObj);
}
initMap();""", code_top=3.3, size=18, code_size=14)

    d.slide("Useful controls for a mini-app", [
        "Keep the toolbar small — Inquiry UI lives in your HTML panel",
    ], kicker="controls[]", code="""controls: [
  'basemaps',
  'legend',
  'searchbar',
  'zoom_controls',
  'compass',
  'scalebar',
  'minimap'
]""", code_top=3.2, size=17, code_size=13)

    # ===== NISOC mini-apps =====
    d.section("05", "NISOC mini-apps", "Inquiry + nearest assets on the map")

    d.slide("Two operational demos", [
        "nisoc-minimap — HSE incident Inquiry (INTERSECTS)",
        "nisoc-nearest-assets — site planning (ST_DWithin + distance)",
        "Same HTML/CSS/JS skills · different SQL stories",
    ], kicker="Project", size=18)

    d.slide("Inquiry flow", [
        "1. Select target layer(s)",
        "2. Draw / pick AOI geometry",
        "3. If point → require radius → buffer AOI",
        "4. executeQuery with INTERSECTS join",
        "5. Show or save matching features",
    ], kicker="Runtime", size=18)

    d.slide("Inquiry core SQL", [
        "Keep source geometries · INTERSECTS against AOI",
    ], kicker="SQL", code="""SELECT layer.geom, layer.*
FROM layer
JOIN intersect
  ON INTERSECTS(layer.geom, intersect.geom);""", code_top=3.35, size=17, code_size=14)

    d.slide("executeQuery for Inquiry", [
        "layer = target features · intersect = AOI (or buffered AOI)",
    ], kicker="API", code="""async function inquireLayer(layerUuid, aoiUuid) {
  return server.executeQuery({
    sql: 'SELECT layer.geom, layer.* FROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)',
    params: [
      { name: 'layer', type: 'Layer', value: layerUuid },
      { name: 'intersect', type: 'Layer', value: aoiUuid }
    ],
    geom_name: 'geom',
    skip_geometry: false,
  });
}""", code_top=3.0, size=14, code_size=11)

    d.slide("Nearest assets SQL (second story)", [
        "Rank wells/pipelines by distance from a proposed site",
    ], kicker="ST_DWithin", code="""SELECT layer.geom, layer.*,
  ST_Distance(layer.geom::geography, site.geom::geography) AS distance_m
FROM layer
JOIN site ON ST_DWithin(
  layer.geom::geography, site.geom::geography, radius)
ORDER BY distance_m
LIMIT n;""", code_top=3.15, size=15, code_size=12)

    d.slide("Wire the Run button", [
        "HTML button → JS handler → Inquiry steps in order",
    ], kicker="Putting it together", code="""document.getElementById('run-inquiry').onclick = async () => {
  if (!aoiFeature) return setStatus('Draw AOI first');
  const radius = Number(document.getElementById('radius').value) || 0;
  let aoi = await createAoiLayer(aoiFeature);
  if (aoiFeature.geometry.type === 'Point') {
    if (radius <= 0) return setStatus('Radius required');
    aoi = await createBufferedAoiLayer(aoi.uuid, radius);
  }
  for (const layerUuid of selectedLayerUuids) {
    await inquireLayer(layerUuid, aoi.uuid);
  }
  setStatus('Inquiry finished');
};""", code_top=2.9, size=13, code_size=11)

    d.slide("Suggested folders", [
        "Course demos live under presentations/",
    ], kicker="Layout", code="""presentations/
  nisoc-minimap/           # HSE Inquiry
  nisoc-nearest-assets/    # Distance ranking
    index.html             # FA
    index.en.html          # EN
    styles.css
    app.js
    config.js
    geobox-gl.js / .css

# run:  npx serve presentations/nisoc-minimap""", code_top=3.05, size=15, code_size=12)

    d.slide("Practice checklist", [
        "Refresh config.js token (never paste real tokens on slides)",
        "npx serve presentations/nisoc-minimap",
        "Select layers · draw AOI · Run Inquiry",
        "Then try nisoc-nearest-assets for distance ranking",
        "Tweak HTML/CSS panel · re-test the flow",
    ], kicker="Lab", size=17)


# ---------- Persian content ----------
def content_fa(d: ThemeDeck):
    d.section("۰۱", "HTML", "ساختار هر صفحه وب")

    d.slide("HTML چیست؟", [
        "زبان نشانه‌گذاری ابرمتنی — اسکلت صفحه",
        "تگ‌ها معنا را توصیف می‌کنند: عنوان، پاراگراف، فرم، میزبان نقشه",
        "مرورگر HTML را می‌خواند → با CSS رنگ می‌زند → JS را اجرا می‌کند",
        "برای اپ NISOC: نشانه‌گذاری پنل + ظرف #map",
    ], kicker="مفاهیم پایه", size=17)

    d.slide("مرورگر چگونه صفحه می‌سازد؟", [
        "Parse HTML → درخت DOM",
        "بارگذاری CSS → CSSOM → درخت رندر",
        "Layout → Paint → Composite",
        "JS می‌تواند بعد از بارگذاری DOM را عوض کند",
    ], kicker="مدل ذهنی", size=17)

    d.slide("اسکلت سند", [
        "هر صفحه به doctype، html، head و body نیاز دارد",
    ], kicker="قالب پایه", code="""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>استعلام دارایی NISOC</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <!-- محتوای قابل‌مشاهده -->
</body>
</html>""", code_top=2.9, size=14, code_size=12)

    d.slide("عنصر، تگ، ویژگی", [
        "عنصر = تگ باز + محتوا + تگ بسته",
        "ویژگی‌ها: id، class، href، type، value",
        "تگ‌های خالی بدون بستن: img، input، br، meta",
    ], kicker="نحو", code="""<button id="run" class="primary" type="button">
  اجرای استعلام
</button>
<input id="radius" type="number" value="500" min="0" />
<img src="logo.png" alt="NISOC" width="120" />""", code_top=3.2, size=15, code_size=13)

    d.slide("HTML معنایی", [
        "به‌جای فقط div از عناصر معنایی استفاده کنید",
        "header، nav، main، aside، section، footer، article",
        "دسترس‌پذیری و نگهداری بهتر",
        "اپ نقشه: aside برای ابزار · #map برای بوم",
    ], kicker="معنا", size=17)

    d.slide("عنوان، متن، لینک، فهرست", [
        "یک h1 در هر نما · سلسله‌مراتب h2 تا h6",
        "a[href] برای ناوبری · ul/ol/li برای چک‌لیست",
    ], kicker="محتوا", code="""<h1>استعلام دارایی</h1>
<p>لایه را انتخاب کنید، شعاع بگذارید، استعلام را اجرا کنید.</p>
<a href="index.en.html">English</a>
<ul id="layer-list">
  <li><label><input type="checkbox" /> چاه‌ها</label></li>
</ul>""", code_top=3.15, size=15, code_size=12)

    d.slide("فرم‌ها و کنترل‌ها", [
        "فرم‌ها پارامترهای استعلام را جمع می‌کنند",
        "جفت label + input تجربه بهتری می‌دهد",
        "button type=button از ارسال ناخواسته صفحه جلوگیری می‌کند",
    ], kicker="ورودی UI", code="""<form id="inquiry-form">
  <label for="radius">شعاع ایمنی (متر)</label>
  <input id="radius" name="radius" type="number" value="500" />
  <select id="mode">
    <option value="point">AOI نقطه‌ای</option>
    <option value="polygon">AOI چندضلعی</option>
  </select>
  <button type="button" id="run-inquiry">اجرا</button>
</form>""", code_top=3.05, size=14, code_size=12)

    d.slide("id، class و data-*", [
        "id — قلاب یکتا برای getElementById",
        "class — قلاب استایل قابل استفاده مجدد",
        "data-* — نگه‌داشتن وضعیت کوچک در نشانه‌گذاری",
    ], kicker="قلاب‌ها", code="""<div id="map" class="map-host"></div>
<button class="btn primary" data-layer="wells">چاه‌ها</button>
<!-- JS: el.dataset.layer  →  "wells" -->""", code_top=3.25, size=16, code_size=13)

    d.slide("مقدمات دسترس‌پذیری", [
        "همیشه lang را روی html بگذارید (fa یا en)",
        "متن alt معنادار برای تصاویر",
        "label را با for / id به input وصل کنید",
        "صفحه باید با صفحه‌کلید قابل پیمایش باشد",
    ], kicker="a11y", size=17)

    d.slide("پوسته HTML مینی‌اپ NISOC", [
        "نقشه تمام‌صفحه + پنل استعلام",
    ], kicker="هدف نشانه‌گذاری", code="""<div id="app">
  <aside id="panel">
    <h1>استعلام NISOC</h1>
    <div id="layer-list"></div>
    <label for="radius">شعاع (متر)</label>
    <input id="radius" type="number" value="500" />
    <button id="draw-aoi" type="button">رسم AOI</button>
    <button id="run-inquiry" type="button">اجرای استعلام</button>
    <p id="status" role="status"></p>
  </aside>
  <div id="map"></div>
</div>""", code_top=2.85, size=13, code_size=11)

    d.section("۰۲", "CSS", "ظاهر، چیدمان و رابط واکنش‌گرا")

    d.slide("CSS چیست؟", [
        "برگه‌های سبک آبشاری — قوانین بصری برای HTML",
        "سلکتور عناصر را هدف می‌گیرد؛ ویژگی‌ها ظاهر را می‌سازند",
        "آبشار + specificity مشخص می‌کند کدام قانون برنده است",
        "برای نقشه: #map کل نما را پر می‌کند؛ پنل شناور یا کنار است",
    ], kicker="پایه", size=16)

    d.slide("راه‌های اعمال CSS", [
        "فایل خارجی (بهترین): link stylesheet",
        "style داخلی در head — فقط برای دمو سریع",
        "style درون‌خطی — برای نگهداری مناسب نیست",
    ], kicker="محل استایل", size=17)

    d.slide("سلکتورها", [
        "element · .class · #id · نسل · فرزند · شبه‌کلاس",
    ], kicker="هدف‌گیری", code="""#map { height: 100%; }
.panel { width: 320px; }
button.primary { background: #c49212; }
#panel button { margin-top: 8px; }
button:hover { filter: brightness(1.08); }
input:focus { outline: 2px solid #c49212; }""", code_top=3.15, size=15, code_size=13)

    d.slide("specificity و آبشار", [
        "Inline > #id > .class > element",
        "در تساوی، قانون بعدی برنده است",
        "!important آخرین راه است — سلکتور واضح‌تر بهتر است",
    ], kicker="چه کسی برنده است؟", code="""button        { color: #182433; }   /* 0,0,1 */
.primary      { color: #fff; }      /* 0,1,0 */
#run-inquiry  { color: #fff; }      /* 1,0,0 */""", code_top=3.25, size=16, code_size=13)

    d.slide("رنگ، فونت، واحد", [
        "رنگ: hex، rgb()، hsl() · ترجیح با متغیر CSS",
        "فونت: خانواده، اندازه، وزن، فاصله خطوط",
        "واحد: px، %، rem، em، vh، vw",
    ], kicker="توکن‌های بصری", code=""":root {
  --ink: #081220;
  --gold: #c49212;
  --panel: #0e1f35;
  --sand: #f3f1ec;
}
body {
  font-family: Tahoma, Calibri, sans-serif;
  font-size: 16px;
  color: var(--ink);
  background: var(--sand);
}""", code_top=3.1, size=14, code_size=12)

    d.slide("مدل جعبه‌ای", [
        "محتوا → padding → border → margin",
        "box-sizing: border-box برای عرض قابل پیش‌بینی",
    ], kicker="ریاضی چیدمان", code="""* { box-sizing: border-box; }
.card {
  width: 320px;
  padding: 16px;
  border: 1px solid #d9d2c4;
  margin: 12px;
}""", code_top=3.25, size=16, code_size=13)

    d.slide("display و position", [
        "display: block | inline | flex | grid | none",
        "position: static | relative | absolute | fixed | sticky",
        "z-index پنل را بالای نقشه نگه می‌دارد",
    ], kicker="کنترل جریان", size=17)

    d.slide("Flexbox — پوسته اپ", [
        "ردیف پنل + نقشه · نقشه فضای باقی‌مانده را می‌گیرد",
    ], kicker="چیدمان اصلی", code="""html, body, #app { height: 100%; margin: 0; }
#app { display: flex; }
#panel {
  width: 320px; padding: 16px;
  background: var(--panel); color: #fff;
  overflow: auto; z-index: 2;
}
#map { flex: 1; min-width: 0; height: 100%; }""", code_top=3.1, size=14, code_size=12)

    d.slide("راهنمای سریع Flex", [
        "justify-content محور اصلی · align-items محور متقاطع",
        "gap جایگزین حاشیه بین فرزندان",
        "flex: 1 به #map عرض باقی‌مانده می‌دهد",
    ], kicker="ابزار Flex", code=""".toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.grow { flex: 1; }""", code_top=3.3, size=15, code_size=13)

    d.slide("CSS Grid — چیدمان دوبعدی", [
        "مناسب داشبورد و کارت نتایج",
        "سطر/ستون را یک‌بار تعریف کنید",
    ], kicker="Grid", code=""".results {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
.results .full { grid-column: 1 / -1; }""", code_top=3.25, size=16, code_size=13)

    d.slide("پرداخت پنل UI برای NISOC", [
        "فاصله خوانا در فرم · دکمه طلایی اقدام اصلی",
    ], kicker="UI", code="""#panel label { display: block; margin-top: 12px; font-size: 12px; }
#panel input, #panel select {
  width: 100%; padding: 8px; margin-top: 4px;
  border: 1px solid #2a3f55; background: #142b45; color: #fff;
}
#run-inquiry {
  width: 100%; margin-top: 16px; padding: 10px;
  background: var(--gold); color: #081220; border: 0; cursor: pointer;
}""", code_top=3.05, size=13, code_size=11)

    d.slide("گذار و بازخورد hover", [
        "حرکت باید تعامل را تأیید کند — نه منحرف کند",
    ], kicker="ریزتعامل", code="""button {
  transition: background 160ms ease, transform 120ms ease;
}
button:hover { transform: translateY(-1px); }
button:active { transform: translateY(0); }""", code_top=3.3, size=16, code_size=13)

    d.slide("واکنش‌گرا و موبایل", [
        "meta viewport الزامی است",
        "media query عرض پنل / چیدمان ستونی را تنظیم می‌کند",
        "نقشه: حداقل حدود ۵۰vh ارتفاع روی گوشی",
    ], kicker="شکست‌نقطه", code="""@media (max-width: 768px) {
  #app { flex-direction: column; }
  #panel { width: 100%; max-height: 42vh; }
  #map { height: 58vh; }
}""", code_top=3.25, size=15, code_size=13)

    d.slide("RTL برای رابط فارسی", [
        "html[lang=fa] { direction: rtl; }",
        "ویژگی‌های منطقی: margin-inline-start به‌جای margin-left",
        "Flex همچنان کار می‌کند — شروع محور با direction عوض می‌شود",
    ], kicker="فارسی", code="""html[lang="fa"] { direction: rtl; }
#panel { text-align: right; }
.status { margin-inline-start: 8px; }""", code_top=3.25, size=15, code_size=13)

    d.section("۰۳", "JavaScript", "رفتار، DOM و APIهای ناهمگام")

    d.slide("JavaScript چیست؟", [
        "زبان مرورگر — به کلیک پاسخ می‌دهد و با API حرف می‌زند",
        "DOM را می‌خواند و می‌نویسد",
        "async/await برای درخواست‌های سرور Geobox",
        "بعد از parse HTML (یا بارگذاری ماژول) اجرا می‌شود",
    ], kicker="پایه", size=16)

    d.slide("بارگذاری اسکریپت", [
        "script قبل از </body> یا با defer",
        "type=module برای import/export",
        "ترتیب: geobox.min.js → geobox-gl.js → app.js",
    ], kicker="ترتیب بار", code="""<script src="https://api.geobox.ir/libs/geobox-js/geobox.min.js"></script>
<script src="geobox-gl.js"></script>
<script src="config.js"></script>
<script src="app.js" defer></script>""", code_top=3.25, size=15, code_size=12)

    d.slide("متغیرها و انواع", [
        "پیش‌فرض const · let برای تغییر مجدد · از var پرهیز کنید",
        "اولیه: string، number، boolean، null، undefined",
        "آرایه و شیء از نوع مرجع هستند",
    ], kicker="نحو", code="""const mapId = 'xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx';
let radius = 500;
const layers = ['wells', 'pipelines'];
const ready = true;
const feature = {
  type: 'Feature',
  geometry: { type: 'Point', coordinates: [48.68, 31.32] }
};""", code_top=3.1, size=14, code_size=12)

    d.slide("عملگرها و شرط‌ها", [
        "تساوی سخت === · && || ! · سه‌تایی · if / else",
    ], kicker="جریان کنترل", code="""if (aoiFeature == null) {
  setStatus('ابتدا AOI رسم کنید');
} else if (aoiFeature.geometry.type === 'Point' && radius <= 0) {
  setStatus('برای AOI نقطه‌ای شعاع لازم است');
} else {
  await runInquiry(radius);
}""", code_top=3.15, size=14, code_size=12)

    d.slide("آرایه و شیء", [
        "map روی لایه‌های انتخاب‌شده · destructure فیلدهای config",
    ], kicker="ساختار داده", code="""const selected = layers.filter((l) => l.checked);
const names = selected.map((l) => l.name);
const { origin, accessToken, mapId } = CONFIG;

for (const layer of selected) {
  await inquireLayer(layer.uuid, aoiUuid);
}""", code_top=3.2, size=15, code_size=13)

    d.slide("توابع", [
        "نام‌دار · arrow · async — بر اساس خوانایی انتخاب کنید",
    ], kicker="بازاستفاده", code="""function setStatus(msg) {
  document.getElementById('status').textContent = msg;
}
const meters = (n) => Number(n) || 0;

async function loadMap() {
  const mapObj = await server.getMap(mapId);
  await map.openMap(mapObj);
}""", code_top=3.15, size=15, code_size=13)

    d.slide("انتخاب و به‌روزرسانی DOM", [
        "querySelector / getElementById · textContent · classList",
    ], kicker="DOM", code="""const runBtn = document.getElementById('run-inquiry');
const list = document.querySelector('#layer-list');

list.innerHTML = '';
layers.forEach((layer) => {
  const row = document.createElement('label');
  row.textContent = layer.name;
  list.appendChild(row);
});""", code_top=3.2, size=15, code_size=12)

    d.slide("رویدادها", [
        "addEventListener · click، change، input، keydown",
        "preventDefault برای فرم‌ها",
        "یک هندلر → خط لوله ناهمگام استعلام",
    ], kicker="تعامل", code="""runBtn.addEventListener('click', async () => {
  const radius = meters(radiusInput.value);
  setStatus('در حال اجرای استعلام…');
  try {
    await runInquiry(radius);
  } catch (err) {
    setStatus(err.message || 'استعلام ناموفق');
  }
});""", code_top=3.15, size=14, code_size=12)

    d.slide("Promise و async / await", [
        "فراخوانی سرور Promise برمی‌گرداند — به‌ترتیب await کنید",
        "try / catch برای خطای قابل‌نمایش به کاربر",
        "هرگز قبل از وجود لایه AOI بافر نزنید",
    ], kicker="ناهمگام", code="""async function runInquiry(radius) {
  const aoi = await createAoiLayer(drawnFeature);
  if (radius > 0) {
    await bufferAoi(aoi.uuid, radius);
  }
  await inquireLayer(targetLayerUuid, aoi.uuid);
  setStatus('انجام شد');
}""", code_top=3.15, size=14, code_size=12)

    d.slide("JSON و بار API", [
        "بدنه executeQuery و عوارض GeoJSON اشیاء ساده هستند",
    ], kicker="تبادل داده", code="""const payload = {
  sql: 'SELECT layer.geom, layer.* FROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)',
  params: [
    { name: 'layer', type: 'Layer', value: layerUuid },
    { name: 'intersect', type: 'Layer', value: aoiUuid }
  ]
};""", code_top=3.2, size=13, code_size=11)

    d.slide("خطا و UI دفاعی", [
        "نبود AOI / لایه خالی را کنترل کنید",
        "متن وضعیت نشان دهید — شکست خاموش ممنوع",
        "console.error برای توسعه‌دهنده؛ setStatus برای کاربر عملیاتی",
    ], kicker="قابلیت اطمینان", size=17)

    d.slide("ماژول و config", [
        "توکن را در اسلاید نگذارید — در config.js نگه دارید",
        "شیء CONFIG: origin، mapId، accessToken، userId",
    ], kicker="بهداشت پروژه", code="""// config.js
const CONFIG = {
  origin: 'https://api.geobox.ir',
  mapId: 'YOUR_MAP_UUID',
  userId: 'YOUR_USER_ID',
  accessToken: 'YOUR_ACCESS_TOKEN'
};""", code_top=3.25, size=15, code_size=13)

    d.section("۰۴", "Geobox GL SDK", "نقشه NISOC را در مرورگر بگذارید")

    d.slide("دو کتابخانه", [
        "geobox.min.js — Geobox.Server (نقشه، لایه، executeQuery)",
        "geobox-gl.js + css — geoboxgl.Map (رابط نقشه)",
        "هر دو برای مینی‌اپ استعلام لازم‌اند",
    ], kicker="معماری", size=17)

    d.slide("استفاده از فایل‌های build", [
        "SDK را بسازید، سپس به پوشه مینی‌اپ کپی کنید",
    ], kicker="الگوی examples/basic", code="""# from geobox-gl-js root
npm run start

copy build\\dev\\geobox-gl.js presentations\\nisoc-minimap\\
copy build\\dev\\geobox-gl.css presentations\\nisoc-minimap\\

npx serve presentations/nisoc-minimap""", code_top=3.15, size=15, code_size=12)

    d.slide("دارایی‌های HTML", [
        "CSS + Geobox JS + Geobox GL + div نقشه",
    ], kicker="پوسته", code="""<link rel="stylesheet" href="geobox-gl.css" />
<script src="https://api.geobox.ir/libs/geobox-js/geobox.min.js"></script>
<script src="geobox-gl.js"></script>
<div id="map"></div>""", code_top=3.25, size=16, code_size=13)

    d.slide("اتصال Geobox.Server", [
        "origin + accessToken (در انقضا تازه‌سازی کنید)",
    ], kicker="احراز هویت", code="""const server = new Geobox.Server({
  origin: CONFIG.origin
});
server.accessToken = CONFIG.accessToken;""", code_top=3.25, size=16, code_size=13)

    d.slide("ساخت geoboxgl.Map", [
        "container · server · userId · options",
    ], kicker="سازنده", code="""const map = new geoboxgl.Map('map', server, CONFIG.userId, {
  theme: 'dark',
  lang: 'fa',
  radius: 2,
  controls: ['basemaps', 'legend', 'zoom_controls', 'compass'],
  settingsControl: false,
  appearanceControl: false,
});""", code_top=3.2, size=15, code_size=12)

    d.slide("بارگذاری نقشه ذخیره‌شده", [
        "سازنده alone پوسته خالی است — openMap را صدا بزنید",
    ], kicker="openMap", code="""async function initMap() {
  const mapObj = await server.getMap(CONFIG.mapId);
  await map.openMap(mapObj);
}
initMap();""", code_top=3.3, size=17, code_size=14)

    d.slide("کنترل‌های مفید برای مینی‌اپ", [
        "نوار ابزار را سبک نگه دارید — UI استعلام در پنل HTML شماست",
    ], kicker="controls[]", code="""controls: [
  'basemaps',
  'legend',
  'searchbar',
  'zoom_controls',
  'compass',
  'scalebar',
  'minimap'
]""", code_top=3.2, size=16, code_size=13)

    d.section("۰۵", "مینی‌اپ‌های NISOC", "استعلام و نزدیک‌ترین دارایی‌ها روی نقشه")

    d.slide("دو دموی عملیاتی", [
        "nisoc-minimap — استعلام HSE (INTERSECTS)",
        "nisoc-nearest-assets — برنامه‌ریزی سایت (ST_DWithin + فاصله)",
        "همان مهارت HTML/CSS/JS · داستان SQL متفاوت",
    ], kicker="پروژه", size=17)

    d.slide("جریان استعلام", [
        "۱. انتخاب لایه(های) هدف",
        "۲. رسم / انتخاب هندسه AOI",
        "۳. اگر نقطه → شعاع اجباری → بافر AOI",
        "۴. executeQuery با JOIN از نوع INTERSECTS",
        "۵. نمایش یا ذخیره عوارض مطابق",
    ], kicker="زمان اجرا", size=17)

    d.slide("SQL هسته استعلام", [
        "حفظ هندسه مبدأ · INTERSECTS در برابر AOI",
    ], kicker="SQL", code="""SELECT layer.geom, layer.*
FROM layer
JOIN intersect
  ON INTERSECTS(layer.geom, intersect.geom);""", code_top=3.35, size=16, code_size=14)

    d.slide("executeQuery برای استعلام", [
        "layer = عوارض هدف · intersect = AOI (یا بافرشده)",
    ], kicker="API", code="""async function inquireLayer(layerUuid, aoiUuid) {
  return server.executeQuery({
    sql: 'SELECT layer.geom, layer.* FROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)',
    params: [
      { name: 'layer', type: 'Layer', value: layerUuid },
      { name: 'intersect', type: 'Layer', value: aoiUuid }
    ],
    geom_name: 'geom',
    skip_geometry: false,
  });
}""", code_top=3.0, size=13, code_size=11)

    d.slide("SQL نزدیک‌ترین دارایی‌ها (داستان دوم)", [
        "رتبه‌بندی چاه/خط لوله بر اساس فاصله از سایت پیشنهادی",
    ], kicker="ST_DWithin", code="""SELECT layer.geom, layer.*,
  ST_Distance(layer.geom::geography, site.geom::geography) AS distance_m
FROM layer
JOIN site ON ST_DWithin(
  layer.geom::geography, site.geom::geography, radius)
ORDER BY distance_m
LIMIT n;""", code_top=3.15, size=14, code_size=12)

    d.slide("اتصال دکمه اجرا", [
        "دکمه HTML → هندلر JS → مراحل استعلام به‌ترتیب",
    ], kicker="کنار هم گذاشتن", code="""document.getElementById('run-inquiry').onclick = async () => {
  if (!aoiFeature) return setStatus('ابتدا AOI رسم کنید');
  const radius = Number(document.getElementById('radius').value) || 0;
  let aoi = await createAoiLayer(aoiFeature);
  if (aoiFeature.geometry.type === 'Point') {
    if (radius <= 0) return setStatus('شعاع لازم است');
    aoi = await createBufferedAoiLayer(aoi.uuid, radius);
  }
  for (const layerUuid of selectedLayerUuids) {
    await inquireLayer(layerUuid, aoi.uuid);
  }
  setStatus('استعلام تمام شد');
};""", code_top=2.9, size=12, code_size=11)

    d.slide("پوشه‌های پیشنهادی", [
        "دموهای دوره زیر presentations/",
    ], kicker="چیدمان", code="""presentations/
  nisoc-minimap/
  nisoc-nearest-assets/
    index.html
    index.en.html
    styles.css
    app.js
    config.js
    geobox-gl.js / .css

# run:  npx serve presentations/nisoc-minimap""", code_top=3.05, size=14, code_size=12)

    d.slide("چک‌لیست تمرین", [
        "توکن config.js را تازه کنید (در اسلاید توکن واقعی نگذارید)",
        "npx serve presentations/nisoc-minimap",
        "انتخاب لایه · رسم AOI · اجرای استعلام",
        "سپس nisoc-nearest-assets را برای رتبه‌بندی فاصله امتحان کنید",
        "پنل HTML/CSS را تغییر دهید و دوباره تست کنید",
    ], kicker="آزمایشگاه", size=16)


def build():
    for lang, path, content in (
        ("en", r"d:\geo\presentations\NISOC-HTML-CSS-JS-EN.pptx", content_en),
        ("fa", r"d:\geo\presentations\NISOC-HTML-CSS-JS.pptx", content_fa),
    ):
        d = ThemeDeck(lang)
        d.title_slide()
        d.agenda()
        content(d)
        d.closing()
        d.finish(path)


if __name__ == "__main__":
    build()
