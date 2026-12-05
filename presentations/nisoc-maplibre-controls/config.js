/**
 * MapLibre map demo — center on southern Iran oil region.
 * No Geobox token required for this controls-only lesson.
 */
window.MAPLIBRE_CONTROLS_CONFIG = {
  // Public demo style (no API key). Swap for MapTiler / Geobox style when needed.
  styleUrl: "https://demotiles.maplibre.org/style.json",
  // Approximate Ahvaz / southern oil fields
  center: [48.67, 31.32],
  zoom: 7,
  pitch: 0,
  bearing: 0,
  // Which MapLibre controls to attach (toggled from the side panel too)
  controls: {
    navigation: true, // zoom + compass (NavigationControl)
    scale: true, // ScaleControl
    fullscreen: true, // FullscreenControl
    geolocate: true, // GeolocateControl
    attribution: true, // AttributionControl (compact)
  },
};
