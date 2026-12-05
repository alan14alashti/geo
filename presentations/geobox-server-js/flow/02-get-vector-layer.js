/**
 * Step 2 — Get an existing vector layer by UUID
 *
 * Docs: https://en.geobox.ir/developers/docs/vector/working-with-vectorlayer/
 *
 * Replace LAYER_UUID with a vector layer uuid from the Geobox portal.
 * Docs API: getVectorLayer — geobox-client / minimap often use getVector.
 */

// Paste your published vector layer uuid here
const LAYER_UUID = "4f9f3e4b-4dc1-469b-83ab-00ae00f02581";

const vectorLayer =
  (await server.getVectorLayer?.(LAYER_UUID)) ||
  (await server.getVector?.(LAYER_UUID));

console.log("layer", vectorLayer?.uuid || LAYER_UUID, vectorLayer?.name);
