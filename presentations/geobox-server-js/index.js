/**
 * Geobox Server JS — get vector layer by UUID → edit feature → delete feature
 *
 * Run:
 *   node index.js
 *
 * Uses Geobox REST API (same endpoints as geobox.min.js).
 * Docs: https://en.geobox.ir/developers/docs-category/geobox-api-for-javascript/
 *
 * Refresh accessToken when it expires. Replace LAYER_UUID with your layer.
 */

const ORIGIN = "https://api.geobox.ir";
const ACCESS_TOKEN =
  "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOjE3MywiaWF0IjoxNzk2MjAxMjU2LCJuYmYiOjE3OTYyMDEyNTYsImp0aSI6IjQ5MDM4ZWJkLWY2NjUtNGUzNC1hNDJmLTE5NWYxM2ZhYjUyMyIsImV4cCI6MTc5NjI4NzY1NiwidHlwZSI6ImFjY2VzcyIsImZyZXNoIjp0cnVlLCJob3N0IjoiMTg1LjIxNS4yMzIuMTkxIiwiYWdlbnQiOiJQQywgV2luZG93cyAxMCwgQ2hyb21lIDE1OC4wLjAifQ.R77-jfmwtcTc_r-Z-4neDMFBC5frcxBtq4dNwRgehY0FJ4iaLIiStmybF1g72tucXKyH9w6L5Z1HkNV91qn6pFaDVomI_8n3J7HWeu9hNaC6_NPboq1ebWOt8jpcLB-lQKM6IjRAZEZrG8L_xxNhupCLR63K6EwcNGeBoi--dIgFj9FynONmh-z0Ekeq5Rw6ovPxxHFFE23sPCepvwvVCo2GraHhxa7vt4g9IrmQ2PcWuybXK0hIjcL3WlyVjekoOxbB8Wkb1qjiE71UZyVYRTpmDhC_olpYHRk9Svk5dLUidqW6TQgjX222jbpUcUn8k1f0pJ4srhvLT2Hxpd0PDA";

// Replace with your published vector layer uuid from the Geobox portal
const LAYER_UUID = "4f9f3e4b-4dc1-469b-83ab-00ae00f02581";

const API = `${ORIGIN}/v1`;

async function request(method, path, body) {
  const headers = {
    Authorization: `Bearer ${ACCESS_TOKEN}`,
  };
  const opts = { method, headers };
  if (body !== undefined) {
    headers["Content-Type"] = "application/json";
    opts.body = JSON.stringify(body);
  }

  const res = await fetch(`${API}${path}`, opts);
  if (res.status === 204) return null;

  const contentType = res.headers.get("content-type") || "";
  const data = contentType.includes("application/json")
    ? await res.json()
    : await res.text();

  if (!res.ok) {
    throw new Error(
      typeof data === "string" ? data : JSON.stringify(data, null, 2)
    );
  }
  return data;
}

async function getVectorLayer(uuid) {
  // Same as server.getVectorLayer(uuid)
  return request("GET", `/vectorLayers/${uuid}`);
}

async function getFeatures(layerUuid, { limit = 10, outSrid = 4326 } = {}) {
  // Same as vectorLayer.getFeatures({ f: 'json', out_srid, limit })
  const qs = new URLSearchParams({
    f: "json",
    out_srid: String(outSrid),
    limit: String(limit),
  });
  return request("GET", `/vectorLayers/${layerUuid}/features?${qs}`);
}

async function updateFeatureProps(layerUuid, featureId, properties) {
  // Same as vectorLayer.updateFeatureProps(id, props) → PUT Feature
  return request("PUT", `/vectorLayers/${layerUuid}/features/${featureId}`, {
    type: "Feature",
    properties,
  });
}

async function deleteFeature(layerUuid, featureId) {
  // Same as vectorLayer.deleteFeature(id) → DELETE
  return request("DELETE", `/vectorLayers/${layerUuid}/features/${featureId}`);
}

async function main() {
  console.log("1) getVectorLayer", LAYER_UUID);
  const layer = await getVectorLayer(LAYER_UUID);
  console.log("   layer:", layer?.uuid || LAYER_UUID, layer?.name || layer?.display_name);

  console.log("2) getFeatures");
  const collection = await getFeatures(LAYER_UUID, { limit: 10, outSrid: 4326 });
  const features = collection?.features || collection?.data?.features || [];
  if (!features.length) {
    throw new Error("Layer has no features to edit");
  }

  const featureId = features[0].id ?? features[0].properties?.id;
  const oldName = features[0].properties?.name || "Feature";
  console.log("   first feature id:", featureId);

  console.log("3) updateFeatureProps");
  const edited = await updateFeatureProps(LAYER_UUID, featureId, {
    name: `${oldName} (edited)`,
  });
  console.log("   edited:", edited?.id ?? featureId, edited?.properties?.name);

  console.log("4) deleteFeature");
  await deleteFeature(LAYER_UUID, featureId);
  console.log("   deleted:", featureId);

  console.log("done");
}

main().catch((err) => {
  console.error("failed:", err.message || err);
  process.exit(1);
});
