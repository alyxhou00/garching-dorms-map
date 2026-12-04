# To do

Open work, in the order worth doing. Finished work is in `CHANGELOG.md`.

## Next

1. [ ] **Ask the providers by e-mail** (on hold: we don't write to providers for now). What no public source answers (rechecked 3 Dec 2026, also by Gemini Deep Research): livingscience rent per room type (one resident: CHF 720 for 20 m² with own bath in a 2-person flat, 2023); Empa/Eawag guesthouse price and sharing; WOKO deposit amount (residents paid CHF 500 in 2023 and about CHF 1,000–1,400 in 2019–2022); SSWZ Schaffhauserstrasse layout and rents; Heilbronn layouts of Albrecht, Käthchenhof and Rheno-Silesia; Heilbronn rents of Albrecht, Studibude, Lohtor (only sublet ads, €550) and Käthchenhof.
2. [ ] **More first-hand accounts** (optional): run the Part C search again with ChatGPT deep research. Gemini found only Reddit accounts, and the Japanese, Korean and European-language pass (3 Dec 2026) found only more accounts of the big Studierendenwerk and WOKO houses: still none for Heilbronn, the church and association houses in Munich or the non-WOKO houses in Zurich. Use controls as before (a made-up link, and a real page asked about something it doesn't contain).
3. [ ] **Leads from the 4 Dec 2026 recall audit, not confirmed:** Munich: Campus Viva München IV (Georg-Wopfner-Str. 3, Freimann; only a directory listing, its page is empty), Leinthal Studios (Leinthalerstr. 16+18, Freimann; 63 studios, ready 2027, sold to investors), The Base Munich (Schätzweg 1; serviced apartments from €1,260). Zurich: OASE (Freiestrasse 38; domain for sale), City Pop Zug (Metallstrasse 4; not on City Pop's site), Evangelisches Studienhaus (theology students), Verbindungshaus «Kantorei» (StGV members). TomoDomo X-TRA (Limmatplatz) left out because it closes 27.06.2027. Gemini's Munich report also names a municipal apartment house in Unterföhring for students and trainees (€450, no address published) and student fraternity houses along the U6 (Moenania Dietlindenstr. 5, Tuiskonia Ungererstr. 45, Hansea Leopoldstr. 49 and others): decide whether fraternity houses belong on the map. Also: Google ratings and reviews for the entries added that day.

Reddit can't be read by Claude directly: the built-in browser, web search and Claude in Chrome all block reddit.com. Gemini can read it; check its quotes against a second run before using them.

## Bathroom and kitchen sharing

Known for Munich 31/31, Zurich 135/137, Heilbronn 21/24 (3 Dec 2026). Missing: Zurich SSWZ Schaffhauserstrasse (not open yet) and the Empa guesthouse; Heilbronn Albrecht, Käthchenhof, Rheno-Silesia. All three Heilbronn houses publish nothing; they are in item 1.

## How we work

**Token budget (learned Dec 2026):** the first Zurich run used about 10 research subagents in parallel. Each inherited Opus and used 150–300k tokens, and the run hit the usage limit. Since then:

- Pass `model: "sonnet"`, or `"haiku"` for plain page reading and Google Maps.
- Run at most 2–3 agents at once.
- Ask for compact JSON.
- Use scripts (curl, Overpass, search.ch, EFA-BW, Nominatim) wherever they can do the job.
- Avoid subagents that browse pages one by one. Fetch pages with `curl` and extract only the needed fields, or use APIs and the search tool's snippets. Use the browser only where nothing else works (Google Maps, WOKO's JavaScript pages).
