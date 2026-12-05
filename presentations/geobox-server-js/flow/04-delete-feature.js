/**
 * Step 4 — Delete a feature
 *
 * Docs: https://en.geobox.ir/developers/docs/view/working-with-view/
 *   deleteFeature(feature_id) — null/empty message means success
 */

const result = await vectorLayer.deleteFeature(featureId);
if (result) {
  throw new Error(String(result));
}

console.log("deleted feature", featureId);

// Batch delete:
// await vectorLayer.deleteFeatures([10, 20]);
