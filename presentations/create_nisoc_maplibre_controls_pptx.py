# -*- coding: utf-8 -*-
"""NISOC-branded MapLibre GL map + controls deck (English).

Same ThemeDeck visual system as NISOC-SQL-PostgreSQL-EN.pptx.
Companion demo: presentations/nisoc-maplibre-controls/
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
        label = "NISOC  |  MapLibre GL  ·  Map + controls"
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
        fill(s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), 0, Inches(0.12), SH), GOLD)
        fill(
            s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.7), Inches(1.5), Inches(0.04), Inches(4.5)),
            AMBER,
        )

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
        self._align(p)
        run(p, "Prepared for NISOC", size=14, bold=True, color=GOLD_SOFT, font=self.font)
        p2 = tf.add_paragraph()
        self._align(p2)
        p2.space_before = Pt(10)
        run(p2, "MapLibre GL\nMap & Controls", size=32, bold=True, color=WHITE, font=self.title_font)
        p3 = tf.add_paragraph()
        self._align(p3)
        p3.space_before = Pt(14)
        run(
            p3,
            "A simple full-page map with hardcoded MapLibre controls at init",
            size=16,
            color=RGBColor(0xB5, 0xC5, 0xD4),
            font=self.font,
        )
        flow = s.shapes.add_textbox(Inches(5.2), Inches(5.5), Inches(7.5), Inches(0.9))
        p = flow.text_frame.paragraphs[0]
        self._align(p)
        run(
            p,
            "maplibre-gl.css  →  maplibre-gl.js  →  Map  →  hardcoded addControl",
            size=13,
            color=GOLD_SOFT,
            font=FONT_CODE,
        )
        foot = s.shapes.add_textbox(Inches(5.2), Inches(6.55), Inches(7.5), Inches(0.35))
        p = foot.text_frame.paragraphs[0]
        self._align(p)
        run(p, "Operational training course  ·  Geobox / MapLibre", size=12, color=MUTED, font=self.font)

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
        run(p, f"PART  {num}", size=14, bold=True, color=GOLD_SOFT, font=self.font)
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
            "Agenda",
            "NISOC training",
            "Three parts — from MapLibre assets to a runnable controls demo.",
        )
        items = [
            (1, "MapLibre basics", "What MapLibre GL is and why NISOC uses it"),
            (2, "Load a map", "HTML shell, style, center, zoom"),
            (3, "Controls", "Navigation · Scale · Fullscreen · Geolocate"),
        ]
        pos = [(0.7, 2.1), (6.8, 2.1), (3.75, 4.45)]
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
        run(p1, "Takeaways", size=34, bold=True, color=WHITE, font=self.title_font)
        for line in (
            "",
            "maplibre-gl.css + maplibre-gl.js are enough to draw a map",
            "new maplibregl.Map({ container, style, center, zoom })",
            "Hardcode true/false in config — addControl only for enabled controls",
            "Demo folder: presentations/nisoc-maplibre-controls/",
            "Next: Geobox GL Inquiry mini-apps (panel + map + server)",
            "",
            "Questions?",
        ):
            p2 = tf.add_paragraph()
            self._align(p2)
            p2.space_after = Pt(5)
            is_q = line == "Questions?"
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
    # ---- Part 01 ----
    d.section(
        "01",
        "MapLibre basics",
        "Open-source WebGL maps — the engine under Geobox GL and many NISOC demos.",
    )
    d.slide(
        "What is MapLibre GL JS?",
        [
            "Browser library for interactive vector / raster maps",
            "Fork of Mapbox GL JS — open license (BSD)",
            "Geobox GL builds on MapLibre for NISOC Inquiry UIs",
        ],
        kicker="Overview",
        desc="Today we use MapLibre alone — no Geobox token — to learn the map shell and controls.",
        size=16,
    )
    d.cards2(
        "Two files you need",
        "Styles",
        [
            "maplibre-gl.css",
            "Control icons + map canvas layout",
            "Link it in <head>",
        ],
        "Script",
        [
            "maplibre-gl.js",
            "Exposes window.maplibregl",
            "Map, controls, markers, popups",
        ],
        kicker="Assets",
        desc="Vendored next to index.html — same idea as geobox-gl.js in nisoc-minimap.",
    )
    d.slide(
        "Simple full-page map",
        [
            "One full-viewport #map — no side panel",
            "Controls are hardcoded in config.js (true / false)",
            "app.js adds only the enabled controls at init",
        ],
        kicker="UI shell",
        desc="presentations/nisoc-maplibre-controls/ is the smallest MapLibre starter for class.",
        size=16,
    )

    # ---- Part 02 ----
    d.section(
        "02",
        "Load a map",
        "HTML shell, style URL, center over the southern oil region, then new Map().",
    )
    d.slide(
        "HTML shell",
        [
            "MapLibre CSS + full-page styles",
            "Scripts: maplibre-gl.js → config.js → app.js",
        ],
        kicker="Markup",
        code="""<link rel="stylesheet" href="maplibre-gl.css" />
<link rel="stylesheet" href="styles.css" />
<script src="maplibre-gl.js"></script>
<script src="config.js"></script>
<div id="map"></div>
<script src="app.js"></script>""",
        code_size=13,
    )
    d.slide(
        "Create the map",
        [
            "container must already exist in the DOM",
            "style is a MapLibre style JSON URL",
            "center is [longitude, latitude]",
        ],
        kicker="maplibregl.Map",
        desc="Default demo centers near Ahvaz / southern oil fields.",
        code="""const map = new maplibregl.Map({
  container: 'map',
  style: 'https://demotiles.maplibre.org/style.json',
  center: [48.67, 31.32],
  zoom: 7,
  attributionControl: false
});""",
        code_size=13,
    )
    d.slide(
        "config.js — hardcode which controls show",
        [
            "styleUrl · center · zoom",
            "controls.* true = add at init · false = skip",
        ],
        kicker="Config",
        code="""window.MAPLIBRE_CONTROLS_CONFIG = {
  styleUrl: 'https://demotiles.maplibre.org/style.json',
  center: [48.67, 31.32],
  zoom: 7,
  controls: {
    navigation: true,
    scale: true,
    fullscreen: true,
    geolocate: true,
    attribution: true
  }
};""",
        code_size=12,
    )

    # ---- Part 03 ----
    d.section(
        "03",
        "Controls",
        "On map load, addControl only for flags set true in config.",
    )
    d.cards2(
        "Controls in this demo",
        "Top-right cluster",
        [
            "NavigationControl — zoom + compass",
            "FullscreenControl",
            "GeolocateControl — browser GPS",
        ],
        "Bottom chrome",
        [
            "ScaleControl — metric bar",
            "AttributionControl — data credits",
            "Set false in config to hide any of these",
        ],
        kicker="map.addControl",
        desc="One control class per job — enable or disable in config before class.",
    )
    d.slide(
        "NavigationControl",
        [
            "Zoom in / out buttons",
            "Compass resets bearing; pitch visualization optional",
        ],
        kicker="Zoom & compass",
        code="""if (flags.navigation !== false) {
  map.addControl(
    new maplibregl.NavigationControl({
      visualizePitch: true,
      showCompass: true,
      showZoom: true
    }),
    'top-right'
  );
}""",
        code_size=12,
    )
    d.slide(
        "ScaleControl",
        [
            "Shows ground distance for the current zoom",
            "Use metric for NISOC field work",
        ],
        kicker="Scale bar",
        code="""if (flags.scale !== false) {
  map.addControl(
    new maplibregl.ScaleControl({
      maxWidth: 120,
      unit: 'metric'
    }),
    'bottom-left'
  );
}""",
        code_size=13,
    )
    d.slide(
        "Fullscreen + Geolocate",
        [
            "Fullscreen expands the map canvas",
            "Geolocate uses the browser location API (HTTPS / permission)",
        ],
        kicker="More controls",
        code="""if (flags.fullscreen !== false) {
  map.addControl(new maplibregl.FullscreenControl(), 'top-right');
}
if (flags.geolocate !== false) {
  map.addControl(
    new maplibregl.GeolocateControl({
      positionOptions: { enableHighAccuracy: true },
      trackUserLocation: false
    }),
    'top-right'
  );
}""",
        code_size=12,
    )
    d.slide(
        "Init pattern — no panel UI",
        [
            "Read flags from config once",
            "On map 'load', add only enabled controls",
        ],
        kicker="app.js",
        desc="Change true/false in config.js and reload — that is the whole demo.",
        code="""map.on('load', () => {
  if (flags.navigation !== false) {
    map.addControl(new maplibregl.NavigationControl(), 'top-right');
  }
  // scale · fullscreen · geolocate · attribution …
});""",
        code_size=13,
    )
    d.slide(
        "Run the demo",
        [
            "Serve the folder — do not open index.html as a file:// URL",
            "English: index.en.html · فارسی: index.html",
        ],
        kicker="Class lab",
        code="""cd presentations/nisoc-maplibre-controls
npx serve .

# then open
# http://localhost:3000/index.en.html""",
        code_size=14,
    )
    d.slide(
        "Bridge to Geobox Inquiry",
        [
            "nisoc-minimap adds a NISOC panel + Geobox.Server on top of MapLibre",
            "Geobox GL wraps MapLibre and adds basemaps, legend, Inquiry tools",
            "Master this simple map first — then wire Geobox.Server",
        ],
        kicker="Next step",
        size=16,
    )


def main():
    d = ThemeDeck(lang="en")
    d.title_slide()
    d.agenda()
    content_en(d)
    d.closing()
    d.finish(OUT / "NISOC-MapLibre-Controls-EN.pptx")


if __name__ == "__main__":
    main()
