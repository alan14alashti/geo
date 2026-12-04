# Inquiry Mini Map

Standalone HTML / CSS / JS demo for the **HTML · CSS · JS · Geobox** course.

Implements the Geobox **Inquiry** flow:

1. Open a Geobox map with Geobox GL  
2. Select vector/view layers  
3. Draw a **point** or **polygon** AOI  
4. Point AOI → `ST_Buffer` (meters)  
5. Run:

```sql
SELECT layer.geom, layer.*
FROM layer
JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)
```

6. Optional `saveQueryAsLayer` + on-map preview  

## Files

| File | Role |
| --- | --- |
| `index.html` | Panel + `#map` |
| `styles.css` | Layout / panel UI |
| `app.js` | Map + Inquiry logic |
| `config.js` | `origin`, `mapId`, `userId`, `accessToken` |
| `geobox-gl.js` / `geobox-gl.css` | Geobox GL SDK build |

Course deck (English): `../NISOC-HTML-CSS-JS-EN.pptx`  
Descriptions are on each slide for reading in class (no separate speaker-hint files).

## Configure

Edit `config.js` — refresh `accessToken` when it expires.

## Run

From this folder:

```bash
cd d:\geo\presentations\inquiry-minimap
npx serve .
```

Or from the repo root:

```bash
npx serve presentations/inquiry-minimap
```

| Page | URL path |
| --- | --- |
| English (LTR) | `/` or `/index.html` |
| Persian RTL | `/index.fa.html` |

Persian UI uses `lang="fa" dir="rtl"` and Geobox GL `lang: "fa"`. Shared logic is in `app.js`.

## Refresh SDK assets (optional)

Copy latest build from `geobox-gl-js`:

```bash
copy d:\geobox\geobox-gl-js\build\dev\geobox-gl.js d:\geo\presentations\inquiry-minimap\
copy d:\geobox\geobox-gl-js\build\dev\geobox-gl.css d:\geo\presentations\inquiry-minimap\
```

Or from the SDK basic example:

```bash
copy d:\geobox\geobox-gl-js\examples\basic\geobox-gl.js d:\geo\presentations\inquiry-minimap\
copy d:\geobox\geobox-gl-js\examples\basic\geobox-gl.css d:\geo\presentations\inquiry-minimap\
```

## Notes

- AOI coordinates are converted to **Web Mercator** before `createFeature` (same as geobox-client).
- Polygon layers use **MultiPolygon** features.
- Inquiry keeps source geometries (`layer.geom`), not `ST_Intersection` clips.
- `geobox.min.js` loads from `https://api.geobox.ir/libs/geobox-js/geobox.min.js`.
