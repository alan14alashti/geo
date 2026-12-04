# Speaker hints — NISOC HTML / CSS / JavaScript & Geobox

Present with:
- `NISOC-HTML-CSS-JS.pptx` (FA)
- `NISOC-HTML-CSS-JS-EN.pptx` (EN)

Title slide: **Prepared for NISOC** / **ارائه برای NISOC**.  
Richer web fundamentals (~59 slides). Pace ≈ **90–110 minutes** (or split into two sessions).

**Live demos:**
- `presentations/nisoc-minimap/`
- `presentations/nisoc-nearest-assets/`

Never paste real tokens on screen.

---

## Opening

**Title** — After SQL/PostGIS, build UI and put Inquiry on a real NISOC map.  
**Agenda** — HTML → CSS → JS → Geobox GL → NISOC mini-apps.

---

## Part 01 — HTML (richer)

| Theme | Say |
|---|---|
| What / browser model | Skeleton → paint → behavior. DOM is the live tree. |
| Skeleton & syntax | Walk doctype → head → body; tags, attributes, void elements. |
| Semantic HTML | aside/panel vs #map; meaning beats div soup. |
| Content & forms | Headings, lists, labels; type=button for Inquiry actions. |
| Hooks & a11y | id/class/data-*; lang=fa/en; label pairing. |
| Shell | Show the NISOC panel + map markup we will style next. |

**Bridge:** “Structure ready — make it look like a product.”

---

## Part 02 — CSS (richer)

| Theme | Say |
|---|---|
| What / where | External CSS preferred; cascade decides winners. |
| Selectors & specificity | #id for unique pieces; later rule vs higher specificity. |
| Tokens & box model | CSS variables (NISOC navy/gold); border-box. |
| Display / position | z-index keeps panel above map. |
| Flex shell | Critical: `#app { display:flex }` · `#map { flex:1 }`. |
| Flex tools + Grid | Toolbar alignment; results grids. |
| Polish / motion / responsive | Gold CTA; short transitions; mobile stack. |
| RTL | direction:rtl for Persian; logical properties. |

**Bridge:** “Static layout works — now behavior.”

---

## Part 03 — JavaScript (richer)

| Theme | Say |
|---|---|
| What / load order | geobox.min → geobox-gl → config → app. |
| Vars / operators / data | const default; GeoJSON Feature object; filter/map layers. |
| Functions / DOM / events | setStatus helper; click → async Inquiry. |
| async / JSON / errors | Order: AOI → buffer → inquire; try/catch → status text. |
| config.js | Tokens stay in config — not on slides. |

**Bridge:** “We can call APIs — load the map SDK.”

---

## Part 04 — Geobox GL

| Slide | Say |
|---|---|
| Two libraries | Server SDK vs Map SDK. Both required. |
| Build files | Copy geobox-gl.js/css into mini-app · `npx serve`. |
| Server + Map + openMap | Empty shell without openMap. |
| Controls | Keep toolbar light; Inquiry UI is **our** HTML panel. |

---

## Part 05 — NISOC mini-apps

| Theme | Say |
|---|---|
| Two demos | Inquiry = INTERSECTS (HSE). Nearest = ST_DWithin + distance (planning). |
| Flow + SQL + executeQuery | Same contract as SQL course climax. |
| Wire Run button | HTML → JS → ordered awaits. |
| Lab checklist | Serve both folders; tweak CSS; re-test. |

**Close** — Operators use the panel; engineers understand HTML/CSS/JS under it.
