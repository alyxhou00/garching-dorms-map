# Research to do

Open items first, roughly in the order worth doing. Finished work is listed under **Done** at the bottom.

**Token budget (learned Dec 2026):** the first Zurich run used about 10 research subagents in parallel. Each inherited Opus and used 150–300k tokens, and the run hit the usage limit. Since then:

- Pass `model: "sonnet"`, or `"haiku"` for plain page reading and Google Maps.
- Run at most 2–3 agents at once.
- Ask for compact JSON.
- Use scripts (curl, Overpass, search.ch, EFA-BW, Nominatim) wherever they can do the job.
- Avoid subagents that browse pages one by one. Fetch pages with `curl` and extract only the needed fields, or use APIs and the search tool's snippets. Use the browser only where nothing else works (Google Maps, WOKO's JavaScript pages).

## Next

1. [ ] **Zurich: compare with WOKO's full property list** (all towns). woko.ch › Properties shows the list only in a browser, after the cookie banner. Check whether these unnamed "dormitory" buildings from OpenStreetMap are WOKO/SWOWI houses missing from our list: Winterthur St. Gallerstrasse 30, Klosterstrasse 14, Grüzefeldstrasse 27/29, Bleichestrasse 9, Eichgutstrasse 15; Zurich Rötelstrasse 98, Forchstrasse 91. SWOWI has about 280 rooms for ZHAW students in Winterthur; we list only 10 WOKO addresses there.
2. [ ] **Zurich: university recommendation lists.** Compare our list with:
   - the ETH Housing Office (wohnen.ethz.ch, including "further search alternatives", which needs an ETH login)
   - the UZH/ETH partner residences
   - VSETH, VSUZH, ZHAW, the ZHdK guide (PDF, Oct 2023), PHZH and OST
   - names still to verify: Foyer Hottingen, CVJM/YMCA, student fraternity houses, "Wohnen für Hilfe" in Zurich, Genossenschaft Turicerhaus (seen on Google, 5.0 ★ from 10)
3. [ ] **Zurich: open questions.**
   - WOKO deposit amount
   - Hillel-Haus street address (Google shows a bare entry at Guggachstrasse 25)
   - Rebhüsliweg: 65 or 67 rooms
   - Türmlihuus: how to apply; attach its Google listing (5.0 ★ from 8, seen in batch 4)
   - SSWZ Schaffhauserstrasse 560–562: opening date
   - Am Wasser 6/15: 1 or 4 studios
   - Studenten Dahei: which street number belongs to which house
   - rents at Student Village and livingscience (not on their sites); Empa's price (site behind a bot check)
4. [ ] **Zug.** Find dorms in Zug: student houses, foundations, private and co-living. Zug is about 25–30 min by train to Zürich HB. Add them as their own area, with the same details, reviews and transit as the rest.
5. [ ] **Bathroom and kitchen sharing** for every room type: how many people share one bathroom and one kitchen (`bath` / `kitchen` on a room; the page already shows them). Heilbronn has it for all houses; Zurich only for the 21 houses from `make_b3.py`; Munich not at all.
6. [ ] **Student comments outside Google Maps** (not started), into each dorm's `other` field:
   - Zurich: Reddit (r/ETHZ, r/zurich, r/UZH), students.ch, Polykum and ZS, NZZ and Tages-Anzeiger, resident ads on wgzimmer.ch and flatfox
   - Heilbronn: Reddit r/Heilbronn, TUM Heilbronn student groups, WG-Gesucht ads
7. [ ] **Zurich: Google Maps for the small houses.** 63 small WOKO/JUWO houses (under 30 places) are still "not checked"; most probably have no own listing. Low priority.
8. [ ] **Zurich: second pass on details.** Re-check WOKO batch B's `facts_other`, which partly rests on search summaries.
9. [ ] **Last: when to start searching and applying.** Once the Zurich data is complete, answer in both Traditional Chinese and Thai (Thai marks it as important): given ETH's admission dates and what we know about every dorm, when is the best time to start searching for a room and to apply? ETH dates for the MSc start in autumn 2027:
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
  - 133 dorms with official details and travel times to ETH Zentrum, Hönggerberg and UZH BIN (search.ch). No placeholders left (JUWO, Hönggerberg, betahouse and Empa filled in with curl, `research/zurich/make_b3.py`).
  - Sorted by the estimated best time to apply for moving in on 1 Sep 2027; each dorm shows its estimate in an "Apply" row.
  - Google Maps for 70 of 133 houses (batches 1–4). Batch 4 read only 3–10 written reviews per listing; unsure matches: City Pop 2Night (hotel listing), Haus Justinus (listed as a hotel), Empa guesthouse.
  - Gap check, first pass (web search and OpenStreetMap): added OST Studentenwohnheim II (Oberseestrasse 101) as a second building of the OST dorm. Not student housing: Leimbachstrasse 160 (refugees). Nothing public found, so not added: Oase Studentenheim (Freiestrasse 38), Foyer St. Anton (a church building in OSM), Helveterhaus / Moussonstrasse 16, a Kolpinghaus, Fuhrstrasse 42 and Rötibodenstrasse 2/4 in Wädenswil. Context: the city may fund new student flats with CHF 40 million until 2033; no opening dates yet.
- **Heilbronn**: third city with 24 residences (`research/heilbronn/details.json`), travel times to TUM Campus Heilbronn from EFA-BW (`tools/transit_heilbronn.py`), Google Maps for all 24 (21 with a listing).
- **Code**: refactor (CSS by component, colours as variables, one render function per panel section, data checks in `tools/check_data.py`, U6 names dropped, mobile layout); legend rows hide and show their dorms; search box; editable dorm number.
