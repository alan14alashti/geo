/**
 * Step 1 — Connect Geobox.Server (geobox.min.js)
 *
 * Docs: https://en.geobox.ir/developers/docs/geobox-api-for-javascript/quick-installation/
 *
 * Hardcoded token — refresh when it expires.
 */

const server = new Geobox.Server({ origin: "https://api.geobox.ir" });
server.accessToken =
  "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOjE3MywiaWF0IjoxNzk2MjAxMjU2LCJuYmYiOjE3OTYyMDEyNTYsImp0aSI6IjQ5MDM4ZWJkLWY2NjUtNGUzNC1hNDJmLTE5NWYxM2ZhYjUyMyIsImV4cCI6MTc5NjI4NzY1NiwidHlwZSI6ImFjY2VzcyIsImZyZXNoIjp0cnVlLCJob3N0IjoiMTg1LjIxNS4yMzIuMTkxIiwiYWdlbnQiOiJQQywgV2luZG93cyAxMCwgQ2hyb21lIDE1OC4wLjAifQ.R77-jfmwtcTc_r-Z-4neDMFBC5frcxBtq4dNwRgehY0FJ4iaLIiStmybF1g72tucXKyH9w6L5Z1HkNV91qn6pFaDVomI_8n3J7HWeu9hNaC6_NPboq1ebWOt8jpcLB-lQKM6IjRAZEZrG8L_xxNhupCLR63K6EwcNGeBoi--dIgFj9FynONmh-z0Ekeq5Rw6ovPxxHFFE23sPCepvwvVCo2GraHhxa7vt4g9IrmQ2PcWuybXK0hIjcL3WlyVjekoOxbB8Wkb1qjiE71UZyVYRTpmDhC_olpYHRk9Svk5dLUidqW6TQgjX222jbpUcUn8k1f0pJ4srhvLT2Hxpd0PDA";
