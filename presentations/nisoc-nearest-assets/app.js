/**
 * NISOC Nearest Assets Mini Map
 * User story: planning engineer evaluates a proposed well/facility site
 * and lists nearby existing assets sorted by distance (ST_DWithin).
 *
 * Different from Inquiry (INTERSECTS join): this ranks assets by meters.
 */
(function () {
  "use strict";

  const CFG = window.INQUIRY_MINIMAP_CONFIG || {};
  const LANG = (document.documentElement.lang || "en").toLowerCase().startsWith("fa")
    ? "fa"
    : "en";

  const I18N = {
    en: {
      siteCleared: "Proposed site cleared",
      hint: "Click the map to place the proposed site point.",
      noLayers: "No vector/view asset layers found on this map.",
      selectLayer: "Select at least one existing asset layer.",
      needSite: "Place a proposed site point on the map first.",
      radiusRequired: "Search radius must be greater than 0.",
      creatingSite: "Creating temporary site layer…",
      searching: (title) => `Searching nearest in ${title}…`,
      noneFound: "No assets found inside the search radius.",
      done: (n, layers) => `Found ${n} asset(s) across ${layers} layer(s).`,
      failed: "Nearest-asset search failed",
      siteReady: "Proposed site ready — set radius and run search.",
      loadedLayers: (n) => `Loaded ${n} asset layer(s)`,
      sdkMissing: "Geobox JS SDK failed to load (geobox.min.js).",
      glMissing: "geobox-gl.js failed to load.",
      configMissing: "Set accessToken and mapId in config.js",
      loadingMap: "Loading NISOC operational map…",
      mapReady: "Map ready — select layers and click a proposed site.",
      mapOpenFail: "Failed to open map. Refresh accessToken in config.js if expired.",
      invalidGeom: "Invalid site geometry",
      siteCreateFail: "Could not create temporary site layer",
      siteLoadFail: "Could not load temporary site layer",
      noResultsYet: "No results yet.",
      meters: "m",
      layer: "Layer",
    },
    fa: {
      siteCleared: "نقطه محل پیشنهادی پاک شد",
      hint: "روی نقشه کلیک کنید تا نقطه محل پیشنهادی ثبت شود.",
      noLayers: "هیچ لایه دارایی برداری/ویویی روی این نقشه پیدا نشد.",
      selectLayer: "حداقل یک لایه دارایی موجود را انتخاب کنید.",
      needSite: "ابتدا نقطه محل پیشنهادی را روی نقشه مشخص کنید.",
      radiusRequired: "شعاع جستجو باید بزرگ‌تر از صفر باشد.",
      creatingSite: "در حال ساخت لایه موقت محل پیشنهادی…",
      searching: (title) => `در حال جستجوی نزدیک‌ترین‌ها در ${title}…`,
      noneFound: "هیچ دارایی داخل شعاع جستجو یافت نشد.",
      done: (n, layers) => `${n} دارایی در ${layers} لایه یافت شد.`,
      failed: "جستجوی نزدیک‌ترین دارایی‌ها ناموفق بود",
      siteReady: "محل پیشنهادی آماده است — شعاع را تنظیم و جستجو را اجرا کنید.",
      loadedLayers: (n) => `${n} لایه دارایی بارگذاری شد`,
      sdkMissing: "بارگذاری SDK جئوباکس ناموفق بود (geobox.min.js).",
      glMissing: "بارگذاری geobox-gl.js ناموفق بود.",
      configMissing: "مقادیر accessToken و mapId را در config.js تنظیم کنید",
      loadingMap: "در حال بارگذاری نقشه عملیاتی NISOC…",
      mapReady: "نقشه آماده است — لایه‌ها را انتخاب و محل پیشنهادی را کلیک کنید.",
      mapOpenFail: "باز کردن نقشه ناموفق بود. اگر توکن منقضی شده، config.js را به‌روز کنید.",
      invalidGeom: "هندسه محل نامعتبر است",
      siteCreateFail: "ساخت لایه موقت محل ممکن نشد",
      siteLoadFail: "بارگذاری لایه موقت محل ممکن نشد",
      noResultsYet: "هنوز نتیجه‌ای نیست.",
      meters: "متر",
      layer: "لایه",
    },
  };

  const t = I18N[LANG] || I18N.en;

  const SITE_SOURCE = "nisoc-site-point";
  const SITE_POINT = "nisoc-site-point-circle";
  const RESULT_SOURCE = "nisoc-nearest-result";
  const RESULT_FILL = "nisoc-nearest-fill";
  const RESULT_LINE = "nisoc-nearest-line";
  const RESULT_POINT = "nisoc-nearest-point";

  // site = proposed location layer; layer = existing assets; radius = meters
  const NEAREST_SQL = `SELECT layer.geom, layer.*,
  ST_Distance(layer.geom::geography, site.geom::geography) AS distance_m
FROM layer
JOIN site ON ST_DWithin(layer.geom::geography, site.geom::geography, radius)
ORDER BY distance_m
LIMIT max_rows`;

  let server = null;
  let map = null;
  /** @type {GeoJSON.Feature|null} */
  let siteFeature = null;
  let running = false;

  const el = {
    status: document.getElementById("status"),
    layerList: document.getElementById("layer-list"),
    results: document.getElementById("results"),
    radius: document.getElementById("radius"),
    limit: document.getElementById("limit"),
    run: document.getElementById("btn-run"),
    clearSite: document.getElementById("btn-clear-site"),
    refreshLayers: document.getElementById("btn-refresh-layers"),
    hint: document.getElementById("site-hint"),
    showOverlay: document.getElementById("opt-show-overlay"),
  };

  function setStatus(message, kind) {
    el.status.textContent = message;
    el.status.classList.remove("error", "ok");
    if (kind) el.status.classList.add(kind);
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

  function positionToMercator(coord) {
    return window.geoboxgl.Utils.lngLatToWebMercator(coord[0], coord[1]);
  }

  function toApiPoint(geometry) {
    if (!geometry || geometry.type !== "Point") return null;
    return {
      type: "Point",
      coordinates: positionToMercator(geometry.coordinates),
    };
  }

  function ensureOverlays() {
    const lm = map?.LibreMap;
    if (!lm) return;

    if (!lm.getSource(SITE_SOURCE)) {
      lm.addSource(SITE_SOURCE, {
        type: "geojson",
        data: { type: "FeatureCollection", features: [] },
      });
      lm.addLayer({
        id: SITE_POINT,
        type: "circle",
        source: SITE_SOURCE,
        paint: {
          "circle-radius": 9,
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
        paint: { "fill-color": "#d4a017", "fill-opacity": 0.25 },
      });
      lm.addLayer({
        id: RESULT_LINE,
        type: "line",
        source: RESULT_SOURCE,
        filter: [
          "in",
          ["geometry-type"],
          ["literal", ["Polygon", "MultiPolygon", "LineString", "MultiLineString"]],
        ],
        paint: { "line-color": "#f0c14a", "line-width": 2.5 },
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

  function setOverlay(sourceId, fc) {
    const lm = map?.LibreMap;
    if (!lm) return;
    ensureOverlays();
    const src = lm.getSource(sourceId);
    if (src) src.setData(fc || { type: "FeatureCollection", features: [] });
  }

  function paintSite() {
    setOverlay(SITE_SOURCE, {
      type: "FeatureCollection",
      features: siteFeature ? [siteFeature] : [],
    });
  }

  function clearSite() {
    siteFeature = null;
    paintSite();
    setOverlay(RESULT_SOURCE, { type: "FeatureCollection", features: [] });
    el.results.innerHTML = `<p class="muted">${escapeHtml(t.noResultsYet)}</p>`;
    setStatus(t.siteCleared);
  }

  function listAssetLayers() {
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
    const seen = new Set();
    return options.filter((o) => {
      if (seen.has(o.uuid)) return false;
      seen.add(o.uuid);
      return true;
    });
  }

  function renderLayerList() {
    const layers = listAssetLayers();
    if (!layers.length) {
      el.layerList.innerHTML = `<p class="muted">${escapeHtml(t.noLayers)}</p>`;
      return;
    }
    el.layerList.innerHTML = layers
      .map(
        (layer) => `
      <label class="layer-item">
        <input type="checkbox" name="asset-layer" value="${layer.uuid}"
          data-name="${escapeAttr(layer.name)}"
          data-type="${escapeAttr(layer.layerType)}"
          data-title="${escapeAttr(layer.title)}" checked />
        <span>
          ${escapeHtml(layer.title)}
          <span class="layer-meta">${escapeHtml(layer.layerType)} · ${escapeHtml(layer.uuid.slice(0, 8))}…</span>
        </span>
      </label>`
      )
      .join("");
  }

  function selectedLayers() {
    return Array.from(el.layerList.querySelectorAll('input[name="asset-layer"]:checked')).map(
      (input) => ({
        uuid: input.value,
        name: input.dataset.name,
        layerType: input.dataset.type,
        title: input.dataset.title,
      })
    );
  }

  async function createSiteLayer(geometry) {
    const apiGeom = toApiPoint(geometry);
    if (!apiGeom) throw new Error(t.invalidGeom);

    const created = await server.createVectorLayer({
      name: `nisoc_site_${Date.now()}`,
      layer_type: "Point",
      temporary: true,
      user_id: CFG.userId,
    });
    if (!created?.uuid) throw new Error(t.siteCreateFail);

    const vector = await server.getVector(created.uuid);
    if (!vector) throw new Error(t.siteLoadFail);

    await vector.createFeature({
      type: "Feature",
      geometry: apiGeom,
      properties: { role: "proposed_site" },
    });

    return created;
  }

  async function queryNearest(layerUuid, siteUuid, radius, maxRows) {
    const sql = NEAREST_SQL.replace("max_rows", String(Math.max(1, Math.min(100, maxRows | 0))));
    return server.executeQuery({
      sql,
      params: [
        { name: "layer", type: "Layer", value: layerUuid, default_value: null, domain: null },
        { name: "site", type: "Layer", value: siteUuid, default_value: null, domain: null },
        { name: "radius", type: "Float", value: radius, default_value: null, domain: null },
      ],
      geom_name: "geom",
      skip_geometry: false,
      return_count: false,
      result_type: "both",
      f: "json",
    });
  }

  function extractFeatures(result) {
    if (!result) return [];
    if (Array.isArray(result.features)) return result.features;
    if (Array.isArray(result?.data?.features)) return result.data.features;
    if (result.type === "FeatureCollection" && Array.isArray(result.features)) return result.features;
    return [];
  }

  function featureLabel(f, fallback) {
    const p = f.properties || {};
    return (
      p.name ||
      p.Name ||
      p.title ||
      p.well_name ||
      p.WELL_NAME ||
      p.pipeline ||
      p.id ||
      fallback
    );
  }

  function featureDistance(f) {
    const p = f.properties || {};
    const raw = p.distance_m ?? p.DISTANCE_M ?? p.distance ?? p.DISTANCE;
    const n = Number(raw);
    return Number.isFinite(n) ? n : null;
  }

  function renderResults(rows) {
    if (!rows.length) {
      el.results.innerHTML = `<p class="muted">${escapeHtml(t.noneFound)}</p>`;
      return;
    }
    el.results.innerHTML = rows
      .map((row) => {
        const dist =
          row.distance != null
            ? `${Math.round(row.distance).toLocaleString(LANG === "fa" ? "fa-IR" : "en-US")} ${t.meters}`
            : "—";
        return `<div class="result-item">
          <div class="result-dist">${escapeHtml(dist)}</div>
          <div class="result-title">${escapeHtml(row.label)}</div>
          <div class="result-meta">${escapeHtml(t.layer)}: ${escapeHtml(row.layerTitle)}</div>
        </div>`;
      })
      .join("");
  }

  async function runSearch() {
    if (running) return;
    const layers = selectedLayers();
    if (!layers.length) {
      setStatus(t.selectLayer, "error");
      return;
    }
    if (!siteFeature?.geometry) {
      setStatus(t.needSite, "error");
      return;
    }
    const radius = Number(el.radius.value) || 0;
    if (radius <= 0) {
      setStatus(t.radiusRequired, "error");
      return;
    }
    const maxRows = Number(el.limit.value) || 20;

    running = true;
    el.run.disabled = true;
    setStatus(t.creatingSite);

    const preview = [];
    const rows = [];

    try {
      const siteLayer = await createSiteLayer(siteFeature.geometry);

      for (const layer of layers) {
        setStatus(t.searching(layer.title));
        try {
          const result = await queryNearest(layer.uuid, siteLayer.uuid, radius, maxRows);
          const feats = extractFeatures(result);
          for (const f of feats) {
            preview.push(f);
            rows.push({
              label: String(featureLabel(f, layer.title)),
              layerTitle: layer.title,
              distance: featureDistance(f),
            });
          }
        } catch (err) {
          console.warn(layer.title, err);
        }
      }

      rows.sort((a, b) => {
        if (a.distance == null) return 1;
        if (b.distance == null) return -1;
        return a.distance - b.distance;
      });

      renderResults(rows);

      if (el.showOverlay.checked) {
        setOverlay(RESULT_SOURCE, { type: "FeatureCollection", features: preview });
      }

      if (!rows.length) setStatus(t.noneFound, "error");
      else setStatus(t.done(rows.length, layers.length), "ok");
    } catch (err) {
      console.error(err);
      setStatus(err?.message || String(err) || t.failed, "error");
    } finally {
      running = false;
      el.run.disabled = false;
    }
  }

  function onMapClick(e) {
    siteFeature = {
      type: "Feature",
      properties: { role: "proposed_site" },
      geometry: {
        type: "Point",
        coordinates: [e.lngLat.lng, e.lngLat.lat],
      },
    };
    paintSite();
    setStatus(t.siteReady, "ok");
  }

  function bindUi() {
    el.hint.textContent = t.hint;
    el.clearSite.addEventListener("click", clearSite);
    el.refreshLayers.addEventListener("click", () => {
      renderLayerList();
      setStatus(t.loadedLayers(listAssetLayers().length));
    });
    el.run.addEventListener("click", () => void runSearch());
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

    server = new Geobox.Server({ origin: CFG.origin || "https://api.geobox.ir" });
    server.accessToken = CFG.accessToken;

    map = new geoboxgl.Map("map", server, CFG.userId, {
      theme: "dark",
      lang: LANG,
      radius: 2,
      controls: ["basemaps", "legend", "zoom_controls", "compass", "scalebar", "minimap"],
      settingsControl: false,
      appearanceControl: false,
    });

    setStatus(t.loadingMap);
    try {
      const mapObj = await server.getMap(CFG.mapId);
      await map.openMap(mapObj);
      setTimeout(() => {
        ensureOverlays();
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
