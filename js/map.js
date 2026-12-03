// The map: base style, the city's transit line and stops, dorm markers and clustering.
/* global maplibregl */
import { reduceMotion, isNarrow } from "./util.js";
import { isDark, onThemeChange } from "./theme.js";
import { markOf, STATUS } from "./marks.js";

/** Marker colour for an allocation channel (CSS custom property per channel). */
export const channelColor = ch => `var(--${ch})`;

const STYLE_LIGHT = "https://tiles.openfreemap.org/styles/positron";
const STYLE_DARK = "https://tiles.openfreemap.org/styles/dark";

/** Space the open panel takes up, so the map can keep things visible next to it. */
export const panelPadding = () => isNarrow() ? { bottom: innerHeight * .56 } : { right: 380 };
const fitPadding = () => isNarrow() ? { top: 40, bottom: innerHeight * .58, left: 30, right: 30 } : { top: 60, bottom: 60, left: 60, right: 400 };

/** fitBounds that still works on a small map: MapLibre skips the move when the padding leaves no room. */
function fitBox(map, box, opts) {
  const padding = map.cameraForBounds(box, { padding: opts.padding }) ? opts.padding : 10;
  map.fitBounds(box, { ...opts, padding });
}

export function createMap(state) {
  const map = new maplibregl.Map({
    container: "map", style: isDark() ? STYLE_DARK : STYLE_LIGHT,
    center: [10, 48], zoom: 5,
    attributionControl: { compact: true }, dragRotate: false, pitchWithRotate: false
  });
  map.touchZoomRotate.disableRotation();
  // the container can be 0×0 while the page is still laying out (or hidden); follow its real size
  new ResizeObserver(() => map.resize()).observe(map.getContainer());
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-left");
  map.addControl(new maplibregl.ScaleControl({ unit: "metric" }), "bottom-left");

  // dark tiles sometimes fail; fall back to the light style once
  let fellBack = false;
  map.on("error", () => { if (!fellBack && isDark() && !map.isStyleLoaded()) { fellBack = true; map.setStyle(STYLE_LIGHT); } });
  onThemeChange(d => { fellBack = false; map.setStyle(d ? STYLE_DARK : STYLE_LIGHT); });

  // a new style drops our layers, so draw the lines again
  map.on("style.load", () => { state.styleReady = true; drawLines(state); });
  // hide stop names when zoomed out
  const labelZoom = () => document.body.classList.toggle("far", map.getZoom() < (state.city?.hub.labelZoom ?? 0));
  map.on("zoom", labelZoom);
  state.labelZoom = labelZoom;

  state.map = map;
  setupClustering(state);
  return map;
}

/** Swap everything on the map for another city. */
export function showCity(state, onSelect) {
  const { map } = state;
  state.cityMarkers?.forEach(m => m.remove());
  state.markers?.forEach(m => m?.remove());
  state.cityMarkers = addStops(state);
  state.markers = addDormMarkers(state, onSelect);
  if (state.styleReady) drawLines(state);
  state.clearClusters();
  state.labelZoom();
  fitBox(map, state.city.view, { padding: fitPadding(), duration: 0 });
}

let drawnLines = [];
function drawLines(state) {
  const { map, city } = state;
  if (!city) return;
  drawnLines.forEach(id => {
    [`${id}-casing`, `${id}-line`].forEach(l => map.getLayer(l) && map.removeLayer(l));
    if (map.getSource(id)) map.removeSource(id);
  });
  drawnLines = [];
  (city.lines || []).forEach(({ id, color, coords }) => {
    map.addSource(id, { type: "geojson", data: { type: "Feature", geometry: { type: "LineString", coordinates: coords } } });
    const layout = { "line-cap": "round", "line-join": "round" };
    map.addLayer({ id: `${id}-casing`, type: "line", source: id, layout,
      paint: { "line-color": isDark() ? "#15171a" : "#ffffff", "line-width": ["interpolate", ["linear"], ["zoom"], 11, 4, 16, 9], "line-opacity": .9 } });
    map.addLayer({ id: `${id}-line`, type: "line", source: id, layout,
      paint: { "line-color": color, "line-width": ["interpolate", ["linear"], ["zoom"], 11, 2, 16, 5] } });
    drawnLines.push(id);
  });
}

/** Stations of the city's line, or campus markers: a coloured badge with the name beside it. */
function addStops({ map, city }) {
  return (city.stops || []).map(([n, lng, lat, badge, keep]) => {
    const el = document.createElement("div");
    el.className = "stn" + (keep ? " keep" : "");
    el.style.setProperty("--hub", city.hub.color);
    el.innerHTML = '<span class="stn-in"><span class="u" aria-hidden="true"></span><span class="s"></span></span>';
    el.querySelector(".u").textContent = badge || city.hub.badge;
    el.querySelector(".s").textContent = n;
    return new maplibregl.Marker({ element: el, anchor: "center" }).setLngLat([lng, lat]).addTo(map);
  });
}

/** One label marker per dorm (null for providers without a fixed address). The marker root stays unstyled so MapLibre can position it. */
function addDormMarkers(state, onSelect) {
  return state.dorms.map((d, i) => {
    if (d.offmap) return null;
    const root = document.createElement("div");
    root.className = `mk st-${d.areaInfo?.style || "solid"}`;
    const inner = document.createElement("span");
    inner.className = "mk-in"; inner.tabIndex = 0;
    inner.setAttribute("role", "button");
    inner.style.setProperty("--c", channelColor(d.ch));
    inner.textContent = d.short;
    if (d.parts && d.parts.length > 1 && !d.partsLabel) {
      const b = document.createElement("span"); b.className = "pc"; b.textContent = d.parts.length;
      b.title = `Made up of ${d.parts.length} parts`; inner.appendChild(b);
    }
    inner.setAttribute("aria-label", d.name + (d.parts ? `, made up of ${d.parts.length} parts` : ""));
    inner.addEventListener("click", () => onSelect(i, false));
    inner.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); onSelect(i, true); } });
    root.appendChild(inner);
    return new maplibregl.Marker({ element: root, anchor: "bottom" }).setLngLat([d.lng, d.lat]).addTo(state.map);
  });
}

/** Show your marks on the markers: a heart (with the application status) or faded when hidden. */
export function paintMarks(state) {
  state.markers?.forEach((mk, i) => {
    if (!mk) return;
    const d = state.dorms[i], m = markOf(state.cityId, d), root = mk.getElement(), inner = root.firstChild;
    root.classList.toggle("fav", !!m.heart);
    root.classList.toggle("hid", !!m.hide);
    if (m.status) inner.dataset.status = m.status; else delete inner.dataset.status;
    const mine = m.heart ? `, on my shortlist${m.status ? ` (${STATUS[m.status].toLowerCase()})` : ""}` : m.hide ? ", hidden by me" : "";
    inner.setAttribute("aria-label", d.name + (d.parts ? `, made up of ${d.parts.length} parts` : "") + mine);
    inner._w = 0; // the heart changes the width
  });
}

/** Labels that would overlap on screen collapse into a count bubble; click it to zoom in. */
function setupClustering(state) {
  const { map } = state;
  const pool = [];
  const widthOf = i => {
    const el = state.markers[i].getElement().firstChild;
    if (!el._w || el._w < 10) el._w = el.offsetWidth || (state.dorms[i].short.length * 7 + 28);
    return el._w;
  };
  const centre = ids => [ids.reduce((s, i) => s + state.dorms[i].lng, 0) / ids.length, ids.reduce((s, i) => s + state.dorms[i].lat, 0) / ids.length];

  function recluster() {
    const { dorms, markers } = state;
    if (!markers?.length) return;
    // 1. greedy grouping by screen overlap; the open dorm always stays on its own
    const groups = [];
    dorms.forEach((d, i) => {
      if (!markers[i]) return; // no fixed address, no marker
      if (!state.shown(i)) { markers[i].getElement().style.display = "none"; return; }
      const p = map.project([d.lng, d.lat]), w = widthOf(i);
      if (state.panelOpen && i === state.cur) { groups.push({ m: [i], keep: true }); return; }
      const g = groups.find(g => !g.keep && Math.abs(g.p.x - p.x) < (g.w + w) / 2 + 6 && Math.abs(g.p.y - p.y) < 30);
      if (g) { g.m.push(i); g.w = Math.max(g.w, w); } else groups.push({ p, w, m: [i] });
    });
    // 2. merge groups whose labels or bubbles would still overlap, until stable
    const geo = g => g.m.length === 1
      ? { p: g.p || map.project([dorms[g.m[0]].lng, dorms[g.m[0]].lat]), w: g.w || widthOf(g.m[0]) }
      : { p: map.project(centre(g.m)), w: 34 };
    for (let pass = 0, merged = true; merged && pass < 6; pass++) {
      merged = false;
      for (let a = 0; a < groups.length && !merged; a++) for (let b = a + 1; b < groups.length && !merged; b++) {
        if (groups[a].keep || groups[b].keep) continue;
        const A = geo(groups[a]), B = geo(groups[b]);
        if (Math.abs(A.p.x - B.p.x) < (A.w + B.w) / 2 + 6 && Math.abs(A.p.y - B.p.y) < 32) {
          groups[a].m.push(...groups[b].m); groups[a].p = null; groups[a].w = null; groups.splice(b, 1); merged = true;
        }
      }
    }
    // 3. show singles, draw a bubble per group
    let used = 0;
    groups.forEach(g => {
      if (g.m.length === 1) { markers[g.m[0]].getElement().style.display = ""; return; }
      g.m.forEach(i => markers[i].getElement().style.display = "none");
      const c = pool[used] || makeBubble();
      c.members = g.m;
      c.marker.setLngLat(centre(g.m));
      c.el.style.display = "";
      c.b.textContent = g.m.length;
      const names = g.m.map(i => dorms[i].short);
      c.b.title = names.join(" · ");
      c.b.setAttribute("aria-label", `${g.m.length} dorms here: ${names.join(", ")}. Zoom in`);
      c.b.style.setProperty("--c", channelColor(dorms[g.m[0]].ch));
      c.el.classList.toggle("away", g.m.every(i => dorms[i].areaInfo?.style !== "solid"));
      used++;
    });
    for (let k = used; k < pool.length; k++) pool[k].el.style.display = "none";
  }

  function makeBubble() {
    const el = document.createElement("div"); el.className = "cl";
    const b = document.createElement("button"); b.type = "button"; b.className = "cl-in"; el.appendChild(b);
    const c = { el, b, members: [], marker: new maplibregl.Marker({ element: el, anchor: "bottom" }).setLngLat([0, 0]).addTo(map) };
    b.addEventListener("click", () => {
      const pad = isNarrow() ? { top: 80, bottom: innerHeight * .58, left: 60, right: 60 } : { top: 120, bottom: 120, left: 120, right: 460 };
      map.fitBounds(bounds(c.members.map(i => state.dorms[i])), { padding: pad, maxZoom: Math.max(map.getZoom() + 2, 17.5), duration: reduceMotion ? 0 : 700 });
    });
    pool.push(c);
    return c;
  }

  let raf = 0;
  state.recluster = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; recluster(); }); };
  state.clearClusters = () => { pool.forEach(c => { c.el.style.display = "none"; }); state.recluster(); };
  map.on("move", state.recluster); map.on("load", state.recluster);
  addEventListener("resize", state.recluster);
  if (document.fonts) document.fonts.ready.then(() => { state.markers?.forEach(m => { if (m) m.getElement().firstChild._w = 0; }); state.recluster(); });
}

const bounds = pts => [[Math.min(...pts.map(p => p.lng)), Math.min(...pts.map(p => p.lat))], [Math.max(...pts.map(p => p.lng)), Math.max(...pts.map(p => p.lat))]];

/** Zoom so that every dorm passing `filter(dorm, index)` is in view; the whole city when none of them has a marker. */
export function fitDorms(state, filter) {
  const pts = state.dorms.filter((d, i) => !d.offmap && filter(d, i));
  const box = pts.length ? bounds(pts) : state.city.view;
  fitBox(state.map, box, { padding: fitPadding(), maxZoom: 15, duration: reduceMotion ? 0 : 900 });
}
