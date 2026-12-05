/**
 * Step 3 — Edit a feature on the vector layer
 *
 * Docs: https://en.geobox.ir/developers/docs/view/working-with-view/
 *   updateFeature / updateFeatureProps / updateFeatureGeometry
 */

// List a few features (out_srid 4326 = lon/lat)
const collection = await vectorLayer.getFeatures({
  f: "json",
  out_srid: 4326,
  limit: 10,
});
const features = collection?.features || collection?.data?.features || [];
const featureId = features[0]?.id ?? features[0]?.properties?.id;

// Update attributes only
const edited = await vectorLayer.updateFeatureProps(featureId, {
  name: "Edited name",
});

// Or replace full GeoJSON:
// await vectorLayer.updateFeature(featureId, {
//   type: 'Feature',
//   geometry: { type: 'Point', coordinates: [51.41, 35.70] },
//   properties: { name: 'Edited name' },
// });

console.log("edited feature", featureId, edited);
