/**
 * NISOC MapLibre controls demo
 * Layout mirrors nisoc-minimap (panel + #map), but only loads a MapLibre map
 * and attaches standard maplibre-gl controls — no Geobox / Inquiry logic.
 */
(function () {
  const CFG = window.MAPLIBRE_CONTROLS_CONFIG || {};
  const LANG = document.documentElement.lang === "fa" ? "fa" : "en";

  const t =
    LANG === "fa"
      ? {
          ready: "نقشه آماده است — کنترل‌ها را از پنل روشن/خاموش کنید.",
          missing: "MapLibre GL بارگذاری نشد (maplibre-gl.js).",
          styleFail: "بارگذاری استایل نقشه ناموفق بود.",
          applied: (n) => `${n} کنترل فعال روی نقشه`,
          resetView: "بازگشت به نمای اولیه",
        }
      : {
          ready: "Map ready — toggle controls from the side panel.",
          missing: "MapLibre GL failed to load (maplibre-gl.js).",
          styleFail: "Map style failed to load.",
          applied: (n) => `${n} control(s) active on the map`,
          resetView: "Reset to initial view",
        };

  const CONTROL_DEFS = [
    {
      key: "navigation",
      en: "Navigation",
      fa: "زوم و قطب‌نما",
      metaEn: "NavigationControl — zoom in/out + compass",
      metaFa: "NavigationControl — بزرگ‌نمایی و قطب‌نما",
    },
    {
      key: "scale",
      en: "Scale bar",
      fa: "مقیاس",
      metaEn: "ScaleControl — distance scale",
      metaFa: "ScaleControl — نوار مقیاس فاصله",
    },
    {
      key: "fullscreen",
      en: "Fullscreen",
      fa: "تمام‌صفحه",
      metaEn: "FullscreenControl — expand the map",
      metaFa: "FullscreenControl — تمام‌صفحه کردن نقشه",
    },
    {
      key: "geolocate",
      en: "Geolocate",
      fa: "موقعیت من",
      metaEn: "GeolocateControl — browser location",
      metaFa: "GeolocateControl — موقعیت مرورگر",
    },
    {
      key: "attribution",
      en: "Attribution",
      fa: "منبع نقشه",
      metaEn: "AttributionControl — data credits",
      metaFa: "AttributionControl — ذکر منبع داده",
    },
  ];

  const el = {
    status: document.getElementById("status"),
    controlList: document.getElementById("control-list"),
    btnReset: document.getElementById("btn-reset-view"),
    btnApply: document.getElementById("btn-apply-controls"),
    zoomReadout: document.getElementById("zoom-readout"),
    centerReadout: document.getElementById("center-readout"),
  };

  /** @type {maplibregl.Map | null} */
  let map = null;
  /** @type {Record<string, any>} */
  const attached = {};

  function setStatus(msg, kind) {
    if (!el.status) return;
    el.status.textContent = msg;
    el.status.classList.remove("ok", "error");
    if (kind) el.status.classList.add(kind);
  }

  function wantedFlags() {
    const fromCfg = CFG.controls || {};
    const flags = {};
    CONTROL_DEFS.forEach((d) => {
      const input = el.controlList?.querySelector(`input[data-key="${d.key}"]`);
      if (input) flags[d.key] = input.checked;
      else flags[d.key] = fromCfg[d.key] !== false;
    });
    return flags;
  }

  function removeAllControls() {
    Object.keys(attached).forEach((key) => {
      try {
        map.removeControl(attached[key]);
      } catch (_) {
        /* already removed */
      }
      delete attached[key];
    });
  }

  function addControls(flags) {
    removeAllControls();
    let n = 0;

    if (flags.navigation) {
      attached.navigation = new maplibregl.NavigationControl({
        visualizePitch: true,
        showCompass: true,
        showZoom: true,
      });
      map.addControl(attached.navigation, "top-right");
      n += 1;
    }
    if (flags.fullscreen) {
      attached.fullscreen = new maplibregl.FullscreenControl();
      map.addControl(attached.fullscreen, "top-right");
      n += 1;
    }
    if (flags.geolocate) {
      attached.geolocate = new maplibregl.GeolocateControl({
        positionOptions: { enableHighAccuracy: true },
        trackUserLocation: false,
        showAccuracyCircle: true,
      });
      map.addControl(attached.geolocate, "top-right");
      n += 1;
    }
    if (flags.scale) {
      attached.scale = new maplibregl.ScaleControl({ maxWidth: 120, unit: "metric" });
      map.addControl(attached.scale, "bottom-left");
      n += 1;
    }
    if (flags.attribution) {
      attached.attribution = new maplibregl.AttributionControl({ compact: true });
      map.addControl(attached.attribution, "bottom-right");
      n += 1;
    }

    setStatus(t.applied(n) + " · " + t.ready, "ok");
  }

  function updateReadout() {
    if (!map) return;
    const c = map.getCenter();
    if (el.zoomReadout) el.zoomReadout.textContent = map.getZoom().toFixed(2);
    if (el.centerReadout) {
      el.centerReadout.textContent = `${c.lng.toFixed(4)}, ${c.lat.toFixed(4)}`;
    }
  }

  function renderControlList() {
    if (!el.controlList) return;
    const fromCfg = CFG.controls || {};
    el.controlList.innerHTML = "";
    CONTROL_DEFS.forEach((d) => {
      const label = document.createElement("label");
      label.className = "control-item";
      const checked = fromCfg[d.key] !== false;
      label.innerHTML = `
        <input type="checkbox" data-key="${d.key}" ${checked ? "checked" : ""} />
        <span>
          <strong>${LANG === "fa" ? d.fa : d.en}</strong>
          <span class="control-meta">${LANG === "fa" ? d.metaFa : d.metaEn}</span>
        </span>
      `;
      el.controlList.appendChild(label);
    });
  }

  function bindUi() {
    el.btnApply?.addEventListener("click", () => addControls(wantedFlags()));
    el.btnReset?.addEventListener("click", () => {
      if (!map) return;
      map.easeTo({
        center: CFG.center || [48.67, 31.32],
        zoom: CFG.zoom ?? 7,
        pitch: CFG.pitch ?? 0,
        bearing: CFG.bearing ?? 0,
        duration: 800,
      });
      setStatus(t.resetView, "ok");
    });
  }

  function init() {
    if (!window.maplibregl?.Map) {
      setStatus(t.missing, "error");
      return;
    }

    renderControlList();
    bindUi();

    map = new maplibregl.Map({
      container: "map",
      style: CFG.styleUrl || "https://demotiles.maplibre.org/style.json",
      center: CFG.center || [48.67, 31.32],
      zoom: CFG.zoom ?? 7,
      pitch: CFG.pitch ?? 0,
      bearing: CFG.bearing ?? 0,
      attributionControl: false, // we add it ourselves when toggled
    });

    map.on("load", () => {
      addControls(wantedFlags());
      updateReadout();
    });
    map.on("move", updateReadout);
    map.on("error", (e) => {
      console.error(e);
      setStatus((e?.error?.message) || t.styleFail, "error");
    });
  }

  init();
})();
