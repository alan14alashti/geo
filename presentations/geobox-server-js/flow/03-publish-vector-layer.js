/**
 * Step 3 — Publish uploaded GeoJSON as a vector layer
 *
 * Docs:
 *  - https://en.geobox.ir/developers/docs/files/files/  (publishFile)
 *  - https://en.geobox.ir/developers/docs/tasks/tasks/  (getTask / getTaskStatus)
 *  - https://en.geobox.ir/developers/docs/vector/working-with-vectorlayer/
 *
 * publishFile is asynchronous: it returns a task id. Poll until SUCCESS,
 * then resolve the new vector layer uuid and load it with getVectorLayer / getVector.
 */

/**
 * Poll a Geobox background task until it finishes.
 * @param {Geobox.Server} server
 * @param {string} taskUuid
 * @param {{ intervalMs?: number, timeoutMs?: number }} [opts]
 */
export async function waitForTask(server, taskUuid, opts = {}) {
  const intervalMs = opts.intervalMs ?? 1500;
  const timeoutMs = opts.timeoutMs ?? 120000;
  const started = Date.now();

  while (Date.now() - started < timeoutMs) {
    const status = await server.getTaskStatus(taskUuid);
    const state = status?.state || status?.status || status;

    if (state === "SUCCESS") {
      return server.getTask(taskUuid);
    }
    if (state === "FAILURE" || state === "ABORTED") {
      const detail = await server.getTask(taskUuid);
      throw new Error(`Task ${state}: ${JSON.stringify(detail)}`);
    }

    await new Promise((r) => setTimeout(r, intervalMs));
  }

  throw new Error(`Task ${taskUuid} timed out after ${timeoutMs}ms`);
}

/**
 * Extract vector layer uuid from a completed publish task payload.
 * Shape can vary slightly by Geobox version — check common fields.
 */
export function layerUuidFromTask(taskInfo) {
  return (
    taskInfo?.result?.uuid ||
    taskInfo?.result?.layer_uuid ||
    taskInfo?.result?.vector_layer_uuid ||
    taskInfo?.layer_uuid ||
    taskInfo?.uuid ||
    null
  );
}

/**
 * Publish an uploaded file as a vector layer.
 *
 * @param {Geobox.Server} server
 * @param {string} fileUuid  from uploadFile
 * @param {object} options
 * @param {string} options.layerName
 * @param {string} [options.geomType='POINT']  POINT | LINESTRING | POLYGON | AUTO | ...
 * @param {number} [options.inputSrid=4326]
 * @param {string} [options.inputLayer='cities']  layer / dataset name inside the file
 * @param {string} [options.inputDataset]        optional for multi-dataset files
 * @param {number} [options.userId]
 * @returns {Promise<{taskInfo: any, layerUuid: string, vectorLayer: any}>}
 */
export async function publishGeoJsonAsVectorLayer(server, fileUuid, options) {
  const {
    layerName,
    geomType = "POINT",
    inputSrid = 4326,
    inputLayer = "cities",
    inputDataset,
    userId,
  } = options;

  const formData = new FormData();
  formData.append("publish_as", "vector");
  formData.append("layer_name", layerName);
  formData.append("input_srid", inputSrid);
  formData.append("input_geom_type", geomType);
  formData.append("file_encoding", "utf-8");
  formData.append("report_errors", true);
  formData.append("input_layer", inputLayer);
  if (inputDataset) formData.append("input_dataset", inputDataset);
  if (userId != null) formData.append("user_id", userId);

  const publishResult = await server.publishFile(fileUuid, formData);
  const taskUuid =
    publishResult?.task_uuid ||
    publishResult?.uuid ||
    publishResult?.id ||
    publishResult;

  if (!taskUuid || typeof taskUuid === "object") {
    // Some SDK builds return { task_uuid: '...' }
    if (!publishResult?.task_uuid && !publishResult?.uuid) {
      throw new Error("publishFile did not return a task uuid");
    }
  }

  const taskId = String(
    publishResult?.task_uuid || publishResult?.uuid || publishResult
  );

  const taskInfo = await waitForTask(server, taskId);
  let layerUuid = layerUuidFromTask(taskInfo);

  // Fallback: look up by layer name if task payload does not include uuid
  if (!layerUuid) {
    const found = await server.getVectorLayerByName(layerName, userId ?? 0);
    layerUuid = found?.uuid;
  }

  if (!layerUuid) {
    throw new Error("Could not resolve published vector layer uuid");
  }

  // geobox-client / minimap often use getVector; docs use getVectorLayer
  const vectorLayer =
    (await server.getVectorLayer?.(layerUuid)) ||
    (await server.getVector?.(layerUuid));

  return { taskInfo, layerUuid, vectorLayer };
}
