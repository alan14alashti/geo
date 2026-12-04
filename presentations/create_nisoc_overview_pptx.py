# -*- coding: utf-8 -*-
"""NISOC course overview deck (English) — goals, path, and outcomes."""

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

FONT_EN = "Georgia"
FONT_BODY = "Calibri"
FONT_FA = "Tahoma"
SW, SH = Inches(13.333), Inches(7.5)
OUT = Path(__file__).resolve().parent


def fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()


def run(p, text, size=18, bold=False, color=DARK, font=FONT_BODY):
    r = p.add_run()
    r.text = text
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    r.font.name = font
    return r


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


def rail(slide):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.14), SH)
    fill(sh, GOLD)


class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = SW, SH
        self.page = 0
        self.total = 1
        self._pending = []

    def _n(self):
        self.page += 1
        return self.page

    def footer(self, slide, page):
        rule = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(6.95), Inches(11.9), Inches(0.015)
        )
        fill(rule, LINE)
        box = slide.shapes.add_textbox(Inches(0.7), Inches(7.05), Inches(9.5), Inches(0.3))
        p = box.text_frame.paragraphs[0]
        run(p, "NISOC  |  Course Overview", size=11, color=MUTED)
        num = slide.shapes.add_textbox(Inches(11.0), Inches(7.05), Inches(1.6), Inches(0.3))
        p = num.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.RIGHT
        run(p, f"{page}  /  {self.total}", size=11, color=MUTED)

    def heading(self, slide, title, kicker=None, desc=None):
        top = 0.28
        if kicker:
            kb = slide.shapes.add_textbox(Inches(0.7), Inches(top), Inches(11.8), Inches(0.28))
            p = kb.text_frame.paragraphs[0]
            run(p, kicker, size=12, bold=True, color=GOLD)
            top = 0.52
        box = slide.shapes.add_textbox(Inches(0.7), Inches(top), Inches(11.8), Inches(0.55))
        p = box.text_frame.paragraphs[0]
        run(p, title, size=26, bold=True, color=INK, font=FONT_EN)
        bar_y = top + 0.58
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(bar_y), Inches(0.7), Inches(0.06))
        fill(bar, GOLD)
        content_top = bar_y + 0.22
        if desc:
            db = slide.shapes.add_textbox(Inches(0.7), Inches(content_top), Inches(11.8), Inches(0.6))
            tf = db.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            run(p, desc, size=15, color=MUTED)
            content_top += 0.58
        return content_top

    def bullets(self, slide, items, top=1.5, size=17, left=0.7, width=11.8, height=4.8):
        box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        tf = box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(10)
            run(p, "●   " + item, size=size, color=DARK)

    def card(self, slide, x, y, w, h, number, title, body):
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
        nb = slide.shapes.add_textbox(Inches(x + 0.28), Inches(y + 0.22), Inches(w - 0.5), Inches(0.28))
        p = nb.text_frame.paragraphs[0]
        run(p, f"{number:02d}", size=13, bold=True, color=GOLD)
        tb = slide.shapes.add_textbox(Inches(x + 0.28), Inches(y + 0.5), Inches(w - 0.5), Inches(0.4))
        p = tb.text_frame.paragraphs[0]
        run(p, title, size=16, bold=True, color=INK, font=FONT_EN)
        bb = slide.shapes.add_textbox(Inches(x + 0.28), Inches(y + 0.95), Inches(w - 0.5), Inches(h - 1.15))
        tf = bb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, body, size=13, color=MUTED)

    def slide(self, title, items=None, kicker=None, desc=None, size=17):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s)
        content_top = self.heading(s, title, kicker, desc)
        if items:
            self.bullets(s, items, top=content_top + 0.1, size=size)
        self._pending.append((s, page))
        return s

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
        run(p, "Prepared for NISOC", size=14, bold=True, color=GOLD_SOFT)
        p2 = tf.add_paragraph()
        p2.space_before = Pt(10)
        run(p2, "Course Overview", size=34, bold=True, color=WHITE, font=FONT_EN)
        p3 = tf.add_paragraph()
        p3.space_before = Pt(14)
        run(
            p3,
            "What we will do · what you will achieve · the mini-app at the end",
            size=16,
            color=RGBColor(0xB5, 0xC5, 0xD4),
        )
        flow = s.shapes.add_textbox(Inches(5.2), Inches(5.5), Inches(7.5), Inches(0.9))
        p = flow.text_frame.paragraphs[0]
        run(p, "SQL  →  HTML / CSS / JS  →  Geobox Mini-App", size=15, color=GOLD_SOFT)
        foot = s.shapes.add_textbox(Inches(5.2), Inches(6.55), Inches(7.5), Inches(0.35))
        p = foot.text_frame.paragraphs[0]
        run(p, "Operational training path  ·  Geobox", size=12, color=MUTED)

    def section(self, num, title, blurb):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, NAVY)
        oil_texture(s)
        rail(s)
        badge = s.shapes.add_textbox(Inches(0.9), Inches(1.5), Inches(11.3), Inches(0.35))
        p = badge.text_frame.paragraphs[0]
        run(p, "NISOC", size=12, bold=True, color=GOLD, font=FONT_EN)
        n = s.shapes.add_textbox(Inches(0.9), Inches(2.15), Inches(11.3), Inches(0.4))
        p = n.text_frame.paragraphs[0]
        run(p, f"PART  {num}", size=14, bold=True, color=GOLD_SOFT)
        t = s.shapes.add_textbox(Inches(0.9), Inches(2.65), Inches(11.3), Inches(1.2))
        p = t.text_frame.paragraphs[0]
        run(p, title, size=34, bold=True, color=WHITE, font=FONT_EN)
        b = s.shapes.add_textbox(Inches(0.9), Inches(4.05), Inches(11), Inches(1.2))
        tf = b.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, blurb, size=18, color=RGBColor(0xB8, 0xC8, 0xD6))

    def path_slide(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s)
        self.heading(
            s,
            "The training path",
            "Three stages",
            "One continuous path: learn data language, build the web UI, ship a working NISOC map tool.",
        )
        cards = [
            (1, "SQL & PostGIS", "Query wells, fields, and locations. Distance, nearby, inside, buffer."),
            (2, "HTML · CSS · JS", "Structure the panel, lay out map + tools, wire Run with async APIs."),
            (3, "Mini-app", "Geobox map + Inquiry / nearest-assets demos you can operate in class."),
        ]
        for i, (n, t, b) in enumerate(cards):
            self.card(s, 0.7 + i * 4.1, 2.0, 3.9, 4.3, n, t, b)
        self._pending.append((s, page))

    def closing(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        oil_texture(s)
        rail(s)
        box = s.shapes.add_textbox(Inches(0.9), Inches(1.4), Inches(11.2), Inches(5.0))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, "NISOC", size=16, bold=True, color=GOLD, font=FONT_EN)
        p1 = tf.add_paragraph()
        p1.space_before = Pt(8)
        run(p1, "After this course", size=32, bold=True, color=WHITE, font=FONT_EN)
        lines = [
            "",
            "You can query oil & gas asset data with SQL and PostGIS",
            "You can build a clear HTML/CSS/JS panel beside a live map",
            "You can run Inquiry and nearest-asset workflows in Geobox",
            "You leave with working mini-apps — not only slides",
            "",
            "Questions?",
        ]
        for line in lines:
            p2 = tf.add_paragraph()
            p2.space_after = Pt(5)
            is_q = line == "Questions?"
            run(
                p2,
                line,
                size=22 if is_q else 17,
                bold=is_q,
                color=GOLD_SOFT if is_q else RGBColor(0xB8, 0xC8, 0xD6),
            )

    def finish(self, path):
        self.total = self.page
        for s, page in self._pending:
            self.footer(s, page)
        self.prs.save(str(path))
        print(path)
        print(f"slides: {self.total}")


def content(d: Deck):
    d.section(
        "01",
        "Why this course",
        "NISOC engineers need the same skill chain: ask spatial questions in SQL, then run them from a map UI.",
    )
    d.slide(
        "What we want to do",
        [
            "Train one shared path for oil-field spatial work",
            "Connect database skills to a browser map tool",
            "Use NISOC-style examples: wells, pipelines, HSE AOIs",
            "Finish with mini-apps you can open and operate",
        ],
        kicker="Goal",
        desc="This is not three separate courses. It is one operational path from data → interface → live Inquiry.",
        size=17,
    )
    d.slide(
        "Who it is for",
        [
            "Engineers and specialists who work with NISOC asset maps",
            "People who need to filter, join, and measure locations in SQL",
            "People who will click Run Inquiry in a web panel — and should understand why it works",
        ],
        kicker="Audience",
        desc="Read this aloud: every module exists so the final mini-app is understandable, not magical.",
        size=17,
    )
    d.slide(
        "Course materials (English only)",
        [
            "NISOC-Course-Overview-EN.pptx — this deck",
            "NISOC-SQL-PostgreSQL-EN.pptx — SQL / PostgreSQL / PostGIS",
            "NISOC-HTML-CSS-JS-EN.pptx — web UI + Geobox wiring",
            "Demos: presentations/nisoc-minimap and nisoc-nearest-assets",
        ],
        kicker="What you open",
        desc="Two teaching decks plus this overview. Descriptions are written on each slide for reading in class.",
        size=16,
    )

    d.section(
        "02",
        "The path",
        "SQL first, then the web stack, then the mini-app that uses both.",
    )
    d.path_slide()
    d.slide(
        "Stage 1 — SQL & PostGIS",
        [
            "Build the lab with Docker (shared Postgres + PostGIS)",
            "Learn read/write SQL with oil-field tables",
            "Learn spatial questions: distance, nearby, inside, buffer, intersects",
            "Connect lesson SQL to Geobox Inquiry SQL",
        ],
        kicker="What we do",
        desc="In this stage you learn to ask clear questions of asset data — including where / near / inside.",
        size=16,
    )
    d.slide(
        "Stage 2 — HTML, CSS, JavaScript",
        [
            "HTML: panel structure, forms, #map host",
            "CSS: Flex shell, NISOC panel polish, responsive layout",
            "JavaScript: DOM, events, async/await, executeQuery payloads",
            "Geobox GL: Server + Map + openMap",
        ],
        kicker="What we do",
        desc="In this stage you build the operator interface that sits beside the map and talks to Geobox.",
        size=16,
    )
    d.slide(
        "Stage 3 — Implement the mini-app",
        [
            "nisoc-minimap — HSE Inquiry with INTERSECTS",
            "nisoc-nearest-assets — rank assets by distance",
            "Select layers · draw AOI · optional buffer · Run",
            "See matching features on the live map",
        ],
        kicker="What we do",
        desc="This is the proof: the same SQL ideas run from a real HTML/CSS/JS panel on a Geobox map.",
        size=16,
    )

    d.section(
        "03",
        "What you achieve",
        "Concrete outcomes after each stage — and after the full course.",
    )
    d.slide(
        "After SQL & PostGIS",
        [
            "Write SELECT / WHERE / JOIN / GROUP BY with confidence",
            "Create spatial tables and GiST indexes",
            "Answer nearby / inside / buffer questions in PostGIS",
            "Explain why Inquiry uses INTERSECTS and keeps layer.geom",
        ],
        kicker="Outcomes",
        desc="You leave Stage 1 able to read and write the spatial SQL that powers the mini-app.",
        size=16,
    )
    d.slide(
        "After HTML · CSS · JavaScript",
        [
            "Build a clean panel + map page from scratch",
            "Style a usable NISOC-looking operator UI",
            "Handle clicks and async Geobox calls without race bugs",
            "Keep tokens in config.js — never on slides",
        ],
        kicker="Outcomes",
        desc="You leave Stage 2 able to own the front end of an operational map tool.",
        size=16,
    )
    d.slide(
        "After the mini-app lab",
        [
            "Run HSE Inquiry: AOI → buffer (if needed) → INTERSECTS → results",
            "Run nearest-assets: site point → ST_DWithin → ranked distances",
            "Change panel HTML/CSS and re-test the flow",
            "Connect classroom SQL to a tool operators can use",
        ],
        kicker="Outcomes",
        desc="You leave Stage 3 with working demos, not only theory — ready to adapt for NISOC workflows.",
        size=16,
    )
    d.slide(
        "End capability (pass the course)",
        [
            "Ask spatial questions about oil & gas assets in SQL",
            "Build the web UI that collects AOI, radius, and layer choice",
            "Call Geobox executeQuery safely and show results on the map",
            "Demonstrate Inquiry and nearest-asset workflows live",
        ],
        kicker="Final achievement",
        desc="Passing means you can explain and operate the full chain: data → SQL → panel → map → result.",
        size=16,
    )

    d.section(
        "04",
        "How we use class time",
        "Slides carry the teaching text. Labs prove the skill.",
    )
    d.slide(
        "How to follow each module",
        [
            "Read the description under each slide title in class",
            "Walk the code example on the projector",
            "Then open the matching mini-app folder and try it",
            "No separate teacher-hint files — the deck is the script",
        ],
        kicker="Classroom",
        desc="If you can read the slide description, you can teach the slide. Labs lock the learning in.",
        size=16,
    )
    d.slide(
        "Suggested order in class",
        [
            "1. This overview (goals and outcomes)",
            "2. SQL / PostgreSQL / PostGIS deck",
            "3. HTML / CSS / JavaScript + Geobox deck",
            "4. Live labs: nisoc-minimap, then nisoc-nearest-assets",
        ],
        kicker="Agenda for the full course",
        desc="Keep this order. The mini-app only makes sense after SQL and the web stack.",
        size=16,
    )
    d.slide(
        "Success checklist",
        [
            "Can write a nearby-wells PostGIS query",
            "Can build panel + #map with Flex",
            "Can wire Run → create AOI → buffer → executeQuery",
            "Can demo Inquiry and nearest-assets without a script beside the slides",
        ],
        kicker="Pass criteria",
        desc="Use this list at the end of the course. If all four are true, the training path worked.",
        size=16,
    )


def build():
    d = Deck()
    d.title_slide()
    content(d)
    d.closing()
    d.finish(OUT / "NISOC-Course-Overview-EN.pptx")


if __name__ == "__main__":
    build()
