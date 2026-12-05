# Geobox Server JS — get layer, edit & delete features

Materials for the **Geobox API for JavaScript** (`geobox.min.js` / `Geobox.Server`).

Docs: [Geobox API for JavaScript](https://en.geobox.ir/developers/docs-category/geobox-api-for-javascript/)

## Flow

1. Connect `Geobox.Server` (hardcoded token in the scripts)
2. **Get** a vector layer by UUID (`getVectorLayer` / `getVector`)
3. **Edit** a feature (`updateFeatureProps` / `updateFeature`)
4. **Delete** a feature (`deleteFeature`)

No upload / publish in this lesson — use a layer that already exists in the portal.

## Layout

```
geobox-server-js/
├── README.md
├── flow/
│   ├── 01-setup-server.js
│   ├── 02-get-vector-layer.js
│   ├── 03-edit-feature.js
│   ├── 04-delete-feature.js
│   └── complete-flow.js
└── (deck) ../Geobox-Server-JS-SDK.pptx
```

## Run the complete flow

Load `geobox.min.js`, then run `flow/complete-flow.js` (replace `LAYER_UUID` and refresh `accessToken` when needed).

```html
<script src="https://api.geobox.ir/libs/geobox-js/geobox.min.js"></script>
<script src="flow/complete-flow.js"></script>
```

## Key SDK calls

| Step | API |
|------|-----|
| Auth | `new Geobox.Server({ origin })` + `server.accessToken` |
| Load | `server.getVectorLayer(uuid)` or `server.getVector(uuid)` |
| List | `vectorLayer.getFeatures({ … })` |
| Edit | `vectorLayer.updateFeatureProps(id, props)` |
| Delete | `vectorLayer.deleteFeature(id)` |

## Generate the PowerPoint

```bash
python3 presentations/create_geobox_server_js_pptx.py
```
