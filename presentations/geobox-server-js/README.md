# Geobox Server JS — get layer, edit & delete features

One runnable Node script for the **Geobox Server** feature flow, using the same `Geobox.Server` object as geobox-client’s geoboxServer store.

Docs: [Geobox API for JavaScript](https://en.geobox.ir/developers/docs-category/geobox-api-for-javascript/)

## Flow

1. `new Geobox.Server({ origin })` + `server.accessToken`
2. **Get** vector layer — `server.getVectorLayer(uuid)`
3. **List** features — `vectorLayer.getFeatures(…)`
4. **Edit** — `vectorLayer.updateFeatureProps(id, props)`
5. **Delete** — `vectorLayer.deleteFeature(id)`

No upload / publish — use a layer that already exists in the portal.

## Run

```bash
cd presentations/geobox-server-js
node index.js
```

Requires Node 18+ (built-in `fetch`). Loads local `geobox.min.js` (same SDK as the CDN).

Edit hardcoded values in `index.js`:

- `server.accessToken` — refresh when expired  
- `LAYER_UUID` — your vector layer uuid from the portal  

## Files

```
geobox-server-js/
├── README.md
├── index.js          # runnable: node index.js
├── geobox.min.js     # Geobox.Server SDK
└── (deck) ../Geobox-Server-JS-SDK.pptx
```

## Key SDK calls

| Step | API |
|------|-----|
| Auth | `new Geobox.Server({ origin })` + `server.accessToken` |
| Load | `server.getVectorLayer(uuid)` |
| List | `vectorLayer.getFeatures({ … })` |
| Edit | `vectorLayer.updateFeatureProps(id, props)` |
| Delete | `vectorLayer.deleteFeature(id)` |

## Generate the PowerPoint

```bash
python3 presentations/create_geobox_server_js_pptx.py
```
