# To do

Open work, in the order worth doing. Finished work is in `CHANGELOG.md`.

## Next

1. [ ] **More first-hand accounts** (optional): run the Part C search again with ChatGPT deep research. Gemini found only Reddit accounts, and the Japanese, Korean and European-language pass (3 Dec 2026) found only more accounts of the big Studierendenwerk and WOKO houses: still none for Heilbronn, the church and association houses in Munich or the non-WOKO houses in Zurich. Use controls as before (a made-up link, and a real page asked about something it doesn't contain).
2. [ ] **Leinthal Studios** (Leinthalerstr. 16+18, Freimann; 63 student apartments, expected 2027): in Munich's "Not on the map" list as planned. Recheck in 2027 for operator, rents and opening; put it on the map when it opens.

3. [ ] **WG listings as a second layer** (private flat-shares, not dorms): feasibility checked 4 Dec 2026, design not decided. See "WG listings" below.

Reddit can't be read by Claude directly: the built-in browser, web search and Claude in Chrome all block reddit.com. Gemini can read it; check its quotes against a second run before using them.

## Known gaps (no public source)

Rechecked 3 Dec 2026, also by Gemini Deep Research. These stay open unless a public source turns up (we never ask providers: see How we work): livingscience rent per room type (one resident: CHF 720 for 20 m² with own bath in a 2-person flat, 2023); Empa/Eawag guesthouse price and sharing; WOKO deposit amount (residents paid CHF 500 in 2023 and about CHF 1,000–1,400 in 2019–2022); SSWZ Schaffhauserstrasse layout and rents; Heilbronn layouts of Albrecht and Käthchenhof; Heilbronn rents of Albrecht, Studibude, Lohtor (only sublet ads, €550) and Käthchenhof.

Rents rechecked on the providers' own pages 4 Dec 2026, still not published: Studentenwohnheim Kaiserstraße 3b (price only in the booking step), Livit Studentenwohnen Winterthur (not on the site or in the application PDF), wfs, the Reformierte Studentenhäuser (Steinwiesstrasse, Freudenbergstrasse), Hillel-Haus, the Rotary house, efde WG rooms, Hotel zur Post apartments (site did not load), Student Village (room ads only), Empa guesthouse (403).

## Bathroom and kitchen sharing

Known for Munich 31/31, Zurich 135/137, Heilbronn 21/24 (3 Dec 2026). Missing: Zurich SSWZ Schaffhauserstrasse (not open yet) and the Empa guesthouse; Heilbronn Albrecht, Käthchenhof. Both Heilbronn houses publish nothing (see Known gaps).

## WG listings (feasibility, 4 Dec 2026)

Goal: show current WG rooms on the map next to the dorms, with the listing's details (photos, rent, size, dates, description) in the right panel.

**Architecture.** The browser can't fetch these sites itself: Flatfox sends no CORS header, and WG-Gesucht's pages don't allow it either. So listings have to be fetched at build time: a scheduled GitHub Actions job (every few hours) writes `data/wg/<city>.json` and publishes to gh-pages. The site stays static. Listings go stale within days, so each one needs a "fetched at" time, and old ones must drop out.

**Sources checked**

| Source | Area | What we found | Usable? |
|---|---|---|---|
| Flatfox (`flatfox.ch/api/v1/public-listing/`) | Switzerland | Open JSON API, no key; about 38,700 listings, 100 per page. Each has coordinates, rent, size, rooms, dates, description and image ids. Type `SHARED`/`SHARED_FLAT` = WG room: 27 of 300 recent listings, 13 of 49 Zurich rentals. Can't filter by type in the query, so fetch everything and filter. | **Yes, best candidate.** Still to do: read Flatfox's terms, and find the image URL format (`/thumb/ff/<id>/` returned 400). |
| WG-Gesucht | Germany (Munich, Garching, Heilbronn), also Zurich | No official API; robots.txt blocks `/api/` but not search or listing pages. Plain requests with an honest user agent work (4 Dec 2026). A captcha ("Bitte bestätigen Sie, dass Sie ein Mensch sind") exists for suspicious traffic. City ids from the sitemap: München 90, Garching b. München 400, Heilbronn 60, Zürich 159. Listing pages have exact coordinates, address, rent/utilities/deposit/buyout, size, dates, flat details, wanted flatmate, 4 description tabs and a photo gallery; photos load fine from other sites. AGB §8–9: the "Daten- und Datenbankstruktur" is protected; posters license photos and texts to WG-Gesucht (SMP GmbH & Co. KG), not to us. | **Works: `tools/fetch_wg_gesucht.py`** (see below). Legal risk stays: re-publishing many listings could breach their database right (§87b UrhG), and photos are the posters' copyright. |
| GitHub tools for WG-Gesucht | | flathunter (flathunters org, also ImmoScout24), wg-gesucht-crawler-cli, wg-gesucht-notifier, yawgbot: personal alert bots that scrape HTML or log in to message posters. Apify sells paid WG-Gesucht and Flatfox scrapers. flathunter's `crawler/wggesucht.py` (read 4 Dec 2026) is out of date: it looks for the old card layout (title link in `h2.truncate_title`), so it would find no listings today; it also has captcha solving through paid services, which we don't use. | We read it and wrote our own with the same approach instead of installing it. |
| wgmap.com | Germany | Puts WG-Gesucht listings on a map. Its API (`api.wgmap.com/listings?swLat…`) returned 2,511 listings for Munich, 176 for Heilbronn and **3 in Garching**. The Garching ones are filed by posters under city "München", district "Garching". Data per listing: title, rent, size, dates, approximate position, link. No photos or descriptions. | **Garching isn't filtered out.** Its city check says "Garching" is not indexed but "Garching bei München" is, so searching plain "Garching" probably shows "not on the map yet". There are simply very few WG offers there. Their API is private, so link to wgmap, don't depend on it. |
| WOKO room board (`woko.ch/…/zimmer-in-zuerich`) | Zurich | WG rooms and sublets posted by WOKO residents. robots.txt allows everything. The page redirected to 404 from curl, so the structure isn't checked yet. | To check (may need the browser). |
| wgzimmer.ch | Switzerland | robots.txt blocks only account, payment and edit pages. Terms not read yet. Someone already scrapes it to show the rooms on a map: [wg-map.chrisbaumann.ch](https://wg-map.chrisbaumann.ch/index.html) ([github.com/chbauman/wg-map](https://github.com/chbauman/wg-map)). | To check; read that scraper for how it gets the listings. |
| Kleinanzeigen, ImmoScout24 (DE), homegate / immoscout24.ch (CH) | | Bot protection and restrictive terms. ImmoScout24 has an API for partners only. | No. |
| TUM Wohnungsbörse, Studierendenwerk Privatzimmervermittlung | Munich | TUM's board is for TUM members (login). The Studierendenwerk service is run through its office. | Link only. |

**Plan**

1. [ ] Decide the design: a separate "WG" layer or toggle on each city map, marker style, what the right panel shows, filters (rent, size, move-in date).
2. [ ] Zurich via Flatfox: read the terms, find the image URL format, write `tools/fetch_flatfox.py` (page through, keep `SHARED*` listings in the Zurich area, write `data/wg/zurich.json`). Show photos by linking to Flatfox's own image URLs, not by copying them, and always link to the listing.
3. [ ] Scheduled GitHub Actions workflow: run the fetchers, drop expired listings, publish to gh-pages (see the gh-pages deploy note). Check that `tools/check_data.py` ignores `data/wg/`.
4. [x] Munich, Garching, Heilbronn: our own WG-Gesucht fetcher, `tools/fetch_wg_gesucht.py <munich|garching|heilbronn|zurich>` (4 Dec 2026). It reads the search pages, opens only listings it hasn't seen, and writes `data/wg/<city>.json`. Plain requests, one every 4–5.5 s, no login, no captcha solving (it stops and keeps the old file). Photos stay links to `img.wg-gesucht.de`.
   - First runs (4 Dec 2026, saved in `data/wg/`, not committed): Garching 11/11 listings, all with coordinates and photos. Heilbronn 144 listings, then a **captcha after about 150 requests** at one per 4–5.5 s. **`data/wg/heilbronn.json` is incomplete: the listings after that point are missing**; rerun to fill them in. So: slower delay (10–15 s?), spread runs over the day, and only open new listings.
   - [ ] Full Munich run: about 2,500 listings, so the first run takes about 3.5 hours; later runs only open new listings.
   - [ ] Test whether it still works from GitHub Actions servers (they may get the captcha where a home connection doesn't).
   - [ ] Before publishing: decide what to show. Listings contain private people's street addresses, first names and self-descriptions. Possible approach: rounded position (street level, not house), short facts, the first photo, and a link to the full ad, rather than the whole text.
   - [ ] Generated data, not sources: decide whether `data/wg/` is committed or only built in the Actions job. Not committed so far.
   - Kept as extra links per city: wgmap.com, the TUM board and the Studierendenwerk service.
5. [ ] wgmap and Garching: wgmap has none of the 11 WG rooms WG-Gesucht lists for Garching b. München (city id 400, checked 4 Dec 2026), although its city check says "indexed: true"; it does collect nearby Eching (id 7563). Check other small towns the same way (WG-Gesucht list vs `api.wgmap.com/listings` box) to see whether the gap is only Garching or every town nobody requested.
6. [ ] Check the WOKO room board and wgzimmer.ch (terms, structure, coordinates) as more Zurich sources.
7. [ ] Open question: ask WG-Gesucht for a data licence? That would mean contacting a provider, which we don't do for dorm facts (see How we work); decide whether a data partnership is an exception.

## How we work

**We never write to providers.** As the site's developers and the dataset's annotators we use only public sources (provider websites, university lists, press, ads, first-hand accounts); we don't e-mail, call or use contact forms to ask providers anything. What no public source answers is listed under Known gaps.

**Edit the sources, not the generated files.** Anything written straight into a generated file is lost on the next build, without any warning. This happened once (4 Dec 2026: a new dorm and Google ratings went into `data/zurich.json` and had to be moved back to the sources).

| City | Generated? | Edit here | Then run |
|---|---|---|---|
| Munich | No | `data/munich.json` | `python tools/check_data.py --fix` |
| Zurich | Yes | `research/zurich/`: new dorm in `master.json` + `details_b*.json`; rating in `google_g?.json`; travel times in `transit.json`; apply dates in `APPLY` in `build_zurich.py` | `python research/zurich/build_zurich.py`, then `check_data.py --fix` |
| Heilbronn | Yes | `research/heilbronn/`: dorm in `details.json`; rating in `google.json`; travel times in `transit.json` | `python research/heilbronn/build_heilbronn.py`, then `check_data.py --fix` |

- `tools/transit_zurich.py` writes into `data/zurich.json`, so copy its result into `research/zurich/transit.json` (or use `research/zurich/transit_master.py`, which writes there). `tools/transit_heilbronn.py` already writes to `research/heilbronn/transit.json`.
- Before committing: rebuild Zurich and Heilbronn and check with `git diff data/` that nothing you meant to keep disappears.

**Token budget (learned Dec 2026):** the first Zurich run used about 10 research subagents in parallel. Each inherited Opus and used 150–300k tokens, and the run hit the usage limit. Since then:

- Pass `model: "sonnet"`, or `"haiku"` for plain page reading and Google Maps.
- Run at most 2–3 agents at once.
- Ask for compact JSON.
- Use scripts (curl, Overpass, search.ch, EFA-BW, Nominatim) wherever they can do the job.
- Avoid subagents that browse pages one by one. Fetch pages with `curl` and extract only the needed fields, or use APIs and the search tool's snippets. Use the browser only where nothing else works (Google Maps, WOKO's JavaScript pages).
