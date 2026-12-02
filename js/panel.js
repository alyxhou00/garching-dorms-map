// The floating detail panel for one dorm, with its pager.
/* global maplibregl */
import { $, el, fmtDist, walkMinutes, fmtMinutes, reduceMotion } from "./util.js";
import { channelColor, panelPadding } from "./map.js";

const ROOM = {
  studio: ["Studio", "own kitchen · own bath"],
  part: ["Room + own bath", "shared kitchen"],
  wg: ["WG room", "kitchen and bath shared in the flat"],
  room: ["Corridor room", "shared kitchen and bath on the floor"],
  unk: ["Not confirmed", ""]
};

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

export function setupPanel(state) {
  let partMarkers = [];
  const clearParts = () => { partMarkers.forEach(m => m.remove()); partMarkers = []; };

  function show(i, fly) {
    const { dorms, markers, map, city } = state;
    state.cur = (i + dorms.length) % dorms.length;
    state.panelOpen = true;
    const d = dorms[state.cur];
    const walk = d.walk && { m: d.walk.m, st: d.walk.station, min: walkMinutes(d.walk.m) };

    const panel = $("panel");
    panel.hidden = false;
    panel.style.setProperty("--c", channelColor(d.ch));
    panel.style.setProperty("--hub", city.hub.color);
    $("p-op").textContent = `${d.op} · ${d.areaInfo?.label ?? ""}`;
    $("p-name").textContent = d.name;
    $("p-meta").textContent = `${d.rating} · ${d.street}`;
    renderHubRow(d, walk);
    const town = d.areaInfo?.town;
    const dest = d.name + ", " + d.street + (/\b\d{4,5}\b/.test(d.street) || !town ? "" : ", " + town);
    $("p-dir").href = `https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(dest)}&travelmode=transit`;
    $("p-web").href = d.url;

    const chips = d.chips.slice();
    const far = city.hub.far;
    if (far && walk && d.nearest && d.nearest.m > far.m) chips.push(["far", `${far.text} · ${fmtMinutes(walk.min)}`]);
    $("p-chips").replaceChildren(...chips.map(([k, tx]) => el("span", "chip " + k, tx)));
    $("p-how").textContent = d.how; $("p-when").textContent = d.when;
    $("p-rent").textContent = d.rent; $("p-wait").textContent = d.wait;
    $("p-note").textContent = d.note || "";
    $("p-note").hidden = !d.note;

    renderRooms(d);
    renderConn(d, walk);
    clearParts();
    renderParts(d);
    renderReviews(d);

    $("count").textContent = `${state.cur + 1} of ${dorms.length}`;
    markers.forEach((m, j) => m.getElement().classList.toggle("on", j === state.cur));
    if (fly) map.flyTo({ center: [d.lng, d.lat], zoom: Math.max(map.getZoom(), 15.5), padding: panelPadding(), duration: reduceMotion ? 0 : 800 });
    state.recluster();
  }

  /** One line under the name: how you get to the line (Munich) or campus (Zurich). */
  function renderHubRow(d, walk) {
    const { hub } = state.city;
    const u = el("span", "u", hub.badge); u.setAttribute("aria-hidden", "true");
    let text;
    if (d.conn) {
      const via = d.conn.steps.filter(s => s.kind !== "walk").map(lineName).join(" + ");
      const to = hub.rowPrefix != null ? hub.rowPrefix + d.conn.station : hub.name;
      text = via ? `${to} via ${via} · ≈ ${d.conn.door} min` : `${to} · ${d.conn.door} min on foot`;
    } else if (walk) text = `${hub.rowPrefix ?? ""}${walk.st} · ${fmtMinutes(walk.min)} walk (${fmtDist(walk.m)})`;
    else text = "";
    $("p-u6").replaceChildren(u, el("span", null, text));
  }

  function renderRooms(d) {
    $("p-rooms").replaceChildren(...(d.rooms || []).map(({ kind, note }) => {
      const [label, detail] = ROOM[kind] || ROOM.unk;
      const head = el("div", "rt-head");
      head.append(el("span", "rt " + kind, label));
      if (detail) head.append(el("span", "rt-k", detail));
      const li = el("li"); li.append(head);
      if (note) li.append(el("div", "rt-n", note));
      return li;
    }));
  }

  function badge(s) {
    if (s.kind === "walk") { const b = el("span", "bd walk"); b.setAttribute("aria-label", "Walk"); b.innerHTML = WALK_ICON; return b; }
    const b = el("span", "bd " + s.kind, lineName(s));
    if (s.color) { b.style.background = s.color; b.style.color = isLight(s.color) ? "#111" : "#fff"; }
    return b;
  }
  function step(s) {
    const li = el("li", s.end ? "cn-end" : null); li.append(badge(s));
    const b = el("div", "cn-t"); b.append(el("span", null, s.text)); if (s.time) b.append(el("span", "cn-time", s.time));
    li.append(b); return li;
  }

  function renderConn(d, walk) {
    const { city } = state, { hub } = city;
    $("p-conn-label").textContent = hub.section;
    $("p-conn-src").textContent = ` · ${city.transitSource}`;
    const rows = d.conn
      ? d.conn.steps.map(step)
      : walk ? [step({ kind: "walk", text: `to ${hub.rowPrefix ?? ""}${walk.st}`, time: `${fmtMinutes(walk.min)} · ${fmtDist(walk.m)} on foot` })] : [];
    const station = d.conn ? d.conn.station : walk?.st;
    if (hub.endStep && station) rows.push(step({ ...hub.endStep, text: fill(hub.endStep.text, station), end: true }));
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
    if (!d.parts || !d.parts.length) { box.hidden = true; return; }
    box.hidden = false;
    $("p-parts-label").textContent = d.partsLabel || (d.parts.length > 1 ? `Made up of ${d.parts.length} parts` : "Made up of");
    $("p-parts-list").replaceChildren(...d.parts.map(p => {
      const li = el("li");
      const name = el(p.lng ? "button" : "span", "pt-name", p.name);
      if (p.lng) {
        name.type = "button"; name.title = "Show on map";
        name.addEventListener("click", () => state.map.flyTo({ center: [p.lng, p.lat], zoom: 17, padding: panelPadding(), duration: reduceMotion ? 0 : 700 }));
        const dot = el("div", "pt");
        dot.innerHTML = '<span class="pt-dot"></span><span class="pt-label"></span>';
        dot.querySelector(".pt-label").textContent = p.name;
        dot.style.setProperty("--c", channelColor(d.ch));
        partMarkers.push(new maplibregl.Marker({ element: dot, anchor: "center" }).setLngLat([p.lng, p.lat]).addTo(state.map));
      }
      li.append(name);
      if (p.note) li.append(el("span", "pt-note", p.note));
      return li;
    }));
  }

  function renderReviews(d) {
    const list = (id, arr, empty) => $(id).replaceChildren(...(arr.length ? arr.map(x => el("li", null, x)) : [el("li", "none", empty)]));
    list("p-good", d.rev.good, "Nothing mentioned");
    list("p-bad", d.rev.bad, "Nothing mentioned");
    list("p-other", d.other || [], "Nothing found outside Google Maps");
    const r = /([\d.]+) ★ \((\d+)\)/.exec(d.rating || "");
    $("p-basis").textContent = "Google Maps: " + (r ? `${r[1]} / 5 from ${r[2]} ratings · ` : "") + d.rev.basis.replace(/ \(of \d+ ratings\)/, "") + ` Read ${state.city.reviewsRead}.`;
  }

  function close() {
    $("panel").hidden = true; state.panelOpen = false; clearParts();
    state.markers.forEach(m => m.getElement().classList.remove("on"));
    state.recluster();
  }

  $("prev").addEventListener("click", () => show(state.cur - 1, true));
  $("next").addEventListener("click", () => show(state.cur + 1, true));
  $("close").addEventListener("click", close);
  return { show, clearParts };
}
