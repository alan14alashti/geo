/**
 * MapLibre map demo — southern Iran oil region.
 * Controls are hardcoded here; they attach once when the map initializes.
 */
window.MAPLIBRE_CONTROLS_CONFIG = {
  // Public demo style (no API key). Swap for MapTiler / Geobox style when needed.
  styleUrl: "https://demotiles.maplibre.org/style.json",
  // Approximate Ahvaz / southern oil fields
  center: [48.67, 31.32],
  zoom: 7,
  pitch: 0,
  bearing: 0,
  // Hardcoded: true = show on init, false = do not add
  controls: {
    navigation: true, // NavigationControl — zoom + compass
    scale: true, // ScaleControl
    fullscreen: true, // FullscreenControl
    geolocate: true, // GeolocateControl
    attribution: true, // AttributionControl (compact)
  },
};
