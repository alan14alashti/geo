# Geobox Server JS — GeoJSON lifecycle

Presentation materials for the **Geobox API for JavaScript** (`geobox.min.js` / `Geobox.Server`).

Docs: [Geobox API for JavaScript](https://en.geobox.ir/developers/docs-category/geobox-api-for-javascript/)

## What this folder covers

End-to-end flow used by **geobox-client** (geoboxServer layer + map store) and the NISOC mini-apps:

1. Connect `Geobox.Server`
2. **Upload** a GeoJSON file (`uploadFile`)
3. **Publish** it as a vector layer (`publishFile` + task poll)
4. **Edit** a feature (`updateFeature` / `updateFeatureProps`)
5. **Delete** a feature (`deleteFeature`)

## Layout

```
geobox-server-js/
├── README.md
├── sample-data/
│   └── cities.geojson          # sample Point layer
├── flow/
│   ├── 01-setup-server.js
│   ├── 02-upload-geojson.js
│   ├── 03-publish-vector-layer.js
│   ├── 04-edit-feature.js
│   ├── 05-delete-feature.js
│   └── complete-flow.js        # wires all steps
└── (deck) ../Geobox-Server-JS-SDK.pptx
```

## Generate the PowerPoint

From the `presentations/` folder:

```bash
python3 create_geobox_server_js_pptx.py
```

Output: `presentations/Geobox-Server-JS-SDK.pptx`

## Run the flow (browser sketch)

```html
<link rel="stylesheet" href="https://api.geobox.ir/libs/geobox-gl/geobox-gl.min.css" />
<script src="https://api.geobox.ir/libs/geobox-js/geobox.min.js"></script>
<script src="https://api.geobox.ir/libs/geobox-gl/geobox-gl.min.js"></script>

<input id="geojson" type="file" accept=".geojson,application/json" />
<button id="run">Run lifecycle</button>
<div id="map" style="width:100%;height:60vh"></div>

<script type="module">
  import { bindDemoUi } from "./flow/complete-flow.js";
  // Set CONFIG.accessToken inside complete-flow.js first
  bindDemoUi();
</script>
```

## Key SDK calls

| Step | API |
|------|-----|
| Auth | `new Geobox.Server({ origin })` + `server.accessToken` |
| Upload | `server.uploadFile(FormData)` → `file.uuid` |
| Publish | `server.publishFile(uuid, FormData)` → task → vector layer |
| Wait | `server.getTaskStatus` / `server.getTask` |
| Load | `server.getVectorLayer(uuid)` or `server.getVector(uuid)` |
| Edit | `vector.updateFeature` / `updateFeatureProps` / `updateFeatureGeometry` |
| Delete | `vector.deleteFeature(id)` |
| Map | `map.addVectorLayer(vectorLayer, options)` |

## Related in this repo

- `presentations/nisoc-minimap/` — live `Geobox.Server` + `createFeature` usage
- `presentations/create_nisoc_web_pptx.py` — sibling Geobox GL training deck
