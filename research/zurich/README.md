# Zurich research files

Intermediate data behind `data/zurich.json` (Dec 2026), kept so the research can continue.

- `master.json`: all candidate residences, with id, address, coordinates and group
- `details_b*.json`: official details per batch (`details_b3` is missing, see TODO.md)
- `google_g*.json`: Google Maps rating and reviews (`g3` is partial)
- `transit.json`: search.ch connections per id, filled by `transit_master.py`
- `build_zurich.py`: merges all of the above into `data/zurich.json`; run it again after adding results
- `brief_*.md`, `recipe_gmaps.md`: the instructions given to research agents
