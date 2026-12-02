# Research to do

Open research items. Each one is a job for one subagent at most.

**Token budget (learned Dec 2026):** the first Zurich run used about 10 research subagents in parallel. Each inherited Opus and used 150–300k tokens, and the run hit the usage limit. Next time:

- Pass `model: "sonnet"`, or `"haiku"` for plain page reading and Google Maps.
- Run at most 2–3 agents at once.
- Ask for compact JSON.
- Use scripts (curl, Overpass, search.ch, Nominatim) wherever they can do the job.
- Avoid subagents that browse pages one by one. Fetch pages with `curl` in a script and extract only the needed fields, or use APIs and the search tool's snippets. Use the browser only for Google Maps, where nothing else works.

## Zurich

- [x] **Details for JUWO, Hönggerberg, betahouse, Empa** (curl, Dec 2026: `research/zurich/make_b3.py`). Still unknown: rents at Student Village and livingscience (not on their sites), Empa's price (site behind a bot check).
- [x] **Gap check, first pass** (Dec 2026, web search and OpenStreetMap; WOKO's property list loads only in a browser after cookie consent, so it was not compared house by house).
  - Added: OST Studentenwohnheim II (Oberseestrasse 101) as the second building of the OST dorm.
  - Not student housing: Leimbachstrasse 160 (temporary housing for refugees, OSM).
  - Nothing public found, so not added: Oase Studentenheim (Freiestrasse 38; oase-zh.ch does not respond), Foyer St. Anton (OSM marks it as a church building), Genossenschaft Helveterhaus and Moussonstrasse 16, a Kolpinghaus in Zurich, Fuhrstrasse 42 "Wohnheim Fuhr" in Wädenswil, Rötibodenstrasse 2/4 (a new general housing estate).
  - Unnamed "dormitory" buildings in OSM with no public source: Rötelstrasse 98, Forchstrasse 91; Winterthur St. Gallerstrasse 30, Klosterstrasse 14, Grüzefeldstrasse 27/29, Bleichestrasse 9, Eichgutstrasse 15. The Winterthur ones are probably SWOWI houses (about 280 rooms for ZHAW students, run by WOKO). WOKO lists only 10 Winterthur addresses here, so open woko.ch › Properties › Winterthur in a browser and compare.
  - Context: the city of Zurich may fund new student flats with CHF 40 million until 2033 (vote, Südostschweiz); no opening dates yet.
- [ ] **Gap check, still open:** compare with WOKO's full property list in a browser (all towns); Foyer Hottingen, CVJM/YMCA, student fraternity houses, "Wohnen für Hilfe" in Zurich.
- [ ] **Zug.** Find dorms in Zug: student houses, foundations, private and co-living. Zug is about 25–30 min by train to Zürich HB. Add them as their own area, with the same details, reviews and transit as the rest.
- [ ] **University recommendation lists.** Compare our list with:
  - the ETH Housing Office (wohnen.ethz.ch, including "further search alternatives", which needs an ETH login)
  - the UZH/ETH partner residences
  - VSETH, VSUZH, ZHAW, the ZHdK guide (PDF, Oct 2023), PHZH and OST
- [x] **Google Maps reviews, batch 4** (Haiku agent, Dec 2026, `research/zurich/google_g4.json`): the 30 named houses, City Pop and TomoDomo. Most listings had only 3–10 written reviews read, in Google's default order. Unsure: City Pop 2Night (hotel listing, reviews would not open), Haus Justinus (listed as a hotel), Empa guesthouse.
- [ ] **Google Maps reviews, small houses:** 63 small WOKO/JUWO houses (under 30 places) are still "not checked"; most have no own listing. Leads from Google: Genossenschaft Turicerhaus (5.0 ★, 10; not in our list), and Türmlihuus Winterthur has a listing (5.0 ★, 8) that is not attached yet.
- [ ] **Student comments outside Google Maps** (not started): Reddit (r/ETHZ, r/zurich, r/UZH), students.ch, Polykum and ZS, NZZ and Tages-Anzeiger, resident ads on wgzimmer.ch and flatfox. These go into each dorm's `other` field.
- [ ] **Second pass on details.** Re-check WOKO batch B's `facts_other`, which partly rests on search summaries.
- [ ] **Open questions:**
  - WOKO deposit amount
  - Hillel-Haus street address
  - Rebhüsliweg: 65 or 67 rooms
  - Türmlihuus: how to apply
  - SSWZ Schaffhauserstrasse 560–562: opening date
  - Am Wasser 6/15: 1 or 4 studios
  - Studenten Dahei: which street number belongs to which house

- [x] **Transit times.** All 133 dorms have connections (search.ch, Dec 2026).
- [x] **Placeholders.** Dorms whose details are still missing say so on the map. Fill them in once the details round is done.
- [x] **Sort the Zurich dorms by application period.** Earliest window first, then by provider. Use the user's timeline: ETH admission at the end of March 2027, semester start 20 Sep 2027, move-in about 1 Sep. For providers without fixed dates ("all year", "any time"), sort by an estimated best time for that move-in, not by "any time", and show the estimate. For example:
  - Allenmoos 15 Feb; waiting lists (ALV, Hönggerberg, JUWO, Hillel) right after admission, late March
  - Maximilianeum April; Justinus 15 Apr–15 May; Steinwies and Mousson May
  - Loge21/71 Winterthur about June (contracts end only on 31 Aug with 3 months' notice); Rotary-Haus from June
  - WOKO June to mid-July (rooms for 1 Sep are posted in summer, ads last about 10 days, the proposal is due 6 weeks before move-in, so by about 21 Jul)
  - other private houses with monthly notice (Livit, Dahei, Schützenstrasse) July–August
  - co-living (City Pop, TomoDomo, THE FLAG) last, as a fallback in August Today they are sorted by area, then travel time. The order sets the pager ("1 of 133") and the prev/next buttons.
- [ ] **Last: when to start searching and applying.** Once the Zurich data is complete, answer in both Traditional Chinese and Thai (Thai marks it as important): given ETH's admission dates and what we know about every dorm, when is the best time to start searching for a room and to apply? ETH dates for the MSc start in autumn 2027:
  - online application (MSc, ESOP, direct doctorate): 1–30 Nov 2026 (deadline 30 Nov, 11:59 CET)
  - admission decision: by the end of March 2027; ESOP decision (about 60 scholarships) also at the end of March
  - confirmation of registration, for the visa: from May 2027
  - semester start: Monday, 20 September 2027

## All cities

- [ ] **How many people share a bathroom and a kitchen.** The page shows `bath` / `kitchen` on a room type when set; so far only the Zurich houses from `make_b3.py` have it. For every room type, record how many people share one bathroom and how many share one kitchen. Add it to the data and show it in the room-type list. Do this for Zurich, retroactively for Munich, and for Heilbronn as it is added.

## Code

- [x] **Refactor for maintainability** (asked for after Zurich; not started). Ideas:
  - one render function per panel section, driven by the data
  - CSS grouped by component, with the per-city colours as variables
  - a schema for the city files, with `tools/check_data.py` checking it
  - drop leftover U6-specific names (`p-u6`, `.u6row`)
  - make it look good on mobile (README TODO)

## Features

- [x] **Hide a category from the legend.** Clicking a row in the top-left legend (a channel colour, or an area line style) hides those dorms on the map, and the row turns grey. Clicking it again shows them. Prev/next and the count should skip hidden dorms.
- [x] **Search.** A search box that finds a dorm by name, short label, street or operator, then flies to it and opens its panel.
- [x] **Jump to a number.** Make the count in the panel footer ("1 of 31") editable: type a number and press Enter to go to that dorm.

## Heilbronn

- [x] Added as a third city (Dec 2026): 24 residences from one Sonnet research pass (`research/heilbronn/details.json`), travel times from EFA-BW (`tools/transit_heilbronn.py`), built with `research/heilbronn/build_heilbronn.py`.
- [x] **Google Maps rating and reviews** (Haiku agent, Dec 2026, `research/heilbronn/google.json`): 21 of 24 have a listing. Unsure: whether "Wohnheim Stadtsiedlung" (Am Gesundbrunnen 34) is the Neckargartach micro-apartments; Rosenberg Quartier's listing is the hotel, so it has no rating.
- [ ] **Comments outside Google Maps** (Reddit r/Heilbronn, TUM Heilbronn student groups, WG-Gesucht ads).
- [ ] **Rents not published**: THE PLAZE, Stay4Job, Albrecht, Studibude, Lohtor, Käthchenhof, E|1 and the three i Live houses. W|27 and GEWO rents are TUM 2024 figures.
- [ ] **Unconfirmed**: whether Rosenberg Quartier still takes students; approximate markers for Käthchenhof, Wohnraum Heilbronn, Stadtsiedlung, WH|1, E|1.
- [ ] **Best time to apply** (`apply` estimates, as for Zurich) once the Heilbronn timeline is known. STW Heidelberg: apply by 15 Jul for the winter semester.
