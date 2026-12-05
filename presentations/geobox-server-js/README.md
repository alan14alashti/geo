# Geobox Server JS — get layer, edit & delete features

One runnable Node script for the **Geobox Server** feature flow.

Docs: [Geobox API for JavaScript](https://en.geobox.ir/developers/docs-category/geobox-api-for-javascript/)

## Flow

1. **Get** vector layer by UUID  
2. **List** features  
3. **Edit** feature properties  
4. **Delete** feature  

No upload / publish — use a layer that already exists in the portal.

## Run

```bash
cd presentations/geobox-server-js
node index.js
```

Requires Node 18+ (built-in `fetch`). No npm install.

Edit hardcoded values at the top of `index.js`:

- `ACCESS_TOKEN` — refresh when expired  
- `LAYER_UUID` — your vector layer uuid from the portal  

## Files

```
geobox-server-js/
├── README.md
├── index.js                 # runnable: node index.js
└── (deck) ../Geobox-Server-JS-SDK.pptx
```

## API used (same as geobox.min.js)

| Step | HTTP |
|------|------|
| Get layer | `GET /v1/vectorLayers/{uuid}` |
| List features | `GET /v1/vectorLayers/{uuid}/features?f=json&out_srid=4326` |
| Edit props | `PUT /v1/vectorLayers/{uuid}/features/{id}` |
| Delete | `DELETE /v1/vectorLayers/{uuid}/features/{id}` |

Auth header: `Authorization: Bearer <accessToken>`

## Generate the PowerPoint

```bash
python3 presentations/create_geobox_server_js_pptx.py
```
