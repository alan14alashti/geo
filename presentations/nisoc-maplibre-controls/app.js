/**
 * NISOC Geobox GL — simple full-page map with hardcoded controls.
 * Same geobox-gl.js / geobox-gl.css as nearest-assets.
 * Refresh accessToken when it expires.
 */
(async function () {
  const server = new Geobox.Server({ origin: "https://api.geobox.ir" });
  server.accessToken =
    "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOjE3MywiaWF0IjoxNzk2MjAxMjU2LCJuYmYiOjE3OTYyMDEyNTYsImp0aSI6IjQ5MDM4ZWJkLWY2NjUtNGUzNC1hNDJmLTE5NWYxM2ZhYjUyMyIsImV4cCI6MTc5NjI4NzY1NiwidHlwZSI6ImFjY2VzcyIsImZyZXNoIjp0cnVlLCJob3N0IjoiMTg1LjIxNS4yMzIuMTkxIiwiYWdlbnQiOiJQQywgV2luZG93cyAxMCwgQ2hyb21lIDE1OC4wLjAifQ.R77-jfmwtcTc_r-Z-4neDMFBC5frcxBtq4dNwRgehY0FJ4iaLIiStmybF1g72tucXKyH9w6L5Z1HkNV91qn6pFaDVomI_8n3J7HWeu9hNaC6_NPboq1ebWOt8jpcLB-lQKM6IjRAZEZrG8L_xxNhupCLR63K6EwcNGeBoi--dIgFj9FynONmh-z0Ekeq5Rw6ovPxxHFFE23sPCepvwvVCo2GraHhxa7vt4g9IrmQ2PcWuybXK0hIjcL3WlyVjekoOxbB8Wkb1qjiE71UZyVYRTpmDhC_olpYHRk9Svk5dLUidqW6TQgjX222jbpUcUn8k1f0pJ4srhvLT2Hxpd0PDA";

  const map = new geoboxgl.Map("map", server, 173, {
    theme: "dark",
    lang: document.documentElement.lang === "fa" ? "fa" : "en",
    controls: [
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

  const mapObj = await server.getMap("402382a8-e7a2-47c2-bae9-48ffd02a977c");
  await map.openMap(mapObj);
})();
