# -*- coding: utf-8 -*-
"""Clean English deck — PostgreSQL / SQL / PostGIS / Geobox + Inquiry."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

INK = RGBColor(0x0B, 0x1F, 0x33)
SLATE = RGBColor(0x14, 0x32, 0x4A)
TEAL = RGBColor(0x0D, 0x94, 0x88)
TEAL_SOFT = RGBColor(0xCC, 0xF0, 0xEC)
ACCENT = RGBColor(0xF0, 0x8C, 0x3A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
OFF = RGBColor(0xF4, 0xF7, 0xF9)
CARD = RGBColor(0xFF, 0xFF, 0xFF)
DARK = RGBColor(0x1A, 0x2B, 0x3C)
MUTED = RGBColor(0x5B, 0x6B, 0x7C)
LINE = RGBColor(0xD7, 0xE0, 0xE8)
CODE_BG = RGBColor(0x12, 0x24, 0x38)
CODE_FG = RGBColor(0xE6, 0xED, 0xF3)

FONT_TITLE = "Georgia"
FONT_BODY = "Calibri"
FONT_CODE = "Consolas"
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
TOTAL = 1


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
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    fill(sh, color)
    spTree = slide.shapes._spTree
    el = sh._element
    spTree.remove(el)
    spTree.insert(2, el)


def left_rail(slide, color=TEAL):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.14), SLIDE_H)
    fill(sh, color)


def footer(slide, page):
    rule = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(6.95), Inches(11.9), Inches(0.015)
    )
    fill(rule, LINE)
    box = slide.shapes.add_textbox(Inches(0.7), Inches(7.05), Inches(9.5), Inches(0.3))
    p = box.text_frame.paragraphs[0]
    run(p, "PostgreSQL · SQL · PostGIS · Geobox", size=11, color=MUTED)
    num = slide.shapes.add_textbox(Inches(11.2), Inches(7.05), Inches(1.5), Inches(0.3))
    p = num.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    run(p, f"{page}  /  {TOTAL}", size=11, color=MUTED)


def heading(slide, title, kicker=None):
    if kicker:
        kb = slide.shapes.add_textbox(Inches(0.7), Inches(0.28), Inches(11.5), Inches(0.32))
        p = kb.text_frame.paragraphs[0]
        run(p, kicker.upper(), size=12, bold=True, color=TEAL)
    box = slide.shapes.add_textbox(Inches(0.7), Inches(0.55), Inches(11.8), Inches(0.65))
    p = box.text_frame.paragraphs[0]
    run(p, title, size=30, bold=True, color=INK, font=FONT_TITLE)
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.2), Inches(0.7), Inches(0.07)
    )
    fill(bar, ACCENT)


def bullets(slide, items, left=0.7, top=1.45, width=11.8, height=4.8, size=19):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(11)
        text = item["text"] if isinstance(item, dict) else item
        bold = item.get("bold", False) if isinstance(item, dict) else False
        color = item.get("color", DARK) if isinstance(item, dict) else DARK
        run(p, "●   " + text, size=size, bold=bold, color=color)


def code_block(slide, code, left=0.7, top=3.85, width=11.9, height=2.65, size=13):
    sh = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    sh.adjustments[0] = 0.06
    fill(sh, CODE_BG)
    accent = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.08), Inches(height)
    )
    fill(accent, TEAL)
    box = slide.shapes.add_textbox(
        Inches(left + 0.28), Inches(top + 0.15), Inches(width - 0.45), Inches(height - 0.26)
    )
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(code.strip("\n").split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(1)
        run(p, line, size=size, color=CODE_FG, font=FONT_CODE)


def card(slide, x, y, w, h, title, body, number=None):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.08
    fill(sh, CARD)
    sh.line.fill.solid()
    sh.line.color.rgb = LINE
    sh.line.width = Pt(1)
    top = y + 0.2
    if number is not None:
        nb = slide.shapes.add_textbox(Inches(x + 0.25), Inches(top), Inches(w - 0.4), Inches(0.3))
        p = nb.text_frame.paragraphs[0]
        run(p, f"{number:02d}", size=13, bold=True, color=TEAL)
        top += 0.28
    tb = slide.shapes.add_textbox(Inches(x + 0.25), Inches(top), Inches(w - 0.45), Inches(0.36))
    p = tb.text_frame.paragraphs[0]
    run(p, title, size=16, bold=True, color=INK, font=FONT_TITLE)
    bb = slide.shapes.add_textbox(
        Inches(x + 0.25), Inches(top + 0.36), Inches(w - 0.45), Inches(h - (top - y) - 0.52)
    )
    tf = bb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run(p, body, size=13, color=MUTED)


def pill(slide, x, y, w, text):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.36))
    sh.adjustments[0] = 0.5
    fill(sh, TEAL_SOFT)
    box = slide.shapes.add_textbox(Inches(x), Inches(y + 0.04), Inches(w), Inches(0.28))
    p = box.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run(p, text, size=12, bold=True, color=TEAL)


class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = SLIDE_W
        self.prs.slide_height = SLIDE_H
        self.page = 0
        self._pending = []

    def _next(self):
        self.page += 1
        return self.page

    def title(self):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._next()
        bg(slide, INK)
        panel = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.2), 0, Inches(4.14), SLIDE_H)
        fill(panel, SLATE)
        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.2), 0, Inches(0.1), SLIDE_H)
        fill(stripe, TEAL)
        pill(slide, 0.7, 1.6, 2.3, "WORKSHOP")
        box = slide.shapes.add_textbox(Inches(0.7), Inches(2.2), Inches(8.0), Inches(2.5))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, "PostgreSQL, SQL,\nPostGIS & Geobox", size=40, bold=True, color=WHITE, font=FONT_TITLE)
        p2 = tf.add_paragraph()
        p2.space_before = Pt(14)
        run(p2, "From Docker setup to Inquiry spatial SQL.", size=18, color=RGBColor(0xA8, 0xC0, 0xD0))
        side = slide.shapes.add_textbox(Inches(9.6), Inches(2.4), Inches(3.3), Inches(3.4))
        tf = side.text_frame
        for i, t in enumerate(["Docker", "SQL toolkit", "PostGIS", "Geobox Inquiry"]):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(16)
            run(p, f"0{i+1}   {t}", size=15, color=WHITE)

    def section(self, num, title, blurb):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._next()
        bg(slide, SLATE)
        left_rail(slide, TEAL)
        nbox = slide.shapes.add_textbox(Inches(0.9), Inches(2.1), Inches(11), Inches(0.45))
        p = nbox.text_frame.paragraphs[0]
        run(p, f"PART  {num}", size=14, bold=True, color=TEAL)
        tbox = slide.shapes.add_textbox(Inches(0.9), Inches(2.6), Inches(11), Inches(1.1))
        p = tbox.text_frame.paragraphs[0]
        run(p, title, size=40, bold=True, color=WHITE, font=FONT_TITLE)
        bbox = slide.shapes.add_textbox(Inches(0.9), Inches(3.95), Inches(10), Inches(0.7))
        p = bbox.text_frame.paragraphs[0]
        run(p, blurb, size=18, color=RGBColor(0xB5, 0xCB, 0xD8))

    def slide(self, title, items, kicker=None, code=None, code_top=3.8, size=19, code_size=13):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._next()
        bg(slide, OFF)
        left_rail(slide)
        heading(slide, title, kicker)
        if code:
            bullets(slide, items, top=1.4, height=max(0.7, code_top - 1.5), size=size)
            code_block(slide, code, top=code_top, height=6.85 - code_top, size=code_size)
        else:
            bullets(slide, items, size=size)
        self._pending.append((slide, page))

    def cards2(self, title, left_title, left_items, right_title, right_items, kicker=None):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._next()
        bg(slide, OFF)
        left_rail(slide)
        heading(slide, title, kicker)
        for x, t, items in ((0.7, left_title, left_items), (6.8, right_title, right_items)):
            sh = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.5), Inches(5.8), Inches(5.05)
            )
            sh.adjustments[0] = 0.05
            fill(sh, CARD)
            sh.line.color.rgb = LINE
            sh.line.width = Pt(1)
            lt = slide.shapes.add_textbox(Inches(x + 0.3), Inches(1.75), Inches(5.2), Inches(0.4))
            p = lt.text_frame.paragraphs[0]
            run(p, t, size=17, bold=True, color=TEAL, font=FONT_TITLE)
            bullets(slide, items, left=x + 0.3, top=2.3, width=5.2, height=3.9, size=16)
        self._pending.append((slide, page))

    def agenda(self):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._next()
        bg(slide, OFF)
        left_rail(slide)
        heading(slide, "Agenda", "Today")
        items = [
            (1, "Docker setup", "Start PostgreSQL + PostGIS"),
            (2, "SQL toolkit", "SELECT, CRUD, joins, aggregates"),
            (3, "PostGIS", "Distance, nearby, containment"),
            (4, "Geobox Inquiry", "executeQuery + Inquiry SQL"),
        ]
        pos = [(0.7, 1.5), (6.8, 1.5), (0.7, 4.15), (6.8, 4.15)]
        for (n, t, b), (x, y) in zip(items, pos):
            card(slide, x, y, 5.8, 2.3, t, b, number=n)
        self._pending.append((slide, page))

    def closing(self):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._next()
        bg(slide, INK)
        left_rail(slide, TEAL)
        box = slide.shapes.add_textbox(Inches(0.9), Inches(1.8), Inches(11.2), Inches(4.5))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, "Takeaways", size=36, bold=True, color=WHITE, font=FONT_TITLE)
        for line in [
            "",
            "Docker gives a repeatable Postgres + PostGIS lab",
            "SQL: filter, write, join, aggregate with clear statements",
            "PostGIS answers where / near / inside questions",
            "Inquiry = INTERSECTS join via executeQuery — keep layer.geom",
            "",
            "Questions?",
        ]:
            p2 = tf.add_paragraph()
            p2.space_after = Pt(6)
            color = ACCENT if line == "Questions?" else RGBColor(0xB8, 0xCB, 0xD8)
            size = 22 if line == "Questions?" else 17
            run(p2, line, size=size, bold=(line == "Questions?"), color=color)

    def finish(self, path):
        global TOTAL
        TOTAL = self.page
        for slide, page in self._pending:
            footer(slide, page)
        self.prs.save(path)
        print(path)
        print(f"slides: {TOTAL}")


def build():
    d = Deck()
    d.title()
    d.agenda()

    # ---- Docker (tight) ----
    d.section("01", "Docker setup", "Get the database running")

    d.slide("Why Docker?", [
        "Same Postgres + PostGIS version for everyone",
        "No local install conflicts",
        "Reset the lab with one command",
    ], kicker="Environment", size=21)

    d.slide("Start the database", [
        "Image: postgis/postgis:15-3.3",
        "DB geodb · user geouser · password geopass · port 5432",
    ], kicker="docker compose", code="""docker compose up -d
docker compose ps

# Connection
# host: localhost  port: 5432
# database: geodb  user: geouser  password: geopass""", code_top=3.35, size=18, code_size=14)

    d.slide("Connect with psql", [
        "Open a shell inside the container and verify PostGIS",
    ], kicker="Check", code="""docker exec -it geo-postgres psql -U geouser -d geodb

SELECT version();
SELECT PostGIS_Version();
\\dt
\\q""", code_top=3.2, size=19, code_size=14)

    # ---- SQL ----
    d.section("02", "SQL toolkit", "One clear idea per slide")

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
    ], kicker="DDL", code="""CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  username VARCHAR(50) NOT NULL UNIQUE,
  email VARCHAR(100) NOT NULL UNIQUE,
  age INTEGER CHECK (age >= 0),
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);""", code_top=2.95, size=17, code_size=13)

    d.slide("SELECT", [
        "Choose columns · alias with AS · DISTINCT for unique values",
    ], kicker="Read", code="""SELECT * FROM users;

SELECT username AS user_name, email, age
FROM users;

SELECT DISTINCT city FROM customers;""", code_top=3.2, size=19, code_size=14)

    d.slide("WHERE — filter rows", [
        "Comparisons, AND/OR, IN, BETWEEN, LIKE/ILIKE, IS NULL",
    ], kicker="Filter", code="""SELECT * FROM users WHERE age >= 30 AND is_active = TRUE;
SELECT * FROM users WHERE age BETWEEN 25 AND 40;
SELECT * FROM users WHERE username IN ('john_doe', 'jane_smith');
SELECT * FROM users WHERE email LIKE '%@example.com';
SELECT * FROM users WHERE phone IS NULL;""", code_top=3.15, size=17, code_size=13)

    d.slide("ORDER BY · LIMIT · OFFSET", [
        "Sort results and page them",
    ], kicker="Sort & page", code="""SELECT username, age FROM users
ORDER BY age DESC, username ASC;

SELECT * FROM users
ORDER BY created_at DESC
LIMIT 10 OFFSET 20;""", code_top=3.2, size=19, code_size=14)

    d.slide("INSERT", [
        "Single row · multi-row · RETURNING to get new ids",
    ], kicker="Create", code="""INSERT INTO users (username, email, age)
VALUES ('john_doe', 'john@example.com', 30);

INSERT INTO users (username, email, age) VALUES
  ('jane_smith', 'jane@example.com', 28),
  ('bob_wilson', 'bob@example.com', 35)
RETURNING id, username;""", code_top=3.15, size=18, code_size=13)

    d.slide("UPDATE", [
        "Always use WHERE · RETURNING confirms the change",
    ], kicker="Modify", code="""UPDATE users
SET age = 31, is_active = TRUE
WHERE username = 'john_doe'
RETURNING *;""", code_top=3.35, size=20, code_size=14)

    d.slide("DELETE", [
        "Always scope with WHERE — otherwise every row is removed",
    ], kicker="Remove", code="""DELETE FROM users
WHERE is_active = FALSE
RETURNING id, username;""", code_top=3.4, size=20, code_size=14)

    d.slide("Foreign keys", [
        "Child references parent · CASCADE vs RESTRICT on delete",
    ], kicker="Relationships", code="""CREATE TABLE products (
  id SERIAL PRIMARY KEY,
  name VARCHAR(200) NOT NULL,
  price DECIMAL(10,2) NOT NULL CHECK (price >= 0),
  category_id INTEGER NOT NULL
    REFERENCES categories(id) ON DELETE CASCADE
);""", code_top=3.25, size=18, code_size=13)

    d.slide("INNER JOIN", [
        "Only rows that match in both tables",
    ], kicker="Combine", code="""SELECT p.name AS product, p.price, c.name AS category
FROM products p
INNER JOIN categories c ON p.category_id = c.id;""", code_top=3.35, size=19, code_size=14)

    d.slide("LEFT JOIN", [
        "Keep all left rows — NULL when there is no match",
    ], kicker="Combine", code="""SELECT c.name AS category, COUNT(p.id) AS product_count
FROM categories c
LEFT JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name
ORDER BY product_count DESC;""", code_top=3.25, size=18, code_size=13)

    d.slide("Aggregates · GROUP BY · HAVING", [
        "COUNT SUM AVG MIN MAX · HAVING filters groups",
    ], kicker="Analytics", code="""SELECT c.name, COUNT(p.id) AS n, AVG(p.price) AS avg_price
FROM categories c
JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name
HAVING COUNT(p.id) > 2
ORDER BY n DESC;""", code_top=3.2, size=18, code_size=13)

    d.slide("Subquery & CTE", [
        "Nested SELECT · WITH for readable multi-step logic",
    ], kicker="Composition", code="""SELECT name, price FROM products
WHERE price > (SELECT AVG(price) FROM products);

WITH stats AS (
  SELECT category_id, AVG(price) AS avg_price
  FROM products GROUP BY category_id
)
SELECT p.name, p.price, s.avg_price
FROM products p JOIN stats s USING (category_id);""", code_top=3.1, size=17, code_size=12)

    d.slide("Transactions & indexes", [
        "BEGIN / COMMIT / ROLLBACK · index hot WHERE and JOIN columns",
    ], kicker="Safety & speed", code="""BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;

CREATE INDEX idx_products_category ON products(category_id);""", code_top=3.25, size=17, code_size=13)

    # ---- PostGIS ----
    d.section("03", "PostGIS", "Spatial SQL essentials")

    d.slide("What PostGIS adds", [
        "Geometry types: Point, LineString, Polygon",
        "Spatial functions: distance, within, buffer, intersects",
        "GiST indexes · SRID 4326 (GPS) / 3857 (web maps)",
        "WKT order: POINT(longitude latitude)",
    ], kicker="Extension", size=19)

    d.slide("Spatial table + GiST", [
        "Declare geometry type and SRID · always index it",
    ], kicker="DDL", code="""CREATE TABLE locations (
  id SERIAL PRIMARY KEY,
  name VARCHAR(200) NOT NULL,
  location GEOMETRY(POINT, 4326)
);
CREATE INDEX idx_locations_geom ON locations USING GIST (location);

INSERT INTO locations (name, location) VALUES
  ('Empire State', ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326));""", code_top=3.05, size=17, code_size=12)

    d.slide("Distance & nearby", [
        "geography for meters · ST_DWithin for radius · <-> for KNN",
    ], kicker="Location", code="""SELECT name,
  ST_Distance(location::geography,
    ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography) AS m
FROM restaurants
WHERE ST_DWithin(
  location::geography,
  ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography, 500)
ORDER BY m;""", code_top=3.1, size=17, code_size=12)

    d.slide("Within & buffer", [
        "Point-in-polygon · service radius around a point",
    ], kicker="Containment", code="""SELECT r.name, dz.zone_name
FROM restaurants r
JOIN delivery_zones dz ON ST_Within(r.location, dz.zone_area);

SELECT ST_Buffer(
  ST_SetSRID(ST_MakePoint(-73.9855, 40.7580), 4326)::geography,
  1000)::geometry AS zone_1km;""", code_top=3.15, size=17, code_size=12)

    # ---- Geobox + Inquiry ----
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
}""", code_top=3.25, size=17, code_size=13)

    d.slide("Param types", [
        "Layer / Table — bind a Geobox resource as a relation",
        "Attribute — bind a dynamic column name",
        "Float / Integer / Text / Boolean — scalar values",
    ], kicker="params[]", size=20)

    d.slide("Simple executeQuery example", [
        "Stats and filters use the same API",
    ], kicker="Pattern", code="""await geobox.executeQuery({
  params: [{ name: 'layer', type: 'Layer', value: layerUuid }],
  sql: `SELECT MIN(depth) AS min_val, MAX(depth) AS max_val
        FROM layer WHERE depth IS NOT NULL`,
  result_type: 'data',
  f: 'json',
});""", code_top=3.2, size=18, code_size=13)

    d.slide("What the Inquiry tool does", [
        "User picks one or more map layers to query",
        "User draws or selects an AOI (point / polygon / …)",
        "Point AOI requires a search radius (buffer in meters)",
        "Returns source features that touch the AOI — original geometry kept",
    ], kicker="Inquiry", size=19)

    d.slide("Inquiry flow", [
        "1. Create a temporary AOI layer from the drawn geometry",
        "2. Optional: buffer the AOI when radius > 0 (points always)",
        "3. For each selected layer → run Inquiry SQL via executeQuery",
        "4. Save matching features as a result layer (saveQueryAsLayer)",
    ], kicker="Runtime", size=19)

    d.slide("Inquiry — core SQL", [
        "Spatial join: keep features from layer that INTERSECT the AOI",
        "SELECT layer.geom explicitly so geometry is preserved",
    ], kicker="The query", code="""SELECT layer.geom, layer.*
FROM layer
JOIN intersect
  ON INTERSECTS(layer.geom, intersect.geom);""", code_top=3.35, size=18, code_size=15)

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
}""", code_top=3.1, size=16, code_size=12)

    d.slide("Optional AOI buffer (for points)", [
        "Point inquiry requires radius > 0",
        "Buffer builds a polygon AOI, then Inquiry SQL runs on that",
    ], kicker="Before the join", code="""-- Buffer the AOI layer (distance in meters)
SELECT layer.*,
  (ST_Buffer((ST_Transform(geom, 4326))::geography, distance))::geometry
FROM layer;

-- params: layer = AOI uuid, distance = Float (e.g. 500)""", code_top=3.25, size=17, code_size=13)

    d.slide("Why this SQL (not ST_Intersection)?", [
        "Inquiry wants the original features (points stay points)",
        "ST_Intersection would clip geometry to the AOI shape",
        "INTERSECTS only tests overlap — then return layer.geom",
        "Result layer type matches the source layer type",
    ], kicker="Design choice", size=19)

    d.slide("Inquiry — mental model", [
        "AOI (intersect)  ∩  Layer features  →  matching rows",
        "Same PostGIS idea as ST_Intersects / JOIN … ON INTERSECTS",
        "Geobox only adds Layer UUID binding through executeQuery",
        "Repeat once per selected layer",
    ], kicker="Summary", size=20)

    d.slide("Lesson SQL → Inquiry SQL", [
        "Hard-coded tables become Layer params",
    ], kicker="Bridge", code="""-- Lesson style
SELECT r.* FROM restaurants r
JOIN zones z ON ST_Intersects(r.location, z.area);

-- Inquiry / Geobox style
SELECT layer.geom, layer.*
FROM layer
JOIN intersect ON INTERSECTS(layer.geom, intersect.geom);
-- params: layer + intersect (both type Layer)""", code_top=3.15, size=16, code_size=13)

    d.closing()
    d.finish(r"d:\geo\presentations\SQL-PostgreSQL-English.pptx")


if __name__ == "__main__":
    build()
