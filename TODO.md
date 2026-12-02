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
- [ ] **Gap check.** Stopped before it saved anything. Still to check:
  - OpenStreetMap hits not in our list: Oase Studentenheim (Freiestrasse 38), Foyer St. Anton, Rötelstrasse 98, Leimbachstrasse 160, Forchstrasse 91, Wädenswil Rötibodenstrasse 2/4 and Fuhrstrasse 42, Winterthur St. Gallerstrasse 30, Klosterstrasse 14, Grüzefeldstrasse 27/29, Bleichestrasse 9 and Eichgutstrasse 15
  - leads from Google Maps: Genossenschaft Helveterhaus Zürich, "Moussonstrasse 16" (next to the Reformed house at no. 17?), OST Studentenwohnheim I/II at Oberseestrasse 99/101 in Rapperswil
  - names to verify: Foyer Hottingen, Kolpinghaus, CVJM/YMCA, student fraternity houses, "Wohnen für Hilfe", city-owned student flats, new projects for 2026–2027
- [ ] **Zug.** Find dorms in Zug: student houses, foundations, private and co-living. Zug is about 25–30 min by train to Zürich HB. Add them as their own area, with the same details, reviews and transit as the rest.
- [ ] **University recommendation lists.** Compare our list with:
  - the ETH Housing Office (wohnen.ethz.ch, including "further search alternatives", which needs an ETH login)
  - the UZH/ETH partner residences
  - VSETH, VSUZH, ZHAW, the ZHdK guide (PDF, Oct 2023), PHZH and OST
- [ ] **Google Maps reviews still missing:**
  - batch 3 stopped after 21 of 52 houses; the remaining JUWO, church, Winterthur and co-living houses are still to do
  - houses under 30 places were skipped on purpose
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

- [ ] Add Heilbronn as a third city in the dropdown (`data/cities.json`, `data/heilbronn.json`).
- [ ] Find every dorm open to students: Studierendenwerk Heidelberg (runs the Heilbronn houses), Bildungscampus / Dieter Schwarz Stiftung, church and foundation houses, and private ones. Then run the same rounds as Zurich at a smaller scale, with the budget rules above:
  - official details: rent, room types, how and when to apply, waiting time
  - Google Maps rating and all reviews first, then comments elsewhere on the internet
  - transit to where computer science students have lectures (TUM Campus Heilbronn at the Bildungscampus), using a local transport API (e.g. EFA-BW or bahn.de)
- [ ] Commit and push when finished.
