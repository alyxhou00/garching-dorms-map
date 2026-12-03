// The floating detail panel for one dorm, with its pager. Each section has its own render function.
/* global maplibregl */
import { $, el, fmtDist, walkMinutes, fmtMinutes, reduceMotion } from "./util.js";
import { channelColor, panelPadding, fitDorms } from "./map.js";
import { markOf, setMark, onMarks, STATUS } from "./marks.js";

const ROOM = {
  studio: ["Studio", "own kitchen · own bath"],
  part: ["Room + own bath", "shared kitchen"],
  wg: ["WG room", "kitchen and bath shared in the flat"],
  room: ["Corridor room", "shared kitchen and bath on the floor"],
  unk: ["Not confirmed", ""]
};

/** The rows of the facts table: [label, dorm field, monospace?]. Rows without a value are left out. */
const FACTS = [
  ["How", d => d.how],
  ["When", d => d.when],
  ["Apply", d => d.apply?.text],
  ["Rent", d => d.rent, true],
  ["Wait", d => d.wait, true]
];

const BADGE_TEXT = { bus: "Bus ", tram: "Tram ", s: "", train: "", funi: "", boat: "" };

const WALK_ICON = '<svg width="11" height="13" viewBox="0 0 11 13" aria-hidden="true"><circle cx="6" cy="1.8" r="1.6" fill="currentColor"/><path d="M5.2 4.2 3.4 7.6M5.2 4.2l1.1 3.6 2.4 1.4M5.8 7.8 4.6 12M6.3 7.8l1.9 4.2M5.2 4.2 7.8 5.6" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" fill="none"/></svg>';

/** True for light background colours like "#c1d59f" or "#fff", which need dark text. */
function isLight(hex) {
  let h = hex.replace("#", "");
  if (h.length === 3) h = [...h].map(c => c + c).join("");
  const [r, g, b] = [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16));
  return 0.299 * r + 0.587 * g + 0.114 * b > 160;
}

const fill = (tpl, station) => tpl.replace("{station}", station);
const lineName = s => (BADGE_TEXT[s.kind] ?? "") + s.line;
const list = (id, items, empty) => $(id).replaceChildren(...(items.length ? items.map(x => el("li", null, x)) : [el("li", "none", empty)]));

export function setupPanel(state) {
  let partMarkers = [];
  const clearParts = () => { partMarkers.forEach(m => m.remove()); partMarkers = []; };

  function show(i, fly) {
    const { dorms, markers, map, city } = state;
    saveNote(); // a note being typed belongs to the dorm shown so far
    state.cur = (i + dorms.length) % dorms.length;
    state.panelOpen = true;
    const d = dorms[state.cur];
    const walk = d.walk && { m: d.walk.m, st: d.walk.station, min: walkMinutes(d.walk.m) };

    const panel = $("panel");
    panel.hidden = false;
    panel.style.setProperty("--c", channelColor(d.ch));
    panel.style.setProperty("--hub", city.hub.color);
    renderHead(d, walk);
    renderMine(d, true);
    renderChips(d, walk);
    renderFacts(d);
    renderRooms(d);
    renderConn(d, walk);
    clearParts();
    renderParts(d);
    renderMoreFacts(d);
    renderReviews(d);
    updateCount();

    markers.forEach((m, j) => m?.getElement().classList.toggle("on", j === state.cur));
    state.onShow?.(state.cur); // the "Not on the map" list highlights its entry
    // no fixed address: nothing to fly to, so show the whole city instead
    if (fly && d.offmap) fitDorms(state, () => false);
    else if (fly) map.flyTo({ center: [d.lng, d.lat], zoom: Math.max(map.getZoom(), 15.5), padding: panelPadding(), duration: reduceMotion ? 0 : 800 });
    state.recluster();
  }

  /** Step through the dorms the legend filters let through. */
  function step(dir) {
    const vis = state.visible();
    if (!vis.length) return;
    const k = vis.indexOf(state.cur);
    show(vis[k < 0 ? 0 : (k + dir + vis.length) % vis.length], true);
  }

  /** "3 of 31", counting only the visible dorms; the number can be typed over to jump. */
  function updateCount() {
    const vis = state.visible();
    const n = $("count-n");
    n.value = vis.indexOf(state.cur) + 1;
    n.max = vis.length;
    n.style.width = `${String(vis.length).length + 2.2}ch`;
    $("count-of").textContent = `of ${vis.length}`;
  }

  function renderHead(d, walk) {
    const town = d.areaInfo?.town;
    $("p-op").textContent = `${d.op} · ${d.areaInfo?.label ?? ""}`;
    $("p-name").textContent = d.name;
    $("p-meta").textContent = `${d.rating} · ${d.street}`;
    renderHubRow(d, walk);
    const dest = d.name + ", " + d.street + (/\b\d{4,5}\b/.test(d.street) || !town ? "" : ", " + town);
    $("p-dir").href = `https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(dest)}&travelmode=transit`;
    $("p-web").href = d.url;
    $("p-dir").hidden = !!d.offmap; // no address to route to
  }

  /** One line under the name: how you get to the line (Munich) or to campus (Zurich). */
  function renderHubRow(d, walk) {
    const { hub } = state.city;
    const u = el("span", "u", hub.badge); u.setAttribute("aria-hidden", "true");
    let text = "";
    if (d.conn) {
      const via = d.conn.steps.filter(s => s.kind !== "walk").map(lineName).join(" + ");
      const to = hub.rowPrefix != null ? hub.rowPrefix + d.conn.station : hub.name;
      text = via ? `${to} via ${via} · ≈ ${d.conn.door} min` : `${to} · ${d.conn.door} min on foot`;
    } else if (walk) text = `${hub.rowPrefix ?? ""}${walk.st} · ${fmtMinutes(walk.min)} walk (${fmtDist(walk.m)})`;
    $("p-hub").replaceChildren(u, el("span", null, text));
    $("p-hub").hidden = !text;
  }

  function renderChips(d, walk) {
    const chips = d.chips.slice();
    const far = state.city.hub.far;
    if (far && walk && d.nearest && d.nearest.m > far.m) chips.push(["far", `${far.text} · ${fmtMinutes(walk.min)}`]);
    $("p-chips").replaceChildren(...chips.map(([k, tx]) => el("span", "chip " + k, tx)));
  }

  function renderFacts(d) {
    $("p-facts").replaceChildren(...FACTS.flatMap(([label, get, mono]) => {
      const v = get(d);
      return v ? [el("dt", null, label), el("dd", mono ? "num" : null, v)] : [];
    }));
    $("p-desc").textContent = d.desc || "";
    $("p-desc").hidden = !d.desc;
  }

  /** Official facts (provider pages, university lists, press, ads), kept apart from experiences. */
  function renderMoreFacts(d) {
    const facts = d.facts || [];
    $("p-more").hidden = !facts.length;
    $("p-more-list").replaceChildren(...facts.map(t => el("li", null, t)));
  }

  function renderRooms(d) {
    $("p-rooms").replaceChildren(...(d.rooms || []).map(({ kind, note, bath, kitchen }) => {
      const [label, detail] = ROOM[kind] || ROOM.unk;
      const head = el("div", "rt-head");
      head.append(el("span", "rt " + kind, label));
      if (detail) head.append(el("span", "rt-k", detail));
      const li = el("li"); li.append(head);
      if (note) li.append(el("div", "rt-n", note));
      const share = [bath && `Bath: ${bath}`, kitchen && `Kitchen: ${kitchen}`].filter(Boolean).join(" · ");
      if (share) li.append(el("div", "rt-share", share));
      return li;
    }));
  }

  function badge(s) {
    if (s.kind === "walk") { const b = el("span", "bd walk"); b.setAttribute("aria-label", "Walk"); b.innerHTML = WALK_ICON; return b; }
    const b = el("span", "bd " + s.kind, lineName(s));
    if (s.color) { b.style.background = s.color; b.style.color = isLight(s.color) ? "#111" : "#fff"; }
    return b;
  }
  function connStep(s) {
    const li = el("li", s.end ? "cn-end" : null); li.append(badge(s));
    const b = el("div", "cn-t"); b.append(el("span", null, s.text)); if (s.time) b.append(el("span", "cn-time", s.time));
    li.append(b); return li;
  }

  function renderConn(d, walk) {
    const { city } = state, { hub } = city;
    $("p-conn").closest(".sec").hidden = !!d.offmap; // no fixed address, so no route to campus
    $("p-conn-label").textContent = hub.section;
    $("p-conn-src").textContent = ` · ${city.transitSource}`;
    const rows = d.conn
      ? d.conn.steps.map(connStep)
      : walk ? [connStep({ kind: "walk", text: `to ${hub.rowPrefix ?? ""}${walk.st}`, time: `${fmtMinutes(walk.min)} · ${fmtDist(walk.m)} on foot` })] : [];
    const station = d.conn ? d.conn.station : walk?.st;
    if (hub.endStep && station) rows.push(connStep({ ...hub.endStep, text: fill(hub.endStep.text, station), end: true }));
    $("p-conn").replaceChildren(...rows);

    const sum = [];
    if (d.conn && hub.doorText) {
      sum.push(`≈ ${d.conn.door} min ${hub.doorText}.`);
      if (walk) sum.push(`Walking all the way instead: ${fmtMinutes(walk.min)} to ${hub.rowPrefix ?? ""}${walk.st} (${fmtDist(walk.m)}).`);
    } else if (d.walkAlt) sum.push(d.walkAlt);
    if (d.conn?.alt) sum.push(d.conn.alt);
    if (d.areaInfo?.connNote) sum.push(d.areaInfo.connNote);
    $("p-conn-alt").textContent = sum.join(" ");
    $("p-conn-alt").hidden = !sum.length;
    $("p-campus").textContent = d.campus ? `≈ ${d.campus} min door to door to ${city.campus}` : "";
    const also = (d.also || []).map(a => `${a.to} ≈ ${a.min} min`).join(" · ");
    $("p-also").textContent = also ? `Also: ${also}` : "";
    $("p-also").hidden = !also;
  }

  function renderParts(d) {
    const box = $("p-parts");
    box.hidden = !d.parts?.length;
    if (box.hidden) return;
    $("p-parts-label").textContent = d.partsLabel || (d.parts.length > 1 ? `Made up of ${d.parts.length} parts` : "Made up of");
    $("p-parts-list").replaceChildren(...d.parts.map(p => {
      const li = el("li");
      const name = el(p.lng ? "button" : "span", "pt-name", p.name);
      if (p.lng) {
        name.type = "button"; name.title = "Show on map";
        name.addEventListener("click", () => state.map.flyTo({ center: [p.lng, p.lat], zoom: 17, padding: panelPadding(), duration: reduceMotion ? 0 : 700 }));
        const dot = el("div", "pt");
        dot.append(el("span", "pt-dot"), el("span", "pt-label", p.name));
        dot.style.setProperty("--c", channelColor(d.ch));
        partMarkers.push(new maplibregl.Marker({ element: dot, anchor: "center" }).setLngLat([p.lng, p.lat]).addTo(state.map));
      }
      li.append(name);
      if (p.note) li.append(el("span", "pt-note", p.note));
      return li;
    }));
  }

  function renderReviews(d) {
    list("p-good", d.rev.good, "Nothing mentioned");
    list("p-bad", d.rev.bad, "Nothing mentioned");
    list("p-other", d.other || [], "No first-hand accounts found outside Google Maps");
    const r = /([\d.]+) ★ \((\d+)\)/.exec(d.rating || "");
    $("p-basis").textContent = "Google Maps: " + (r ? `${r[1]} / 5 from ${r[2]} ratings · ` : "") + d.rev.basis.replace(/ \(of \d+ ratings\)/, "") + ` Read ${state.city.reviewsRead}.`;
  }

  /** Your own mark: heart, hide, application status and note. */
  function renderMine(d, force) {
    const m = markOf(state.cityId, d);
    $("p-heart").setAttribute("aria-pressed", String(!!m.heart));
    $("p-hide").setAttribute("aria-pressed", String(!!m.hide));
    $("p-status-box").hidden = !m.heart;
    $("p-status").value = m.status || "";
    const note = $("p-note");
    if (force || document.activeElement !== note) { note.value = m.note || ""; fitNote(); }
  }
  const fitNote = () => { const n = $("p-note"); n.style.height = "auto"; n.style.height = n.scrollHeight + 2 + "px"; };

  $("p-status").replaceChildren(...Object.entries(STATUS).map(([v, t]) => { const o = el("option", null, t); o.value = v; return o; }));
  const cur = () => state.dorms[state.cur];
  $("p-heart").addEventListener("click", () => setMark(state.cityId, cur(), { heart: !markOf(state.cityId, cur()).heart }));
  $("p-hide").addEventListener("click", () => setMark(state.cityId, cur(), { hide: !markOf(state.cityId, cur()).hide }));
  $("p-status").addEventListener("change", e => setMark(state.cityId, cur(), { status: e.target.value }));
  let noteTimer = 0, noteDorm = null;
  const saveNote = () => { clearTimeout(noteTimer); if (noteDorm) setMark(noteDorm.city, noteDorm.d, { note: $("p-note").value.trim() }); noteDorm = null; };
  $("p-note").addEventListener("input", () => { noteDorm = { city: state.cityId, d: cur() }; fitNote(); clearTimeout(noteTimer); noteTimer = setTimeout(saveNote, 400); });
  $("p-note").addEventListener("blur", saveNote);
  onMarks(() => { if (state.panelOpen && state.dorms.length) renderMine(cur()); });

  function close() {
    $("panel").hidden = true; state.panelOpen = false; clearParts();
    state.markers.forEach(m => m?.getElement().classList.remove("on"));
    state.onShow?.(-1);
    state.recluster();
  }

  $("prev").addEventListener("click", () => step(-1));
  $("next").addEventListener("click", () => step(1));
  $("close").addEventListener("click", close);
  $("count-n").addEventListener("change", e => {
    const vis = state.visible(), k = Math.round(Number(e.target.value)) - 1;
    if (vis[k] != null) show(vis[k], true); else updateCount();
  });
  $("count-n").addEventListener("keydown", e => { if (e.key === "Enter") e.target.blur(); });
  return { show, close, clearParts, updateCount };
}
