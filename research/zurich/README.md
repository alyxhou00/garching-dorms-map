# Zurich research files

Sources behind `data/zurich.json`. `build_zurich.py` reads the files below and overwrites `data/zurich.json`; run it after every change, then `python tools/check_data.py --fix`.

**Never edit `data/zurich.json` directly:** the next build overwrites it and the change is lost. Every change goes into the files below. `tools/transit_zurich.py` writes into `data/zurich.json`, so copy its result into `transit.json` here (or use `transit_master.py`).

- `master.json`: all residences, with id, address, coordinates and group
- `details_b*.json`: official details per batch (provider pages, university lists, press); edit these by hand
- `comments.json`: first-hand student accounts, shown as "Elsewhere" (`[field, start of value, text]`; field is `name`, `op` or `street`)
- `sharing.json`, `sharing_rooms.json`: who shares bath and kitchen
- `google_g?.json`: Google Maps rating and review summaries
- `transit.json`: search.ch connections per id, filled by `transit_master.py`
- `agent-briefs/`: instructions and batch inputs given to research subagents (Dec 2026); not read by the build
- `raw/`: one-off inputs (OpenStreetMap dump, WOKO property list, gap-search candidates). `raw/make_b3.py` generated the first `details_b3.json`; don't rerun it, it would overwrite later hand edits
