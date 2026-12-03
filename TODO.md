# To do

Open work, in the order worth doing. Finished work is in `CHANGELOG.md`.

## Next

1. [ ] **Reddit in Claude in Chrome** (read only, in your own Chrome: no sign-in, posting or voting; waits for your go-ahead). Reddit is blocked in the built-in browser and in web search.
   - First the 13 claims marked `open` and the 2 marked `partly` in `research/reddit-pending.json` (e.g. whether Ueberlandstrasse 17 rooms really have their own bath). Add what holds to `research/*/comments.json` or `data/munich.json` (`other`).
   - Then the gaps the providers' sites don't answer (rechecked 3 Dec 2026): livingscience rent per room type (only the sample lease's three tiers are known); Empa/Eawag guesthouse price and bath/kitchen sharing; WOKO deposit; which of Breitestrasse 127 and 149 is Studenten Dahei's Breiti 1 or 2; SSWZ Schaffhauserstrasse room layout; Heilbronn layouts of Albrecht, Käthchenhof and Rheno-Silesia; Heilbronn rents of THE PLAZE, Albrecht, Studibude, Lohtor and Käthchenhof.
   - Subreddits: r/ethz, r/zurich, r/askswitzerland, r/TUM, r/tumunich, r/munich, r/heilbronn.
2. [ ] **Second research pass with Gemini Deep Research** (optionally ChatGPT deep research too). First-hand accounts from exchange students who went to Germany or Switzerland (university exchange-report archives), forums, blogs and Reddit, for all three cities. Output: plain text with citations, then JSON. Claude checks every link and quote before anything goes on the map. Include a control: a real thread on another topic, so an invented dorm quote from it would show. Can run alongside item 1.
3. [ ] **Ask the providers by e-mail** (on hold: we don't write to providers for now). Whatever item 1 leaves open from its gap list.

## Bathroom and kitchen sharing

Known for Munich 31/31, Zurich 135/137, Heilbronn 21/24 (3 Dec 2026). Missing: Zurich SSWZ Schaffhauserstrasse (not open yet) and the Empa guesthouse; Heilbronn Albrecht, Käthchenhof, Rheno-Silesia. All three Heilbronn houses publish nothing; they are in item 1.

## How we work

**Token budget (learned Dec 2026):** the first Zurich run used about 10 research subagents in parallel. Each inherited Opus and used 150–300k tokens, and the run hit the usage limit. Since then:

- Pass `model: "sonnet"`, or `"haiku"` for plain page reading and Google Maps.
- Run at most 2–3 agents at once.
- Ask for compact JSON.
- Use scripts (curl, Overpass, search.ch, EFA-BW, Nominatim) wherever they can do the job.
- Avoid subagents that browse pages one by one. Fetch pages with `curl` and extract only the needed fields, or use APIs and the search tool's snippets. Use the browser only where nothing else works (Google Maps, WOKO's JavaScript pages).
