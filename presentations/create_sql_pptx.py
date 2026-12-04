# -*- coding: utf-8 -*-
"""Generate a Persian presentation deck for PostgreSQL / SQL course."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree
from copy import deepcopy

# Colors
NAVY = RGBColor(0x0F, 0x2C, 0x59)
TEAL = RGBColor(0x1A, 0x7A, 0x7A)
ACCENT = RGBColor(0xE8, 0x7A, 0x2E)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xF5, 0xF7, 0xFA)
DARK = RGBColor(0x1E, 0x29, 0x3B)
MUTED = RGBColor(0x64, 0x74, 0x8B)
CODE_BG = RGBColor(0x1E, 0x29, 0x3B)
SOFT = RGBColor(0xE8, 0xF0, 0xF0)

FONT_FA = "Tahoma"
FONT_CODE = "Consolas"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def rgb(shape_or_fill, color):
    fill = shape_or_fill if hasattr(shape_or_fill, "fore_color") else shape_or_fill.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_rtl_paragraph(paragraph, align=PP_ALIGN.RIGHT):
    paragraph.alignment = align
    pPr = paragraph._p.get_or_add_pPr()
    pPr.set("rtl", "1")


def add_run(paragraph, text, size=18, bold=False, color=DARK, font=FONT_FA):
    run = paragraph.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font
    return run


def clear_placeholders(slide):
    for shape in list(slide.shapes):
        if shape.is_placeholder:
            sp = shape._element
            sp.getparent().remove(sp)


def add_bg(slide, color=LIGHT):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    shape.line.fill.background()
    rgb(shape, color)
    # send to back
    spTree = slide.shapes._spTree
    sp = shape._element
    spTree.remove(sp)
    spTree.insert(2, sp)
    return shape


def add_top_bar(slide):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, Inches(0.12))
    bar.line.fill.background()
    rgb(bar, TEAL)
    return bar


def add_footer(slide, page, total):
    box = slide.shapes.add_textbox(Inches(0.5), Inches(7.05), Inches(12.3), Inches(0.35))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    set_rtl_paragraph(p)
    add_run(p, f"دوره PostgreSQL و SQL  |  صفحه {page} از {total}", size=11, color=MUTED)


def add_title_box(slide, title, subtitle=None):
    box = slide.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.0))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    set_rtl_paragraph(p)
    add_run(p, title, size=32, bold=True, color=NAVY)
    if subtitle:
        p2 = tf.add_paragraph()
        set_rtl_paragraph(p2)
        add_run(p2, subtitle, size=16, color=MUTED)
    # accent line under title
    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(11.5), Inches(1.25), Inches(1.2), Inches(0.06)
    )
    line.line.fill.background()
    rgb(line, ACCENT)


def add_bullets(slide, items, left=0.7, top=1.5, width=12, height=5.2, size=18):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        set_rtl_paragraph(p)
        p.space_after = Pt(10)
        p.level = item.get("level", 0) if isinstance(item, dict) else 0
        text = item["text"] if isinstance(item, dict) else item
        bold = item.get("bold", False) if isinstance(item, dict) else False
        color = item.get("color", DARK) if isinstance(item, dict) else DARK
        add_run(p, "•  " + text if p.level == 0 else "–  " + text, size=size - p.level * 2, bold=bold, color=color)
    return box


def add_code_box(slide, code, left=0.7, top=3.5, width=12, height=2.8, size=14):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.adjustments[0] = 0.05
    shape.line.fill.background()
    rgb(shape, CODE_BG)

    box = slide.shapes.add_textbox(
        Inches(left + 0.25), Inches(top + 0.2), Inches(width - 0.5), Inches(height - 0.35)
    )
    tf = box.text_frame
    tf.word_wrap = True
    lines = code.strip("\n").split("\n")
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(2)
        add_run(p, line, size=size, color=WHITE, font=FONT_CODE)
    return shape


def add_two_columns(slide, right_items, left_items, right_title, left_title):
    # right column (Persian RTL: primary content often on right)
    r_title = slide.shapes.add_textbox(Inches(6.9), Inches(1.5), Inches(5.8), Inches(0.4))
    p = r_title.text_frame.paragraphs[0]
    set_rtl_paragraph(p)
    add_run(p, right_title, size=20, bold=True, color=TEAL)

    add_bullets(slide, right_items, left=6.9, top=2.0, width=5.8, height=4.5, size=16)

    l_title = slide.shapes.add_textbox(Inches(0.6), Inches(1.5), Inches(5.8), Inches(0.4))
    p = l_title.text_frame.paragraphs[0]
    set_rtl_paragraph(p)
    add_run(p, left_title, size=20, bold=True, color=TEAL)

    add_bullets(slide, left_items, left=0.6, top=2.0, width=5.8, height=4.5, size=16)

    # divider
    div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.55), Inches(1.6), Inches(0.03), Inches(4.8))
    div.line.fill.background()
    rgb(div, RGBColor(0xCB, 0xD5, 0xE1))


def make_title_slide(prs, total):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, NAVY)

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(5.9), SLIDE_W, Inches(1.6))
    accent.line.fill.background()
    rgb(accent, TEAL)

    box = slide.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(11.7), Inches(2.5))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    set_rtl_paragraph(p, PP_ALIGN.CENTER)
    add_run(p, "آموزش عملی PostgreSQL، SQL و PostGIS", size=38, bold=True, color=WHITE)

    p2 = tf.add_paragraph()
    set_rtl_paragraph(p2, PP_ALIGN.CENTER)
    add_run(p2, "از راه‌اندازی با Docker تا داده‌های مکانی", size=22, color=RGBColor(0xB8, 0xD4, 0xD4))

    foot = slide.shapes.add_textbox(Inches(0.8), Inches(6.25), Inches(11.7), Inches(0.9))
    tf = foot.text_frame
    p = tf.paragraphs[0]
    set_rtl_paragraph(p, PP_ALIGN.CENTER)
    add_run(p, "آماده‌سازی برای ارائه  |  نسخه فشرده و قابل ارائه", size=16, color=WHITE)
    return slide


def make_section(prs, number, title, blurb):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, TEAL)
    box = slide.shapes.add_textbox(Inches(1), Inches(2.4), Inches(11.3), Inches(2.5))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    set_rtl_paragraph(p, PP_ALIGN.CENTER)
    add_run(p, f"بخش {number}", size=18, color=WHITE)
    p2 = tf.add_paragraph()
    set_rtl_paragraph(p2, PP_ALIGN.CENTER)
    add_run(p2, title, size=36, bold=True, color=WHITE)
    p3 = tf.add_paragraph()
    set_rtl_paragraph(p3, PP_ALIGN.CENTER)
    add_run(p3, blurb, size=18, color=RGBColor(0xD0, 0xEE, 0xEE))
    return slide


def content_slide(prs, title, items, code=None, subtitle=None, page=1, total=1, code_top=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, LIGHT)
    add_top_bar(slide)
    add_title_box(slide, title, subtitle)
    if code:
        h = 3.2 if len(items) <= 4 else 2.6
        add_bullets(slide, items, top=1.5, height=h if code_top is None else code_top - 1.6)
        add_code_box(slide, code, top=code_top or 4.0, height=2.6 if code_top is None else 7.0 - (code_top or 4.0) - 0.5)
    else:
        add_bullets(slide, items)
    add_footer(slide, page, total)
    return slide


def build():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    TOTAL = 34

    make_title_slide(prs, 1)

    # Agenda
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, LIGHT)
    add_top_bar(s)
    add_title_box(s, "فهرست مطالب")
    add_bullets(
        s,
        [
            "آشنایی با PostgreSQL و نقش آن در پروژه‌ها",
            "راه‌اندازی پایگاه‌داده با Docker و Docker Compose",
            "انواع داده، ساخت جدول، CRUD و فیلتر",
            "روابط جداول، JOIN، تجمیع، CTE و تراکنش",
            "PostGIS: هندسه، SRID و جدول مکانی",
            "فاصله، نزدیک‌ترین همسایه و Point-in-Polygon",
            "Buffer، روابط مکانی و نکات عملکردی",
        ],
        size=20,
    )
    add_footer(s, 2, TOTAL)

    make_section(prs, "۱", "مقدمات و راه‌اندازی", "PostgreSQL روی Docker در چند دقیقه")

    # What is PG
    content_slide(
        prs,
        "PostgreSQL چیست؟",
        [
            "یک پایگاه‌داده رابطه‌ای متن‌باز، قدرتمند و پایدار",
            "پشتیبانی عالی از SQL استاندارد و قابلیت‌های پیشرفته",
            "قابل توسعه با افزونه‌هایی مثل PostGIS برای داده‌های مکانی",
            "مناسب برای اپلیکیشن‌های وب، داده مکانی و سیستم‌های سازمانی",
            {"text": "در این دوره: تمرکز روی SQL کاربردی + راه‌اندازی عملی", "bold": True},
        ],
        page=4,
        total=TOTAL,
    )

    # Docker why
    content_slide(
        prs,
        "چرا Docker برای PostgreSQL؟",
        [
            "نصب سریع و یکسان روی ویندوز، مک و لینوکس",
            "جداسازی محیط توسعه از سیستم اصلی",
            "امکان پاک‌سازی و شروع مجدد بدون دردسر",
            "نسخه مشخص دیتابیس برای کل تیم",
            "در این پروژه: ایمیج postgis/postgis (PostgreSQL + PostGIS)",
        ],
        page=5,
        total=TOTAL,
    )

    # Docker prerequisites
    content_slide(
        prs,
        "پیش‌نیاز راه‌اندازی",
        [
            "نصب Docker Desktop و اطمینان از روشن بودن آن",
            "داشتن فایل docker-compose.yml در ریشه پروژه",
            "پورت ۵۴۳۲ روی سیستم آزاد باشد",
            "اختیاری: کلاینت‌هایی مثل psql، DBeaver یا pgAdmin",
        ],
        page=6,
        total=TOTAL,
    )

    # docker-compose explained
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, LIGHT)
    add_top_bar(s)
    add_title_box(s, "ساختار docker-compose.yml", "سرویس اصلی: postgres")
    add_bullets(
        s,
        [
            "image: postgis/postgis:15-3.3",
            "کاربر / رمز / دیتابیس: geouser / geopass / geodb",
            "پورت: 5432:5432",
            "Volume برای ماندگاری داده + اسکریپت‌های init",
        ],
        top=1.45,
        height=2.2,
        size=17,
    )
    add_code_box(
        s,
        """services:
  postgres:
    image: postgis/postgis:15-3.3
    container_name: geo-postgres
    environment:
      POSTGRES_USER: geouser
      POSTGRES_PASSWORD: geopass
      POSTGRES_DB: geodb
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init-scripts:/docker-entrypoint-initdb.d""",
        top=3.6,
        height=3.1,
        size=12,
    )
    add_footer(s, 7, 24)

    # Start commands
    content_slide(
        prs,
        "راه‌اندازی دیتابیس با Docker",
        [
            "در ریشه پروژه این دستورات را اجرا کنید:",
            "docker compose up -d   ← اجرای پس‌زمینه",
            "docker compose ps     ← بررسی وضعیت کانتینر",
            "باید geo-postgres در حالت running باشد",
        ],
        code="""# شروع سرویس
docker compose up -d

# وضعیت
docker compose ps

# لاگ‌ها (در صورت مشکل)
docker compose logs postgres""",
        page=8,
        total=TOTAL,
        code_top=3.5,
    )

    # Connect
    content_slide(
        prs,
        "اتصال به پایگاه‌داده",
        [
            "Host: localhost   |   Port: 5432",
            "Database: geodb   |   User: geouser   |   Password: geopass",
            "روش سریع با psql داخل کانتینر:",
        ],
        code="""docker exec -it geo-postgres psql -U geouser -d geodb

-- داخل psql:
SELECT version();
SELECT PostGIS_Version();
\\dt
\\q""",
        page=9,
        total=TOTAL,
        code_top=3.3,
    )

    # Useful docker cmds
    content_slide(
        prs,
        "دستورات مفید Docker",
        [
            "توقف: docker compose stop",
            "شروع مجدد: docker compose start",
            "توقف و حذف کانتینر (داده در volume می‌ماند): docker compose down",
            "پاک‌سازی کامل داده: docker compose down -v",
            "اجرای pgAdmin اختیاری: docker compose --profile tools up -d",
            "آدرس pgAdmin: http://localhost:5050  (admin@example.com / admin)",
        ],
        page=10,
        total=TOTAL,
    )

    make_section(prs, "۲", "مبانی SQL", "جدول، نوع داده و CRUD")

    # Data types
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, LIGHT)
    add_top_bar(s)
    add_title_box(s, "انواع داده پرکاربرد")
    add_two_columns(
        s,
        [
            "INTEGER / BIGINT",
            "DECIMAL / NUMERIC",
            "VARCHAR(n) / TEXT",
            "BOOLEAN",
        ],
        [
            "DATE / TIME / TIMESTAMP",
            "UUID",
            "JSON / JSONB",
            "ARRAY",
        ],
        "عددی و متنی",
        "زمانی و پیشرفته",
    )
    add_footer(s, 12, 24)

    # CREATE TABLE
    content_slide(
        prs,
        "ساخت جدول",
        [
            "SERIAL PRIMARY KEY برای شناسه خودکار",
            "NOT NULL و UNIQUE برای یکپارچگی داده",
            "DEFAULT برای مقدار پیش‌فرض",
        ],
        code="""CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    full_name VARCHAR(100),
    age INTEGER,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);""",
        page=13,
        total=TOTAL,
        code_top=3.2,
    )

    # CRUD overview
    content_slide(
        prs,
        "عملیات CRUD",
        [
            "Create → INSERT",
            "Read → SELECT",
            "Update → UPDATE",
            "Delete → DELETE",
            "RETURNING برای دیدن نتیجه بلافاصله بعد از تغییر",
        ],
        page=14,
        total=TOTAL,
    )

    content_slide(
        prs,
        "INSERT و SELECT",
        [
            "درج تک‌ردیفی و چندردیفی",
            "انتخاب همه ستون‌ها یا ستون‌های مشخص",
        ],
        code="""INSERT INTO users (username, email, full_name, age)
VALUES ('john_doe', 'john@example.com', 'John Doe', 30);

SELECT username, email, age
FROM users
WHERE age > 25 AND is_active = TRUE
ORDER BY age DESC
LIMIT 10;""",
        page=15,
        total=TOTAL,
        code_top=3.0,
    )

    content_slide(
        prs,
        "فیلتر و مرتب‌سازی",
        [
            "WHERE برای شرط‌ها (AND / OR / IN / LIKE)",
            "ORDER BY برای صعودی یا نزولی",
            "LIMIT و OFFSET برای صفحه‌بندی",
            "LIKE 'j%' یعنی شروع‌شونده با j",
        ],
        page=16,
        total=TOTAL,
    )

    content_slide(
        prs,
        "UPDATE و DELETE",
        [
            "همیشه با WHERE محدود کنید",
            "بدون WHERE کل جدول تغییر/حذف می‌شود",
        ],
        code="""UPDATE users
SET age = 31
WHERE username = 'john_doe'
RETURNING *;

DELETE FROM users
WHERE is_active = FALSE
RETURNING *;""",
        page=17,
        total=TOTAL,
        code_top=3.2,
    )

    make_section(prs, "۳", "SQL متوسط", "روابط، JOIN، تجمیع و CTE")

    content_slide(
        prs,
        "روابط و کلید خارجی",
        [
            "یک‌به‌چند: یک دسته ← چند محصول",
            "چندبه‌چند: سفارش ↔ محصول (با جدول واسط)",
            "ON DELETE CASCADE: حذف فرزندان با والد",
            "ON DELETE RESTRICT: جلوگیری از حذف والد در صورت وجود فرزند",
        ],
        code="""CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    price DECIMAL(10, 2) NOT NULL CHECK (price >= 0),
    category_id INTEGER NOT NULL,
    FOREIGN KEY (category_id)
        REFERENCES categories(id) ON DELETE CASCADE
);""",
        page=19,
        total=TOTAL,
        code_top=3.5,
    )

    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, LIGHT)
    add_top_bar(s)
    add_title_box(s, "انواع JOIN", "ترکیب ردیف‌های چند جدول")
    add_bullets(
        s,
        [
            "INNER JOIN: فقط ردیف‌های دارای تطابق در هر دو جدول",
            "LEFT JOIN: همه ردیف‌های چپ + تطابق راست (در غیر این صورت NULL)",
            "RIGHT JOIN: برعکس LEFT JOIN",
            "FULL OUTER JOIN: همه ردیف‌ها از هر دو طرف",
        ],
        top=1.5,
        height=2.4,
        size=17,
    )
    add_code_box(
        s,
        """SELECT p.name, p.price, c.name AS category
FROM products p
INNER JOIN categories c ON p.category_id = c.id;""",
        top=4.1,
        height=2.0,
        size=15,
    )
    add_footer(s, 20, 24)

    content_slide(
        prs,
        "تجمیع و GROUP BY",
        [
            "توابع: COUNT، SUM، AVG، MIN، MAX، STRING_AGG",
            "GROUP BY برای گروه‌بندی",
            "HAVING برای فیلتر روی نتیجه تجمیع (مثل WHERE برای گروه‌ها)",
        ],
        code="""SELECT c.name, COUNT(p.id) AS product_count, AVG(p.price) AS avg_price
FROM categories c
LEFT JOIN products p ON c.id = p.category_id
GROUP BY c.id, c.name
HAVING COUNT(p.id) > 2
ORDER BY product_count DESC;""",
        page=21,
        total=TOTAL,
        code_top=3.4,
    )

    content_slide(
        prs,
        "Subquery و CTE",
        [
            "Subquery: کوئری داخل کوئری دیگر",
            "CTE با WITH: خوانایی بیشتر برای منطق چندمرحله‌ای",
            "مناسب برای گزارش‌ها و فیلترهای پیچیده",
        ],
        code="""-- محصولات گران‌تر از میانگین
SELECT name, price FROM products
WHERE price > (SELECT AVG(price) FROM products);

WITH cat_stats AS (
  SELECT category_id, AVG(price) AS avg_price
  FROM products GROUP BY category_id
)
SELECT p.name, p.price, cs.avg_price
FROM products p JOIN cat_stats cs ON p.category_id = cs.category_id;""",
        page=22,
        total=TOTAL,
        code_top=3.3,
    )

    content_slide(
        prs,
        "تراکنش و ایندکس",
        [
            "تراکنش: BEGIN → عملیات → COMMIT یا ROLLBACK",
            "ویژگی‌های ACID: Atomicity, Consistency, Isolation, Durability",
            "ایندکس سرعت جستجو را بالا می‌برد؛ روی ستون‌های پرتکرار در WHERE/JOIN",
            "ایندکس زیاد نوشتن را کند می‌کند؛ فقط در صورت نیاز بسازید",
        ],
        code="""BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;

CREATE INDEX idx_products_category ON products(category_id);""",
        page=23,
        total=TOTAL,
        code_top=3.6,
    )

    # ---- PostGIS ----
    make_section(prs, "۴", "مقدمات PostGIS", "داده مکانی روی PostgreSQL")

    content_slide(
        prs,
        "PostGIS چیست؟",
        [
            "افزونه مکانی برای PostgreSQL",
            "ذخیره و کوئری نقطه، خط و چندضلعی",
            "توابع فاصله، تقاطع، بافر و روابط مکانی",
            "ایندکس مکانی (GiST) برای سرعت بالا",
            "سیستم مختصات (SRID) مثل GPS و Web Mercator",
        ],
        page=25,
        total=TOTAL,
    )

    content_slide(
        prs,
        "فعال‌سازی و SRID",
        [
            "در این پروژه با ایمیج postgis/postgis از قبل فعال است",
            "SRID 4326: مختصات GPS (طول و عرض جغرافیایی)",
            "SRID 3857: Web Mercator (نقشه‌های وب مثل OSM)",
            "توجه: ترتیب WKT معمولاً POINT(longitude latitude) است",
        ],
        code="""CREATE EXTENSION IF NOT EXISTS postgis;

SELECT PostGIS_Version();

SELECT srid, auth_name, auth_srid
FROM spatial_ref_sys
WHERE srid IN (4326, 3857);""",
        page=26,
        total=TOTAL,
        code_top=3.5,
    )

    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, LIGHT)
    add_top_bar(s)
    add_title_box(s, "انواع هندسه (Geometry)")
    add_two_columns(
        s,
        [
            "Point: یک موقعیت",
            "LineString: مسیر / جاده",
            "Polygon: محدوده بسته",
        ],
        [
            "MultiPoint / MultiLineString",
            "MultiPolygon",
            "GeometryCollection",
        ],
        "پایه",
        "ترکیبی",
    )
    add_footer(s, 27, TOTAL)

    content_slide(
        prs,
        "ساخت جدول مکانی",
        [
            "ستون از نوع GEOMETRY(POINT, 4326)",
            "ایندکس GIST برای کوئری‌های مکانی ضروری است",
            "درج با ST_MakePoint یا ST_GeomFromText",
        ],
        code="""CREATE TABLE locations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    location GEOMETRY(POINT, 4326)
);
CREATE INDEX idx_locations_geom ON locations USING GIST (location);

INSERT INTO locations (name, location) VALUES
 ('برج آزادی', ST_SetSRID(ST_MakePoint(51.3880, 35.6997), 4326));""",
        page=28,
        total=TOTAL,
        code_top=3.3,
    )

    content_slide(
        prs,
        "خواندن مختصات و خروجی",
        [
            "ST_X / ST_Y برای طول و عرض",
            "ST_AsText برای WKT",
            "ST_AsGeoJSON برای استفاده در نقشه وب",
        ],
        code="""SELECT
  name,
  ST_X(location) AS longitude,
  ST_Y(location) AS latitude,
  ST_AsGeoJSON(location) AS geojson
FROM locations;""",
        page=29,
        total=TOTAL,
        code_top=3.5,
    )

    content_slide(
        prs,
        "فاصله و مکان‌های نزدیک",
        [
            "برای متر دقیق: تبدیل به geography",
            "ST_DWithin برای جستجوی شعاعی (سریع‌تر از فیلتر با ST_Distance)",
            "اپراتور <-> برای نزدیک‌ترین همسایه (KNN)",
        ],
        code="""-- رستوران‌ها در شعاع ۵۰۰ متر
SELECT name, rating,
  ST_Distance(location::geography, ST_MakePoint(51.42, 35.70)::geography) AS m
FROM restaurants
WHERE ST_DWithin(
  location::geography,
  ST_SetSRID(ST_MakePoint(51.42, 35.70), 4326)::geography,
  500)
ORDER BY m;""",
        page=30,
        total=TOTAL,
        code_top=3.4,
    )

    content_slide(
        prs,
        "روابط مکانی",
        [
            "ST_Within / ST_Contains: نقطه داخل چندضلعی",
            "مناسب برای منطقه تحویل، geofencing، محدوده شهری",
            "ST_Intersects: آیا دو هندسه هم‌پوشانی دارند؟",
            "&& برای فیلتر سریع Bounding Box قبل از تست دقیق",
        ],
        code="""SELECT r.name, dz.zone_name
FROM restaurants r
JOIN delivery_zones dz
  ON ST_Within(r.location, dz.zone_area);""",
        page=31,
        total=TOTAL,
        code_top=4.0,
    )

    content_slide(
        prs,
        "Buffer و عملیات پیشرفته",
        [
            "ST_Buffer: ساخت محدوده حول نقطه/خط (مثلاً ۱ کیلومتر)",
            "ST_Intersection / ST_Union: هم‌پوشانی و ادغام مناطق",
            "ST_Centroid / ST_ConvexHull: مرکز و پوسته محدب نقاط",
            "کاربرد: geofence، ناحیه سرویس، تحلیل پوشش",
        ],
        code="""SELECT ST_Buffer(
  ST_SetSRID(ST_MakePoint(51.42, 35.70), 4326)::geography,
  1000  -- متر
)::geometry AS zone_1km;""",
        page=32,
        total=TOTAL,
        code_top=4.0,
    )

    content_slide(
        prs,
        "نکات عملی PostGIS",
        [
            "همیشه روی ستون هندسه ایندکس GIST بسازید",
            "برای فاصله دقیق از geography استفاده کنید",
            "ترجیح ST_DWithin بر ST_Distance در WHERE",
            "نتایج را با QGIS یا kepler.gl روی نقشه ببینید",
            "با EXPLAIN ANALYZE عملکرد کوئری را بررسی کنید",
        ],
        page=33,
        total=TOTAL,
    )

    # Closing — will be slide 34; bump TOTAL if needed after count
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, NAVY)
    box = s.shapes.add_textbox(Inches(1), Inches(1.8), Inches(11.3), Inches(4.2))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    set_rtl_paragraph(p, PP_ALIGN.CENTER)
    add_run(p, "جمع‌بندی", size=36, bold=True, color=WHITE)
    for line in [
        "Docker Compose دیتابیس PostgreSQL/PostGIS را سریع بالا می‌آورد",
        "SQL رابطه‌ای پایه کار با داده است",
        "JOIN، تجمیع و CTE برای تحلیل چندجدولی",
        "PostGIS نقطه، خط و محدوده را قابل کوئری می‌کند",
        "فاصله، ST_DWithin و ایندکس GIST هسته اپلیکیشن مکانی‌اند",
        "",
        "سؤالی دارید؟",
    ]:
        p2 = tf.add_paragraph()
        set_rtl_paragraph(p2, PP_ALIGN.CENTER)
        add_run(p2, line, size=17, color=RGBColor(0xC8, 0xDE, 0xDE))

    out = r"d:\geo\presentations\SQL-PostgreSQL-Persian.pptx"
    prs.save(out)
    print(out)
    print(f"slides: {len(prs.slides)}")


if __name__ == "__main__":
    build()

