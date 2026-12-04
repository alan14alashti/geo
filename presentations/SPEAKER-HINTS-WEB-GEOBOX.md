# Speaker hints — HTML, CSS, JS & Geobox Inquiry mini-map

Present with: `HTML-CSS-JS-Geobox-Inquiry.pptx`  
Follows the SQL course. Pace ≈ **55–70 minutes**.

**Live demo folder:** `presentations/inquiry-minimap/`  
Run: `npx serve presentations/inquiry-minimap` (edit `config.js` token first).

Do **not** paste real access tokens on screen — use placeholders.

---

## Opening

**Title** — After SQL/PostGIS, we build UI and put Inquiry on a real map.  
**Agenda** — Five parts. Finish line = mini-map that runs the same Inquiry SQL.

---

## Part 01 — HTML

| Slide | Say |
|---|---|
| What is HTML? | Skeleton only. CSS paints. JS acts. |
| Document structure | Walk `<!DOCTYPE>` → `head` (meta, title, css) → `body`. |
| Useful tags | Focus on what the mini-app needs: `div`, form controls, `script`. |
| Mini-map HTML layout | Point at panel vs `#map`. This is the app shell we style next. |

**Bridge:** “Structure ready — make it look like a product.”

---

## Part 02 — CSS

| Slide | Say |
|---|---|
| What is CSS? | Rules attached to selectors. |
| Selectors | `#id` for unique pieces (`#map`, `#panel`). |
| Box model | `border-box` avoids width surprises. |
| Flex layout | Critical: `#app { display:flex }` · `#map { flex:1 }`. |
| Panel polish | Labels, inputs, primary Run button. |

**Bridge:** “Static layout works — now behavior.”

---

## Part 03 — JavaScript

| Slide | Say |
|---|---|
| What is JS? | Clicks → functions → Geobox API. |
| Variables | `const` by default; show a GeoJSON Feature object. |
| Functions | Sync helpers + `async loadMap`. |
| DOM & events | `getElementById` + `click` → `runInquiry`. |
| async/await | Order matters: AOI → buffer → inquire. try/catch for status text. |
| JSON | executeQuery payload is just an object. |

**Bridge:** “We can call APIs — load the map SDK.”

---

## Part 04 — Geobox GL SDK

| Slide | Say |
|---|---|
| Two libraries | Server SDK vs Map SDK. Both required. |
| Use the build files | From `geobox-gl-js`: build → copy into `examples/basic` (or your folder) → `npx serve`. |
| HTML assets | Same three includes as the basic example. |
| Geobox.Server | `origin` + `accessToken`. Token expires — refresh offline. |
| geoboxgl.Map | container id, server, userId, slim `controls`. |
| openMap | `getMap(uuid)` then `openMap`. Empty shell without this. |
| Controls | Keep toolbar light; Inquiry UI is **our** HTML panel. |

**Demo (if network allows):** open `examples/basic`, show map load.

**Bridge:** “Map works — implement Inquiry like Geobox does.”

---

## Part 05 — Inquiry mini-map (climax)

| Slide | Say |
|---|---|
| Goal | Small standalone app, same Inquiry contract. |
| Flow | Layers → AOI → buffer if point → INTERSECTS query → show/save. |
| Draw AOI | Store GeoJSON Feature. Don’t over-detail draw API — concept first. |
| Temp AOI layer | Inquiry needs a Layer UUID for `intersect`. |
| Buffer | Point AOI + radius → polygon AOI via `ST_Buffer` executeQuery. |
| Core SQL | Read aloud: `SELECT layer.geom, layer.* … INTERSECTS`. |
| executeQuery | Two params: `layer`, `intersect`. |
| saveQueryAsLayer | Optional persistence so results appear as a map layer. |
| Wire Run button | Walk the `onclick` sequence once, slowly. |
| Why it matches | Same SQL / params / buffer order as Geobox Inquiry. |
| File layout | `index.html`, `styles.css`, `app.js`, copied `geobox-gl.*`. |
| Checklist | Lab homework list — leave on screen. |

### 20-second whiteboard
```
[Panel: layers, radius, Run]     [#map Geobox GL]
              │
              ▼
     AOI Feature → temp Layer
              │
     (point?) → Buffer Layer
              │
     executeQuery INTERSECTS
              │
         result features
```

---

## Closing

HTML/CSS/JS → Geobox GL → Inquiry SQL.  
Q&A. Offer to scaffold `inquiry-minimap/` next session if they want code files.

### Recovery lines
- **Too much SDK detail?** “Remember only: Server for data, Map for view, executeQuery for Inquiry.”  
- **Draw API questions?** “Any path that gives a GeoJSON Feature is fine for this course.”  
- **Token errors?** “Expired token — replace `accessToken`, reload.”

---

## Timing

| Block | Minutes |
|---|---|
| Open + HTML | 8 |
| CSS | 8 |
| JavaScript | 12 |
| Geobox GL | 12 |
| Inquiry mini-map | 15 |
| Q&A | 5+ |
