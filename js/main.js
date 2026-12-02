// Entry point: city picker, legend, map and panel.
import { $, el } from "./util.js";
import { loadCities, loadCity } from "./data.js";
import { createMap, showCity, fitDorms, channelColor } from "./map.js";
import { setupPanel } from "./panel.js";

const state = { city: null, dorms: [], markers: [], cur: 0, panelOpen: true, recluster: () => {} };

function buildLegend(data) {
  const { city } = data;
  const item = (swatch, text) => { const s = el("span"); s.append(swatch, text); return s; };
  const sw = (cls, color) => { const i = el("i", cls); if (color) i.style.setProperty("--c", color); return i; };

  $("legend-title").textContent = city.title;
  const rows = Object.entries(data.channels).map(([id, c]) => item(sw("sw", channelColor(id)), c.legend));
  if (city.hub.legend) {
    const hub = el("span");
    hub.style.setProperty("--hub", city.hub.color);
    hub.append(el("i", "ux", city.hub.badge));
    if (city.lines?.length) hub.append(sw("sw hubline"));
    hub.append(city.hub.legend);
    rows.push(hub);
  }
  const seen = new Set();
  data.areas.forEach(a => { if (!seen.has(a.legend)) { seen.add(a.legend); rows.push(item(sw(`sw ln ${a.style}`), a.legend)); } });
  rows.push(item(el("i", "clx", "3"), "Dorms too close together; click to zoom in"));
  $("legend-items").replaceChildren(...rows);

  // providers without one address (scattered flats, room networks)
  const off = city.offmap || [];
  $("offmap").hidden = !off.length;
  $("offmap-sum").textContent = `Not on the map (${off.length})`;
  $("offmap-list").replaceChildren(...off.map(o => {
    const li = el("li"), a = el("a", null, o.name);
    a.href = o.url; a.target = "_blank"; a.rel = "noopener";
    li.append(a, el("span", null, " · " + o.note));
    return li;
  }));

  const all = el("option", null, "All areas"); all.value = "all";
  $("go-area").replaceChildren(all, ...data.areas.map(a => { const o = el("option", null, a.label); o.value = a.id; return o; }));
}

async function start() {
  const cities = await loadCities();
  createMap(state);
  const panel = setupPanel(state);

  const pick = $("go-city");
  pick.replaceChildren(...cities.map(c => { const o = el("option", null, c.label); o.value = c.id; return o; }));

  async function openCity(id) {
    const entry = cities.find(c => c.id === id) || cities[0];
    const data = await loadCity(entry);
    panel.clearParts();
    state.city = data.city;
    state.dorms = data.dorms;
    state.cur = 0;
    pick.value = entry.id;
    document.title = data.city.title;
    $("map").setAttribute("aria-label", `Map of ${data.city.description || data.city.title}`);
    buildLegend(data);
    showCity(state, panel.show);
    if (state.dorms.length) panel.show(0, false); else { $("panel").hidden = true; state.panelOpen = false; }
    if (location.hash.slice(1) !== entry.id) history.replaceState(null, "", "#" + entry.id);
  }

  pick.addEventListener("change", e => openCity(e.target.value).catch(fail));
  $("go-area").addEventListener("change", e => {
    const v = e.target.value;
    fitDorms(state, v === "all" ? () => true : d => d.area === v);
  });
  addEventListener("hashchange", () => { const id = location.hash.slice(1); if (id && id !== pick.value) openCity(id).catch(fail); });

  await openCity(location.hash.slice(1));
  window.showDorm = panel.show; // handy for testing in the console
  window.app = state;
}

function fail(err) {
  console.error(err);
  $("panel").hidden = true;
  $("legend-items").textContent = "Could not load the dorm data.";
}

start().catch(fail);
