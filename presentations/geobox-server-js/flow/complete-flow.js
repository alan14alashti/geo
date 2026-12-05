/**
 * Complete GeoJSON lifecycle with Geobox Server JS SDK
 *
 * Upload → Publish as vector layer → Edit feature → Delete feature
 *
 * Mirrors the pattern used in geobox-client (geoboxServer layer + map store)
 * and the nisoc-minimap demos in this repo.
 *
 * Docs category:
 *   https://en.geobox.ir/developers/docs-category/geobox-api-for-javascript/
 *
 * HTML shell (CDN):
 *   <script src="https://api.geobox.ir/libs/geobox-js/geobox.min.js"></script>
 *   <script src="https://api.geobox.ir/libs/geobox-gl/geobox-gl.min.js"></script>
 */

import { createServer, openMap } from "./01-setup-server.js";
import { uploadGeoJson } from "./02-upload-geojson.js";
import { publishGeoJsonAsVectorLayer } from "./03-publish-vector-layer.js";
import { listFeatures, editFeatureProps } from "./04-edit-feature.js";
import { deleteFeature } from "./05-delete-feature.js";

const CONFIG = {
  origin: "https://api.geobox.ir",
  accessToken: "<your access token here>",
  userId: 0,
  // optional: add published layer to an existing map
  mapId: null,
  mapElementId: "map",
};

/**
 * Run the full flow against a File/Blob GeoJSON.
 * @param {File|Blob} geojsonFile
 * @param {object} [overrides]
 */
export async function runGeoJsonLifecycle(geojsonFile, overrides = {}) {
  const cfg = { ...CONFIG, ...overrides };
  const server = createServer(cfg);

  // 1) Upload
  const uploaded = await uploadGeoJson(server, geojsonFile, cfg.userId);
  console.log("1. uploaded", uploaded.uuid);

  // 2) Publish as vector layer
  const layerName = `cities_${Date.now()}`;
  const { layerUuid, vectorLayer } = await publishGeoJsonAsVectorLayer(
    server,
    uploaded.uuid,
    {
      layerName,
      geomType: "POINT",
      inputSrid: 4326,
      inputLayer: "cities",
      userId: cfg.userId,
    }
  );
  console.log("2. published vector layer", layerUuid);

  // Optional: show on map (geobox-client map store style)
  let map = null;
  if (cfg.mapId && window.geoboxgl?.Map) {
    map = await openMap(server, cfg.mapElementId, cfg.mapId, cfg.userId);
    await map.addVectorLayer(vectorLayer, {
      type: "circle",
      paint: { "circle-color": "#c49212", "circle-radius": 6 },
      selection_color: "#0e1f35",
    });
  }

  // 3) Edit first feature
  const collection = await listFeatures(vectorLayer, { limit: 10 });
  const features = collection?.features || collection?.data?.features || [];
  if (!features.length) {
    throw new Error("Published layer has no features to edit");
  }

  const featureId = features[0].id ?? features[0].properties?.id;
  const edited = await editFeatureProps(vectorLayer, featureId, {
    name: `${features[0].properties?.name || "City"} (edited)`,
    population: Number(features[0].properties?.population || 0) + 1,
  });
  console.log("3. edited feature", featureId, edited);

  // 4) Delete the same feature (demo cleanup — comment out to keep it)
  await deleteFeature(vectorLayer, featureId);
  console.log("4. deleted feature", featureId);

  return {
    fileUuid: uploaded.uuid,
    layerUuid,
    editedFeatureId: featureId,
    map,
    vectorLayer,
  };
}

/**
 * Browser entry: wire a file input + Run button.
 *
 * <input id="geojson" type="file" accept=".geojson,application/geo+json,application/json" />
 * <button id="run">Run lifecycle</button>
 */
export function bindDemoUi() {
  const input = document.getElementById("geojson");
  const button = document.getElementById("run");
  if (!input || !button) return;

  button.addEventListener("click", async () => {
    const file = input.files?.[0];
    if (!file) {
      alert("Choose a GeoJSON file first (sample-data/cities.geojson)");
      return;
    }
    button.disabled = true;
    try {
      const result = await runGeoJsonLifecycle(file);
      console.log("Lifecycle complete", result);
      alert(`Done.\nLayer: ${result.layerUuid}\nEdited then deleted feature: ${result.editedFeatureId}`);
    } catch (err) {
      console.error(err);
      alert(err.message || String(err));
    } finally {
      button.disabled = false;
    }
  });
}

// Uncomment when loaded as a classic module page:
// bindDemoUi();
