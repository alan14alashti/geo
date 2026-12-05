# NISOC Geobox GL Map Controls

Simple full-page Geobox GL map. No `config.js` — everything is hardcoded in `app.js`.

Same SDK files as `nisoc-nearest-assets`:

- `geobox-gl.js` / `geobox-gl.css`
- CDN `geobox.min.js`

## Files

| File | Role |
| --- | --- |
| `index.en.html` / `index.html` | Page shell + `#map` |
| `app.js` | Server, Map, controls, openMap (all hardcoded) |
| `geobox-gl.js` / `geobox-gl.css` | Geobox GL SDK |
| `styles.css` | Full-page map |

## Edit controls

In `app.js`, change the `controls` array:

```js
controls: [
  "basemaps",
  "legend",
  "zoom_controls",
  "compass",
  "scalebar",
  "minimap",
],
```

Refresh `accessToken` in `app.js` when it expires.

## Run

```bash
cd presentations/nisoc-maplibre-controls
npx serve .
```

## Deck

`../NISOC-MapLibre-Controls-EN.pptx` — regenerate with:

```bash
python3 ../create_nisoc_maplibre_controls_pptx.py
```
