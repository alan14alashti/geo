/**
 * Step 4 — Edit a vector layer feature
 *
 * Docs:
 *  - Server API: https://en.geobox.ir/developers/docs/view/working-with-view/
 *      updateFeature / updateFeatureProps / updateFeatureGeometry
 *  - MapLibre UI: https://en.geobox.ir/developers/docs/working-with-features/edit-features/
 *
 * Pattern used in geobox-client (geoboxServer layer + map store):
 *   1) get vector layer from store / server.getVector(uuid)
 *   2) getFeatures / getFeature
 *   3) updateFeature or updateFeatureProps (+ optional geometry)
 */

/**
 * List features from a published vector layer.
 * @param {any} vectorLayer  result of getVectorLayer / getVector
 * @param {object} [query]
 */
export async function listFeatures(vectorLayer, query = {}) {
  return vectorLayer.getFeatures({
    f: "json",
    out_srid: 4326,
    limit: 100,
    ...query,
  });
}

/**
 * Update full GeoJSON of one feature (geometry + properties).
 * @param {any} vectorLayer
 * @param {number|string} featureId
 * @param {GeoJSON.Feature} geojson
 */
export async function editFeature(vectorLayer, featureId, geojson) {
  return vectorLayer.updateFeature(featureId, geojson);
}

/**
 * Update attributes only.
 */
export async function editFeatureProps(vectorLayer, featureId, props) {
  return vectorLayer.updateFeatureProps(featureId, props);
}

/**
 * Update geometry only.
 */
export async function editFeatureGeometry(vectorLayer, featureId, geometry) {
  return vectorLayer.updateFeatureGeometry(featureId, geometry);
}

/**
 * Example: rename "Tehran" and bump population.
 */
export async function exampleEditCity(vectorLayer, featureId) {
  // Read current feature
  const current = await vectorLayer.getFeature(featureId);

  // Option A — properties only
  const updated = await editFeatureProps(vectorLayer, featureId, {
    name: "Tehran Metro",
    population: (current?.properties?.population || 0) + 1000,
  });

  // Option B — full feature replace
  // const updated = await editFeature(vectorLayer, featureId, {
  //   type: 'Feature',
  //   geometry: {
  //     type: 'Point',
  //     coordinates: [51.41, 35.70], // lon, lat in EPSG:4326 (or WebMercator if layer expects 3857)
  //   },
  //   properties: {
  //     name: 'Tehran Metro',
  //     population: 9001000,
  //   },
  // });

  return updated;
}

/**
 * MapLibre interactive edit (after layer is on the map).
 * Docs: working-with-features/edit-features
 *
 * @param {geoboxgl.Map} map
 * @param {string} layerName  key in map.getFeatureLayers()
 * @param {number} featureId
 */
export async function editFeatureOnMap(map, layerName, featureId) {
  const layers = map.getFeatureLayers();
  const featureLayer = layers[layerName];
  if (!featureLayer) throw new Error(`Layer not on map: ${layerName}`);

  featureLayer.beginEditFeature(featureId);
  // user moves vertices / attributes in UI, then:
  // await featureLayer.saveEditFeature(featureId);
  return featureLayer;
}
