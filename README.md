# Student dorms map

Interactive map of student dorms (Studentenwohnheime) with how to apply, rent, waiting times, room types, public transport to the campus and review summaries. Pick the city at the top of the legend:

- **Munich (Garching)**: dorms along the U6 (Garching to Münchner Freiheit) and nearby areas, timed to TUM Garching-Forschungszentrum.
- **Zurich**: dorms in and around Zurich, timed to ETH Zentrum (computer science, CAB), with times to ETH Hönggerberg and UZH Informatik as well.
- **Heilbronn**: Studierendenwerk Heidelberg halls and private student apartments, timed to TUM Campus Heilbronn (Bildungscampus).

Live page: https://alyxhou00.github.io/garching-dorms-map/ (add `#zurich` to open a city directly)

Basemap: OpenFreeMap, © OpenMapTiles, data © OpenStreetMap contributors. U6 track from OpenStreetMap. Zurich timetable data from search.ch, Heilbronn from EFA-BW (NVBW).

---

### Where things are

| Path | What it is |
|---|---|
| `index.html`, `css/`, `js/` | The page itself (see "Code" below) |
| `data/` | What the page shows: `cities.json` plus one file per city. `munich.json` is edited by hand; `zurich.json` and `heilbronn.json` are **generated**, don't edit them |
| `research/zurich/` | Sources for `data/zurich.json`: `details_b*.json` (official facts), `comments.json` (student accounts), `sharing*.json`, `google_g?.json`, `transit.json`, `master.json`; `build_zurich.py` merges them. `agent-briefs/` holds the instructions given to research subagents; `raw/` holds one-off inputs |
| `research/heilbronn/` | Sources for `data/heilbronn.json`: `details.json`, `comments.json`, `google.json`, `transit.json`; `build_heilbronn.py` merges them |
| `research/reddit-pending.*` | Reddit claims not yet verified, with what each check found |
| `tools/` | `check_data.py` (checks and formats the data), `bump_version.py` (cache busting before publishing), `transit_*.py` (travel times) |
| `TODO.md` | Open work |
| `CHANGELOG.md` | Finished work, newest first |

### How to add a dorm

**Munich:** add one object to `dorms` in `data/munich.json`, copying an existing entry. **Zurich and Heilbronn:** add it to the research files instead (`research/zurich/details_b*.json` and `master.json`, or `research/heilbronn/details.json`), then run the city's build script; the data file is overwritten on every build, so **anything edited directly in `data/zurich.json` or `data/heilbronn.json` is lost**. You need at least `short` (map label), `name`, `area` (an `id` from `areas`), `ch` (`queue` waiting list, `select` the house chooses, `market` first come first served), `lng`/`lat`, `chips`, `how`, `when`, `rent`, `wait`, `rooms` and `rev`. Dorms that share rules can use `"template": "<id>"` from `templates` instead of `how` and `when`. A new area only needs one entry in `areas`.

Then run `python tools/check_data.py --fix`: it checks the fields and ids and keeps the file format consistent. For Zurich, `python tools/transit_zurich.py <short>` fills in the connection and travel times; for Heilbronn, `python tools/transit_heilbronn.py` then `python research/heilbronn/build_heilbronn.py`.

### How to add a city

Add it to `data/cities.json` and create `data/<id>.json` with a `city` block (title, opening `view`, `campus`, `hub` labels, optional `lines` and `stops` to draw) plus `areas`, `channels`, `templates` and `dorms`. See the two existing files.

### How to publish

The live page is built from the `gh-pages` branch. Run `python tools/bump_version.py` so visitors don't get a mix of old cached scripts and the new page, commit, then push `main` and `git push origin main:gh-pages`.

Code: `index.html` (layout), `css/style.css` (grouped by component; colours are variables at the top), `js/` (`main.js` wiring and state, `legend.js` legend filters, area picker and search, `map.js` map, markers and clustering, `panel.js` detail panel, one render function per section, `data.js` loading). The old single-file version is on the `single-file-v1` branch.

Optional dorm fields: `desc` (the short description under the connection), `facts` (official facts: provider pages, university lists, press, ads; shown as "More facts"), `other` (first-hand accounts from students and residents only; shown as "Elsewhere", the house's own accounts first, then operator-wide ones, each newest first), `apply` (`{date, text}`: estimated best time to apply; the build script sorts Zurich by it) and `bath` / `kitchen` on a room type (who shares them, e.g. `"own"`, `"shared by 4"`).

---

**Some personal comments:**
- TODO: Add functionalities for finding WGs in the future. Any (unofficial) APIs? 
- Preferred location for a WG: Garching, Ismaning, (Unterföhring), M Schwabing-Freimann?
- TODO: Stuttgart for comparison?

**Other towns nearby:**

| From | Time | How |
|---|---|---|
| Neufahrn b FS | 20 min | bus 690, straight to campus, every 20 min |
| Ismaning | 24–30 min | bus 230 or X202, then U6; or X205 straight to campus |
| Eching | 29 min | bus 695 to Garching-Hochbrück, then U6 (bus 690 straight to campus takes 42 min) |
| Oberschleißheim | 30–31 min | bus 292, then U6; or X201 straight to campus |
| Unterföhring | 31 min | bus X205, straight to campus |
| Unterschleißheim | 34 min | bus 219 to Garching-Hochbrück (every 10 min), then U6 |


