/**
 * NISOC Asset Inquiry Mini Map
 * Oil & gas operational story for National Iranian South Oil Company.
 * Same Geobox Inquiry flow:
 * AOI layer → optional ST_Buffer → executeQuery INTERSECTS → saveQueryAsLayer
 */
(function () {
  "use strict";

  const CFG = window.INQUIRY_MINIMAP_CONFIG || {};
  const LANG = (document.documentElement.lang || "en").toLowerCase().startsWith("fa")
    ? "fa"
    : "en";

  const I18N = {
    en: {
      aoiCleared: "Operational AOI cleared",
      hintPoint: "Click the map to place the incident point. Safety radius is required.",
      hintPolygon: "Click field-area vertices, then Finish area (min 3 points).",
      noLayers: "No vector/view asset layers found on this map.",
      selectLayer: "Select at least one asset layer (wells, pipelines, facilities…).",
      drawAoi: "Mark an incident point or field area first.",
      radiusRequired: "Incident point requires safety radius > 0 (meters).",
      creatingAoi: "Creating temporary incident / AOI layer…",
      buffering: (m) => `Building ${m} m safety buffer…`,
      inquiring: (title) => `Inquiring assets in ${title}…`,
      noIntersect: "No oil assets intersect the selected safety area.",
      noResults: "Operational inquiry failed — no results.",
      done: (started, feats, empty, saved) =>
        `Inquiry complete. ${started} asset layer(s) matched` +
        (feats ? ` · ${feats} asset(s) previewed` : "") +
        (empty ? ` · ${empty} empty` : "") +
        (saved ? " · save task(s) started" : ""),
      failed: "Operational inquiry failed",
      pointReady: "Incident point ready — set safety radius and run inquiry.",
      polyVerts: (n) => `Field vertices: ${n} (need ≥ 3, then Finish)`,
      polyNeed3: "Need at least 3 vertices for a field area.",
      polyReady: "Field area ready.",
      loadedLayers: (n) => `Loaded ${n} asset layer(s)`,
      sdkMissing: "Geobox JS SDK failed to load (geobox.min.js).",
      glMissing: "geobox-gl.js failed to load.",
      configMissing: "Set accessToken and mapId in config.js",
      loadingMap: "Loading NISOC operational map…",
      mapReady: "Map ready — select asset layers and mark the incident AOI.",
      mapOpenFail: "Failed to open map. Refresh accessToken in config.js if expired.",
      invalidGeom: "Invalid AOI geometry",
      aoiCreateFail: "Could not create temporary AOI layer",
      aoiLoadFail: "Could not load temporary AOI layer",
      bufferEmpty: "Safety buffer produced no geometry",
      bufferCreateFail: "Could not create buffer layer",
    },
    fa: {
      aoiCleared: "محدوده عملیاتی پاک شد",
      hintPoint: "روی نقشه کلیک کنید تا نقطه حادثه ثبت شود. شعاع ایمنی الزامی است.",
      hintPolygon: "رأس‌های محدوده میدان را کلیک کنید، سپس «اتمام محدوده» را بزنید (حداقل ۳ نقطه).",
      noLayers: "هیچ لایه دارایی برداری/ویویی روی این نقشه پیدا نشد.",
      selectLayer: "حداقل یک لایه دارایی را انتخاب کنید (چاه، خط لوله، تأسیسات…).",
      drawAoi: "ابتدا نقطه حادثه یا محدوده میدان را مشخص کنید.",
      radiusRequired: "برای نقطه حادثه، شعاع ایمنی باید بزرگ‌تر از صفر باشد (متر).",
      creatingAoi: "در حال ساخت لایه موقت حادثه / محدوده…",
      buffering: (m) => `در حال ساخت بافر ایمنی ${m} متری…`,
      inquiring: (title) => `در حال استعلام دارایی‌های ${title}…`,
      noIntersect: "هیچ دارایی نفتی داخل محدوده ایمنی یافت نشد.",
      noResults: "استعلام عملیاتی ناموفق بود — نتیجه‌ای نیست.",
      done: (started, feats, empty, saved) =>
        `استعلام انجام شد. ${started} لایه دارایی نتیجه داشت` +
        (feats ? ` · ${feats} دارایی در پیش‌نمایش` : "") +
        (empty ? ` · ${empty} خالی` : "") +
        (saved ? " · تسک ذخیره شروع شد" : ""),
      failed: "استعلام عملیاتی ناموفق بود",
      pointReady: "نقطه حادثه آماده است — شعاع ایمنی را تنظیم و استعلام را اجرا کنید.",
      polyVerts: (n) => `تعداد رأس‌ها: ${n} (حداقل ۳، سپس اتمام)`,
      polyNeed3: "برای محدوده میدان حداقل ۳ رأس لازم است.",
      polyReady: "محدوده میدان آماده است.",
      loadedLayers: (n) => `${n} لایه دارایی بارگذاری شد`,
      sdkMissing: "بارگذاری SDK جئوباکس ناموفق بود (geobox.min.js).",
      glMissing: "بارگذاری geobox-gl.js ناموفق بود.",
      configMissing: "مقادیر accessToken و mapId را در config.js تنظیم کنید",
      loadingMap: "در حال بارگذاری نقشه عملیاتی NISOC…",
      mapReady: "نقشه آماده است — لایه‌های دارایی را انتخاب و محدوده حادثه را مشخص کنید.",
      mapOpenFail: "باز کردن نقشه ناموفق بود. اگر توکن منقضی شده، config.js را به‌روز کنید.",
      invalidGeom: "هندسه محدوده نامعتبر است",
      aoiCreateFail: "ساخت لایه موقت محدوده ممکن نشد",
      aoiLoadFail: "بارگذاری لایه موقت محدوده ممکن نشد",
      bufferEmpty: "بافر ایمنی هیچ هندسه‌ای تولید نکرد",
      bufferCreateFail: "ساخت لایه بافر ممکن نشد",
    },
  };

  const t = I18N[LANG] || I18N.en;

  const AOI_SOURCE = "inquiry-minimap-aoi";
  const AOI_FILL = "inquiry-minimap-aoi-fill";
  const AOI_LINE = "inquiry-minimap-aoi-line";
  const AOI_POINT = "inquiry-minimap-aoi-point";
  const RESULT_SOURCE = "inquiry-minimap-result";
  const RESULT_FILL = "inquiry-minimap-result-fill";
  const RESULT_LINE = "inquiry-minimap-result-line";
  const RESULT_POINT = "inquiry-minimap-result-point";

  const INQUIRY_SQL =
    "SELECT layer.geom, layer.*\nFROM layer JOIN intersect ON INTERSECTS(layer.geom, intersect.geom)";

  const BUFFER_SQL =
    "SELECT layer.*, (ST_Buffer((ST_Transform(geom, 4326))::geography, distance))::geometry\nFROM layer";

  /** @type {any} */
  let server = null;
  /** @type {any} */
  let map = null;
  /** @type {'point'|'polygon'} */
  let drawMode = "point";
  /** @type {GeoJSON.Feature|null} */
  let aoiFeature = null;
  /** @type {number[][]} */
  let polygonRing = [];
  let drawing = false;
  let running = false;

  const el = {
    status: document.getElementById("status"),
    layerList: document.getElementById("layer-list"),
    radius: document.getElementById("radius"),
    resultTitle: document.getElementById("result-title"),
    run: document.getElementById("btn-run"),
    clearAoi: document.getElementById("btn-clear-aoi"),
    finishPoly: document.getElementById("btn-finish-polygon"),
    refreshLayers: document.getElementById("btn-refresh-layers"),
    hint: document.getElementById("aoi-hint"),
    saveLayer: document.getElementById("opt-save-layer"),
    showOverlay: document.getElementById("opt-show-overlay"),
  };

  function setStatus(message, kind) {
    el.status.textContent = message;
    el.status.classList.remove("error", "ok");
    if (kind) el.status.classList.add(kind);
  }

  function isPointLike(geometry) {
    return geometry && (geometry.type === "Point" || geometry.type === "MultiPoint");
  }

  function layerTypeForGeometry(geometry) {
    return isPointLike(geometry) ? "Point" : "Polygon";
  }

  function positionToMercator(coord) {
    return window.geoboxgl.Utils.lngLatToWebMercator(coord[0], coord[1]);
  }

  function geometryToMercator(geometry) {
    switch (geometry.type) {
      case "Point":
        return { type: "Point", coordinates: positionToMercator(geometry.coordinates) };
      case "Polygon":
        return {
          type: "Polygon",
          coordinates: geometry.coordinates.map((ring) => ring.map(positionToMercator)),
        };
      case "MultiPolygon":
        return {
          type: "MultiPolygon",
          coordinates: geometry.coordinates.map((poly) =>
            poly.map((ring) => ring.map(positionToMercator))
          ),
        };
      default:
        return null;
    }
  }

  /** Geobox Polygon layers store MultiPolygon features (same as geobox-client). */
  function toApiCreateGeometry(geometry) {
    const mercator = geometryToMercator(geometry);
    if (!mercator) return null;
    if (mercator.type === "Polygon") {
      return { type: "MultiPolygon", coordinates: [mercator.coordinates] };
    }
    return mercator;
  }

  function normalizeBufferFeature(feature) {
    if (!feature?.geometry) return null;
    if (feature.geometry.type === "Polygon") {
      return {
        ...feature,
        geometry: {
          type: "MultiPolygon",
          coordinates: [feature.geometry.coordinates],
        },
      };
    }
    if (feature.geometry.type === "MultiPolygon") return feature;
    return null;
  }

  function ensureMapOverlays() {
    const lm = map?.LibreMap;
    if (!lm) return;

    if (!lm.getSource(AOI_SOURCE)) {
      lm.addSource(AOI_SOURCE, {
        type: "geojson",
        data: { type: "FeatureCollection", features: [] },
      });
      lm.addLayer({
        id: AOI_FILL,
        type: "fill",
        source: AOI_SOURCE,
        filter: ["in", ["geometry-type"], ["literal", ["Polygon", "MultiPolygon"]]],
        paint: { "fill-color": "#d4a017", "fill-opacity": 0.2 },
      });
      lm.addLayer({
        id: AOI_LINE,
        type: "line",
        source: AOI_SOURCE,
        filter: [
          "in",
          ["geometry-type"],
          ["literal", ["Polygon", "MultiPolygon", "LineString"]],
        ],
        paint: { "line-color": "#f0c14a", "line-width": 2 },
      });
      lm.addLayer({
        id: AOI_POINT,
        type: "circle",
        source: AOI_SOURCE,
        filter: ["==", ["geometry-type"], "Point"],
        paint: {
          "circle-radius": 8,
          "circle-color": "#e53935",
          "circle-stroke-width": 2,
          "circle-stroke-color": "#fff",
        },
      });
    }

    if (!lm.getSource(RESULT_SOURCE)) {
      lm.addSource(RESULT_SOURCE, {
        type: "geojson",
        data: { type: "FeatureCollection", features: [] },
      });
      lm.addLayer({
        id: RESULT_FILL,
        type: "fill",
        source: RESULT_SOURCE,
        filter: ["in", ["geometry-type"], ["literal", ["Polygon", "MultiPolygon"]]],
        paint: { "fill-color": "#2e7d32", "fill-opacity": 0.28 },
      });
      lm.addLayer({
        id: RESULT_LINE,
        type: "line",
        source: RESULT_SOURCE,
        filter: ["in", ["geometry-type"], ["literal", ["Polygon", "MultiPolygon", "LineString", "MultiLineString"]]],
        paint: { "line-color": "#66bb6a", "line-width": 2.5 },
      });
      lm.addLayer({
        id: RESULT_POINT,
        type: "circle",
        source: RESULT_SOURCE,
        filter: ["in", ["geometry-type"], ["literal", ["Point", "MultiPoint"]]],
        paint: {
          "circle-radius": 6,
          "circle-color": "#66bb6a",
          "circle-stroke-width": 1.5,
          "circle-stroke-color": "#0a1628",
        },
      });
    }
  }

  function setOverlay(sourceId, featureCollection) {
    const lm = map?.LibreMap;
    if (!lm) return;
    ensureMapOverlays();
    const src = lm.getSource(sourceId);
    if (src) src.setData(featureCollection || { type: "FeatureCollection", features: [] });
  }

  function paintAoi() {
    const features = [];
    if (aoiFeature) features.push(aoiFeature);
    else if (polygonRing.length) {
      features.push({
        type: "Feature",
        properties: { draft: true },
        geometry: {
          type: "LineString",
          coordinates: polygonRing.slice(),
        },
      });
      polygonRing.forEach((c) => {
        features.push({
          type: "Feature",
          properties: {},
          geometry: { type: "Point", coordinates: c },
        });
      });
    }
    setOverlay(AOI_SOURCE, { type: "FeatureCollection", features });
  }

  function clearAoi() {
    aoiFeature = null;
    polygonRing = [];
    drawing = drawMode === "polygon";
    paintAoi();
    updateHint();
    setStatus(t.aoiCleared);
  }

  function updateHint() {
    if (drawMode === "point") {
      el.hint.textContent = t.hintPoint;
      el.finishPoly.hidden = true;
    } else {
      el.hint.textContent = t.hintPolygon;
      el.finishPoly.hidden = false;
    }
  }

  function listInquiryLayers() {
    const featureLayers = map?.getFeatureLayers?.() || map?.LibreMapFeatureLayers || {};
    const options = [];
    for (const layerId of Object.keys(featureLayers)) {
      const fl = featureLayers[layerId];
      const source = fl?._source;
      if (!source) continue;
      const sourceType = source.layer_source_type || source.type;
      if (sourceType && sourceType !== "vector" && sourceType !== "view") continue;
      const uuid = source.uuid;
      if (!uuid) continue;
      options.push({
        layerId,
        uuid,
        name: source.name || layerId,
        title: source.display_name || source.name || layerId,
        layerType: source.layer_type || "Point",
      });
    }
    // de-dupe by uuid
    const seen = new Set();
    return options.filter((o) => {
      if (seen.has(o.uuid)) return false;
      seen.add(o.uuid);
      return true;
    });
  }

  function renderLayerList() {
    const layers = listInquiryLayers();
    if (!layers.length) {
      el.layerList.innerHTML = `<p class="muted">${escapeHtml(t.noLayers)}</p>`;
      return;
    }
    el.layerList.innerHTML = layers
      .map(
        (layer) => `
      <label class="layer-item">
        <input type="checkbox" name="inquiry-layer" value="${layer.uuid}"
          data-name="${escapeAttr(layer.name)}"
          data-type="${escapeAttr(layer.layerType)}"
          data-title="${escapeAttr(layer.title)}" />
        <span>
          ${escapeHtml(layer.title)}
          <span class="layer-meta">${escapeHtml(layer.layerType)} · ${escapeHtml(layer.uuid.slice(0, 8))}…</span>
        </span>
      </label>`
      )
      .join("");
  }

  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function escapeAttr(s) {
    return escapeHtml(s).replace(/'/g, "&#39;");
  }

  function selectedLayers() {
    return Array.from(
      el.layerList.querySelectorAll('input[name="inquiry-layer"]:checked')
    ).map((input) => ({
      uuid: input.value,
      name: input.dataset.name,
      layerType: input.dataset.type,
      title: input.dataset.title,
    }));
  }

  async function createAoiLayer(geometry) {
    const apiGeom = toApiCreateGeometry(geometry);
    if (!apiGeom) throw new Error(t.invalidGeom);

    const layerType = layerTypeForGeometry(geometry);
    const created = await server.createVectorLayer({
      name: `inquiry_${layerType.toLowerCase()}_${Date.now()}`,
      layer_type: layerType,
      temporary: true,
      user_id: CFG.userId,
    });
    if (!created?.uuid) throw new Error(t.aoiCreateFail);

    const vector = await server.getVector(created.uuid);
    if (!vector) throw new Error(t.aoiLoadFail);

    await vector.createFeature({
      type: "Feature",
      geometry: apiGeom,
      properties: {},
    });

    return created;
  }

  async function createBufferedAoi(sourceLayerUuid, distance) {
    const bufferResult = await server.executeQuery({
      sql: BUFFER_SQL,
      params: [
        { name: "layer", type: "Layer", value: sourceLayerUuid, default_value: null, domain: null },
        { name: "distance", type: "Float", value: distance, default_value: null, domain: null },
      ],
      geom_name: null,
      skip_geometry: false,
    });

    const raw =
      bufferResult?.data?.features?.[0] ||
      bufferResult?.features?.[0] ||
      null;
    const bufferFeature = normalizeBufferFeature(raw);
    if (!bufferFeature) throw new Error(t.bufferEmpty);

    const created = await server.createVectorLayer({
      name: `inquiry_buffer_${Date.now()}`,
      layer_type: "Polygon",
      temporary: true,
      user_id: CFG.userId,
    });
    if (!created?.uuid) throw new Error(t.bufferCreateFail);

    const vector = await server.getVector(created.uuid);
    await vector.createFeature(bufferFeature);
    return created;
  }

  async function execInquiry(layerUuid, aoiUuid) {
    return server.executeQuery({
      params: [
        { name: "layer", type: "Layer", value: layerUuid, default_value: null, domain: null },
        { name: "intersect", type: "Layer", value: aoiUuid, default_value: null, domain: null },
      ],
      sql: INQUIRY_SQL,
      geom_name: "geom",
      skip_geometry: false,
      return_count: false,
      result_type: "both",
      f: "json",
    });
  }

  async function saveInquiryQueryAsLayer(layerUuid, aoiUuid, layerName, layerType) {
    return server.saveQueryAsLayer({
      params: [
        { name: "layer", type: "Layer", value: layerUuid, default_value: null, domain: null },
        { name: "intersect", type: "Layer", value: aoiUuid, default_value: null, domain: null },
      ],
      sql: INQUIRY_SQL,
      geom_name: "geom",
      user_id: CFG.userId,
      layer_name: layerName,
      layer_type: layerType,
    });
  }

  function extractFeatures(result) {
    if (!result) return [];
    if (Array.isArray(result.features)) return result.features;
    if (Array.isArray(result?.data?.features)) return result.data.features;
    if (result.type === "FeatureCollection" && Array.isArray(result.features)) {
      return result.features;
    }
    return [];
  }

  async function runInquiry() {
    if (running) return;
    const layers = selectedLayers();
    if (!layers.length) {
      setStatus(t.selectLayer, "error");
      return;
    }
    if (!aoiFeature?.geometry) {
      setStatus(t.drawAoi, "error");
      return;
    }

    const radius = Number(el.radius.value) || 0;
    const isPoint = isPointLike(aoiFeature.geometry);
    if (isPoint && radius <= 0) {
      setStatus(t.radiusRequired, "error");
      return;
    }

    running = true;
    el.run.disabled = true;
    setStatus(t.creatingAoi);

    const previewFeatures = [];
    let started = 0;
    let empty = 0;

    try {
      const aoiLayer = await createAoiLayer(aoiFeature.geometry);
      let aoiUuid = aoiLayer.uuid;

      // Match geobox-client: buffer only for point AOI with radius > 0
      if (isPoint && radius > 0) {
        setStatus(t.buffering(radius));
        const buffered = await createBufferedAoi(aoiUuid, radius);
        aoiUuid = buffered.uuid;
      }

      for (const layer of layers) {
        setStatus(t.inquiring(layer.title));
        try {
          const result = await execInquiry(layer.uuid, aoiUuid);
          const feats = extractFeatures(result);
          if (!feats.length) {
            empty += 1;
            continue;
          }
          previewFeatures.push(...feats);

          if (el.saveLayer.checked) {
            const suffix = el.resultTitle.value.trim()
              ? `_${el.resultTitle.value.trim()}`
              : "";
            const name = `${layer.name}_${String(Date.now()).slice(4)}${suffix}`;
            const saved = await saveInquiryQueryAsLayer(
              layer.uuid,
              aoiUuid,
              name,
              layer.layerType
            );
            if (!saved?.task_id && !saved?.uuid) {
              // Some deployments return layer directly; still count as started if features exist
            }
          }
          started += 1;
        } catch (err) {
          const msg = String(err?.message || err || "");
          if (/no geometry|empty|not found/i.test(msg)) {
            empty += 1;
            continue;
          }
          throw err;
        }
      }

      if (el.showOverlay.checked) {
        setOverlay(RESULT_SOURCE, {
          type: "FeatureCollection",
          features: previewFeatures,
        });
      }

      if (started === 0 && empty > 0) {
        setStatus(t.noIntersect, "error");
      } else if (started === 0) {
        setStatus(t.noResults, "error");
      } else {
        setStatus(
          t.done(started, previewFeatures.length, empty, el.saveLayer.checked),
          "ok"
        );
      }
    } catch (err) {
      console.error(err);
      setStatus(err?.message || String(err) || t.failed, "error");
    } finally {
      running = false;
      el.run.disabled = false;
    }
  }

  function onMapClick(e) {
    if (!drawing && drawMode !== "point") return;
    const lngLat = [e.lngLat.lng, e.lngLat.lat];

    if (drawMode === "point") {
      aoiFeature = {
        type: "Feature",
        properties: {},
        geometry: { type: "Point", coordinates: lngLat },
      };
      polygonRing = [];
      paintAoi();
      setStatus(t.pointReady, "ok");
      return;
    }

    // polygon draft
    aoiFeature = null;
    polygonRing.push(lngLat);
    paintAoi();
    setStatus(t.polyVerts(polygonRing.length));
  }

  function finishPolygon() {
    if (polygonRing.length < 3) {
      setStatus(t.polyNeed3, "error");
      return;
    }
    const ring = polygonRing.slice();
    const first = ring[0];
    const last = ring[ring.length - 1];
    if (first[0] !== last[0] || first[1] !== last[1]) ring.push(first.slice());

    aoiFeature = {
      type: "Feature",
      properties: {},
      geometry: { type: "Polygon", coordinates: [ring] },
    };
    polygonRing = [];
    paintAoi();
    setStatus(t.polyReady, "ok");
  }

  function bindUi() {
    document.querySelectorAll(".seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".seg-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        drawMode = btn.dataset.mode === "polygon" ? "polygon" : "point";
        clearAoi();
        drawing = true;
        if (drawMode === "point") el.radius.value = el.radius.value > 0 ? el.radius.value : 1000;
        else if (Number(el.radius.value) === 1000) el.radius.value = 0;
        updateHint();
      });
    });

    el.clearAoi.addEventListener("click", clearAoi);
    el.finishPoly.addEventListener("click", finishPolygon);
    el.refreshLayers.addEventListener("click", () => {
      renderLayerList();
      setStatus(t.loadedLayers(listInquiryLayers().length));
    });
    el.run.addEventListener("click", () => void runInquiry());
  }

  async function init() {
    if (!window.Geobox?.Server) {
      setStatus(t.sdkMissing, "error");
      return;
    }
    if (!window.geoboxgl?.Map) {
      setStatus(t.glMissing, "error");
      return;
    }
    if (!CFG.accessToken || !CFG.mapId) {
      setStatus(t.configMissing, "error");
      return;
    }

    bindUi();
    updateHint();
    drawing = true;

    server = new Geobox.Server({ origin: CFG.origin || "https://api.geobox.ir" });
    server.accessToken = CFG.accessToken;

    map = new geoboxgl.Map("map", server, CFG.userId, {
      theme: "dark",
      lang: LANG,
      radius: 2,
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

    setStatus(t.loadingMap);
    try {
      const mapObj = await server.getMap(CFG.mapId);
      await map.openMap(mapObj);

      // Wait a tick for feature layers to register
      setTimeout(() => {
        ensureMapOverlays();
        renderLayerList();
        map.LibreMap.on("click", onMapClick);
        setStatus(t.mapReady, "ok");
      }, 800);
    } catch (err) {
      console.error(err);
      setStatus((err && err.message) || t.mapOpenFail, "error");
    }
  }

  init();
})();
