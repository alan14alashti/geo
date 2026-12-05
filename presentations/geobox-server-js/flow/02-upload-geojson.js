/**
 * Step 2 — Upload a GeoJSON file to Geobox portal
 *
 * Docs: https://en.geobox.ir/developers/docs/files/files/
 *
 * uploadFile returns file metadata including `uuid` used by publishFile.
 */

/**
 * @param {Geobox.Server} server
 * @param {File|Blob} geojsonFile  e.g. from <input type="file"> or fetch()
 * @param {number} [userId]
 * @returns {Promise<{uuid: string, name?: string, [key: string]: any}>}
 */
export async function uploadGeoJson(server, geojsonFile, userId) {
  const formData = new FormData();
  formData.append("file", geojsonFile, geojsonFile.name || "cities.geojson");
  formData.append("scan_archive", false);
  if (userId != null) {
    formData.append("user_id", userId);
  }

  const uploadedFile = await server.uploadFile(formData);

  if (!uploadedFile?.uuid) {
    throw new Error("uploadFile did not return a file uuid");
  }

  console.log("Uploaded file uuid:", uploadedFile.uuid);
  return uploadedFile;
}

/**
 * Browser helper: read a File from an input, then upload.
 * @param {Geobox.Server} server
 * @param {HTMLInputElement} fileInput
 */
export async function uploadGeoJsonFromInput(server, fileInput) {
  const file = fileInput.files?.[0];
  if (!file) throw new Error("No file selected");
  return uploadGeoJson(server, file);
}
