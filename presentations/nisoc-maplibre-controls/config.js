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
    "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOjE3MywiaWF0IjoxNzk2MjAxMjU2LCJuYmYiOjE3OTYyMDEyNTYsImp0aSI6IjQ5MDM4ZWJkLWY2NjUtNGUzNC1hNDJmLTE5NWYxM2ZhYjUyMyIsImV4cCI6MTc5NjI4NzY1NiwidHlwZSI6ImFjY2VzcyIsImZyZXNoIjp0cnVlLCJob3N0IjoiMTg1LjIxNS4yMzIuMTkxIiwiYWdlbnQiOiJQQywgV2luZG93cyAxMCwgQ2hyb21lIDE1OC4wLjAifQ.R77-jfmwtcTc_r-Z-4neDMFBC5frcxBtq4dNwRgehY0FJ4iaLIiStmybF1g72tucXKyH9w6L5Z1HkNV91qn6pFaDVomI_8n3J7HWeu9hNaC6_NPboq1ebWOt8jpcLB-lQKM6IjRAZEZrG8L_xxNhupCLR63K6EwcNGeBoi--dIgFj9FynONmh-z0Ekeq5Rw6ovPxxHFFE23sPCepvwvVCo2GraHhxa7vt4g9IrmQ2PcWuybXK0hIjcL3WlyVjekoOxbB8Wkb1qjiE71UZyVYRTpmDhC_olpYHRk9Svk5dLUidqW6TQgjX222jbpUcUn8k1f0pJ4srhvLT2Hxpd0PDA",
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
