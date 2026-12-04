# -*- coding: utf-8 -*-
"""NISOC-branded SQL / PostgreSQL / PostGIS course decks (FA + EN)."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

INK = RGBColor(0x08, 0x12, 0x20)
NAVY = RGBColor(0x0E, 0x1F, 0x35)
SLATE = RGBColor(0x14, 0x2B, 0x45)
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
        label = (
            "NISOC  |  SQL · PostgreSQL · PostGIS"
            if self.fa
            else "NISOC  |  SQL · PostgreSQL · PostGIS"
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

    def cards2(self, title, left_title, left_items, right_title, right_items, kicker=None):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s, "right" if self.fa else "left")
        self.heading(s, title, kicker)
        for x, t, items in ((0.7, left_title, left_items), (6.8, right_title, right_items)):
            sh = s.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.5), Inches(5.8), Inches(5.05)
            )
            sh.adjustments[0] = 0.05
            fill(sh, CARD)
            sh.line.color.rgb = LINE
            sh.line.width = Pt(1)
            top_bar = s.shapes.add_shape(
                MSO_SHAPE.RECTANGLE, Inches(x), Inches(1.5), Inches(5.8), Inches(0.06)
            )
            fill(top_bar, GOLD)
            lt = s.shapes.add_textbox(Inches(x + 0.3), Inches(1.75), Inches(5.2), Inches(0.4))
            p = lt.text_frame.paragraphs[0]
            self._align(p)
            run(p, t, size=17, bold=True, color=GOLD, font=self.title_font)
            self.bullets(s, items, left=x + 0.3, top=2.3, width=5.2, height=3.9, size=15)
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
            "ارائه ویژه NISOC" if self.fa else "NISOC training",
        )
        if self.fa:
            items = [
                (1, "راه‌اندازی Docker", "PostgreSQL + PostGIS یکسان برای همه"),
                (2, "جعبه ابزار SQL", "خواندن، نوشتن، JOIN، تجمیع"),
                (3, "PostGIS", "فاصله، نزدیکی، داخل محدوده"),
                (4, "استعلام Geobox", "executeQuery و SQL استعلام"),
            ]
            pos = [(6.8, 1.5), (0.7, 1.5), (6.8, 4.15), (0.7, 4.15)]
        else:
            items = [
                (1, "Docker setup", "Same Postgres + PostGIS for everyone"),
                (2, "SQL toolkit", "Read, write, join, aggregate"),
                (3, "PostGIS", "Distance, nearby, containment"),
                (4, "Geobox Inquiry", "executeQuery + Inquiry SQL"),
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
        run(p1, "جمع‌بندی" if self.fa else "Takeaways", size=34, bold=True, color=WHITE, font=self.title_font)
        lines_fa = [
            "",
            "Docker محیط یکسان Postgres + PostGIS می‌سازد",
            "SQL: فیلتر، نوشتن، JOIN و تجمیع با جملات واضح",
            "PostGIS به سوالات کجا / نزدیک / داخل پاسخ می‌دهد",
            "استعلام = JOIN با INTERSECTS از طریق executeQuery",
            "",
            "پرسش و پاسخ",
        ]
        lines_en = [
            "",
            "Docker gives a repeatable Postgres + PostGIS lab",
            "SQL: filter, write, join, aggregate with clear statements",
            "PostGIS answers where / near / inside questions",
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
        self.prs.save(path)
        print(path)
        print(f"slides: {self.total}")


def content_en(d: ThemeDeck):
    d.section("01", "Docker setup", "Get the NISOC lab database running")
    d.slide("Why Docker for NISOC training?", [
        "Same Postgres + PostGIS version for every engineer",
        "No local install conflicts across machines",
        "Reset the lab with one command after each practice",
    ], kicker="Environment", size=20)
    d.slide("Start the database", [
        "Image: postgis/postgis:15-3.3",
        "DB geodb · user geouser · password geopass · port 5432",
    ], kicker="docker compose", code="""docker compose up -d
docker compose ps

# Connection
# host: localhost  port: 5432
# database: geodb  user: geouser  password: geopass""", code_top=3.35, size=17, code_size=14)
    d.slide("Connect with psql", [
        "Open a shell inside the container and verify PostGIS",
    ], kicker="Check", code="""docker exec -it geo-postgres psql -U geouser -d geodb

SELECT version();
SELECT PostGIS_Version();
\\dt
\\q""", code_top=3.2, size=18, code_size=14)

    d.section("02", "SQL toolkit", "One clear idea per slide — oil-field friendly examples")
    d.cards2(
        "Common data types",
        "Numbers & text",
        ["INTEGER / BIGINT", "DECIMAL / NUMERIC", "VARCHAR(n) / TEXT", "BOOLEAN"],
        "Time & advanced",
        ["DATE / TIMESTAMP", "UUID", "JSON / JSONB", "ARRAY"],
        kicker="PostgreSQL",
    )
    d.slide("CREATE TABLE", [
        "SERIAL PRIMARY KEY · NOT NULL · UNIQUE · DEFAULT · CHECK",
    ], kicker="DDL", code="""CREATE TABLE wells (
  id SERIAL PRIMARY KEY,
  well_name VARCHAR(80) NOT NULL UNIQUE,
  field_name VARCHAR(100) NOT NULL,
  depth_m INTEGER CHECK (depth_m >= 0),
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);""", code_top=2.95, size=16, code_size=13)
    d.slide("SELECT", [
        "Choose columns · alias with AS · DISTINCT for unique values",
    ], kicker="Read", code="""SELECT * FROM wells;

SELECT well_name AS name, field_name, depth_m
FROM wells;

SELECT DISTINCT field_name FROM wells;""", code_top=3.2, size=18, code_size=14)
    d.slide("WHERE — filter rows", [
        "Comparisons, AND/OR, IN, BETWEEN, LIKE/ILIKE, IS NULL",
    ], kicker="Filter", code="""SELECT * FROM wells WHERE depth_m >= 2500 AND is_active = TRUE;
SELECT * FROM wells WHERE depth_m BETWEEN 1500 AND 3500;
SELECT * FROM wells WHERE field_name IN ('Ahvaz', 'Marun');
SELECT * FROM wells WHERE well_name LIKE 'AZ-%';
SELECT * FROM wells WHERE shut_in_date IS NULL;""", code_top=3.15, size=16, code_size=13)
    d.slide("ORDER BY · LIMIT · OFFSET", [
        "Sort results and page them",
    ], kicker="Sort & page", code="""SELECT well_name, depth_m FROM wells
ORDER BY depth_m DESC, well_name ASC;

SELECT * FROM wells
ORDER BY created_at DESC
LIMIT 10 OFFSET 20;""", code_top=3.2, size=18, code_size=14)
    d.slide("INSERT", [
        "Single row · multi-row · RETURNING to get new ids",
    ], kicker="Create", code="""INSERT INTO wells (well_name, field_name, depth_m)
VALUES ('AZ-101', 'Ahvaz', 3120);

INSERT INTO wells (well_name, field_name, depth_m) VALUES
  ('MN-12', 'Marun', 2890),
  ('GZ-7', 'Gachsaran', 2650)
RETURNING id, well_name;""", code_top=3.15, size=17, code_size=13)
    d.slide("UPDATE", [
        "Always use WHERE · RETURNING confirms the change",
    ], kicker="Modify", code="""UPDATE wells
SET depth_m = 3150, is_active = TRUE
WHERE well_name = 'AZ-101'
RETURNING *;""", code_top=3.35, size=19, code_size=14)
    d.slide("DELETE", [
        "Always scope with WHERE — otherwise every row is removed",
    ], kicker="Remove", code="""DELETE FROM wells
WHERE is_active = FALSE
RETURNING id, well_name;""", code_top=3.4, size=19, code_size=14)
    d.slide("Foreign keys", [
        "Child references parent · CASCADE vs RESTRICT on delete",
    ], kicker="Relationships", code="""CREATE TABLE pipelines (
  id SERIAL PRIMARY KEY,
  name VARCHAR(200) NOT NULL,
  diameter_inch DECIMAL(6,2) NOT NULL CHECK (diameter_inch > 0),
  field_id INTEGER NOT NULL
    REFERENCES fields(id) ON DELETE CASCADE
);""", code_top=3.25, size=17, code_size=13)
    d.slide("INNER JOIN", [
        "Only rows that match in both tables",
    ], kicker="Combine", code="""SELECT w.well_name, w.depth_m, f.name AS field
FROM wells w
INNER JOIN fields f ON w.field_id = f.id;""", code_top=3.35, size=18, code_size=14)
    d.slide("LEFT JOIN", [
        "Keep all left rows — NULL when there is no match",
    ], kicker="Combine", code="""SELECT f.name AS field, COUNT(w.id) AS well_count
FROM fields f
LEFT JOIN wells w ON f.id = w.field_id
GROUP BY f.id, f.name
ORDER BY well_count DESC;""", code_top=3.25, size=17, code_size=13)
    d.slide("Aggregates · GROUP BY · HAVING", [
        "COUNT SUM AVG MIN MAX · HAVING filters groups",
    ], kicker="Analytics", code="""SELECT f.name, COUNT(w.id) AS n, AVG(w.depth_m) AS avg_depth
FROM fields f
JOIN wells w ON f.id = w.field_id
GROUP BY f.id, f.name
HAVING COUNT(w.id) > 2
ORDER BY n DESC;""", code_top=3.2, size=17, code_size=13)
    d.slide("Subquery & CTE", [
        "Nested SELECT · WITH for readable multi-step logic",
    ], kicker="Composition", code="""SELECT well_name, depth_m FROM wells
WHERE depth_m > (SELECT AVG(depth_m) FROM wells);

WITH stats AS (
  SELECT field_id, AVG(depth_m) AS avg_depth
  FROM wells GROUP BY field_id
)
SELECT w.well_name, w.depth_m, s.avg_depth
FROM wells w JOIN stats s USING (field_id);""", code_top=3.1, size=16, code_size=12)
    d.slide("Transactions & indexes", [
        "BEGIN / COMMIT / ROLLBACK · index hot WHERE and JOIN columns",
    ], kicker="Safety & speed", code="""BEGIN;
UPDATE inventory SET qty = qty - 10 WHERE sku = 'VALVE-4';
UPDATE inventory SET qty = qty + 10 WHERE sku = 'VALVE-4-SPARE';
COMMIT;

CREATE INDEX idx_wells_field ON wells(field_id);""", code_top=3.25, size=16, code_size=13)

    d.section("03", "PostGIS", "Spatial SQL for NISOC assets")
    d.slide("What PostGIS adds", [
        "Geometry types: Point, LineString, Polygon",
        "Spatial functions: distance, within, buffer, intersects",
        "GiST indexes · SRID 4326 (GPS) / 3857 (web maps)",
        "WKT order: POINT(longitude latitude)",
    ], kicker="Extension", size=18)
    d.slide("Spatial table + GiST", [
        "Declare geometry type and SRID · always index it",
    ], kicker="DDL", code="""CREATE TABLE wells (
  id SERIAL PRIMARY KEY,
  name VARCHAR(200) NOT NULL,
  geom GEOMETRY(POINT, 4326)
);
CREATE INDEX idx_wells_geom ON wells USING GIST (geom);

INSERT INTO wells (name, geom) VALUES
  ('AZ-101', ST_SetSRID(ST_MakePoint(48.68, 31.32), 4326));""", code_top=3.05, size=16, code_size=12)
    d.slide("Distance & nearby", [
        "geography for meters · ST_DWithin for radius · order by distance",
    ], kicker="Location", code="""SELECT name,
  ST_Distance(geom::geography,
    ST_SetSRID(ST_MakePoint(48.70, 31.33), 4326)::geography) AS m
FROM wells
WHERE ST_DWithin(
  geom::geography,
  ST_SetSRID(ST_MakePoint(48.70, 31.33), 4326)::geography, 2000)
ORDER BY m;""", code_top=3.1, size=16, code_size=12)
    d.slide("Within & buffer", [
        "Point-in-polygon · safety radius around an incident",
    ], kicker="Containment", code="""SELECT w.name, z.zone_name
FROM wells w
JOIN hse_zones z ON ST_Within(w.geom, z.geom);

SELECT ST_Buffer(
  ST_SetSRID(ST_MakePoint(48.70, 31.33), 4326)::geography,
  500)::geometry AS safety_500m;""", code_top=3.15, size=16, code_size=12)

    d.section("04", "Geobox & Inquiry", "executeQuery and the Inquiry tool SQL")
    d.slide("executeQuery — the contract", [
        "Run parameterized SQL against Geobox layers/tables",
        "Required: sql + params[]",
        "Param name = relation name in SQL (FROM layer)",
    ], kicker="Geobox API", code="""{
  "sql": "SELECT COUNT(*) AS n FROM layer",
  "params": [
    { "name": "layer", "type": "Layer", "value": "<layer-uuid>" }
  ],
  "result_type": "data",
  "f": "json",
  "skip_geometry": true
}""", code_top=3.25, size=16, code_size=13)
    d.slide("Param types", [
        "Layer / Table — bind a Geobox resource as a relation",
        "Attribute — bind a dynamic column name",
        "Float / Integer / Text / Boolean — scalar values",
    ], kicker="params[]", size=19)
    d.slide("Simple executeQuery example", [
        "Stats and filters use the same API",
    ], kicker="Pattern", code="""await geobox.executeQuery({
  params: [{ name: 'layer', type: 'Layer', value: layerUuid }],
  sql: `SELECT MIN(depth_m) AS min_val, MAX(depth_m) AS max_val
        FROM layer WHERE depth_m IS NOT NULL`,
  result_type: 'data',
  f: 'json',
});""", code_top=3.2, size=17, code_size=13)
    d.slide("What the Inquiry tool does", [
        "User picks one or more map layers to query",
        "User draws or selects an AOI (point / polygon / …)",
        "Point AOI requires a search radius (buffer in meters)",
        "Returns source features that touch the AOI — original geometry kept",
    ], kicker="Inquiry", size=18)
    d.slide("Inquiry flow", [
        "1. Create a temporary AOI layer from the drawn geometry",
        "2. Optional: buffer the AOI when radius > 0 (points always)",
        "3. For each selected layer → run Inquiry SQL via executeQuery",
        "4. Save matching features as a result layer (saveQueryAsLayer)",
    ], kicker="Runtime", size=18)
    d.slide("Inquiry — core SQL", [
        "Spatial join: keep features from layer that INTERSECT the AOI",
        "SELECT layer.geom explicitly so geometry is preserved",
    ], kicker="The query", code="""SELECT layer.geom, layer.*
FROM layer
JOIN intersect
  ON INTERSECTS(layer.geom, intersect.geom);""", code_top=3.35, size=17, code_size=15)
    d.slide("Inquiry — executeQuery payload", [
        "layer = target features · intersect = AOI (or buffered AOI)",
    ], kicker="Params", code="""{
  "sql": "SELECT layer.geom, layer.*\\nFROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)",
  "params": [
    { "name": "layer", "type": "Layer", "value": "<features-uuid>" },
    { "name": "intersect", "type": "Layer", "value": "<aoi-uuid>" }
  ],
  "geom_name": "geom",
  "skip_geometry": true,
  "return_count": false
}""", code_top=3.1, size=15, code_size=12)
    d.slide("Optional AOI buffer (for points)", [
        "Point inquiry requires radius > 0",
        "Buffer builds a polygon AOI, then Inquiry SQL runs on that",
    ], kicker="Before the join", code="""-- Buffer the AOI layer (distance in meters)
SELECT layer.*,
  (ST_Buffer((ST_Transform(geom, 4326))::geography, distance))::geometry
FROM layer;

-- params: layer = AOI uuid, distance = Float (e.g. 500)""", code_top=3.25, size=16, code_size=13)
    d.slide("Why this SQL (not ST_Intersection)?", [
        "Inquiry wants the original features (points stay points)",
        "ST_Intersection would clip geometry to the AOI shape",
        "INTERSECTS only tests overlap — then return layer.geom",
        "Result layer type matches the source layer type",
    ], kicker="Design choice", size=18)
    d.slide("Lesson SQL → Inquiry SQL", [
        "Hard-coded tables become Layer params",
    ], kicker="Bridge", code="""-- Lesson style
SELECT w.* FROM wells w
JOIN zones z ON ST_Intersects(w.geom, z.geom);

-- Inquiry / Geobox style
SELECT layer.geom, layer.*
FROM layer
JOIN intersect ON INTERSECTS(layer.geom, intersect.geom);
-- params: layer + intersect (both type Layer)""", code_top=3.15, size=15, code_size=13)


def content_fa(d: ThemeDeck):
    d.section("۰۱", "راه‌اندازی Docker", "پایگاه داده آزمایشگاهی NISOC را بالا بیاورید")
    d.slide("چرا Docker برای آموزش NISOC؟", [
        "نسخه یکسان Postgres + PostGIS برای همه مهندسان",
        "بدون تداخل نصب محلی روی دستگاه‌های مختلف",
        "با یک دستور محیط تمرین را ریست کنید",
    ], kicker="محیط", size=19)
    d.slide("شروع پایگاه داده", [
        "تصویر: postgis/postgis:15-3.3",
        "DB: geodb · کاربر geouser · رمز geopass · پورت 5432",
    ], kicker="docker compose", code="""docker compose up -d
docker compose ps

# Connection
# host: localhost  port: 5432
# database: geodb  user: geouser  password: geopass""", code_top=3.35, size=16, code_size=14)
    d.slide("اتصال با psql", [
        "شل داخل کانتینر را باز کنید و PostGIS را بررسی کنید",
    ], kicker="بررسی", code="""docker exec -it geo-postgres psql -U geouser -d geodb

SELECT version();
SELECT PostGIS_Version();
\\dt
\\q""", code_top=3.2, size=17, code_size=14)

    d.section("۰۲", "جعبه ابزار SQL", "هر اسلاید یک ایده — مثال‌های نفت و گاز")
    d.cards2(
        "انواع داده رایج",
        "عدد و متن",
        ["INTEGER / BIGINT", "DECIMAL / NUMERIC", "VARCHAR(n) / TEXT", "BOOLEAN"],
        "زمان و پیشرفته",
        ["DATE / TIMESTAMP", "UUID", "JSON / JSONB", "ARRAY"],
        kicker="PostgreSQL",
    )
    d.slide("CREATE TABLE", [
        "SERIAL PRIMARY KEY · NOT NULL · UNIQUE · DEFAULT · CHECK",
    ], kicker="DDL", code="""CREATE TABLE wells (
  id SERIAL PRIMARY KEY,
  well_name VARCHAR(80) NOT NULL UNIQUE,
  field_name VARCHAR(100) NOT NULL,
  depth_m INTEGER CHECK (depth_m >= 0),
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);""", code_top=2.95, size=15, code_size=13)
    d.slide("SELECT", [
        "انتخاب ستون · AS برای نام مستعار · DISTINCT برای یکتا",
    ], kicker="خواندن", code="""SELECT * FROM wells;

SELECT well_name AS name, field_name, depth_m
FROM wells;

SELECT DISTINCT field_name FROM wells;""", code_top=3.2, size=17, code_size=14)
    d.slide("WHERE — فیلتر سطرها", [
        "مقایسه، AND/OR، IN، BETWEEN، LIKE/ILIKE، IS NULL",
    ], kicker="فیلتر", code="""SELECT * FROM wells WHERE depth_m >= 2500 AND is_active = TRUE;
SELECT * FROM wells WHERE depth_m BETWEEN 1500 AND 3500;
SELECT * FROM wells WHERE field_name IN ('Ahvaz', 'Marun');
SELECT * FROM wells WHERE well_name LIKE 'AZ-%';
SELECT * FROM wells WHERE shut_in_date IS NULL;""", code_top=3.15, size=15, code_size=13)
    d.slide("ORDER BY · LIMIT · OFFSET", [
        "مرتب‌سازی و صفحه‌بندی نتایج",
    ], kicker="مرتب و صفحه", code="""SELECT well_name, depth_m FROM wells
ORDER BY depth_m DESC, well_name ASC;

SELECT * FROM wells
ORDER BY created_at DESC
LIMIT 10 OFFSET 20;""", code_top=3.2, size=17, code_size=14)
    d.slide("INSERT", [
        "یک سطر · چند سطر · RETURNING برای گرفتن شناسه جدید",
    ], kicker="ایجاد", code="""INSERT INTO wells (well_name, field_name, depth_m)
VALUES ('AZ-101', 'Ahvaz', 3120);

INSERT INTO wells (well_name, field_name, depth_m) VALUES
  ('MN-12', 'Marun', 2890),
  ('GZ-7', 'Gachsaran', 2650)
RETURNING id, well_name;""", code_top=3.15, size=16, code_size=13)
    d.slide("UPDATE", [
        "همیشه WHERE بگذارید · RETURNING تغییر را تأیید می‌کند",
    ], kicker="ویرایش", code="""UPDATE wells
SET depth_m = 3150, is_active = TRUE
WHERE well_name = 'AZ-101'
RETURNING *;""", code_top=3.35, size=18, code_size=14)
    d.slide("DELETE", [
        "همیشه با WHERE محدود کنید — وگرنه همه سطرها حذف می‌شوند",
    ], kicker="حذف", code="""DELETE FROM wells
WHERE is_active = FALSE
RETURNING id, well_name;""", code_top=3.4, size=18, code_size=14)
    d.slide("کلید خارجی", [
        "فرزند به والد ارجاع می‌دهد · CASCADE در برابر RESTRICT",
    ], kicker="روابط", code="""CREATE TABLE pipelines (
  id SERIAL PRIMARY KEY,
  name VARCHAR(200) NOT NULL,
  diameter_inch DECIMAL(6,2) NOT NULL CHECK (diameter_inch > 0),
  field_id INTEGER NOT NULL
    REFERENCES fields(id) ON DELETE CASCADE
);""", code_top=3.25, size=16, code_size=13)
    d.slide("INNER JOIN", [
        "فقط سطرهایی که در هر دو جدول جور می‌شوند",
    ], kicker="ترکیب", code="""SELECT w.well_name, w.depth_m, f.name AS field
FROM wells w
INNER JOIN fields f ON w.field_id = f.id;""", code_top=3.35, size=17, code_size=14)
    d.slide("LEFT JOIN", [
        "همه سطرهای چپ حفظ می‌شوند — در نبود تطبیق: NULL",
    ], kicker="ترکیب", code="""SELECT f.name AS field, COUNT(w.id) AS well_count
FROM fields f
LEFT JOIN wells w ON f.id = w.field_id
GROUP BY f.id, f.name
ORDER BY well_count DESC;""", code_top=3.25, size=16, code_size=13)
    d.slide("تجمیع · GROUP BY · HAVING", [
        "COUNT SUM AVG MIN MAX · HAVING گروه‌ها را فیلتر می‌کند",
    ], kicker="تحلیل", code="""SELECT f.name, COUNT(w.id) AS n, AVG(w.depth_m) AS avg_depth
FROM fields f
JOIN wells w ON f.id = w.field_id
GROUP BY f.id, f.name
HAVING COUNT(w.id) > 2
ORDER BY n DESC;""", code_top=3.2, size=16, code_size=13)
    d.slide("زیرپرسش و CTE", [
        "SELECT تو در تو · WITH برای منطق چندمرحله‌ای خوانا",
    ], kicker="ترکیب منطقی", code="""SELECT well_name, depth_m FROM wells
WHERE depth_m > (SELECT AVG(depth_m) FROM wells);

WITH stats AS (
  SELECT field_id, AVG(depth_m) AS avg_depth
  FROM wells GROUP BY field_id
)
SELECT w.well_name, w.depth_m, s.avg_depth
FROM wells w JOIN stats s USING (field_id);""", code_top=3.1, size=15, code_size=12)
    d.slide("تراکنش و ایندکس", [
        "BEGIN / COMMIT / ROLLBACK · ایندکس روی WHERE و JOIN پرتکرار",
    ], kicker="ایمنی و سرعت", code="""BEGIN;
UPDATE inventory SET qty = qty - 10 WHERE sku = 'VALVE-4';
UPDATE inventory SET qty = qty + 10 WHERE sku = 'VALVE-4-SPARE';
COMMIT;

CREATE INDEX idx_wells_field ON wells(field_id);""", code_top=3.25, size=15, code_size=13)

    d.section("۰۳", "PostGIS", "SQL مکانی برای دارایی‌های NISOC")
    d.slide("PostGIS چه اضافه می‌کند؟", [
        "انواع هندسه: Point، LineString، Polygon",
        "توابع مکانی: فاصله، داخل، بافر، تقاطع",
        "ایندکس GiST · SRID 4326 / 3857",
        "ترتیب WKT: POINT(طول جغرافیایی عرض جغرافیایی)",
    ], kicker="افزونه", size=17)
    d.slide("جدول مکانی + GiST", [
        "نوع هندسه و SRID را اعلام کنید · همیشه ایندکس بزنید",
    ], kicker="DDL", code="""CREATE TABLE wells (
  id SERIAL PRIMARY KEY,
  name VARCHAR(200) NOT NULL,
  geom GEOMETRY(POINT, 4326)
);
CREATE INDEX idx_wells_geom ON wells USING GIST (geom);

INSERT INTO wells (name, geom) VALUES
  ('AZ-101', ST_SetSRID(ST_MakePoint(48.68, 31.32), 4326));""", code_top=3.05, size=15, code_size=12)
    d.slide("فاصله و نزدیک‌ترین‌ها", [
        "geography برای متر · ST_DWithin برای شعاع · مرتب‌سازی با فاصله",
    ], kicker="موقعیت", code="""SELECT name,
  ST_Distance(geom::geography,
    ST_SetSRID(ST_MakePoint(48.70, 31.33), 4326)::geography) AS m
FROM wells
WHERE ST_DWithin(
  geom::geography,
  ST_SetSRID(ST_MakePoint(48.70, 31.33), 4326)::geography, 2000)
ORDER BY m;""", code_top=3.1, size=15, code_size=12)
    d.slide("داخل محدوده و بافر", [
        "نقطه داخل چندضلعی · شعاع ایمنی دور حادثه",
    ], kicker="شمول", code="""SELECT w.name, z.zone_name
FROM wells w
JOIN hse_zones z ON ST_Within(w.geom, z.geom);

SELECT ST_Buffer(
  ST_SetSRID(ST_MakePoint(48.70, 31.33), 4326)::geography,
  500)::geometry AS safety_500m;""", code_top=3.15, size=15, code_size=12)

    d.section("۰۴", "Geobox و استعلام", "executeQuery و SQL ابزار Inquiry")
    d.slide("قرارداد executeQuery", [
        "اجرای SQL پارامتری روی لایه‌ها/جداول Geobox",
        "الزامی: sql + params[]",
        "نام پارامتر = نام رابطه در SQL (FROM layer)",
    ], kicker="API Geobox", code="""{
  "sql": "SELECT COUNT(*) AS n FROM layer",
  "params": [
    { "name": "layer", "type": "Layer", "value": "<layer-uuid>" }
  ],
  "result_type": "data",
  "f": "json",
  "skip_geometry": true
}""", code_top=3.25, size=15, code_size=13)
    d.slide("انواع پارامتر", [
        "Layer / Table — اتصال منبع Geobox به عنوان رابطه",
        "Attribute — نام ستون پویا",
        "Float / Integer / Text / Boolean — مقادیر اسکالر",
    ], kicker="params[]", size=18)
    d.slide("مثال ساده executeQuery", [
        "آمار و فیلتر از همان API استفاده می‌کنند",
    ], kicker="الگو", code="""await geobox.executeQuery({
  params: [{ name: 'layer', type: 'Layer', value: layerUuid }],
  sql: `SELECT MIN(depth_m) AS min_val, MAX(depth_m) AS max_val
        FROM layer WHERE depth_m IS NOT NULL`,
  result_type: 'data',
  f: 'json',
});""", code_top=3.2, size=16, code_size=13)
    d.slide("ابزار استعلام چه می‌کند؟", [
        "کاربر یک یا چند لایه نقشه را انتخاب می‌کند",
        "AOI رسم یا انتخاب می‌شود (نقطه / چندضلعی / …)",
        "AOI نقطه‌ای به شعاع جستجو نیاز دارد (بافر متری)",
        "عوارض اصلی که AOI را لمس می‌کنند برمی‌گردند — هندسه حفظ می‌شود",
    ], kicker="استعلام", size=17)
    d.slide("جریان استعلام", [
        "۱. ساخت لایه موقت AOI از هندسه رسم‌شده",
        "۲. در صورت نیاز بافر AOI وقتی شعاع > 0 (برای نقطه همیشه)",
        "۳. برای هر لایه انتخاب‌شده → SQL استعلام با executeQuery",
        "۴. ذخیره عوارض مطابق به‌عنوان لایه نتیجه",
    ], kicker="زمان اجرا", size=17)
    d.slide("SQL هسته استعلام", [
        "JOIN مکانی: عوارضی از layer که با AOI تقاطع دارند",
        "SELECT layer.geom صریح تا هندسه حفظ شود",
    ], kicker="پرسش کلیدی", code="""SELECT layer.geom, layer.*
FROM layer
JOIN intersect
  ON INTERSECTS(layer.geom, intersect.geom);""", code_top=3.35, size=16, code_size=15)
    d.slide("بار executeQuery برای استعلام", [
        "layer = عوارض هدف · intersect = AOI (یا AOI بافرشده)",
    ], kicker="پارامترها", code="""{
  "sql": "SELECT layer.geom, layer.*\\nFROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)",
  "params": [
    { "name": "layer", "type": "Layer", "value": "<features-uuid>" },
    { "name": "intersect", "type": "Layer", "value": "<aoi-uuid>" }
  ],
  "geom_name": "geom",
  "skip_geometry": true,
  "return_count": false
}""", code_top=3.1, size=14, code_size=12)
    d.slide("بافر اختیاری AOI (برای نقطه)", [
        "استعلام نقطه‌ای به شعاع > 0 نیاز دارد",
        "بافر AOI چندضلعی می‌سازد؛ سپس SQL استعلام روی آن اجرا می‌شود",
    ], kicker="قبل از JOIN", code="""-- Buffer the AOI layer (distance in meters)
SELECT layer.*,
  (ST_Buffer((ST_Transform(geom, 4326))::geography, distance))::geometry
FROM layer;

-- params: layer = AOI uuid, distance = Float (e.g. 500)""", code_top=3.25, size=15, code_size=13)
    d.slide("چرا این SQL (نه ST_Intersection)؟", [
        "استعلام عوارض اصلی را می‌خواهد (نقطه، نقطه بماند)",
        "ST_Intersection هندسه را به شکل AOI می‌بُرد",
        "INTERSECTS فقط هم‌پوشانی را می‌سنجد — سپس layer.geom",
        "نوع لایه نتیجه با لایه مبدأ یکی است",
    ], kicker="انتخاب طراحی", size=17)
    d.slide("از SQL درس به SQL استعلام", [
        "جداول ثابت به پارامترهای Layer تبدیل می‌شوند",
    ], kicker="پل ارتباطی", code="""-- Lesson style
SELECT w.* FROM wells w
JOIN zones z ON ST_Intersects(w.geom, z.geom);

-- Inquiry / Geobox style
SELECT layer.geom, layer.*
FROM layer
JOIN intersect ON INTERSECTS(layer.geom, intersect.geom);
-- params: layer + intersect (both type Layer)""", code_top=3.15, size=14, code_size=13)


def build():
    for lang, path, content in (
        ("en", r"d:\geo\presentations\NISOC-SQL-PostgreSQL-EN.pptx", content_en),
        ("fa", r"d:\geo\presentations\NISOC-SQL-PostgreSQL.pptx", content_fa),
    ):
        d = ThemeDeck(lang)
        d.title_slide()
        d.agenda()
        content(d)
        d.closing()
        d.finish(path)


if __name__ == "__main__":
    build()
