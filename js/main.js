// Entry point: loads a city and wires the city picker, legend, map and panel together.
import { $, el } from "./util.js";
import { loadCities, loadCity } from "./data.js";
import { createMap, showCity, fitDorms } from "./map.js";
import { buildLegend, setupFold, setupSearch, showStudent } from "./legend.js";
import { setupTheme } from "./theme.js";
import { setupPanel } from "./panel.js";

/**
 * Shared state. `hidden` holds the legend filters that are switched off ("ch:<channel>",
 * "st:<area style>"); `shown(i)` says whether dorm i passes them.
 */
const state = {
  city: null, dorms: [], markers: [], cur: 0, panelOpen: true, hidden: new Set(), recluster: () => {},
  shown(i) { const d = this.dorms[i]; return !this.hidden.has("ch:" + d.ch) && !this.hidden.has("st:" + (d.areaInfo?.style || "solid")); },
  /** Indices of the dorms that pass the filters, in pager order. */
  visible() { return this.dorms.map((_, i) => i).filter(i => this.shown(i)); }
};

async function start() {
  const cities = await loadCities();
  setupTheme($("theme")); // before the map, so it starts with the right tiles
  createMap(state);
  const panel = setupPanel(state);
  setupFold();

  const pick = $("go-city");
  pick.replaceChildren(...cities.map(c => { const o = el("option", null, c.label); o.value = c.id; return o; }));

  function onFilter() {
    state.recluster(); // hidden dorms leave the map and the clusters
    if (!state.panelOpen) return;
    const vis = state.visible();
    if (!vis.length) panel.close();
    else if (!state.shown(state.cur)) panel.show(vis.find(i => i > state.cur) ?? vis[0], false);
    else panel.updateCount();
  }

  /** Open a dorm from the search; if a legend filter hides it, clear the filters first. */
  function openFromSearch(i) {
    if (!state.shown(i)) {
      document.querySelectorAll("#legend-items button.lg-row").forEach(b => b.setAttribute("aria-pressed", "true"));
      state.hidden.clear(); // show() reclusters, which brings the markers back
    }
    panel.show(i, true);
  }

  async function openCity(id) {
    const entry = cities.find(c => c.id === id) || cities[0];
    const data = await loadCity(entry);
    panel.clearParts();
    state.city = data.city;
    state.dorms = data.dorms;
    state.cur = 0;
    state.hidden.clear();
    pick.value = entry.id;
    document.title = data.city.title;
    $("map").setAttribute("aria-label", `Map of ${data.city.description || data.city.title}`);
    buildLegend(state, data, onFilter);
    showStudent(entry.student);
    showCity(state, panel.show);
    if (state.dorms.length) panel.show(0, false); else panel.close();
    if (location.hash.slice(1) !== entry.id) history.replaceState(null, "", "#" + entry.id);
  }

  pick.addEventListener("change", e => openCity(e.target.value).catch(fail));
  $("go-area").addEventListener("change", e => {
    const v = e.target.value;
    fitDorms(state, (d, i) => state.shown(i) && (v === "all" || d.area === v));
  });
  addEventListener("hashchange", () => { const id = location.hash.slice(1); if (id && id !== pick.value) openCity(id).catch(fail); });
  setupSearch(state, openFromSearch);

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
