// Loads the city list and one city's data file, and fills in derived fields.
import { metres } from "./util.js";

async function getJSON(url) {
  const res = await fetch(url, { cache: "no-cache" }); // always check for a newer data file
  if (!res.ok) throw new Error(`Could not load ${url}: ${res.status}`);
  return res.json();
}

/** [{ id, label, file }] from data/cities.json */
export const loadCities = () => getJSON("data/cities.json");

/** One city: { city, areas, channels, templates, dorms } with derived fields on each dorm. */
export async function loadCity(entry) {
  const data = await getJSON(entry.file);
  data.id = entry.id;
  const areas = new Map(data.areas.map(a => [a.id, a]));
  const stops = data.city.stops || [];

  data.dorms.forEach(d => {
    // shared rules, e.g. every STWM dorm applies the same way
    const t = d.template && data.templates?.[d.template];
    if (t) {
      d.how ??= t.how;
      d.when ??= t.when;
      d.chips = [t.chip, ...(d.chips || [])];
    }
    d.chips ??= [];
    d.areaInfo = areas.get(d.area);
    if (!d.areaInfo) console.warn(`${d.short}: unknown area "${d.area}"`);
    // nearest stop of the city's line in a straight line (used for the "far" pill)
    d.nearest = d.offmap ? null : stops.reduce((best, [n, lng, lat]) => {
      const m = metres(d.lng, d.lat, lng, lat);
      return !best || m < best.m ? { n, m } : best;
    }, null);
  });
  return data;
}
