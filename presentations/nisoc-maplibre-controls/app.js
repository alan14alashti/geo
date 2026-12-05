/**
 * NISOC MapLibre controls demo — simple full-page map.
 * Controls are read from config and attached once at init (no panel UI).
 */
(function () {
  const CFG = window.MAPLIBRE_CONTROLS_CONFIG || {};
  const flags = CFG.controls || {};

  if (!window.maplibregl?.Map) {
    console.error("MapLibre GL failed to load (maplibre-gl.js).");
    return;
  }

  const map = new maplibregl.Map({
    container: "map",
    style: CFG.styleUrl || "https://demotiles.maplibre.org/style.json",
    center: CFG.center || [48.67, 31.32],
    zoom: CFG.zoom ?? 7,
    pitch: CFG.pitch ?? 0,
    bearing: CFG.bearing ?? 0,
    attributionControl: false, // add ourselves when flags.attribution is true
  });

  map.on("load", () => {
    if (flags.navigation !== false) {
      map.addControl(
        new maplibregl.NavigationControl({
          visualizePitch: true,
          showCompass: true,
          showZoom: true,
        }),
        "top-right"
      );
    }

    if (flags.fullscreen !== false) {
      map.addControl(new maplibregl.FullscreenControl(), "top-right");
    }

    if (flags.geolocate !== false) {
      map.addControl(
        new maplibregl.GeolocateControl({
          positionOptions: { enableHighAccuracy: true },
          trackUserLocation: false,
          showAccuracyCircle: true,
        }),
        "top-right"
      );
    }

    if (flags.scale !== false) {
      map.addControl(
        new maplibregl.ScaleControl({ maxWidth: 120, unit: "metric" }),
        "bottom-left"
      );
    }

    if (flags.attribution !== false) {
      map.addControl(
        new maplibregl.AttributionControl({ compact: true }),
        "bottom-right"
      );
    }
  });

  map.on("error", (e) => {
    console.error(e?.error || e);
  });
})();
