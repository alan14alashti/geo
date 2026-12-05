# -*- coding: utf-8 -*-
"""Geobox Server JS SDK deck — introduce geobox.min.js and the GeoJSON lifecycle.

Upload → publish as vector → edit feature → delete feature.
Companion code: presentations/geobox-server-js/flow/
"""

from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

OUT = Path(__file__).resolve().parent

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
TEAL = RGBColor(0x1F, 0x6F, 0x6B)

FONT_EN = "Georgia"
FONT_BODY = "Calibri"
FONT_CODE = "Consolas"
SW, SH = Inches(13.333), Inches(7.5)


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
    for y, h, c in ((0, 0.08, GOLD), (7.42, 0.08, GOLD)):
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
        run(p, "Geobox Server JS  ·  geobox.min.js  ·  GeoJSON lifecycle", size=11, color=MUTED)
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
        bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(top + 0.58), Inches(0.7), Inches(0.06)
        )
        fill(bar, GOLD)
        content_top = top + 0.8
        if desc:
            db = slide.shapes.add_textbox(Inches(0.7), Inches(content_top), Inches(11.8), Inches(0.55))
            tf = db.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            run(p, desc, size=15, color=MUTED)
            content_top += 0.55
        return content_top

    def bullets(self, slide, items, left=0.7, top=1.45, width=11.8, height=4.8, size=17):
        box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        tf = box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(10)
            text = item["text"] if isinstance(item, dict) else item
            bold = item.get("bold", False) if isinstance(item, dict) else False
            run(p, "●   " + text, size=size, bold=bold, color=DARK)

    def code_block(self, slide, code, left=0.7, top=3.85, width=11.9, height=2.65, size=12):
        sh = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
        )
        sh.adjustments[0] = 0.05
        fill(sh, CODE_BG)
        accent = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.08), Inches(height)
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
            run(p, f"{number:02d}", size=12, bold=True, color=GOLD)
            top += 0.26
        tb = slide.shapes.add_textbox(Inches(x + 0.2), Inches(top), Inches(w - 0.4), Inches(0.36))
        p = tb.text_frame.paragraphs[0]
        run(p, title, size=14, bold=True, color=INK, font=FONT_EN)
        bb = slide.shapes.add_textbox(
            Inches(x + 0.2), Inches(top + 0.34), Inches(w - 0.4), Inches(h - (top - y) - 0.5)
        )
        tf = bb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, body, size=12, color=MUTED)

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
            MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.35), Inches(1.85), Inches(1.9), Inches(1.5)
        )
        mark.adjustments[0] = 0.16
        fill(mark, GOLD)
        mt = s.shapes.add_textbox(Inches(1.35), Inches(2.25), Inches(1.9), Inches(0.8))
        p = mt.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run(p, "GEOBOX", size=16, bold=True, color=INK, font=FONT_EN)

        brand = s.shapes.add_textbox(Inches(0.45), Inches(3.6), Inches(3.7), Inches(2.4))
        tf = brand.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run(p, "Server JS SDK", size=18, bold=True, color=WHITE, font=FONT_EN)
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(8)
        run(p2, "geobox.min.js", size=14, color=GOLD_SOFT, font=FONT_CODE)
        p3 = tf.add_paragraph()
        p3.alignment = PP_ALIGN.CENTER
        p3.space_before = Pt(14)
        run(p3, "Cloud GIS · Vectors · Tasks", size=12, color=RGBColor(0x9A, 0xB0, 0xC4))

        box = s.shapes.add_textbox(Inches(5.2), Inches(1.85), Inches(7.5), Inches(4.2))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, "Developer training", size=14, bold=True, color=GOLD_SOFT)
        p2 = tf.add_paragraph()
        p2.space_before = Pt(12)
        run(p2, "Introduce Geobox.Server\n& the GeoJSON lifecycle", size=28, bold=True, color=WHITE, font=FONT_EN)
        p3 = tf.add_paragraph()
        p3.space_before = Pt(16)
        run(
            p3,
            "Upload a file → publish as vector layer → edit a feature → delete a feature",
            size=15,
            color=RGBColor(0xB5, 0xC5, 0xD4),
        )

        flow = s.shapes.add_textbox(Inches(5.2), Inches(5.55), Inches(7.5), Inches(0.7))
        p = flow.text_frame.paragraphs[0]
        run(
            p,
            "uploadFile  →  publishFile  →  updateFeature  →  deleteFeature",
            size=13,
            color=GOLD_SOFT,
            font=FONT_CODE,
        )
        foot = s.shapes.add_textbox(Inches(5.2), Inches(6.55), Inches(7.5), Inches(0.35))
        p = foot.text_frame.paragraphs[0]
        run(p, "Docs  ·  en.geobox.ir/developers  ·  presentations/geobox-server-js", size=12, color=MUTED)

    def section(self, num, title, blurb):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, NAVY)
        oil_texture(s)
        rail(s)
        badge = s.shapes.add_textbox(Inches(0.9), Inches(1.5), Inches(11.3), Inches(0.35))
        p = badge.text_frame.paragraphs[0]
        run(p, "GEOBOX SERVER JS", size=12, bold=True, color=GOLD, font=FONT_EN)
        n = s.shapes.add_textbox(Inches(0.9), Inches(2.15), Inches(11.3), Inches(0.4))
        p = n.text_frame.paragraphs[0]
        run(p, f"PART  {num}", size=14, bold=True, color=GOLD_SOFT)
        t = s.shapes.add_textbox(Inches(0.9), Inches(2.65), Inches(11.3), Inches(1.2))
        p = t.text_frame.paragraphs[0]
        run(p, title, size=34, bold=True, color=WHITE, font=FONT_EN)
        b = s.shapes.add_textbox(Inches(0.9), Inches(4.05), Inches(11), Inches(0.9))
        tf = b.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, blurb, size=18, color=RGBColor(0xB8, 0xC8, 0xD6))

    def slide(self, title, items=None, kicker=None, desc=None, code=None, size=17, code_size=12):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s)
        content_top = self.heading(s, title, kicker, desc)
        items = items or []
        if code:
            code_top = min(4.15, content_top + 0.15 + max(0.55, 0.42 * max(1, len(items))))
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
        rail(s)
        self.heading(
            s,
            "Agenda",
            "Four parts",
            "From SDK overview to a runnable GeoJSON lifecycle folder.",
        )
        items = [
            (1, "SDK overview", "What geobox.js is and how it fits Geobox"),
            (2, "Install & Server", "CDN, token, Geobox.Server, optional Map"),
            (3, "GeoJSON lifecycle", "Upload → publish → edit → delete"),
            (4, "Code folder", "flow/*.js + sample cities.geojson"),
        ]
        pos = [(0.7, 1.9), (4.7, 1.9), (8.7, 1.9), (4.7, 4.35)]
        for (n, t, b), (x, y) in zip(items, pos):
            self.card(s, x, y, 3.7, 2.15, t, b, number=n)
        self._pending.append((s, page))

    def flow_diagram(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        oil_texture(s)
        rail(s)
        self.heading(
            s,
            "Lifecycle at a glance",
            "Flow",
            "Same path geobox-client uses via its geoboxServer layer and map store.",
        )
        steps = [
            ("01", "Upload", "uploadFile\n→ file uuid"),
            ("02", "Publish", "publishFile\n→ vector task"),
            ("03", "Edit", "updateFeature\n/ props"),
            ("04", "Delete", "deleteFeature\n→ cleanup"),
        ]
        x = 0.7
        for i, (num, title, body) in enumerate(steps):
            self.card(s, x, 2.0, 2.7, 3.6, title, body, number=int(num))
            if i < len(steps) - 1:
                arr = s.shapes.add_textbox(Inches(x + 2.75), Inches(3.5), Inches(0.45), Inches(0.4))
                p = arr.text_frame.paragraphs[0]
                p.alignment = PP_ALIGN.CENTER
                run(p, "→", size=22, bold=True, color=GOLD, font=FONT_EN)
            x += 3.15
        self._pending.append((s, page))

    def closing(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, NAVY)
        oil_texture(s)
        rail(s)
        t = s.shapes.add_textbox(Inches(0.9), Inches(2.2), Inches(11.3), Inches(1.0))
        p = t.text_frame.paragraphs[0]
        run(p, "Next steps", size=34, bold=True, color=WHITE, font=FONT_EN)
        b = s.shapes.add_textbox(Inches(0.9), Inches(3.4), Inches(11), Inches(2.2))
        tf = b.text_frame
        tf.word_wrap = True
        for i, line in enumerate(
            [
                "1. Open presentations/geobox-server-js/flow/complete-flow.js",
                "2. Set your accessToken and run against sample-data/cities.geojson",
                "3. Docs: en.geobox.ir/developers/docs-category/geobox-api-for-javascript/",
                "4. Compare with nisoc-minimap createFeature / getVector patterns",
            ]
        ):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(10)
            run(p, line, size=18, color=RGBColor(0xB8, 0xC8, 0xD6))
        self._pending.append((s, page))

    def finish(self):
        self.total = max(1, self.page)
        for s, page in self._pending:
            self.footer(s, page)

    def build(self):
        self.title_slide()
        self.agenda()

        # ---- Part 01 Overview ----
        self.section(
            "01",
            "SDK overview",
            "geobox.js talks to Geobox Server — maps, vectors, rasters, files, and tasks.",
        )
        self.slide(
            "What is Geobox Web API?",
            [
                "JavaScript library: geobox.min.js (no hard dependency on other libs)",
                "Gives access to Geobox web services from the browser or bundlers",
                "Create layers & maps, upload files, process and update features",
                "Docs category: Geobox API for JavaScript",
            ],
            kicker="Introduction",
            desc="Official description from the Geobox developer docs.",
            size=16,
        )
        self.slide(
            "Where it sits in the stack",
            [
                "Geobox Server — cloud GIS core (storage, vector, tiles, tasks)",
                "Geobox.Server (JS) — client SDK over that API",
                "geobox-gl — MapLibre-based map UI that consumes the same Server",
                "geobox-client — product UI; geoboxServer layer + map store wrap this SDK",
            ],
            kicker="Architecture",
            desc="Training mini-apps and geobox-client share the same Server object pattern.",
            size=16,
        )
        self.slide(
            "SDK surface you will use today",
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
        self.section(
            "02",
            "Install & Server",
            "Load the library, set a token, create Geobox.Server.",
        )
        self.slide(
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
        self.slide(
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
        self.slide(
            "Optional: open a map",
            [
                "Constructor alone is empty — getMap + openMap load saved layers",
                "Later: map.addVectorLayer(publishedLayer, styleOptions)",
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
        self.section(
            "03",
            "GeoJSON lifecycle",
            "Upload a GeoJSON, publish it as a vector layer, then edit and delete features.",
        )
        self.flow_diagram()

        self.slide(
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

        self.slide(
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

const task = await server.publishFile(fileUuid, fd);
// task.uuid / task.task_uuid → poll next""",
            code_size=13,
        )

        self.slide(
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

        self.slide(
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

        self.slide(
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
});

// or full GeoJSON:
// await vectorLayer.updateFeature(id, { type:'Feature', geometry, properties });""",
            code_size=12,
        )

        self.slide(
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

        self.slide(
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

        self.slide(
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
        self.section(
            "04",
            "Code folder",
            "Runnable snippets live under presentations/geobox-server-js/.",
        )
        self.slide(
            "Folder layout",
            [
                "sample-data/cities.geojson — three Point cities",
                "flow/01-setup-server.js — Geobox.Server + optional map",
                "flow/02-upload-geojson.js — uploadFile helper",
                "flow/03-publish-vector-layer.js — publishFile + task poll",
                "flow/04-edit-feature.js — updateFeature* helpers",
                "flow/05-delete-feature.js — deleteFeature helpers",
                "flow/complete-flow.js — wires the full lifecycle",
            ],
            kicker="presentations/geobox-server-js",
            size=15,
        )
        self.slide(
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
        self.slide(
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

        self.closing()
        self.finish()
        out = OUT / "Geobox-Server-JS-SDK.pptx"
        self.prs.save(out)
        print(f"Wrote {out}")
        return out


if __name__ == "__main__":
    Deck().build()
