# NISOC MapLibre Controls

Minimal map shell for **National Iranian South Oil Company (NISOC)** training.

Same panel + `#map` layout as `nisoc-minimap`, but **only** loads MapLibre GL and shows standard controls — no Geobox Server, no Inquiry.

## Assets

| File | Role |
| --- | --- |
| `maplibre-gl.js` | MapLibre GL JS (vendored) |
| `maplibre-gl.css` | MapLibre GL styles (vendored) |
| `styles.css` | NISOC panel chrome |
| `config.js` | Center, zoom, style URL, default controls |
| `app.js` | Create map + attach controls |
| `index.html` | فارسی RTL |
| `index.en.html` | English LTR |

## Controls covered

- `NavigationControl` — zoom + compass  
- `ScaleControl` — metric scale bar  
- `FullscreenControl`  
- `GeolocateControl`  
- `AttributionControl`  

Toggle them in the side panel, then click **Apply controls**.

## Run

```bash
cd presentations/nisoc-maplibre-controls
npx serve .
```

Open `http://localhost:3000/index.en.html` (or `index.html` for Persian).

Default style: `https://demotiles.maplibre.org/style.json` (no API key).  
Edit `config.js` to point at MapTiler / Geobox / other style JSON when needed.

## Course deck

| File | Topic |
| --- | --- |
| `../NISOC-MapLibre-Controls-EN.pptx` | MapLibre map + controls (NISOC style) |

Regenerate:

```bash
python3 ../create_nisoc_maplibre_controls_pptx.py
```
