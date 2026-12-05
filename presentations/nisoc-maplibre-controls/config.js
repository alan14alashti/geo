/**
 * Geobox GL map demo — same SDK files as nisoc-nearest-assets / nisoc-minimap.
 * Controls are hardcoded below; they attach when geoboxgl.Map is constructed.
 * Token expires — refresh from your Geobox login / basic example.
 */
window.GEOBOX_MAP_CONTROLS_CONFIG = {
  origin: "https://api.geobox.ir",
  // Same demo map as nearest-assets / minimap — replace with yours if needed
  mapId: "402382a8-e7a2-47c2-bae9-48ffd02a977c",
  userId: 173,
  accessToken:
    "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOjE3MywiaWF0IjoxNzk2NDgxODQ3LCJuYmYiOjE3OTY0ODE4NDcsImp0aSI6ImY3Y2M5MDY1LTA0NmUtNDEzYi05YTQ5LTI0MWUyNTNlNGVjNSIsImV4cCI6MTc5NjU2ODI0NywidHlwZSI6ImFjY2VzcyIsImZyZXNoIjp0cnVlLCJob3N0IjoiMTg1LjIxNS4yMzIuMTkxIiwiYWdlbnQiOiJQQywgTWFjIE9TIFggMTAuMTUuNywgQ2hyb21lIDE1OC4wLjAsIE1hYyBBcHBsZSBNYWMifQ.XI2IUC3C7Wg6U98_HsVbfATmGMFdbx_Vev1DsX0yev3AvB3O2f3vZnvbNE9_Dl0XOUyX2qLkTdFf6IzEclpQEcyKvH4AlFeunjSkJ1NIX_X-ktAX5PEOTmEw2eymFYGlFGcS_bmZLCQnpjUo73H7GcP0UhhKNPnwMgpvlPAydsyQ8LU2MKGOiIt3AKnfPySvHD0aTQSGmnSNBo2wAeC1Zip50XGnOfcvYO35ExiMQYVxYXDsuchBqVnzAQrtphujKwTtwwr5Pg8NX7qjVD3v8wGvcMfYY3lbVkWYUM-pPf92-88uS9TmmUZ4Ar1a3_RiAAS3WHGj1VTpaFtkMxSgSA",
  theme: "dark",
  // Hardcoded Geobox GL controls shown at init (omit a name to hide it)
  controls: [
    "basemaps",
    "legend",
    "zoom_controls",
    "compass",
    "scalebar",
    "minimap",
  ],
};
