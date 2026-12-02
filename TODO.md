# Research to do

Open items first, roughly in the order worth doing. Finished work is listed under **Done** at the bottom.

**Token budget (learned Dec 2026):** the first Zurich run used about 10 research subagents in parallel. Each inherited Opus and used 150–300k tokens, and the run hit the usage limit. Since then:

- Pass `model: "sonnet"`, or `"haiku"` for plain page reading and Google Maps.
- Run at most 2–3 agents at once.
- Ask for compact JSON.
- Use scripts (curl, Overpass, search.ch, EFA-BW, Nominatim) wherever they can do the job.
- Avoid subagents that browse pages one by one. Fetch pages with `curl` and extract only the needed fields, or use APIs and the search tool's snippets. Use the browser only where nothing else works (Google Maps, WOKO's JavaScript pages).

## Next

0. [ ] **Blog pass for Munich** (Zurich done Dec 2026, see Done; Heilbronn after Munich, same steps). Goal: first-hand ratings and rents paid for the 31 Munich houses, added to each dorm's `other` list in `data/munich.json`, each with source, year and language ("in Traditional Chinese", "in Simplified Chinese"). Skip houses you can't live in (men-only, religious-only); check each house's chips first.
   1. **NTU exchange reports, in Traditional Chinese** (plain HTML, curl): TUM `https://studyabroadexpo.ntu.edu.tw/school/EU-54/notes`, LMU `.../EU-55/notes`; open every `/notes/<n>` and keep only lines near 宿舍|住宿|房租|室友|廚房|Studentenstadt|Garching|Olympi|Straße|strasse|€|歐元. Taiwanese students at TUM/LMU are usually placed in STWM houses (Studentenstadt Freimann, Olympisches Dorf, Garching), so expect most hits there.
   2. **Taiwanese blogs, in Traditional Chinese**: the search tool with `allowed_domains` ["medium.com","vocus.cc","pixnet.net","blogspot.com"], then ["ptt.cc","dcard.tw"]. Queries: 慕尼黑 宿舍 心得; 慕尼黑工業大學 交換 宿舍; TUM 宿舍 Garching 心得; Studentenstadt 宿舍; Olympiadorf 宿舍; 慕尼黑 學生宿舍 STWM 抽籤. Also each Medium author's other posts (Zurich: BOBO's series). Read with curl + the text extractor (skip script/style; print only lines near the keywords).
   3. **Simplified Chinese**: search with `allowed_domains` ["zhihu.com","douban.com","1point3acres.com","sohu.com"]; queries 慕尼黑 宿舍 体验; 慕尼黑工大 宿舍 Garching; Studentenstadt 宿舍 测评; 慕尼黑 学生公寓 Domino OR "The Fizz" OR "Unity". Look for the Chinese students' association in Munich (CSSA München / 慕尼黑学联): a guide or forum with an API (Zurich's ACSSZ had Docmost `POST /api/shares/page-info` and Flarum `/api/discussions?filter[q]=`). Zhihu answers 403 to curl: use snippets only. Forum sublet ads: only dated rents and layouts.
   4. **English and German last**: blogs and Reddit r/munich, r/TUM (search tool, Reddit is blocked for fetching); "Erfahrungsbericht München Wohnheim", "Studentenstadt Freimann Erfahrung", "Olympiadorf Bungalow Erfahrung", "Garching Wohnheim Erfahrung"; TUM/LMU blogs. Skip sources already read in the exchange-report pass (see Done).
   5. Private houses (DOMINO, SLC, GLC, Unity, NP3, My Room Active, Uni Apart, Apian) rarely appear in blogs; Google reviews are already on the map, so only add a blog item when it says something new.
   - Cost: do it in the main thread, or at most 2 Sonnet agents with domain-filtered searches (the plain search tool returned nothing for Simplified Chinese in Zurich). DuckDuckGo/Bing HTML give a bot check after a few curl queries: don't retry.

0b. [ ] **You: run Gemini to close the Zurich gaps** (Claude can't reach these sources). Ask Gemini for first-hand accounts (rents paid, ratings, comments) of:
   - the non-WOKO houses with nothing first-hand yet: Justinus, Rötelstrasse 100, Mousson 17, Steinwies 35, Rotary-Haus, Studentenhaus Danho (Flühgasse, Anna-Stockar), Vinzenz, ALV, Maximilianeum, Turicerhaus, Titania Haus;
   - the KTH exchange reports for ETH (PDFs at `kth.se/polopoly_fs/...ETH...pdf`, e.g. `CH_ETH_TCSCM_Yang_HT19.pdf`, `Master Till Matematik_ethz_ht23...pdf`, `Master_Engineering_Physics_ETH_Parivesh_Autumn24.pdf`): curl gets an HTML page instead of the PDF;
   - Simplified-Chinese posts the search tool hides: Xiaohongshu (小红书, e.g. @Julilune's Zurich housing guides), Zhihu answers (403 to curl), WeChat articles;
   - the four JUWO houses named in residents' ads but not on the map (see "Zurich, open").
   Paste the results back here; Claude adds them to `research/zurich/comments.json` with source, year and language.

0c. [ ] **Reddit: real people's rents, ratings and tips.** Many gaps need human feedback rather than official pages: mainly **rent actually paid and comments/ratings**, and maybe also **when the application period really opens and tips to get a room**. Reddit is the best place for that, but Claude can't fetch it (the search tool blocks reddit.com; curl to the `.json` endpoints isn't reliable). Workarounds: Claude in Chrome (read only in the user's own Chrome: no sign-in, posting or voting) or the user asks Gemini. Subreddits: r/ethz, r/zurich, r/askswitzerland, r/TUM, r/munich, r/heilbronn. Discussions about getting around the block, not readable here, to read first:
   - https://www.reddit.com/r/ClaudeAI/comments/1w8skpx/how_do_you_deal_with_reddit_being_off_limits/
   - https://www.reddit.com/r/ClaudeAI/comments/1xcxqw9/is_reddit_blocking_claude_access/

**We don't write e-mails to providers for now.** But we can still check whether those can be answered (through Reddit in item 0c): residents often post rents, deposits and layouts there.

1. [ ] **Zurich, ask the providers:**
   - livingscience rent and Empa guesthouse price (Empa: ETH students pay the all-inclusive external price)
   - Studenten Dahei: which street number belongs to which house (ZHAW only says 10 rooms in two houses)
   - WOKO deposit: still not published; exchange students paid about CHF 1,000–1,400 (2019–2022), now shown on the map
2. [ ] **Bathroom and kitchen sharing, last gaps:** Munich 31/31, Zurich 135/137, Heilbronn 19/24. Not published: Zurich SSWZ Schaffhauserstrasse (layout not out yet) and the Empa guesthouse; Heilbronn Albrecht, Stay4Job (site loads no text), Rosenberg Quartier (Schwarz Group says only "apartments and studios, fully furnished"), Käthchenhof, Rheno-Silesia.

## Interface

- [ ] **Zurich: unfinished dorms in the top-left panel.** Some Zurich entries listed in the top-left panel are unfinished; find them and fill in the missing details.
- [ ] **Collapsible legend:** the top-left panel's legend sections pile up and block the map; make them collapsible (collapsed by default on small screens).
- [ ] **Theme toggle:** let users choose System | Light | Dark (remember the choice in localStorage; System follows `prefers-color-scheme`).
- [ ] **Student preset per city:** show it like an account picker where you choose a student preset per city. It's a static site with no accounts, so each city offers only one preset: TUM (Garching) Student for Munich/Garching, ETH Zurich Student for Zurich, TUM Heilbronn Student for Heilbronn.
- [ ] **Mobile-friendly:** check the whole interface on a phone (legend, panel, pickers, map controls) and fix what breaks.

- [ ] **Refactor, all dorms in all cities: split facts from experiences in "Elsewhere".** The panel's "What reviewers say → Elsewhere" list (each dorm's `other` field) mixes two kinds of text: provider/official facts (e.g. "Built 2011 by the Werner H. Spross foundation…", annual-report figures, layouts from the provider's site) and real experiences from students and renters (exchange reports, blogs, Reddit, forum posts). Keep only first-hand experiences under "Elsewhere". Move the facts into a new section placed right after the dorm's description (the `note` field, shown as the unlabelled paragraph `#p-note`, e.g. "Under-30 age limit (city youth-housing loan). Near Altstetten station…") and its "Made up of" parts, and before "What reviewers say" (the Google Maps section). Suggested name "More from the provider" or "Facts"; data field e.g. `facts`. Go through `data/munich.json`, `research/zurich/comments.json` + `build_zurich.py` (and the detail files that feed `other`) and `research/heilbronn/build_heilbronn.py`; tag each item fact or experience; update `js/panel.js`, `index.html` and `tools/check_data.py`. Also organize the bullet points of the "Elsewhere" comments themselves (e.g. group or order them by source and year, merge overlaps), though this will be needed less often once the facts are moved out. Also rename `#p-note` (and the `note` field behind it) to something meaningful, e.g. `#p-desc` / `desc` for the dorm's description.

## Zurich, open

- [ ] **JUWO flats not on the map**: residents' ads name JUWO houses at Regensbergstrasse 164 (8050), Wiesendangerstrasse (8003), Hardturmstrasse 8 (8005) and Am Stadtrand 31 (8600 Dübendorf). JUWO publishes no house list; check whether they are whole JUWO houses worth a marker.
- [ ] **KTH exchange reports**: the PDF links found by search (`kth.se/polopoly_fs/...ETH...pdf`) return an HTML page to curl; try once in the browser.

## Heilbronn, open

- [ ] **Rents not published**: THE PLAZE, Stay4Job, Albrecht, Studibude, Lohtor, Käthchenhof, E|1 and the three i Live houses (rechecked Dec 2026; one i Live sublet ad showed €513 + €204 utilities, not used). W|27, GEWO and Rosenberg rents are TUM 2024 figures.
- [ ] **Unconfirmed**:
  - whether Rosenberg Quartier still takes students (its Google listing is a hotel; the TUM deck of Aug 2024 still lists it)
  - whether Stay4Job is student housing (Google lists it as a condominium)
  - approximate markers for Käthchenhof, Wohnraum Heilbronn (scattered flats) and WH|1

## Done

- **Zurich blogs, Chinese first** (Dec 2026): Taiwanese Medium blogs (BOBO's ETH series, 麻糬的異鄉日記), Jayinnn's ETH exchange blog, PTT, National Taiwan University UZH reports (7), dayday.plus, Douban, and the Chinese Students' Association in Switzerland (ACSSZ): its guide (Docmost; read through `POST /api/shares/page-info`) and forum (Flarum; `/api/discussions?filter[q]=`). English: UZH 2021 and UBC 2018 exchange blogs. Added to `research/zurich/comments.json`: Meierwiesenstrasse 62, Caesar-Ritz-Strasse, Bächlerstrasse 44, Alte Landstrasse 98 ("Beugi"), Freilagerstrasse 90, Sonneggstrasse 17, Student Village, livingscience, a WOKO pattern note (small flats rated well, building-wide kitchens worst) and how JUWO viewings work. Searches by house name in Simplified Chinese found mostly sublet ads, used only for dated rents. Nothing first-hand found for the non-WOKO houses (Justinus, Rötelstrasse 100, Mousson, Rotary-Haus, Danho, Vinzenz, ALV, Maximilianeum).

- **Exchange-student reports, full pass** (Dec 2026): about 45 Zurich and 20 Munich reports read (all University of Tokyo ETH/UZH/LMU report collections 2017–2025, Tokyo Tech, Hokkaido, German Erasmus reports from FU Berlin, Stuttgart, Hamburg, Charité, Frankfurt, TUM, plus Karolinska, ANU, UQ, MIT, LMU and student blogs). Zurich comments with rents paid added for Bülachhof, Caesar-Ritz-Strasse, Meierwiesenstrasse 62, Culmannstrasse 26, Sonneggstrasse, Ueberlandstrasse 17, Bächlerstrasse 44, Alte Landstrasse 98 and the WOKO deposit; Munich for Olympisches Dorf and Studentenstadt (`data/munich.json`). No missing dorm found: exchange students are placed in WOKO (Zurich) or Studierendenwerk (Munich) houses already on the maps. HU Berlin reports (bot check) and KTH reports (login) could not be read.

- **Student comments, second pass** (Dec 2026): exchange-student reports (PH Ludwigsburg 2024/25, University of Tokyo about 2024, TU Dortmund 2019, BOKU Wien 2019/20) added for Cäsar-Ritz-Strasse, Bülachhof, Alte Landstrasse 98 and the WOKO deposit (`research/zurich/comments.json`). HU Berlin reports sit behind a bot check and KTH reports behind a login, so they were skipped. ZS, Polykum and the Housing Office pages had no first-hand dorm accounts. Heilbronn: no student reviews beyond the student council's warning; TUM's own guides add only general advice.
- **Heilbronn** (Dec 2026): best time to apply for moving in on 1 Oct 2027, shown in an "Apply" row; the map list is now sorted by it, as for Zurich. Stadtsiedlung micro-apartments confirmed at Am Gesundbrunnen 34 (the site names the pool and SLK clinic next door), marker fixed, full rent table (€460–1,349) and own kitchen and bath added. E|1 marker is exact (geocoded school address).

- **Zurich**
  - 134 dorms with official details and travel times to ETH Zentrum, Hönggerberg and UZH BIN (search.ch). No placeholders left (JUWO, Hönggerberg, betahouse and Empa filled in with curl, `research/zurich/make_b3.py`).
  - Sorted by the estimated best time to apply for moving in on 1 Sep 2027; each dorm shows its estimate in an "Apply" row.
  - Google Maps for 71 of 134 houses (batches 1–4). Batch 4 read only 3–10 written reviews per listing; unsure matches: City Pop 2Night (hotel listing), Haus Justinus (listed as a hotel), Empa guesthouse.
  - Gap check, first pass (web search and OpenStreetMap): added OST Studentenwohnheim II (Oberseestrasse 101) as a second building of the OST dorm. Not student housing: Leimbachstrasse 160 (refugees). Nothing public found, so not added: Oase Studentenheim (Freiestrasse 38), Foyer St. Anton (a church building in OSM), Helveterhaus / Moussonstrasse 16, a Kolpinghaus, Fuhrstrasse 42 and Rötibodenstrasse 2/4 in Wädenswil. Context: the city may fund new student flats with CHF 40 million until 2033; no opening dates yet.
  - Compared with WOKO's full property list (78 properties, `research/zurich/woko_properties.json`, read in the browser, Dec 2026): every one is on the map. Settled from it: Rebhüsliweg has 65 rooms; Am Wasser has 4 studios (56 rooms in all). Google Maps "student dormitory" searches for Zurich and Winterthur found one house we lacked, **Turicerhaus** (Nordstrasse 22, AV Turicia, 20 rooms, CHF 300–600), now added. The unnamed "dormitory" buildings in OpenStreetMap (Winterthur St. Gallerstrasse 30, Klosterstrasse 14, Grüzefeldstrasse 27/29, Bleichestrasse 9, Eichgutstrasse 15; Zurich Rötelstrasse 98, Forchstrasse 91) are not WOKO houses and have no student listing on Google, so they were left out.
  - University lists (Dec 2026): the ZHdK guide (Oct 2023) names 11 providers, all already on the map; VSUZH, UZH and ETH pages point only to WOKO, JUWO, the Housing Office and portals; the Housing Office's "further search alternatives" needs an ETH login. Not found as student housing: Foyer Hottingen, CVJM/YMCA. Fraternity houses: only Turicerhaus. The Ius Alumni House is WOKO Sophienstrasse 1 (law students, apply by 15 May). Open questions settled: Hillel-Haus is at Guggachstrasse 25 (Google entry matches the AKL description); Turicerhaus is for AV Turicia members; Türmlihuus applies through room ads; SSWZ Schaffhauserstrasse plans completion in 2027; Student Village rents from room ads (about CHF 775–985). Added off the map: Wohnen für Hilfe (Pro Senectute) and student flats in the city's care centres.
- **Zug** (Dec 2026), as the area "Zug & Rotkreuz" on the Zurich map: PH Zug Studi-WG (Rägetenweg 4, 17 rooms, CHF 600–1,135; PH Zug students first) and HSLU's two houses in Rotkreuz (Suurstoffi 12 + 18, 74 rooms; Dreilinden, new from Sept 2026), which HSLU books for its own students. About 60–70 min door to door to ETH Zentrum. No other student house found in Zug, Baar or Cham; ariv (Cham) added off the map. Google Maps not yet looked up for these three.
- **Bathroom and kitchen sharing** (Dec 2026): WOKO houses from the woko.ch house descriptions (`research/zurich/sharing.json`); the other Zurich houses and Munich from each house's own description (`research/zurich/sharing_rooms.json`, `data/munich.json`). Munich STWM houses follow STWM's own room-type definitions (studio: own bath and kitchenette; apartment with shared kitchen: own bath; doublet / 2-person flat: shared by 2).
- **Student comments, first pass** (Dec 2026): Reddit r/ethz remarks on Freilagerstrasse, Bächlerstrasse and living on Hönggerberg; the VSUZH tip on where WOKO/JUWO flats post free rooms; the TUM Heilbronn student council's warning about the public dorms (`research/*/comments.json`).
- **Second pass on WOKO details** (Dec 2026): dropped 8 notes that quoted one-off resident sublet ads (they go stale within weeks); corrected Binz 111 (417 units, about 237 for students, moved in Sept 2018); kept annual-report facts.
- **When to search and apply** (Dec 2026): answered in Traditional Chinese and Thai in `research/zurich/apply-timing.md`.
- **Google Maps, small houses** (Dec 2026, batch 5, `research/zurich/google_g5.json`): all 137 Zurich houses now looked up. Of the 66 left, only Ius Alumni-Haus (4.0 ★, 3) and THE FLAG (hotel listing, 4.4 ★, 1,567 guest reviews) have their own listing; the small WOKO/JUWO houses and the three Zug houses have none. Turicerhaus reviews read (5.0 ★, 10).
- **Heilbronn**: third city with 24 residences (`research/heilbronn/details.json`), travel times to TUM Campus Heilbronn from EFA-BW (`tools/transit_heilbronn.py`), Google Maps for all 24 (21 with a listing).
- **Code**: refactor (CSS by component, colours as variables, one render function per panel section, data checks in `tools/check_data.py`, U6 names dropped, mobile layout); legend rows hide and show their dorms; search box; editable dorm number.
