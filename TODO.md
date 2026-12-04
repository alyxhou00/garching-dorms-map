# To do

Open work, in the order worth doing. Finished work is in `CHANGELOG.md`.

## Next

1. [ ] **More first-hand accounts** (optional): run the Part C search again with ChatGPT deep research. Gemini found only Reddit accounts, and the Japanese, Korean and European-language pass (3 Dec 2026) found only more accounts of the big Studierendenwerk and WOKO houses: still none for Heilbronn, the church and association houses in Munich or the non-WOKO houses in Zurich. Use controls as before (a made-up link, and a real page asked about something it doesn't contain).
2. [ ] **Leinthal Studios** (Leinthalerstr. 16+18, Freimann; 63 student apartments, expected 2027): in Munich's "Not on the map" list as planned. Recheck in 2027 for operator, rents and opening; put it on the map when it opens.

Reddit can't be read by Claude directly: the built-in browser, web search and Claude in Chrome all block reddit.com. Gemini can read it; check its quotes against a second run before using them.

## Known gaps (no public source)

Rechecked 3 Dec 2026, also by Gemini Deep Research. These stay open unless a public source turns up (we never ask providers: see How we work): livingscience rent per room type (one resident: CHF 720 for 20 m² with own bath in a 2-person flat, 2023); Empa/Eawag guesthouse price and sharing; WOKO deposit amount (residents paid CHF 500 in 2023 and about CHF 1,000–1,400 in 2019–2022); SSWZ Schaffhauserstrasse layout and rents; Heilbronn layouts of Albrecht and Käthchenhof; Heilbronn rents of Albrecht, Studibude, Lohtor (only sublet ads, €550) and Käthchenhof.

Rents rechecked on the providers' own pages 4 Dec 2026, still not published: Studentenwohnheim Kaiserstraße 3b (price only in the booking step), Livit Studentenwohnen Winterthur (not on the site or in the application PDF), wfs, the Reformierte Studentenhäuser (Steinwiesstrasse, Freudenbergstrasse), Hillel-Haus, the Rotary house, efde WG rooms, Hotel zur Post apartments (site did not load), Student Village (room ads only), Empa guesthouse (403).

## Bathroom and kitchen sharing

Known for Munich 31/31, Zurich 135/137, Heilbronn 21/24 (3 Dec 2026). Missing: Zurich SSWZ Schaffhauserstrasse (not open yet) and the Empa guesthouse; Heilbronn Albrecht, Käthchenhof. Both Heilbronn houses publish nothing (see Known gaps).

## How we work

**We never write to providers.** As the site's developers and the dataset's annotators we use only public sources (provider websites, university lists, press, ads, first-hand accounts); we don't e-mail, call or use contact forms to ask providers anything. What no public source answers is listed under Known gaps.

**Edit the sources, not the generated files.** `data/zurich.json` and `data/heilbronn.json` are rebuilt from `research/<city>/` by `build_zurich.py` / `build_heilbronn.py`; anything written straight into them (a new dorm, a Google rating, a transit time) is silently lost on the next build. Put changes into the research files (`master.json` + `details_b*.json`, `google_g?.json`, `transit.json`; for Heilbronn `details.json`, `google.json`, `transit.json`), then run the build. The transit tools also write only to the research files (Heilbronn) or reformat the whole data file (Zurich), so rebuild afterwards. Before committing, rebuild and check that the data file doesn't change. Only `data/munich.json` is edited by hand.

**Token budget (learned Dec 2026):** the first Zurich run used about 10 research subagents in parallel. Each inherited Opus and used 150–300k tokens, and the run hit the usage limit. Since then:

- Pass `model: "sonnet"`, or `"haiku"` for plain page reading and Google Maps.
- Run at most 2–3 agents at once.
- Ask for compact JSON.
- Use scripts (curl, Overpass, search.ch, EFA-BW, Nominatim) wherever they can do the job.
- Avoid subagents that browse pages one by one. Fetch pages with `curl` and extract only the needed fields, or use APIs and the search tool's snippets. Use the browser only where nothing else works (Google Maps, WOKO's JavaScript pages).
