# -*- coding: utf-8 -*-
"""HTML / CSS / JS basics + Geobox GL Inquiry mini-map course deck."""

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
SW, SH = Inches(13.333), Inches(7.5)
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
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    fill(sh, color)
    sp = slide.shapes._spTree
    el = sh._element
    sp.remove(el)
    sp.insert(2, el)


def rail(slide, color=TEAL):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.14), SH)
    fill(sh, color)


def footer(slide, page):
    rule = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(6.95), Inches(11.9), Inches(0.015)
    )
    fill(rule, LINE)
    box = slide.shapes.add_textbox(Inches(0.7), Inches(7.05), Inches(9.5), Inches(0.3))
    p = box.text_frame.paragraphs[0]
    run(p, "HTML · CSS · JS · Geobox GL · Inquiry", size=11, color=MUTED)
    num = slide.shapes.add_textbox(Inches(11.2), Inches(7.05), Inches(1.5), Inches(0.3))
    p = num.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    run(p, f"{page}  /  {TOTAL}", size=11, color=MUTED)


def heading(slide, title, kicker=None):
    if kicker:
        kb = slide.shapes.add_textbox(Inches(0.7), Inches(0.28), Inches(11.5), Inches(0.3))
        p = kb.text_frame.paragraphs[0]
        run(p, kicker.upper(), size=12, bold=True, color=TEAL)
    box = slide.shapes.add_textbox(Inches(0.7), Inches(0.55), Inches(11.8), Inches(0.65))
    p = box.text_frame.paragraphs[0]
    run(p, title, size=30, bold=True, color=INK, font=FONT_TITLE)
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.2), Inches(0.7), Inches(0.07)
    )
    fill(bar, ACCENT)


def bullets(slide, items, left=0.7, top=1.4, width=11.8, height=4.8, size=19):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(11)
        text = item["text"] if isinstance(item, dict) else item
        bold = item.get("bold", False) if isinstance(item, dict) else False
        run(p, "●   " + text, size=size, bold=bold, color=DARK)


def code_block(slide, code, left=0.7, top=3.8, width=11.9, height=2.7, size=12):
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
        Inches(left + 0.26), Inches(top + 0.14), Inches(width - 0.42), Inches(height - 0.26)
    )
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(code.strip("\n").split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(1)
        run(p, line, size=size, color=CODE_FG, font=FONT_CODE)


def card(slide, x, y, w, h, title, body, number=None):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.08
    fill(sh, CARD)
    sh.line.fill.solid()
    sh.line.color.rgb = LINE
    sh.line.width = Pt(1)
    top = y + 0.18
    if number is not None:
        nb = slide.shapes.add_textbox(Inches(x + 0.22), Inches(top), Inches(w - 0.4), Inches(0.28))
        p = nb.text_frame.paragraphs[0]
        run(p, f"{number:02d}", size=12, bold=True, color=TEAL)
        top += 0.26
    tb = slide.shapes.add_textbox(Inches(x + 0.22), Inches(top), Inches(w - 0.4), Inches(0.35))
    p = tb.text_frame.paragraphs[0]
    run(p, title, size=15, bold=True, color=INK, font=FONT_TITLE)
    bb = slide.shapes.add_textbox(
        Inches(x + 0.22), Inches(top + 0.34), Inches(w - 0.4), Inches(h - (top - y) - 0.5)
    )
    tf = bb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run(p, body, size=12, color=MUTED)


def pill(slide, x, y, w, text):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.34))
    sh.adjustments[0] = 0.5
    fill(sh, TEAL_SOFT)
    box = slide.shapes.add_textbox(Inches(x), Inches(y + 0.04), Inches(w), Inches(0.26))
    p = box.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run(p, text, size=11, bold=True, color=TEAL)


class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = SW, SH
        self.page = 0
        self._pending = []

    def _n(self):
        self.page += 1
        return self.page

    def title(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        panel = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.2), 0, Inches(4.14), SH)
        fill(panel, SLATE)
        stripe = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.2), 0, Inches(0.1), SH)
        fill(stripe, TEAL)
        pill(s, 0.7, 1.55, 2.6, "COURSE 02")
        box = s.shapes.add_textbox(Inches(0.7), Inches(2.15), Inches(8.1), Inches(2.8))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, "HTML, CSS, JavaScript\n& Geobox GL", size=36, bold=True, color=WHITE, font=FONT_TITLE)
        p2 = tf.add_paragraph()
        p2.space_before = Pt(12)
        run(p2, "Build a mini map app — then implement Inquiry.", size=17, color=RGBColor(0xA8, 0xC0, 0xD0))
        side = s.shapes.add_textbox(Inches(9.55), Inches(2.2), Inches(3.4), Inches(3.8))
        tf = side.text_frame
        for i, t in enumerate(["HTML structure", "CSS layout", "JavaScript DOM", "Geobox GL SDK", "Inquiry mini-map"]):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(14)
            run(p, f"0{i+1}   {t}", size=14, color=WHITE)

    def section(self, num, title, blurb):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, SLATE)
        rail(s, TEAL)
        n = s.shapes.add_textbox(Inches(0.9), Inches(2.15), Inches(11), Inches(0.4))
        run(n.text_frame.paragraphs[0], f"PART  {num}", size=14, bold=True, color=TEAL)
        t = s.shapes.add_textbox(Inches(0.9), Inches(2.6), Inches(11), Inches(1.1))
        run(t.text_frame.paragraphs[0], title, size=38, bold=True, color=WHITE, font=FONT_TITLE)
        b = s.shapes.add_textbox(Inches(0.9), Inches(3.9), Inches(10), Inches(0.7))
        run(b.text_frame.paragraphs[0], blurb, size=18, color=RGBColor(0xB5, 0xCB, 0xD8))

    def slide(self, title, items, kicker=None, code=None, code_top=3.75, size=18, code_size=12):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        rail(s)
        heading(s, title, kicker)
        if code:
            bullets(s, items, top=1.38, height=max(0.65, code_top - 1.48), size=size)
            code_block(s, code, top=code_top, height=6.85 - code_top, size=code_size)
        else:
            bullets(s, items, size=size)
        self._pending.append((s, page))

    def agenda(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        page = self._n()
        bg(s, OFF)
        rail(s)
        heading(s, "Agenda", "Course path")
        items = [
            (1, "HTML", "Page structure and semantic tags"),
            (2, "CSS", "Style, box model, flex layout for UI"),
            (3, "JavaScript", "DOM, events, async API calls"),
            (4, "Geobox GL", "SDK build, Map, openMap"),
            (5, "Inquiry mini-map", "Same SQL flow as Geobox Inquiry"),
        ]
        # 2 + 3 layout
        pos = [(0.7, 1.45), (6.8, 1.45), (0.7, 3.55), (6.8, 3.55), (3.75, 5.55)]
        sizes = [(5.8, 1.85)] * 4 + [(5.8, 1.15)]
        for (n, t, b), (x, y), (w, h) in zip(items, pos, sizes):
            card(s, x, y, w, h, t, b, number=n)
        self._pending.append((s, page))

    def closing(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self._n()
        bg(s, INK)
        rail(s, TEAL)
        box = s.shapes.add_textbox(Inches(0.9), Inches(1.7), Inches(11.2), Inches(4.6))
        tf = box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run(p, "Takeaways", size=34, bold=True, color=WHITE, font=FONT_TITLE)
        for line in [
            "",
            "HTML structures the page · CSS layouts the panel + map",
            "JS connects UI events to Geobox API calls",
            "geobox.min.js = Server API · geobox-gl.js = Map SDK",
            "Inquiry mini-map = AOI + INTERSECTS query via executeQuery",
            "",
            "Questions?",
        ]:
            p2 = tf.add_paragraph()
            p2.space_after = Pt(5)
            c = ACCENT if line == "Questions?" else RGBColor(0xB8, 0xCB, 0xD8)
            run(p2, line, size=22 if line == "Questions?" else 17, bold=(line == "Questions?"), color=c)

    def finish(self, path):
        global TOTAL
        TOTAL = self.page
        for s, page in self._pending:
            footer(s, page)
        self.prs.save(path)
        print(path)
        print(f"slides: {TOTAL}")


def build():
    d = Deck()
    d.title()
    d.agenda()

    # ========== HTML ==========
    d.section("01", "HTML", "Structure of every web page")

    d.slide("What is HTML?", [
        "HyperText Markup Language — the skeleton of a page",
        "Tags describe content: headings, paragraphs, inputs, divs",
        "Browser reads HTML, then paints with CSS, then runs JS",
    ], kicker="Basics", size=20)

    d.slide("Document structure", [
        "Every page needs doctype, html, head, and body",
    ], kicker="Skeleton", code="""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Inquiry Mini Map</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <!-- visible content here -->
</body>
</html>""", code_top=2.95, size=16, code_size=12)

    d.slide("Useful tags for our app", [
        "div — layout containers (map host, side panel)",
        "button / input / select / label — Inquiry form controls",
        "ul / li — layer checklist",
        "script / link — load Geobox assets",
    ], kicker="Elements", size=19)

    d.slide("Mini-map HTML layout", [
        "Full-page map + floating Inquiry panel",
    ], kicker="Markup goal", code="""<div id="app">
  <aside id="panel">
    <h1>Inquiry</h1>
    <label>Layers</label>
    <div id="layer-list"></div>
    <label>Radius (m)</label>
    <input id="radius" type="number" value="500" />
    <button id="draw-aoi">Draw AOI</button>
    <button id="run-inquiry">Run Inquiry</button>
    <p id="status"></p>
  </aside>
  <div id="map"></div>
</div>""", code_top=2.9, size=15, code_size=12)

    # ========== CSS ==========
    d.section("02", "CSS", "Look and layout")

    d.slide("What is CSS?", [
        "Cascading Style Sheets — visual rules for HTML",
        "Selectors target elements; properties set appearance",
        "For maps: make #map fill the screen, panel float on top",
    ], kicker="Basics", size=20)

    d.slide("Selectors", [
        "element · .class · #id · parent child",
    ], kicker="Targeting", code="""#map { height: 100%; }
.panel { width: 320px; }
button.primary { background: #0d9488; }
#panel button { margin-top: 8px; }""", code_top=3.25, size=19, code_size=14)

    d.slide("Box model", [
        "content → padding → border → margin",
        "Use box-sizing: border-box for predictable widths",
    ], kicker="Layout math", code="""* { box-sizing: border-box; }
.card {
  width: 320px;
  padding: 16px;
  border: 1px solid #d7e0e8;
  margin: 12px;
}""", code_top=3.25, size=18, code_size=13)

    d.slide("Flex layout for the app shell", [
        "Side panel + map row · map grows to fill space",
    ], kicker="CSS", code="""html, body, #app { height: 100%; margin: 0; }
#app { display: flex; }
#panel {
  width: 320px; padding: 16px;
  background: #0b1f33; color: #fff;
  overflow: auto; z-index: 2;
}
#map { flex: 1; min-width: 0; height: 100%; }""", code_top=3.15, size=17, code_size=13)

    d.slide("Panel polish", [
        "Readable form spacing · primary button accent",
    ], kicker="UI", code="""#panel label { display: block; margin-top: 12px; font-size: 12px; }
#panel input, #panel select {
  width: 100%; padding: 8px; margin-top: 4px;
}
#run-inquiry {
  width: 100%; margin-top: 16px; padding: 10px;
  background: #0d9488; color: #fff; border: 0; cursor: pointer;
}""", code_top=3.15, size=17, code_size=12)

    # ========== JS ==========
    d.section("03", "JavaScript", "Behavior and API calls")

    d.slide("What is JavaScript?", [
        "Language of the browser — responds to clicks, talks to APIs",
        "Reads/writes the DOM (HTML tree)",
        "async/await for Geobox server requests",
    ], kicker="Basics", size=20)

    d.slide("Variables & types", [
        "Prefer const · use let when reassigning",
    ], kicker="Syntax", code="""const mapId = 'xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx';
let radius = 500;
const layers = ['wells', 'parcels'];
const ready = true;
const feature = { type: 'Feature', geometry: { type: 'Point', coordinates: [51.4, 35.7] } };""", code_top=3.25, size=18, code_size=12)

    d.slide("Functions", [
        "Named functions · arrow functions · async functions",
    ], kicker="Reuse", code="""function setStatus(msg) {
  document.getElementById('status').textContent = msg;
}

const meters = (n) => Number(n) || 0;

async function loadMap() {
  const mapObj = await server.getMap(mapId);
  await map.openMap(mapObj);
}""", code_top=3.15, size=17, code_size=13)

    d.slide("DOM & events", [
        "Find elements · listen for clicks · update UI",
    ], kicker="Interaction", code="""const runBtn = document.getElementById('run-inquiry');
const radiusInput = document.getElementById('radius');

runBtn.addEventListener('click', async () => {
  const radius = meters(radiusInput.value);
  setStatus('Running inquiry…');
  await runInquiry(radius);
});""", code_top=3.2, size=17, code_size=13)

    d.slide("async / await", [
        "Server calls return Promises — await them in order",
        "Wrap risky calls in try / catch",
    ], kicker="Async", code="""async function runInquiry(radius) {
  try {
    const aoi = await createAoiLayer(drawnFeature);
    if (radius > 0) {
      await bufferAoi(aoi.uuid, radius);
    }
    await inquireLayer(targetLayerUuid, aoi.uuid);
    setStatus('Done');
  } catch (err) {
    setStatus(err.message || 'Inquiry failed');
  }
}""", code_top=3.1, size=16, code_size=12)

    d.slide("JSON", [
        "executeQuery body and GeoJSON features are JSON objects",
    ], kicker="Data", code="""const payload = {
  sql: 'SELECT layer.geom, layer.* FROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)',
  params: [
    { name: 'layer', type: 'Layer', value: layerUuid },
    { name: 'intersect', type: 'Layer', value: aoiUuid }
  ]
};
// JSON.stringify(payload) when sending raw HTTP
// Geobox.Server helpers accept objects directly""", code_top=3.15, size=15, code_size=11)

    # ========== Geobox GL ==========
    d.section("04", "Geobox GL SDK", "Map in the browser")

    d.slide("Two libraries", [
        "geobox.min.js — Geobox.Server (API: maps, layers, executeQuery)",
        "geobox-gl.js + geobox-gl.css — geoboxgl.Map (map UI & rendering)",
        "Basic example lives in geobox-gl-js/examples/basic",
    ], kicker="Architecture", size=18)

    d.slide("Use the build files", [
        "Build the SDK, then copy assets into your mini-app folder",
    ], kicker="examples/basic", code="""# from geobox-gl-js root
npm run start
# or: npm run dev

copy build\\dev\\geobox-gl.js examples\\basic\\
copy build\\dev\\geobox-gl.css examples\\basic\\

# serve the folder
npx serve examples/basic""", code_top=3.15, size=17, code_size=13)

    d.slide("HTML assets (like basic example)", [
        "CSS + Geobox JS + Geobox GL + a map div",
    ], kicker="Shell", code="""<link rel="stylesheet" href="geobox-gl.css" />
<script src="https://api.geobox.ir/libs/geobox-js/geobox.min.js"></script>
<script src="geobox-gl.js"></script>

<div id="map"></div>""", code_top=3.25, size=18, code_size=13)

    d.slide("Connect Geobox.Server", [
        "origin + accessToken (refresh when expired)",
    ], kicker="Auth", code="""const server = new Geobox.Server({
  origin: 'https://api.geobox.ir'  // or your API origin
});
server.accessToken = 'YOUR_ACCESS_TOKEN';
// alternative: server.apikey = 'YOUR_API_KEY';""", code_top=3.25, size=18, code_size=13)

    d.slide("Create geoboxgl.Map", [
        "container · server · userId · options",
    ], kicker="Constructor", code="""const map = new geoboxgl.Map('map', server, USER_ID, {
  theme: 'dark',
  lang: 'en',
  radius: 2,
  controls: ['basemaps', 'legend', 'zoom_controls', 'compass'],
  settingsControl: false,
  appearanceControl: false,
});""", code_top=3.2, size=17, code_size=13)

    d.slide("Load a saved map", [
        "Constructor alone is an empty shell — call openMap",
    ], kicker="openMap", code="""async function initMap() {
  const mapObj = await server.getMap('YOUR_MAP_UUID');
  await map.openMap(mapObj);
}
initMap();""", code_top=3.3, size=19, code_size=14)

    d.slide("Useful controls for a mini-app", [
        "Keep the toolbar small — Inquiry UI lives in your HTML panel",
    ], kicker="controls[]", code="""controls: [
  'basemaps',
  'legend',
  'searchbar',
  'zoom_controls',
  'compass',
  'scalebar',
  'minimap'   // overview control (optional)
]""", code_top=3.2, size=18, code_size=13)

    # ========== Inquiry mini-map ==========
    d.section("05", "Inquiry mini-map", "Implement the Geobox Inquiry flow")

    d.slide("Goal of this mini-app", [
        "Standalone HTML/CSS/JS page with Geobox GL map",
        "Side panel: pick layers, draw AOI, set radius, run Inquiry",
        "Same SQL contract as Geobox Inquiry tool",
        "Show matching features on the map / as a result layer",
    ], kicker="Project", size=19)

    d.slide("Inquiry flow (same idea as Geobox)", [
        "1. User selects target layer(s)",
        "2. User draws / picks AOI geometry",
        "3. If point → require radius → buffer AOI",
        "4. executeQuery with INTERSECTS join",
        "5. Save or display matching features",
    ], kicker="Runtime", size=19)

    d.slide("Step A — draw / capture AOI", [
        "Use map draw tools or click a feature as AOI",
        "Store a GeoJSON Feature in a variable",
    ], kicker="Geometry", code="""let aoiFeature = null;

// After draw finishes (sketch / draw control callback):
function onAoiReady(feature) {
  aoiFeature = feature; // GeoJSON Feature
  setStatus('AOI ready');
}""", code_top=3.25, size=17, code_size=13)

    d.slide("Step B — create temporary AOI layer", [
        "Inquiry SQL needs an AOI Layer UUID (intersect param)",
    ], kicker="API", code="""async function createAoiLayer(feature) {
  const layer = await server.createVector({
    name: 'inquiry_aoi_' + Date.now(),
    layer_type: feature.geometry.type === 'Point' ? 'Point' : 'Polygon',
  });
  const vector = await server.getVector(layer.uuid);
  await vector.createFeature(feature);
  return layer; // { uuid, ... }
}""", code_top=3.15, size=16, code_size=12)

    d.slide("Step C — optional buffer (points)", [
        "Same buffer SQL used before Inquiry join",
    ], kicker="ST_Buffer", code="""async function bufferAoi(aoiUuid, distanceMeters) {
  return server.executeQuery({
    sql: `SELECT layer.*,
      (ST_Buffer((ST_Transform(geom,4326))::geography, distance))::geometry
      FROM layer`,
    params: [
      { name: 'layer', type: 'Layer', value: aoiUuid },
      { name: 'distance', type: 'Float', value: distanceMeters }
    ],
  });
  // create a new polygon layer from the buffer feature, use that UUID next
}""", code_top=3.0, size=15, code_size=11)

    d.slide("Step D — Inquiry SQL", [
        "Keep source geometries · INTERSECTS against AOI",
    ], kicker="Core query", code="""SELECT layer.geom, layer.*
FROM layer
JOIN intersect
  ON INTERSECTS(layer.geom, intersect.geom);""", code_top=3.35, size=18, code_size=14)

    d.slide("Step E — executeQuery call", [
        "layer = target features · intersect = AOI (or buffered AOI)",
    ], kicker="API", code="""async function inquireLayer(layerUuid, aoiUuid) {
  return server.executeQuery({
    sql: 'SELECT layer.geom, layer.*\\nFROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)',
    params: [
      { name: 'layer', type: 'Layer', value: layerUuid },
      { name: 'intersect', type: 'Layer', value: aoiUuid }
    ],
    geom_name: 'geom',
    skip_geometry: false,  // true if you only need attributes
  });
}""", code_top=3.0, size=15, code_size=11)

    d.slide("Step F — save result layer (optional)", [
        "Same SQL via saveQueryAsLayer — result appears on the map",
    ], kicker="Persist", code="""await server.saveQueryAsLayer({
  sql: 'SELECT layer.geom, layer.*\\nFROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)',
  params: [
    { name: 'layer', type: 'Layer', value: layerUuid },
    { name: 'intersect', type: 'Layer', value: aoiUuid }
  ],
  geom_name: 'geom',
  layer_name: 'inquiry_result_' + Date.now(),
  layer_type: 'Point' // match source layer type
});""", code_top=3.05, size=15, code_size=11)

    d.slide("Wire the Run button", [
        "HTML button → JS handler → Inquiry steps in order",
    ], kicker="Putting it together", code="""document.getElementById('run-inquiry').onclick = async () => {
  if (!aoiFeature) return setStatus('Draw AOI first');
  const radius = Number(document.getElementById('radius').value) || 0;
  let aoi = await createAoiLayer(aoiFeature);
  if (aoiFeature.geometry.type === 'Point') {
    if (radius <= 0) return setStatus('Radius required for point AOI');
    aoi = await createBufferedAoiLayer(aoi.uuid, radius);
  }
  for (const layerUuid of selectedLayerUuids) {
    await inquireLayer(layerUuid, aoi.uuid);
    // or saveQueryAsLayer(...) then refresh map layers
  }
  setStatus('Inquiry finished');
};""", code_top=2.95, size=14, code_size=11)

    d.slide("Why this matches Geobox Inquiry", [
        "Same INTERSECTS join — not ST_Intersection clip",
        "Same Layer + intersect params for executeQuery",
        "Same point → buffer → inquire sequence",
        "Mini-app UI is yours (HTML/CSS); map engine is Geobox GL",
    ], kicker="Design", size=19)

    d.slide("Suggested file layout", [
        "Course demo lives in presentations/inquiry-minimap",
    ], kicker="Project", code="""presentations/inquiry-minimap/
  index.html          # panel + #map
  styles.css          # flex shell + panel
  app.js              # server, map, inquiry flow
  config.js           # origin, mapId, token
  geobox-gl.js        # SDK build
  geobox-gl.css

# run:  npx serve presentations/inquiry-minimap""", code_top=3.05, size=16, code_size=12)

    d.slide("Practice checklist", [
        "Open presentations/inquiry-minimap and refresh config.js token",
        "npx serve presentations/inquiry-minimap",
        "Select layers · draw AOI · Run Inquiry",
        "Confirm INTERSECTS SQL + optional saveQueryAsLayer",
        "Tweak HTML/CSS panel · re-test the flow",
    ], kicker="Lab", size=19)

    d.closing()
    d.finish(r"d:\geo\presentations\HTML-CSS-JS-Geobox-Inquiry.pptx")


if __name__ == "__main__":
    build()
