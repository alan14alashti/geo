/**
 * Step 1 — Connect to Geobox Server (geobox.min.js)
 *
 * Docs: https://en.geobox.ir/developers/docs/geobox-api-for-javascript/quick-installation/
 *
 * In geobox-client this is typically wired once in a geoboxServer / map store
 * layer, then reused by upload, publish, and feature edit actions.
 */

const CONFIG = {
  origin: "https://api.geobox.ir",
  accessToken: "<your access token here>",
  // optional: apikey instead of accessToken
  // apikey: "<your api key here>",
  userId: 0,
};

/**
 * Create a shared Server instance.
 * @returns {Geobox.Server}
 */
export function createServer(config = CONFIG) {
  const server = new Geobox.Server({ origin: config.origin });

  if (config.accessToken) {
    server.accessToken = config.accessToken;
  } else if (config.apikey) {
    server.apikey = config.apikey;
  }

  return server;
}

/**
 * Optional: open a map with geobox-gl (same pattern as geobox-client map store).
 */
export async function openMap(server, mapElementId, mapId, userId = CONFIG.userId) {
  const map = new geoboxgl.Map(mapElementId, server, userId, {
    theme: "light",
    lang: "en",
    controls: ["basemaps", "legend", "zoom_controls", "compass", "scalebar"],
  });

  const mapObj = await server.getMap(mapId);
  await map.openMap(mapObj);
  return map;
}
