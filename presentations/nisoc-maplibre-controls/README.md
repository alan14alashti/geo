# NISOC Geobox GL Map Controls

Simple full-page **Geobox GL** map for NISOC training.

Same SDK files as `nisoc-nearest-assets` / `nisoc-minimap`:

- `geobox-gl.js`
- `geobox-gl.css`
- CDN `geobox.min.js` (Geobox.Server)

No side panel — controls are **hardcoded in `config.js`** and passed into `geoboxgl.Map` at init.

## Assets

| File | Role |
| --- | --- |
| `geobox-gl.js` / `geobox-gl.css` | Geobox GL map UI (vendored, same as nearest-assets) |
| `styles.css` | Full-page `#map` |
| `config.js` | origin, mapId, userId, accessToken, controls[] |
| `app.js` | Server + Map + openMap |
| `index.html` | فارسی |
| `index.en.html` | English |

## Controls (edit the array in config)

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

Remove a name from the array to hide that control.

## Run

```bash
cd presentations/nisoc-maplibre-controls
npx serve .
```

Open `index.en.html` or `index.html`.  
Refresh `accessToken` in `config.js` when it expires.

## Course deck

| File | Topic |
| --- | --- |
| `../NISOC-MapLibre-Controls-EN.pptx` | Geobox GL map + hardcoded controls (NISOC style) |

```bash
python3 ../create_nisoc_maplibre_controls_pptx.py
```
