/**
 * Complete flow — get vector layer by UUID → edit feature → delete feature
 *
 * Requires geobox.min.js (Geobox.Server).
 * Hardcoded token + layer uuid — refresh token when expired.
 *
 * Docs: https://en.geobox.ir/developers/docs-category/geobox-api-for-javascript/
 */
(async function () {
  const LAYER_UUID = "4f9f3e4b-4dc1-469b-83ab-00ae00f02581"; // replace with your layer uuid

  const server = new Geobox.Server({ origin: "https://api.geobox.ir" });
  server.accessToken =
    "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOjE3MywiaWF0IjoxNzk2MjAxMjU2LCJuYmYiOjE3OTYyMDEyNTYsImp0aSI6IjQ5MDM4ZWJkLWY2NjUtNGUzNC1hNDJmLTE5NWYxM2ZhYjUyMyIsImV4cCI6MTc5NjI4NzY1NiwidHlwZSI6ImFjY2VzcyIsImZyZXNoIjp0cnVlLCJob3N0IjoiMTg1LjIxNS4yMzIuMTkxIiwiYWdlbnQiOiJQQywgV2luZG93cyAxMCwgQ2hyb21lIDE1OC4wLjAifQ.R77-jfmwtcTc_r-Z-4neDMFBC5frcxBtq4dNwRgehY0FJ4iaLIiStmybF1g72tucXKyH9w6L5Z1HkNV91qn6pFaDVomI_8n3J7HWeu9hNaC6_NPboq1ebWOt8jpcLB-lQKM6IjRAZEZrG8L_xxNhupCLR63K6EwcNGeBoi--dIgFj9FynONmh-z0Ekeq5Rw6ovPxxHFFE23sPCepvwvVCo2GraHhxa7vt4g9IrmQ2PcWuybXK0hIjcL3WlyVjekoOxbB8Wkb1qjiE71UZyVYRTpmDhC_olpYHRk9Svk5dLUidqW6TQgjX222jbpUcUn8k1f0pJ4srhvLT2Hxpd0PDA";

  // 1) Get vector layer by uuid
  const vectorLayer =
    (await server.getVectorLayer?.(LAYER_UUID)) ||
    (await server.getVector?.(LAYER_UUID));

  // 2) Read features and edit the first one
  const collection = await vectorLayer.getFeatures({
    f: "json",
    out_srid: 4326,
    limit: 10,
  });
  const features = collection?.features || collection?.data?.features || [];
  if (!features.length) {
    throw new Error("Layer has no features to edit");
  }

  const featureId = features[0].id ?? features[0].properties?.id;
  await vectorLayer.updateFeatureProps(featureId, {
    name: `${features[0].properties?.name || "Feature"} (edited)`,
  });
  console.log("edited", featureId);

  // 3) Delete that feature
  const result = await vectorLayer.deleteFeature(featureId);
  if (result) throw new Error(String(result));
  console.log("deleted", featureId);
})();
