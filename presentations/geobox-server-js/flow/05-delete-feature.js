/**
 * Step 5 — Delete a vector layer feature
 *
 * Docs: https://en.geobox.ir/developers/docs/view/working-with-view/
 *   deleteFeature(feature_id)
 *   deleteFeatures([id, id, ...])
 *
 * MapLibre UI path:
 *   map.getFeatureLayers()[name].deleteFeature(id)
 */

/**
 * Delete one feature by id. Null/empty result means success.
 * @param {any} vectorLayer
 * @param {number|string} featureId
 */
export async function deleteFeature(vectorLayer, featureId) {
  const result = await vectorLayer.deleteFeature(featureId);
  if (result) {
    // SDK returns a message string when something went wrong
    throw new Error(String(result));
  }
  return true;
}

/**
 * Delete many features in one call.
 * @param {any} vectorLayer
 * @param {Array<number|string>} featureIds
 */
export async function deleteFeatures(vectorLayer, featureIds) {
  const result = await vectorLayer.deleteFeatures(featureIds);
  if (result) {
    throw new Error(String(result));
  }
  return true;
}

/**
 * MapLibre interactive delete after the layer is on the map.
 * @param {geoboxgl.Map} map
 * @param {string} layerName
 * @param {number} featureId
 */
export async function deleteFeatureOnMap(map, layerName, featureId) {
  const layers = map.getFeatureLayers();
  const featureLayer = layers[layerName];
  if (!featureLayer) throw new Error(`Layer not on map: ${layerName}`);
  return featureLayer.deleteFeature(featureId);
}
