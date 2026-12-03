// Your own marks on dorms: heart (shortlist) with an application status, a note, or hide.
// There are no accounts, so they live in this browser's localStorage, per city and keyed by dorm
// name, and can be exported to / imported from a JSON file.
const KEY = "marks";
const PREFS = "marks-prefs";
export const STATUS = { "": "Not applied yet", applied: "Applied", offer: "Got an offer", rejected: "Rejected" };

const read = (k, def) => { try { return JSON.parse(localStorage.getItem(k)) || def; } catch { return def; } };
const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private mode: marks last for this visit */ } };

let all = read(KEY, {});            // { [cityId]: { [dormName]: { heart, status, note, hide, t } } }
const prefs = read(PREFS, { heartsOnly: false, dropHidden: false });
const listeners = [];

/** Call `cb()` whenever a mark or a preference changes. */
export const onMarks = cb => listeners.push(cb);
const changed = () => { write(KEY, all); write(PREFS, prefs); listeners.forEach(cb => cb()); };

export const pref = k => prefs[k];
export function setPref(k, v) { prefs[k] = v; changed(); }

/** The mark of a dorm in a city; an empty object when there is none. */
export const markOf = (city, d) => all[city]?.[d.name] || {};

/** Change some fields of a dorm's mark. Heart and hide exclude each other. */
export function setMark(city, d, patch) {
  const m = { ...markOf(city, d), ...patch, t: new Date().toISOString() };
  if (patch.heart) m.hide = false;
  if (patch.hide) { m.heart = false; }
  if (patch.status && !patch.heart && !m.heart) { m.heart = true; m.hide = false; } // a status puts it on the shortlist
  if (!m.heart) delete m.status;
  if (!m.heart && !m.hide && !m.status && !m.note) {
    delete all[city]?.[d.name];
    if (all[city] && !Object.keys(all[city]).length) delete all[city];
  } else (all[city] ??= {})[d.name] = clean(m);
  changed();
}

function clean(m) {
  const o = { t: m.t };
  if (m.heart) o.heart = true;
  else if (m.hide) o.hide = true; // heart and hide exclude each other
  if (m.status && STATUS[m.status]) o.status = m.status;
  if (m.note) o.note = String(m.note).slice(0, 2000);
  return o;
}

/** Counts among a city's dorms: { heart, hide }. Marks for names no longer on the map are not counted. */
export function counts(city, dorms) {
  const v = dorms.map(d => markOf(city, d));
  return { heart: v.filter(m => m.heart).length, hide: v.filter(m => m.hide).length };
}

/** Download every mark (all cities) as a JSON file. */
export function exportMarks() {
  const blob = new Blob([JSON.stringify({ app: "student-dorms-map", version: 1, exported: new Date().toISOString(), marks: all }, null, 2)], { type: "application/json" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `dorm-marks-${new Date().toISOString().slice(0, 10)}.json`;
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

/**
 * Merge an exported file into the marks here; for a dorm marked in both, the newer mark wins.
 * Returns how many dorms changed. Throws on a file that is not an export.
 */
export function importMarks(text) {
  const data = JSON.parse(text);
  const marks = data?.marks;
  if (!marks || typeof marks !== "object" || Array.isArray(marks)) throw new Error("This is not a dorm-marks file.");
  let n = 0;
  for (const [city, dorms] of Object.entries(marks)) {
    if (!dorms || typeof dorms !== "object") continue;
    for (const [name, m] of Object.entries(dorms)) {
      if (!m || typeof m !== "object") continue;
      const here = all[city]?.[name];
      if (here && String(here.t || "") >= String(m.t || "")) continue;
      (all[city] ??= {})[name] = clean({ ...m, t: m.t || new Date().toISOString() });
      n++;
    }
  }
  changed();
  return n;
}
