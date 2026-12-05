# NISOC MapLibre Controls

Simple full-page **MapLibre GL** map for NISOC training.

No side panel — controls are **hardcoded in `config.js`** and attached when the map initializes.

## Assets

| File | Role |
| --- | --- |
| `maplibre-gl.js` | MapLibre GL JS (vendored) |
| `maplibre-gl.css` | MapLibre GL styles (vendored) |
| `styles.css` | Full-page `#map` |
| `config.js` | Center, zoom, style URL, which controls to show |
| `app.js` | Create map + add hardcoded controls |
| `index.html` | فارسی |
| `index.en.html` | English |

## Controls (set true/false in config)

```js
controls: {
  navigation: true,  // NavigationControl
  scale: true,       // ScaleControl
  fullscreen: true,  // FullscreenControl
  geolocate: true,   // GeolocateControl
  attribution: true, // AttributionControl
}
```

## Run

```bash
cd presentations/nisoc-maplibre-controls
npx serve .
```

Open `index.en.html` or `index.html`.

Default style: `https://demotiles.maplibre.org/style.json` (no API key).

## Course deck

| File | Topic |
| --- | --- |
| `../NISOC-MapLibre-Controls-EN.pptx` | MapLibre map + controls (NISOC style) |

```bash
python3 ../create_nisoc_maplibre_controls_pptx.py
```
