/**
 * NISOC Geobox GL map + controls demo
 * Full-page map only — same geobox-gl.js / geobox-gl.css as nearest-assets.
 * Controls come from config.controls and are passed into geoboxgl.Map at init.
 */
(function () {
  const CFG = window.GEOBOX_MAP_CONTROLS_CONFIG || {};
  const LANG = document.documentElement.lang === "fa" ? "fa" : "en";

  async function init() {
    if (!window.Geobox?.Server) {
      console.error("Geobox JS SDK failed to load (geobox.min.js).");
      return;
    }
    if (!window.geoboxgl?.Map) {
      console.error("Geobox GL failed to load (geobox-gl.js).");
      return;
    }
    if (!CFG.accessToken || !CFG.mapId) {
      console.error("Set accessToken and mapId in config.js");
      return;
    }

    const server = new Geobox.Server({ origin: CFG.origin || "https://api.geobox.ir" });
    server.accessToken = CFG.accessToken;

    const map = new geoboxgl.Map("map", server, CFG.userId, {
      theme: CFG.theme || "dark",
      lang: LANG,
      radius: 2,
      controls: CFG.controls || [
        "basemaps",
        "legend",
        "zoom_controls",
        "compass",
        "scalebar",
        "minimap",
      ],
      settingsControl: false,
      appearanceControl: false,
    });

    try {
      const mapObj = await server.getMap(CFG.mapId);
      await map.openMap(mapObj);
    } catch (err) {
      console.error(err);
      console.error(
        (err && err.message) || "Failed to open map. Refresh accessToken in config.js if expired."
      );
    }
  }

  init();
})();
