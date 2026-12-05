/**
 * Geobox Server JS — get vector layer by UUID → edit feature → delete feature
 *
 * Same pattern as geobox-client geoboxServer store:
 *   const server = new Geobox.Server({ origin })
 *   server.accessToken = '…'
 *   const layer = await server.getVectorLayer(uuid)
 *
 * Run:
 *   node index.js
 *
 * Requires Node 18+ (built-in fetch) and ./geobox.min.js beside this file.
 * Docs: https://en.geobox.ir/developers/docs-category/geobox-api-for-javascript/
 *
 * Refresh accessToken when it expires. Replace LAYER_UUID with your layer.
 */

const fs = require("fs");
const path = require("path");
const vm = require("vm");

// geobox.min.js may call location.assign on 401 — stub for Node
if (typeof globalThis.location === "undefined") {
  globalThis.location = { assign() {} };
}

vm.runInThisContext(
  fs.readFileSync(path.join(__dirname, "geobox.min.js"), "utf8"),
  { filename: "geobox.min.js" }
);

const LAYER_UUID = "4f9f3e4b-4dc1-469b-83ab-00ae00f02581";

const server = new Geobox.Server({ origin: "https://api.geobox.ir" });
server.accessToken =
  "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOjE3MywiaWF0IjoxNzk2MjAxMjU2LCJuYmYiOjE3OTYyMDEyNTYsImp0aSI6IjQ5MDM4ZWJkLWY2NjUtNGUzNC1hNDJmLTE5NWYxM2ZhYjUyMyIsImV4cCI6MTc5NjI4NzY1NiwidHlwZSI6ImFjY2VzcyIsImZyZXNoIjp0cnVlLCJob3N0IjoiMTg1LjIxNS4yMzIuMTkxIiwiYWdlbnQiOiJQQywgV2luZG93cyAxMCwgQ2hyb21lIDE1OC4wLjAifQ.R77-jfmwtcTc_r-Z-4neDMFBC5frcxBtq4dNwRgehY0FJ4iaLIiStmybF1g72tucXKyH9w6L5Z1HkNV91qn6pFaDVomI_8n3J7HWeu9hNaC6_NPboq1ebWOt8jpcLB-lQKM6IjRAZEZrG8L_xxNhupCLR63K6EwcNGeBoi--dIgFj9FynONmh-z0Ekeq5Rw6ovPxxHFFE23sPCepvwvVCo2GraHhxa7vt4g9IrmQ2PcWuybXK0hIjcL3WlyVjekoOxbB8Wkb1qjiE71UZyVYRTpmDhC_olpYHRk9Svk5dLUidqW6TQgjX222jbpUcUn8k1f0pJ4srhvLT2Hxpd0PDA";

async function main() {
  console.log("1) getVectorLayer", LAYER_UUID);
  const vectorLayer = await server.getVectorLayer(LAYER_UUID);
  console.log(
    "   layer:",
    vectorLayer?.uuid || LAYER_UUID,
    vectorLayer?.name || vectorLayer?.display_name
  );

  console.log("2) getFeatures");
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
  const oldName = features[0].properties?.name || "Feature";
  console.log("   first feature id:", featureId);

  console.log("3) updateFeatureProps");
  const edited = await vectorLayer.updateFeatureProps(featureId, {
    name: `${oldName} (edited)`,
  });
  console.log("   edited:", edited?.id ?? featureId, edited?.properties?.name);

  console.log("4) deleteFeature");
  const result = await vectorLayer.deleteFeature(featureId);
  if (result) throw new Error(String(result));
  console.log("   deleted:", featureId);

  console.log("done");
}

main().catch((err) => {
  const msg =
    err?.detail?.msg ||
    (typeof err === "object" ? JSON.stringify(err) : err?.message) ||
    err;
  console.error("failed:", msg);
  process.exit(1);
});
