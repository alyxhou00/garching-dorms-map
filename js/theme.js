// Light / dark theme. The choice (System, Light or Dark) is kept in localStorage; "System" follows
// prefers-color-scheme. The resolved theme sits on <html data-theme>, which the CSS reads.
// A small inline script in index.html sets it before the page paints, so there is no flash.
const KEY = "theme";
const media = matchMedia("(prefers-color-scheme: dark)");
const listeners = [];

export const themeChoice = () => { try { return localStorage.getItem(KEY) || "system"; } catch { return "system"; } };
export const isDark = () => document.documentElement.dataset.theme === "dark";
/** Call `cb(dark)` whenever the resolved theme changes. */
export const onThemeChange = cb => listeners.push(cb);

function apply() {
  const c = themeChoice();
  const dark = c === "dark" || (c === "system" && media.matches);
  if (dark === isDark() && document.documentElement.dataset.theme) return;
  document.documentElement.dataset.theme = dark ? "dark" : "light";
  listeners.forEach(cb => cb(dark));
}

/** Wire the theme picker (a <select> with system / light / dark). */
export function setupTheme(select) {
  select.value = themeChoice();
  select.addEventListener("change", () => {
    try { select.value === "system" ? localStorage.removeItem(KEY) : localStorage.setItem(KEY, select.value); } catch { /* private mode */ }
    apply();
  });
  media.addEventListener("change", apply);
  apply();
}
