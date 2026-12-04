# Heilbronn research files

Sources behind `data/heilbronn.json`. `build_heilbronn.py` reads the files below and overwrites `data/heilbronn.json`; run it after every change, then `python tools/check_data.py --fix`.

**Never edit `data/heilbronn.json` directly:** the next build overwrites it and the change is lost. Every change goes into the files below.

- `details.json`: all residences with official details (provider pages, university lists, press); planned houses and list-only entries have `"offmap": true`, houses without a published address `"noaddr": true`
- `comments.json`: first-hand student accounts, shown as "Elsewhere"
- `google.json`: Google Maps rating and review summary per id
- `google_in.json`: input list used for the first Google Maps pass
- `transit.json`: EFA-BW connections per id, written by `tools/transit_heilbronn.py`
- `build_heilbronn.py`: also holds the areas and the apply-date rules (`APPLY`)
