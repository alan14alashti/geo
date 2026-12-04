# -*- coding: utf-8 -*-
"""NISOC-branded SQL / PostgreSQL / PostGIS course deck (English only).

One instruction per slide with a class-readable description under the title.
PostGIS examples patterned after PostGIS in Action (Obe & Hsu), plus NISOC adaptations.
No separate speaker-hint files — read the slide descriptions in class.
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
        label = "NISOC  |  SQL · PostgreSQL · PostGIS"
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
            "SQL، PostgreSQL و PostGIS" if self.fa else "SQL, PostgreSQL & PostGIS",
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
            "از راه‌اندازی Docker تا استعلام مکانی دارایی‌های نفت و گاز" if self.fa
            else "From Docker setup to spatial inquiry of oil & gas assets",
            size=16,
            color=RGBColor(0xB5, 0xC5, 0xD4),
            font=self.font,
        )
        flow = s.shapes.add_textbox(Inches(5.2), Inches(5.5), Inches(7.5), Inches(0.9))
        p = flow.text_frame.paragraphs[0]
        self._align(p)
        run(
            p,
            "Docker  →  SQL  →  PostGIS  →  Inquiry" if not self.fa
            else "Docker  →  SQL  →  PostGIS  →  استعلام مکانی",
            size=14,
            color=GOLD_SOFT,
            font=self.font,
        )
        foot = s.shapes.add_textbox(Inches(5.2), Inches(6.55), Inches(7.5), Inches(0.35))
        p = foot.text_frame.paragraphs[0]
        self._align(p)
        run(p, "دوره آموزشی عملیاتی  ·  Geobox" if self.fa else "Operational training course  ·  Geobox", size=12, color=MUTED, font=self.font)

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
        """One idea per slide. Optional description under the title; optional code block."""
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        content_top = self.heading(s, title, kicker, desc)
        items = items or []
        if code:
            # Leave room for code; keep bullets short above it
            if code_top is None:
                # Auto: ~1.1 lines per bullet + padding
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
            "چهار بخش — از محیط مشترک تا استعلام مکانی روی نقشه." if self.fa
            else "Four parts — from a shared lab to spatial inquiry on the map.",
        )
        if self.fa:
            items = [
                (1, "راه‌اندازی Docker", "PostgreSQL + PostGIS یکسان برای همه"),
                (2, "جعبه ابزار SQL", "خواندن، نوشتن، JOIN، تجمیع — هر دستور یک اسلاید"),
                (3, "PostGIS", "مثال‌های PostGIS in Action + دارایی‌های NISOC"),
                (4, "استعلام Geobox", "executeQuery و SQL استعلام"),
            ]
            pos = [(6.8, 1.85), (0.7, 1.85), (6.8, 4.35), (0.7, 4.35)]
        else:
            items = [
                (1, "Docker setup", "Same Postgres + PostGIS for everyone"),
                (2, "SQL toolkit", "Read, write, join, aggregate — one slide each"),
                (3, "PostGIS", "PostGIS in Action patterns + NISOC assets"),
                (4, "Geobox Inquiry", "executeQuery + Inquiry SQL"),
            ]
            pos = [(0.7, 1.85), (6.8, 1.85), (0.7, 4.35), (6.8, 4.35)]
        for (n, t, b), (x, y) in zip(items, pos):
            self.card(s, x, y, 5.8, 2.15, t, b, number=n)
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
        lines_fa = [
            "",
            "Docker محیط یکسان Postgres + PostGIS می‌سازد",
            "هر دستور SQL یک ایده واضح با مثال نفت و گاز دارد",
            "PostGIS (الگوی PostGIS in Action): فاصله، نزدیکی، داخل، بافر",
            "استعلام = JOIN با INTERSECTS از طریق executeQuery — لایه.geom حفظ شود",
            "",
            "پرسش و پاسخ",
        ]
        lines_en = [
            "",
            "Docker gives a repeatable Postgres + PostGIS lab",
            "Each SQL instruction is one clear idea with oil-field examples",
            "PostGIS (PostGIS in Action patterns): distance, nearby, inside, buffer",
            "Inquiry = INTERSECTS join via executeQuery — keep layer.geom",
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
        self.prs.save(str(path))
        print(path)
        print(f"slides: {self.total}")


# ---------------------------------------------------------------------------
# English content
# ---------------------------------------------------------------------------

def content_en(d: ThemeDeck):
    # ---- Part 01 Docker ----
    d.section("01", "Docker setup", "Read each slide description aloud — it is the teaching note for that topic.")

    d.slide(
        "Why Docker for NISOC training?",
        [
            "Same Postgres + PostGIS version for every engineer",
            "No local install conflicts across laptops",
            "Reset the lab with one command after each practice",
        ],
        kicker="Environment",
        desc="A shared container image removes “works on my machine” friction so the class can focus on SQL and spatial queries.",
        size=17,
    )
    d.slide(
        "Start the database",
        [
            "Image: postgis/postgis:15-3.3",
            "DB geodb · user geouser · password geopass · port 5432",
        ],
        kicker="docker compose",
        desc="From the project root, bring the stack up in the background and confirm the container is healthy.",
        code="""docker compose up -d
docker compose ps

# Connection
# host: localhost  port: 5432
# database: geodb  user: geouser  password: geopass""",
        code_size=14,
    )
    d.slide(
        "Connect with psql",
        [
            "Open a shell inside the container",
            "Confirm PostgreSQL and PostGIS versions before any lesson SQL",
        ],
        kicker="Check",
        desc="psql is the fastest way to prove the lab is ready: version strings and an empty table list.",
        code="""docker exec -it geo-postgres psql -U geouser -d geodb

SELECT version();
SELECT PostGIS_Version();
\\dt
\\q""",
        code_size=14,
    )

    # ---- Part 02 SQL ----
    d.section("02", "SQL toolkit", "One clear idea per slide — oil-field friendly examples for every instruction.")

    d.cards2(
        "Common data types",
        "Numbers & text",
        ["INTEGER / BIGINT — counts and IDs", "DECIMAL / NUMERIC — depths, diameters", "VARCHAR(n) / TEXT — names, notes", "BOOLEAN — active / shut-in flags"],
        "Time & advanced",
        ["DATE / TIMESTAMP — events and audits", "UUID — stable external keys", "JSON / JSONB — flexible attributes", "ARRAY — short lists in one column"],
        kicker="PostgreSQL",
        desc="Pick types that match the business meaning of the column — not just “whatever fits.”",
    )
    d.slide(
        "CREATE TABLE",
        [
            "SERIAL PRIMARY KEY for surrogate ids",
            "NOT NULL · UNIQUE · DEFAULT · CHECK constrain reality",
        ],
        kicker="DDL",
        desc="A table is a contract: columns, types, and rules that keep well and field data consistent.",
        code="""CREATE TABLE wells (
  id SERIAL PRIMARY KEY,
  well_name VARCHAR(80) NOT NULL UNIQUE,
  field_name VARCHAR(100) NOT NULL,
  depth_m INTEGER CHECK (depth_m >= 0),
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);""",
        code_size=13,
    )
    d.slide(
        "SELECT — read rows",
        [
            "SELECT * returns every column (fine for exploration)",
            "Name columns explicitly in production queries",
            "AS renames a column in the result set only",
        ],
        kicker="Read",
        desc="SELECT is how you ask the database questions. Start narrow: only the columns you need.",
        code="""SELECT * FROM wells;

SELECT well_name AS name, field_name, depth_m
FROM wells;""",
        code_size=14,
    )
    d.slide(
        "DISTINCT — unique values",
        [
            "Removes duplicate rows from the result",
            "Useful for listing fields, statuses, or categories",
        ],
        kicker="Read",
        desc="When you need “which fields exist in this table?” rather than every well row, use DISTINCT.",
        code="""SELECT DISTINCT field_name
FROM wells
ORDER BY field_name;""",
        code_size=14,
    )
    d.slide(
        "WHERE — filter rows",
        [
            "Comparisons: =  <>  >  >=  <  <=",
            "Combine conditions with AND / OR",
            "Parentheses control evaluation order",
        ],
        kicker="Filter",
        desc="WHERE keeps only rows that match your condition. Always think “which wells do I want to see?”",
        code="""SELECT * FROM wells
WHERE depth_m >= 2500 AND is_active = TRUE;

SELECT * FROM wells
WHERE field_name = 'Ahvaz' OR field_name = 'Marun';""",
        code_size=13,
    )
    d.slide(
        "WHERE — IN · BETWEEN · NULL",
        [
            "IN matches any value in a list",
            "BETWEEN is inclusive on both ends",
            "IS NULL / IS NOT NULL — never use = NULL",
        ],
        kicker="Filter",
        desc="These helpers make common filters readable — lists, ranges, and missing values.",
        code="""SELECT * FROM wells WHERE field_name IN ('Ahvaz', 'Marun');
SELECT * FROM wells WHERE depth_m BETWEEN 1500 AND 3500;
SELECT * FROM wells WHERE shut_in_date IS NULL;""",
        code_size=13,
    )
    d.slide(
        "WHERE — LIKE / ILIKE",
        [
            "% matches any sequence of characters",
            "_ matches a single character",
            "ILIKE is case-insensitive (PostgreSQL)",
        ],
        kicker="Filter",
        desc="Pattern filters find wells by naming conventions — e.g. everything starting with AZ-.",
        code="""SELECT * FROM wells WHERE well_name LIKE 'AZ-%';
SELECT * FROM wells WHERE field_name ILIKE '%marun%';""",
        code_size=14,
    )
    d.slide(
        "ORDER BY · LIMIT · OFFSET",
        [
            "ORDER BY sorts; add ASC or DESC per column",
            "LIMIT caps how many rows you get",
            "OFFSET skips rows — useful for paging",
        ],
        kicker="Sort & page",
        desc="Sorting and paging turn a large well list into something an engineer can scan.",
        code="""SELECT well_name, depth_m FROM wells
ORDER BY depth_m DESC, well_name ASC;

SELECT * FROM wells
ORDER BY created_at DESC
LIMIT 10 OFFSET 20;""",
        code_size=13,
    )
    d.slide(
        "INSERT — add rows",
        [
            "List columns explicitly — order stays clear",
            "Multi-row VALUES inserts several wells at once",
            "RETURNING gives back the new id (and more)",
        ],
        kicker="Create",
        desc="INSERT writes new facts into the table. Prefer RETURNING so the app knows what was created.",
        code="""INSERT INTO wells (well_name, field_name, depth_m)
VALUES ('AZ-101', 'Ahvaz', 3120);

INSERT INTO wells (well_name, field_name, depth_m) VALUES
  ('MN-12', 'Marun', 2890),
  ('GZ-7', 'Gachsaran', 2650)
RETURNING id, well_name;""",
        code_size=13,
    )
    d.slide(
        "UPDATE — change rows",
        [
            "SET lists the columns to change",
            "Always include WHERE — or every row updates",
            "RETURNING confirms what actually changed",
        ],
        kicker="Modify",
        desc="UPDATE corrects or refreshes existing data. Scope it tightly; verify with RETURNING.",
        code="""UPDATE wells
SET depth_m = 3150, is_active = TRUE
WHERE well_name = 'AZ-101'
RETURNING *;""",
        code_size=14,
    )
    d.slide(
        "DELETE — remove rows",
        [
            "DELETE removes whole rows (not just a column)",
            "Always scope with WHERE",
            "RETURNING shows what was removed",
        ],
        kicker="Remove",
        desc="Deletes are permanent unless you are inside a transaction you can ROLLBACK. Be deliberate.",
        code="""DELETE FROM wells
WHERE is_active = FALSE
RETURNING id, well_name;""",
        code_size=14,
    )
    d.slide(
        "Foreign keys",
        [
            "Child row points at a parent primary key",
            "ON DELETE CASCADE removes children with the parent",
            "RESTRICT / NO ACTION blocks deleting a used parent",
        ],
        kicker="Relationships",
        desc="Foreign keys keep pipelines tied to real fields — the database refuses orphan references.",
        code="""CREATE TABLE pipelines (
  id SERIAL PRIMARY KEY,
  name VARCHAR(200) NOT NULL,
  diameter_inch DECIMAL(6,2) NOT NULL CHECK (diameter_inch > 0),
  field_id INTEGER NOT NULL
    REFERENCES fields(id) ON DELETE CASCADE
);""",
        code_size=13,
    )
    d.slide(
        "INNER JOIN",
        [
            "Returns only rows that match in both tables",
            "ON defines how rows pair (usually FK = PK)",
            "Use short aliases (w, f) for readable SQL",
        ],
        kicker="Combine",
        desc="INNER JOIN answers: “wells that belong to a known field.” Non-matching rows disappear.",
        code="""SELECT w.well_name, w.depth_m, f.name AS field
FROM wells w
INNER JOIN fields f ON w.field_id = f.id;""",
        code_size=14,
    )
    d.slide(
        "LEFT JOIN",
        [
            "Keeps every row from the left table",
            "Missing matches show NULL on the right side",
            "Great for “fields with zero wells” reports",
        ],
        kicker="Combine",
        desc="LEFT JOIN preserves the left side even when there is no partner — ideal for completeness checks.",
        code="""SELECT f.name AS field, COUNT(w.id) AS well_count
FROM fields f
LEFT JOIN wells w ON f.id = w.field_id
GROUP BY f.id, f.name
ORDER BY well_count DESC;""",
        code_size=13,
    )
    d.slide(
        "Aggregates · GROUP BY",
        [
            "COUNT SUM AVG MIN MAX summarize groups",
            "GROUP BY lists the non-aggregated columns",
            "Every selected non-aggregate must be in GROUP BY",
        ],
        kicker="Analytics",
        desc="Aggregation turns many well rows into field-level KPIs — counts and average depths.",
        code="""SELECT f.name, COUNT(w.id) AS n, AVG(w.depth_m) AS avg_depth
FROM fields f
JOIN wells w ON f.id = w.field_id
GROUP BY f.id, f.name
ORDER BY n DESC;""",
        code_size=13,
    )
    d.slide(
        "HAVING — filter groups",
        [
            "WHERE filters rows before grouping",
            "HAVING filters groups after aggregation",
            "Use HAVING for “fields with more than N wells”",
        ],
        kicker="Analytics",
        desc="When the filter depends on COUNT/AVG, it belongs in HAVING — not WHERE.",
        code="""SELECT f.name, COUNT(w.id) AS n
FROM fields f
JOIN wells w ON f.id = w.field_id
GROUP BY f.id, f.name
HAVING COUNT(w.id) > 2
ORDER BY n DESC;""",
        code_size=13,
    )
    d.slide(
        "Subquery",
        [
            "A SELECT nested inside another statement",
            "Often used in WHERE for thresholds",
            "Keep it readable — or promote it to a CTE",
        ],
        kicker="Composition",
        desc="Subqueries let one question feed another — e.g. wells deeper than the average depth.",
        code="""SELECT well_name, depth_m FROM wells
WHERE depth_m > (SELECT AVG(depth_m) FROM wells);""",
        code_size=14,
    )
    d.slide(
        "CTE — WITH … AS",
        [
            "Names an intermediate result",
            "Makes multi-step logic easier to read",
            "Can be referenced like a temporary table",
        ],
        kicker="Composition",
        desc="Common Table Expressions (CTEs) are the clean way to stage calculations before the final SELECT.",
        code="""WITH stats AS (
  SELECT field_id, AVG(depth_m) AS avg_depth
  FROM wells GROUP BY field_id
)
SELECT w.well_name, w.depth_m, s.avg_depth
FROM wells w
JOIN stats s USING (field_id);""",
        code_size=13,
    )
    d.slide(
        "Transactions",
        [
            "BEGIN starts an atomic unit of work",
            "COMMIT makes all changes permanent",
            "ROLLBACK undoes everything since BEGIN",
        ],
        kicker="Safety",
        desc="Use a transaction when two updates must succeed or fail together — e.g. moving inventory.",
        code="""BEGIN;
UPDATE inventory SET qty = qty - 10 WHERE sku = 'VALVE-4';
UPDATE inventory SET qty = qty + 10 WHERE sku = 'VALVE-4-SPARE';
COMMIT;""",
        code_size=13,
    )
    d.slide(
        "Indexes",
        [
            "Speed up WHERE and JOIN on hot columns",
            "B-tree is the default for scalars",
            "Too many indexes slow writes — index what you filter",
        ],
        kicker="Speed",
        desc="An index is a lookup structure. Create one on foreign keys and common filter columns.",
        code="""CREATE INDEX idx_wells_field ON wells(field_id);
CREATE INDEX idx_wells_name ON wells(well_name);""",
        code_size=14,
    )

    # ---- Part 03 PostGIS (PostGIS in Action style) ----
    d.section(
        "03",
        "PostGIS",
        "Spatial SQL patterned after PostGIS in Action (Obe & Hsu) — then adapted to NISOC assets.",
    )
    d.slide(
        "What PostGIS adds",
        [
            "Geometry types: Point, LineString, Polygon (and Multi*)",
            "Spatial functions: distance, within, buffer, intersects",
            "GiST spatial indexes for fast map queries",
            "SRIDs: 4326 (GPS) · 3857 (web maps)",
        ],
        kicker="Extension",
        desc="PostGIS turns PostgreSQL into a spatial database: store where things are, then ask where / near / inside.",
        size=16,
    )
    d.slide(
        "Enable & verify PostGIS",
        [
            "CREATE EXTENSION once per database",
            "Already applied in this lab’s init script",
            "Check version before teaching spatial SQL",
        ],
        kicker="Setup · PostGIS in Action",
        desc="Every PostGIS book and course starts here: confirm the extension is alive in your database.",
        code="""CREATE EXTENSION IF NOT EXISTS postgis;

SELECT PostGIS_Version();
SELECT PostGIS_Full_Version();""",
        code_size=14,
    )
    d.slide(
        "geometry vs geography",
        [
            "geometry — planar math; units follow the SRID",
            "geography — spheroidal math; distances in meters on WGS84",
            "Cast with ::geography when you need meters on lat/lon data",
        ],
        kicker="Core idea · PostGIS in Action",
        desc="PostGIS in Action stresses this choice early: use geography for real-world meter distances on lon/lat points.",
        code="""-- Degrees (not meters!) on geometry 4326
SELECT ST_Distance(a.geom, b.geom) FROM ...;

-- Meters on the spheroid
SELECT ST_Distance(a.geom::geography, b.geom::geography);""",
        code_size=13,
    )
    d.slide(
        "SRID — coordinate systems",
        [
            "4326 — WGS 84 lon/lat (GPS, GeoJSON)",
            "3857 — Web Mercator (many basemaps)",
            "Always declare SRID when creating geometry",
        ],
        kicker="CRS",
        desc="Wrong SRID = wrong place on the map. Store 4326 for GPS-style points; transform when a tool needs 3857.",
        code="""SELECT srid, auth_name, auth_srid
FROM spatial_ref_sys
WHERE srid IN (4326, 3857);""",
        code_size=14,
    )
    d.slide(
        "Create a Point — WKT",
        [
            "WKT order: POINT(longitude latitude)",
            "ST_GeomFromText builds geometry from text",
            "Pass SRID as the second argument",
        ],
        kicker="Example · PostGIS in Action",
        desc="PostGIS in Action introduces points with Well-Known Text — the same pattern used throughout the book.",
        code="""-- Empire State Building (lon lat)
SELECT ST_GeomFromText('POINT(-73.9857 40.7484)', 4326);

SELECT ST_AsText(
  ST_GeomFromText('POINT(-73.9857 40.7484)', 4326)
);""",
        code_size=13,
    )
    d.slide(
        "Create a Point — ST_MakePoint",
        [
            "ST_MakePoint(x, y) then ST_SetSRID",
            "Often clearer than WKT strings in application code",
            "x = longitude, y = latitude for SRID 4326",
        ],
        kicker="Example · PostGIS in Action",
        desc="Constructors avoid string quoting mistakes. Set the SRID in the same expression.",
        code="""SELECT ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326);

-- Ahvaz-area well (NISOC)
SELECT ST_SetSRID(ST_MakePoint(48.68, 31.32), 4326);""",
        code_size=13,
    )
    d.slide(
        "LineString & Polygon",
        [
            "LineString — pipelines, roads, routes",
            "Polygon — fields, lease blocks, HSE zones (closed ring)",
            "First and last polygon vertices must match",
        ],
        kicker="Example · PostGIS in Action",
        desc="The book builds from points to lines and areas — the same types you need for NISOC assets.",
        code="""SELECT ST_GeomFromText(
  'LINESTRING(48.68 31.32, 48.70 31.33, 48.72 31.31)', 4326);

SELECT ST_GeomFromText(
  'POLYGON((48.60 31.20, 48.80 31.20, 48.80 31.40,
            48.60 31.40, 48.60 31.20))', 4326);""",
        code_size=12,
    )
    d.slide(
        "Spatial table + GiST index",
        [
            "Declare type and SRID on the column",
            "GiST index is mandatory for interactive map queries",
            "Without GiST, ST_DWithin scans every row",
        ],
        kicker="DDL",
        desc="PostGIS in Action treats the spatial index as part of table design — not an optional later tweak.",
        code="""CREATE TABLE restaurants (
  id SERIAL PRIMARY KEY,
  name VARCHAR(200) NOT NULL,
  cuisine VARCHAR(100),
  rating DECIMAL(3,2),
  geom GEOMETRY(POINT, 4326)
);
CREATE INDEX idx_restaurants_geom ON restaurants USING GIST (geom);""",
        code_size=12,
    )
    d.slide(
        "Load sample points (book-style)",
        [
            "Classic teaching set: landmarks / restaurants in Manhattan",
            "Same pattern later with wells near Ahvaz",
        ],
        kicker="Example · PostGIS in Action",
        desc="Insert lon/lat points with ST_MakePoint — the approach used in PostGIS in Action sample chapters.",
        code="""INSERT INTO restaurants (name, cuisine, rating, geom) VALUES
 ('Pizza Palace',  'Italian',  4.5,
  ST_SetSRID(ST_MakePoint(-73.9851, 40.7580), 4326)),
 ('Sushi Central', 'Japanese', 4.8,
  ST_SetSRID(ST_MakePoint(-73.9857, 40.7490), 4326)),
 ('Thai Garden',   'Thai',     4.6,
  ST_SetSRID(ST_MakePoint(-73.9700, 40.7600), 4326));""",
        code_size=12,
    )
    d.slide(
        "Read coordinates & WKT",
        [
            "ST_X / ST_Y extract longitude and latitude",
            "ST_AsText returns WKT for debugging",
            "Prefer these over opaque binary geometry",
        ],
        kicker="Example · PostGIS in Action",
        desc="Always inspect what you stored. Coordinate extractors are chapter-one tools in the book.",
        code="""SELECT name,
       ST_X(geom) AS lon,
       ST_Y(geom) AS lat,
       ST_AsText(geom) AS wkt
FROM restaurants;""",
        code_size=13,
    )
    d.slide(
        "ST_AsGeoJSON",
        [
            "GeoJSON is what most web maps consume",
            "Useful bridge from SQL to Geobox / Leaflet / MapLibre",
        ],
        kicker="Output",
        desc="Export geometry in a web-friendly format without leaving SQL — a common PostGIS in Action pattern.",
        code="""SELECT name, ST_AsGeoJSON(geom) AS geojson
FROM restaurants;""",
        code_size=14,
    )
    d.slide(
        "Distance in meters",
        [
            "Cast both sides to geography",
            "Order by distance to rank nearest first",
            "Result unit is meters on WGS84",
        ],
        kicker="Example · PostGIS in Action",
        desc="Classic book pattern: distance from a fixed landmark (here, Times Square) to every restaurant.",
        code="""SELECT name,
  ST_Distance(
    geom::geography,
    ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography
  ) AS meters
FROM restaurants
ORDER BY meters;""",
        code_size=12,
    )
    d.slide(
        "ST_DWithin — nearby search",
        [
            "True when two geographies are within N meters",
            "Uses the spatial index when written correctly",
            "Prefer ST_DWithin over “distance < N” filters",
        ],
        kicker="Example · PostGIS in Action",
        desc="The book’s go-to proximity filter: restaurants within 500 m of Times Square.",
        code="""SELECT name, cuisine, rating
FROM restaurants
WHERE ST_DWithin(
  geom::geography,
  ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
  500)
ORDER BY name;""",
        code_size=12,
    )
    d.slide(
        "Nearest neighbors (KNN)",
        [
            "Operator <-> = “distance between” for KNN order",
            "Works with a GiST index on geometry",
            "LIMIT N gives the N closest rows",
        ],
        kicker="Example · PostGIS in Action",
        desc="PostGIS in Action shows KNN ordering for “closest places to me” without computing every distance first.",
        code="""SELECT name, cuisine,
  ST_Distance(
    geom::geography,
    ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)::geography
  ) AS meters
FROM restaurants
ORDER BY geom <-> ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)
LIMIT 3;""",
        code_size=12,
    )
    d.slide(
        "NISOC — wells near a point",
        [
            "Same ST_DWithin pattern as the restaurant example",
            "Swap restaurants for wells; Times Square for a site point",
        ],
        kicker="Adapt to oil field",
        desc="Transfer the PostGIS in Action proximity pattern to NISOC: wells within 2 km of an incident or plant.",
        code="""SELECT name,
  ST_Distance(geom::geography,
    ST_SetSRID(ST_MakePoint(48.70, 31.33), 4326)::geography) AS m
FROM wells
WHERE ST_DWithin(
  geom::geography,
  ST_SetSRID(ST_MakePoint(48.70, 31.33), 4326)::geography, 2000)
ORDER BY m;""",
        code_size=12,
    )
    d.slide(
        "Point in polygon — ST_Within",
        [
            "ST_Within(point, polygon) → is the well inside the zone?",
            "Delivery zones in the book ≈ HSE / lease zones at NISOC",
        ],
        kicker="Example · PostGIS in Action",
        desc="Containment is a core relationship chapter: which points fall inside which areas.",
        code="""SELECT r.name, r.cuisine, z.zone_name
FROM restaurants r
JOIN delivery_zones z ON ST_Within(r.geom, z.geom);

-- NISOC
SELECT w.name, z.zone_name
FROM wells w
JOIN hse_zones z ON ST_Within(w.geom, z.geom);""",
        code_size=12,
    )
    d.slide(
        "ST_Contains vs ST_Within",
        [
            "ST_Contains(A, B) — A completely contains B",
            "ST_Within(B, A) — B is completely inside A",
            "For points-in-zone they are mirrors of each other",
        ],
        kicker="Relationships · PostGIS in Action",
        desc="The book carefully distinguishes relationship predicates — pick the argument order that matches your mental model.",
        code="""SELECT r.name
FROM restaurants r, delivery_zones z
WHERE ST_Contains(z.geom, r.geom)
  AND z.zone_name = 'Midtown Zone';""",
        code_size=13,
    )
    d.slide(
        "ST_Intersects — spatial join",
        [
            "True when geometries share any space",
            "Works for point↔polygon, line↔polygon, etc.",
            "Foundation of Geobox Inquiry SQL later",
        ],
        kicker="Example · PostGIS in Action",
        desc="Intersection joins are how you ask “which assets touch this area?” — parcels & roads in the book, wells & AOI at NISOC.",
        code="""SELECT w.name, z.zone_name
FROM wells w
JOIN zones z ON ST_Intersects(w.geom, z.geom);""",
        code_size=14,
    )
    d.slide(
        "ST_Buffer — radius zones",
        [
            "Buffer grows a geometry outward by N meters",
            "Cast to geography for meter buffers on lon/lat",
            "Book: delivery radius · NISOC: HSE safety radius",
        ],
        kicker="Example · PostGIS in Action",
        desc="Buffers turn a point incident into a polygon you can join against — a staple PostGIS in Action technique.",
        code="""SELECT ST_Buffer(
  ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
  1000)::geometry AS area_1km;

-- NISOC safety bubble
SELECT ST_Buffer(
  ST_SetSRID(ST_MakePoint(48.70, 31.33), 4326)::geography,
  500)::geometry AS safety_500m;""",
        code_size=12,
    )
    d.slide(
        "ST_Length — pipeline length",
        [
            "Length of a LineString in meters via geography",
            "Useful for inspection planning and KPIs",
        ],
        kicker="Measurements",
        desc="Measure linear assets the PostGIS way — cast to geography so the answer is in meters, not degrees.",
        code="""SELECT name,
  ST_Length(geom::geography) AS length_m
FROM pipelines
ORDER BY length_m DESC;""",
        code_size=14,
    )
    d.slide(
        "ST_Area — field / zone area",
        [
            "Area of a Polygon in square meters via geography",
            "Compare lease blocks or HSE zones objectively",
        ],
        kicker="Measurements",
        desc="Area queries mirror the measurement chapters in PostGIS in Action — always mind the units.",
        code="""SELECT zone_name,
  ST_Area(geom::geography) AS area_sqm
FROM hse_zones
ORDER BY area_sqm DESC;""",
        code_size=14,
    )
    d.slide(
        "ST_Transform — change SRID",
        [
            "Reproject geometry from one SRID to another",
            "Keep storage in 4326; transform when a tool needs 3857",
            "Never mix SRIDs inside one ST_Distance call",
        ],
        kicker="CRS · PostGIS in Action",
        desc="The book warns often: transform explicitly. Silent SRID mismatches produce nonsense distances.",
        code="""SELECT name,
  ST_AsText(ST_Transform(geom, 3857)) AS webmercator
FROM wells
LIMIT 5;""",
        code_size=14,
    )
    d.slide(
        "Bounding box && (index assist)",
        [
            "&& tests bounding-box overlap (very fast)",
            "Often used before precise ST_Intersects",
            "GiST indexes accelerate && and many ST_ functions",
        ],
        kicker="Performance · PostGIS in Action",
        desc="PostGIS in Action teaches bbox filters as the first cut — then refine with exact predicates.",
        code="""SELECT w.name
FROM wells w, zones z
WHERE w.geom && z.geom
  AND ST_Intersects(w.geom, z.geom);""",
        code_size=14,
    )
    d.slide(
        "ST_Union & ST_Centroid",
        [
            "ST_Union merges many geometries into one",
            "ST_Collect gathers geometries; Centroid finds a center",
            "Useful for “coverage of all wells in a field” views",
        ],
        kicker="Example · PostGIS in Action",
        desc="Aggregate spatial tools from later book chapters — combine shapes, then summarize them.",
        code="""SELECT ST_Union(ST_Buffer(geom::geography, 300)::geometry)
  AS coverage
FROM wells WHERE field_name = 'Ahvaz';

SELECT ST_Centroid(ST_Collect(geom)) AS center
FROM wells WHERE field_name = 'Ahvaz';""",
        code_size=12,
    )

    # ---- Part 04 Geobox ----
    d.section("04", "Geobox & Inquiry", "executeQuery and the Inquiry tool SQL — PostGIS patterns bound to map layers.")

    d.slide(
        "executeQuery — the contract",
        [
            "Run parameterized SQL against Geobox layers/tables",
            "Required: sql + params[]",
            "Param name = relation name in SQL (FROM layer)",
        ],
        kicker="Geobox API",
        desc="Geobox does not hard-code table names. You pass Layer UUIDs as named params that become relations in SQL.",
        code="""{
  "sql": "SELECT COUNT(*) AS n FROM layer",
  "params": [
    { "name": "layer", "type": "Layer", "value": "<layer-uuid>" }
  ],
  "result_type": "data",
  "f": "json",
  "skip_geometry": true
}""",
        code_size=13,
    )
    d.slide(
        "Param types",
        [
            "Layer / Table — bind a Geobox resource as a relation",
            "Attribute — bind a dynamic column name",
            "Float / Integer / Text / Boolean — scalar values",
        ],
        kicker="params[]",
        desc="Each parameter is typed. Scalars fill literals; Layer params become FROM/JOIN targets.",
        size=18,
    )
    d.slide(
        "Simple executeQuery example",
        [
            "Stats and filters use the same API as Inquiry",
            "result_type: data returns tabular JSON",
        ],
        kicker="Pattern",
        desc="Start with aggregates — min/max depth on a layer — before spatial joins.",
        code="""await geobox.executeQuery({
  params: [{ name: 'layer', type: 'Layer', value: layerUuid }],
  sql: `SELECT MIN(depth_m) AS min_val, MAX(depth_m) AS max_val
        FROM layer WHERE depth_m IS NOT NULL`,
  result_type: 'data',
  f: 'json',
});""",
        code_size=13,
    )
    d.slide(
        "What the Inquiry tool does",
        [
            "User picks one or more map layers to query",
            "User draws or selects an AOI (point / polygon / …)",
            "Point AOI requires a search radius (buffer in meters)",
            "Returns source features that touch the AOI — original geometry kept",
        ],
        kicker="Inquiry",
        desc="Inquiry is the map UI around the same spatial join idea you practiced with ST_Intersects.",
        size=16,
    )
    d.slide(
        "Inquiry flow",
        [
            "1. Create a temporary AOI layer from the drawn geometry",
            "2. Optional: buffer the AOI when radius > 0 (points always)",
            "3. For each selected layer → run Inquiry SQL via executeQuery",
            "4. Save matching features as a result layer (saveQueryAsLayer)",
        ],
        kicker="Runtime",
        desc="Four steps, always in this order — buffer first when needed, then intersect.",
        size=16,
    )
    d.slide(
        "Inquiry — core SQL",
        [
            "Spatial join: keep features from layer that INTERSECT the AOI",
            "SELECT layer.geom explicitly so geometry is preserved",
        ],
        kicker="The query",
        desc="This is ST_Intersects in Geobox dialect — same idea as the PostGIS in Action spatial join slides.",
        code="""SELECT layer.geom, layer.*
FROM layer
JOIN intersect
  ON INTERSECTS(layer.geom, intersect.geom);""",
        code_size=15,
    )
    d.slide(
        "Inquiry — executeQuery payload",
        [
            "layer = target features · intersect = AOI (or buffered AOI)",
        ],
        kicker="Params",
        desc="Two Layer params: the assets you search, and the area you drew.",
        code="""{
  "sql": "SELECT layer.geom, layer.*\\nFROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)",
  "params": [
    { "name": "layer", "type": "Layer", "value": "<features-uuid>" },
    { "name": "intersect", "type": "Layer", "value": "<aoi-uuid>" }
  ],
  "geom_name": "geom",
  "skip_geometry": true,
  "return_count": false
}""",
        code_size=12,
    )
    d.slide(
        "Optional AOI buffer (for points)",
        [
            "Point inquiry requires radius > 0",
            "Buffer builds a polygon AOI, then Inquiry SQL runs on that",
        ],
        kicker="Before the join",
        desc="Same ST_Buffer idea as PostGIS in Action — meters on geography — then the intersect join.",
        code="""-- Buffer the AOI layer (distance in meters)
SELECT layer.*,
  (ST_Buffer((ST_Transform(geom, 4326))::geography, distance))::geometry
FROM layer;

-- params: layer = AOI uuid, distance = Float (e.g. 500)""",
        code_size=13,
    )
    d.slide(
        "Why this SQL (not ST_Intersection)?",
        [
            "Inquiry wants the original features (points stay points)",
            "ST_Intersection would clip geometry to the AOI shape",
            "INTERSECTS only tests overlap — then return layer.geom",
            "Result layer type matches the source layer type",
        ],
        kicker="Design choice",
        desc="Predicate vs construction: test overlap with INTERSECTS; do not rebuild clipped shapes.",
        size=16,
    )
    d.slide(
        "Lesson SQL → Inquiry SQL",
        [
            "Hard-coded tables become Layer params",
            "ST_Intersects ↔ INTERSECTS in Geobox SQL",
        ],
        kicker="Bridge",
        desc="If you can write the PostGIS join, you can write Inquiry — only the relation names become parameters.",
        code="""-- Lesson / PostGIS in Action style
SELECT w.* FROM wells w
JOIN zones z ON ST_Intersects(w.geom, z.geom);

-- Inquiry / Geobox style
SELECT layer.geom, layer.*
FROM layer
JOIN intersect ON INTERSECTS(layer.geom, intersect.geom);
-- params: layer + intersect (both type Layer)""",
        code_size=12,
    )

def build():
    # English-only NISOC SQL deck.
    d = ThemeDeck("en")
    d.title_slide()
    d.agenda()
    content_en(d)
    d.closing()
    d.finish(OUT / "NISOC-SQL-PostgreSQL-EN.pptx")


if __name__ == "__main__":
    build()
