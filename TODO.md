# Research to do

Open items first, roughly in the order worth doing. Finished work is listed under **Done** at the bottom.

**Token budget (learned Dec 2026):** the first Zurich run used about 10 research subagents in parallel. Each inherited Opus and used 150–300k tokens, and the run hit the usage limit. Since then:

- Pass `model: "sonnet"`, or `"haiku"` for plain page reading and Google Maps.
- Run at most 2–3 agents at once.
- Ask for compact JSON.
- Use scripts (curl, Overpass, search.ch, EFA-BW, Nominatim) wherever they can do the job.
- Avoid subagents that browse pages one by one. Fetch pages with `curl` and extract only the needed fields, or use APIs and the search tool's snippets. Use the browser only where nothing else works (Google Maps, WOKO's JavaScript pages).

## Next

1. [ ] **Zurich: open questions left** (minor; most need an e-mail to the provider):
   - WOKO deposit amount: not published; WOKO says a deposit is paid "if relevant" after the room is confirmed and is refunded within about 12 weeks
   - livingscience rent and Empa guesthouse price: not published (Empa: ETH students pay the all-inclusive external price)
   - Studenten Dahei: which street number belongs to which house
   - Turicerhaus: read its 10 Google reviews (with the small-house Google pass, item 4)
2. [ ] **Bathroom and kitchen sharing, rest:** done for Zurich 131/137, Munich 25/31, Heilbronn 18/24. Missing: Munich Studentenstadt Freimann, Garching II, Heidemannstraße, Josef-Wirth-Weg, Studentenwohnheim Schwabing, Biedersteiner Wohnheim (STWM house pages, "Ausstattung"); Zurich SSWZ Schaffhauserstrasse, Titania, Enzenbühlstrasse, Binz 111, Schützenstrasse 56, Empa.
3. [ ] **Student comments, second pass:** Reddit can only be reached through web-search snippets (direct and mirror access is blocked), so few first-hand accounts were found. Try student newspapers (ZS, Polykum), the ETH/UZH Housing Office pages, exchange reports (e.g. FU Berlin, WU Wien Erasmus reports on Zurich) and, for Heilbronn, the TUM student council pages.
4. [ ] **Zurich: Google Maps for the small houses.** 63 small WOKO/JUWO houses (under 30 places) are still "not checked"; most probably have no own listing; also the three Zug houses. Low priority.
5. [ ] **Last: when to start searching and applying.** Once the Zurich data is complete, answer in both Traditional Chinese and Thai (Thai marks it as important): given ETH's admission dates and what we know about every dorm, when is the best time to start searching for a room and to apply? ETH dates for the MSc start in autumn 2027:
   - online application (MSc, ESOP, direct doctorate): 1–30 Nov 2026 (deadline 30 Nov, 11:59 CET)
   - admission decision: by the end of March 2027; ESOP decision (about 60 scholarships) also at the end of March
   - confirmation of registration, for the visa: from May 2027
   - semester start: Monday, 20 September 2027
   The per-dorm estimates are already on the map (`apply`, see `APPLY` in `research/zurich/build_zurich.py`).

## Heilbronn, open

- [ ] **Rents not published**: THE PLAZE, Stay4Job, Albrecht, Studibude, Lohtor, Käthchenhof, E|1 and the three i Live houses. W|27 and GEWO rents are TUM 2024 figures.
- [ ] **Unconfirmed**:
  - whether Rosenberg Quartier still takes students (its Google listing is a hotel)
  - whether "Wohnheim Stadtsiedlung" (Am Gesundbrunnen 34) on Google is our Neckargartach micro-apartments
  - whether Stay4Job is student housing (Google lists it as a condominium)
  - approximate markers for Käthchenhof, Wohnraum Heilbronn, Stadtsiedlung, WH|1, E|1
- [ ] **Best time to apply** (`apply` estimates, as for Zurich) once the Heilbronn timeline is known. STW Heidelberg: apply by 15 Jul for the winter semester.

## Done

- **Zurich**
  - 134 dorms with official details and travel times to ETH Zentrum, Hönggerberg and UZH BIN (search.ch). No placeholders left (JUWO, Hönggerberg, betahouse and Empa filled in with curl, `research/zurich/make_b3.py`).
  - Sorted by the estimated best time to apply for moving in on 1 Sep 2027; each dorm shows its estimate in an "Apply" row.
  - Google Maps for 71 of 134 houses (batches 1–4). Batch 4 read only 3–10 written reviews per listing; unsure matches: City Pop 2Night (hotel listing), Haus Justinus (listed as a hotel), Empa guesthouse.
  - Gap check, first pass (web search and OpenStreetMap): added OST Studentenwohnheim II (Oberseestrasse 101) as a second building of the OST dorm. Not student housing: Leimbachstrasse 160 (refugees). Nothing public found, so not added: Oase Studentenheim (Freiestrasse 38), Foyer St. Anton (a church building in OSM), Helveterhaus / Moussonstrasse 16, a Kolpinghaus, Fuhrstrasse 42 and Rötibodenstrasse 2/4 in Wädenswil. Context: the city may fund new student flats with CHF 40 million until 2033; no opening dates yet.
  - Compared with WOKO's full property list (78 properties, `research/zurich/woko_properties.json`, read in the browser, Dec 2026): every one is on the map. Settled from it: Rebhüsliweg has 65 rooms; Am Wasser has 4 studios (56 rooms in all). Google Maps "student dormitory" searches for Zurich and Winterthur found one house we lacked, **Turicerhaus** (Nordstrasse 22, AV Turicia, 20 rooms, CHF 300–600), now added. The unnamed "dormitory" buildings in OpenStreetMap (Winterthur St. Gallerstrasse 30, Klosterstrasse 14, Grüzefeldstrasse 27/29, Bleichestrasse 9, Eichgutstrasse 15; Zurich Rötelstrasse 98, Forchstrasse 91) are not WOKO houses and have no student listing on Google, so they were left out.
  - University lists (Dec 2026): the ZHdK guide (Oct 2023) names 11 providers, all already on the map; VSUZH, UZH and ETH pages point only to WOKO, JUWO, the Housing Office and portals; the Housing Office's "further search alternatives" needs an ETH login. Not found as student housing: Foyer Hottingen, CVJM/YMCA. Fraternity houses: only Turicerhaus. The Ius Alumni House is WOKO Sophienstrasse 1 (law students, apply by 15 May). Open questions settled: Hillel-Haus is at Guggachstrasse 25 (Google entry matches the AKL description); Turicerhaus is for AV Turicia members; Türmlihuus applies through room ads; SSWZ Schaffhauserstrasse plans completion in 2027; Student Village rents from room ads (about CHF 775–985). Added off the map: Wohnen für Hilfe (Pro Senectute) and student flats in the city's care centres.
- **Zug** (Dec 2026), as the area "Zug & Rotkreuz" on the Zurich map: PH Zug Studi-WG (Rägetenweg 4, 17 rooms, CHF 600–1,135; PH Zug students first) and HSLU's two houses in Rotkreuz (Suurstoffi 12 + 18, 74 rooms; Dreilinden, new from Sept 2026), which HSLU books for its own students. About 60–70 min door to door to ETH Zentrum. No other student house found in Zug, Baar or Cham; ariv (Cham) added off the map. Google Maps not yet looked up for these three.
- **Bathroom and kitchen sharing** (Dec 2026): WOKO houses from the woko.ch house descriptions (`research/zurich/sharing.json`); the other Zurich houses and Munich from each house's own description (`research/zurich/sharing_rooms.json`, `data/munich.json`).
- **Student comments, first pass** (Dec 2026): Reddit r/ethz remarks on Freilagerstrasse, Bächlerstrasse and living on Hönggerberg; the VSUZH tip on where WOKO/JUWO flats post free rooms; the TUM Heilbronn student council's warning about the public dorms (`research/*/comments.json`).
- **Second pass on WOKO details** (Dec 2026): dropped 8 notes that quoted one-off resident sublet ads (they go stale within weeks); corrected Binz 111 (417 units, about 237 for students, moved in Sept 2018); kept annual-report facts.
- **Heilbronn**: third city with 24 residences (`research/heilbronn/details.json`), travel times to TUM Campus Heilbronn from EFA-BW (`tools/transit_heilbronn.py`), Google Maps for all 24 (21 with a listing).
- **Code**: refactor (CSS by component, colours as variables, one render function per panel section, data checks in `tools/check_data.py`, U6 names dropped, mobile layout); legend rows hide and show their dorms; search box; editable dorm number.
