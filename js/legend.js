// The legend box: city title, channel and area rows (click to hide or show those dorms),
// "Zoom to" area picker, dorm search and the list of providers that are not on the map.
import { $, el, isNarrow } from "./util.js";
import { channelColor } from "./map.js";
import { pref, setPref } from "./marks.js";

const swatch = (cls, color) => { const i = el("i", cls); if (color) i.style.setProperty("--c", color); return i; };

/** A legend row that toggles the filter `key` ("ch:queue", "st:dashed") on click. */
function filterRow(state, key, sw, text, onFilter) {
  const b = el("button", "lg-row");
  b.type = "button";
  b.append(sw, text);
  b.setAttribute("aria-pressed", String(!state.hidden.has(key)));
  b.addEventListener("click", () => {
    state.hidden.has(key) ? state.hidden.delete(key) : state.hidden.add(key);
    b.setAttribute("aria-pressed", String(!state.hidden.has(key)));
    onFilter();
  });
  return b;
}

const row = (...children) => { const s = el("span", "lg-row"); s.append(...children); return s; };

export function buildLegend(state, data, onFilter) {
  const { city } = data;
  $("legend-title").textContent = city.title;
  $("legend").style.setProperty("--hub", city.hub.color); // the hub badge and the student avatar

  const rows = Object.entries(data.channels).map(([id, c]) =>
    filterRow(state, "ch:" + id, swatch("sw", channelColor(id)), c.legend, onFilter));
  if (city.hub.legend) {
    const hub = row(el("i", "ux", city.hub.badge));
    if (city.lines?.length) hub.append(swatch("sw hubline"));
    hub.append(city.hub.legend);
    rows.push(hub);
  }
  // one row per border style; several areas can share one
  const styles = new Map();
  data.areas.forEach(a => { if (!styles.has(a.style)) styles.set(a.style, a.legend); });
  styles.forEach((legend, style) => rows.push(filterRow(state, "st:" + style, swatch(`sw ln ${style}`), legend, onFilter)));
  rows.push(row(el("i", "clx", "3"), "Dorms too close together; click to zoom in"));
  // your shortlist: show only the hearted dorms (the count is filled in by main.js)
  const hearts = el("button", "lg-row lg-hearts");
  hearts.type = "button"; hearts.id = "lg-hearts";
  hearts.setAttribute("aria-pressed", String(pref("heartsOnly")));
  const label = el("span", null, "Only my hearts (");
  label.append(el("span", "n", "0"), ")");
  hearts.append(el("i", "hrt", "♥"), label);
  hearts.addEventListener("click", () => setPref("heartsOnly", !pref("heartsOnly")));
  rows.push(hearts);
  $("legend-items").replaceChildren(...rows);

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
  $("search").value = "";
}

/** Fold the legend on phones so the map stays visible; its key section starts collapsed there too. */
export function setupFold() {
  const legend = $("legend"), btn = $("lg-toggle");
  const set = folded => { legend.classList.toggle("folded", folded); btn.setAttribute("aria-expanded", String(!folded)); };
  btn.addEventListener("click", () => set(!legend.classList.contains("folded")));
  set(isNarrow());
  $("lg-key").open = !isNarrow();
  // the settings menu closes on a click elsewhere or Escape
  const acct = $("acct");
  document.addEventListener("click", e => { if (acct.open && !acct.contains(e.target)) acct.open = false; });
  acct.addEventListener("keydown", e => { if (e.key === "Escape" && acct.open) { acct.open = false; acct.querySelector("summary").focus(); } });
  return set;
}

/** The student preset of the city (one per city), shown in the settings menu. */
export function showStudent(st) {
  $("acct-student").hidden = !st;
  if (!st) return;
  $("acct-av2").textContent = st.initials;
  $("acct-name2").textContent = st.label;
}

const norm = s => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();

/** Search box: matches name, label, street and operator; Enter or click opens the dorm. */
export function setupSearch(state, open) {
  const input = $("search"), list = $("search-list");
  let hits = [], sel = 0;

  function render() {
    list.hidden = !hits.length;
    input.setAttribute("aria-expanded", String(!!hits.length));
    list.replaceChildren(...hits.map((i, k) => {
      const d = state.dorms[i];
      const li = el("li");
      li.id = "sr-" + k; li.setAttribute("role", "option"); li.setAttribute("aria-selected", String(k === sel));
      li.append(el("b", null, d.name), el("span", null, `${d.op} · ${d.street}`));
      li.addEventListener("mousedown", e => { e.preventDefault(); pick(k); });
      return li;
    }));
    if (hits.length) input.setAttribute("aria-activedescendant", "sr-" + sel); else input.removeAttribute("aria-activedescendant");
  }
  function pick(k) {
    const i = hits[k];
    if (i == null) return;
    input.value = ""; hits = []; render(); input.blur();
    open(i);
  }
  input.addEventListener("input", () => {
    const words = norm(input.value).split(/\s+/).filter(Boolean);
    sel = 0;
    hits = !words.length ? [] : state.dorms
      .map((d, i) => [i, d.search ??= norm([d.name, d.short, d.street, d.op].join(" "))])
      .filter(([, text]) => words.every(w => text.includes(w)))
      .map(([i]) => i).slice(0, 12);
    render();
  });
  input.addEventListener("keydown", e => {
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      if (!hits.length) return;
      e.preventDefault();
      sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + hits.length) % hits.length;
      render();
    } else if (e.key === "Enter") { e.preventDefault(); pick(sel); }
    else if (e.key === "Escape") { input.value = ""; hits = []; render(); }
  });
  input.addEventListener("blur", () => { hits = []; render(); });
}
