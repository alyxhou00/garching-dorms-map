# Prompt for Gemini (Deep Research): first-hand dorm accounts, Reddit and the open gaps

Copy everything below the line into Gemini (Deep Research works best). Paste its whole answer back to Claude.

---

I am building a free map of student dorms in **Zurich, Munich (Garching) and Heilbronn** for incoming students (ETH Zurich, TUM, LMU). I already have the official facts from the providers' websites. What I am missing is what **real residents and students** say, plus a few facts the providers do not publish. Please research the web, including **Reddit**, and return the results in the exact JSON format at the end.

## What to look for

**Part A: Reddit and forums (most important), all three cities.** Search Reddit (r/ethz, r/zurich, r/askswitzerland, r/TUM, r/munich, r/germany, r/studyingermany, r/heilbronn) and similar forums for posts and comments by people who **lived in** or **visited** a specific dorm. For each, I want:
- the **rent they actually paid** (with the year), deposit, extra costs;
- what they **liked or disliked** (noise, cleanliness, kitchen, neighbours, caretaker, internet, distance, safety, deposit returned or not);
- the **room layout**: own or shared bathroom, own or shared kitchen, and with how many people;
- **when applications really open** and **tips to get a room** (e.g. "WOKO posts rooms in June", "write a personal message", "the waiting list took 3 semesters").
General city-wide tips are welcome too, but mark them as `"house": "general"`.

**Part B: Zurich houses with nothing first-hand yet.** Rents paid, ratings and comments (any language) for: Haus Justinus / Foyer St-Justin (Freudenbergstrasse 146), Reformiertes Studentenhaus Rötelstrasse 100, Reformiertes Studierendenhaus Moussonstrasse 17, Reformiertes StudentInnenhaus Steinwiesstrasse 35, the Rotary Club's Studenten- und Lehrlingshaus (Bergstrasse 126/128), Studentenhaus Danho (Flühgasse) and Studentenhaus Anna-Stockar (Zollikon), Studentenhaus Vinzenz (Loorenstrasse 74), Studentenhaus ALV (Wehntalerstrasse 41), Maximilianeum (Leonhardstrasse 12), Turicerhaus (Nordstrasse 22), Titania Haus (Florhofstrasse 15, Wädenswil). Include Simplified-Chinese sources I cannot reach: **Xiaohongshu (小红书)**, **Zhihu (知乎) answers**, **WeChat (微信) articles**, and Taiwanese blogs.

**Part C: KTH exchange reports for ETH.** KTH publishes student exchange reports as PDFs at `kth.se/polopoly_fs/...` (e.g. `CH_ETH_TCSCM_Yang_HT19.pdf`, `Master Till Matematik_ethz_ht23...pdf`, `Master_Engineering_Physics_ETH_Parivesh_Autumn24.pdf`, and others with "ETH" in the name). Please read as many as you can and extract what they say about **housing**: which house, rent paid, layout, opinion.

**Part D: facts the providers do not publish.** For each, give the answer and where it comes from (an official page, a listing, or a resident):
1. Zurich, **livingscience** (Peter-Debye-Weg 13/15/17, Hönggerberg): monthly rent of a room.
2. Zurich, **Empa/Eawag Guesthouse Dübendorf** (Seidenstrasse 14/18/24): price for an external guest / ETH student, and whether rooms have their own bathroom and kitchen or share them.
3. Zurich, **Studenten Dahei** (Winterthur; Breitestrasse 127 / 149 / 160): which addresses are its houses today, and how many rooms each has.
4. Zurich, **WOKO deposit**: how much WOKO currently asks (exchange students reported CHF 1,000–1,400 in 2019–2022).
5. Zurich, **SSWZ Schaffhauserstrasse 560–562** (conversion, opening about 2027): planned room layout, rents, opening date.
6. Zurich, **JUWO houses** at Regensbergstrasse 164 (8050), Wiesendangerstrasse (8003), Hardturmstrasse 8 (8005), Am Stadtrand 31 (8600 Dübendorf): is each a whole JUWO house, and how many rooms?
7. Heilbronn, **bathroom and kitchen** (own or shared, and by how many) for: Apartments Albrecht (Sichererstraße 18), Stay4Job (Schäfergasse 3), Rosenberg Quartier (Cäcilienstraße 10), Appartmenthaus am Käthchenhof, Landsmannschaft Rheno-Silesia house (Auf dem Bau 6).
8. Heilbronn, **monthly rents** for: THE PLAZE (Karlstraße 31), Stay4Job, Apartments Albrecht, Meine Studibude, Studentenwohnheim Lohtor, Appartmenthaus am Käthchenhof, E|1 Student Residence, and the three i Live houses (Campus Living, Urban Living, Campus Südbahnhof).
9. Heilbronn: does **Rosenberg Quartier** still let rooms to students (or is it only a hotel now)? Is **Stay4Job** student housing? The exact address of **Appartmenthaus am Käthchenhof** and of **WH|1 Wollhaus Living**.

## House names to use

Use these names in the `house` field when the account clearly matches one; otherwise write the name and street exactly as the source gives them.

- **Munich:** Garching I (Jochbergweg 1–7); Garching II (Enzianstraße 1+3); Hochschulhaus Garching (Enzianstraße 5+7); Studentenhaus DOMINO; Student Living Campus (SLC); Garching Living Center (GLC); Studentisches Wohnen im Haidpark (AWO); Heidemannstraße; Georg-Lanzenstiel-Haus; Josef-Wirth-Weg; Unity Alpha; Unity Beta; Helmut-Kamm-Haus; Spengelhof; NP3 Studentenwohnungen; My Room Active; Studentenwohnheim Schwabing (Berzeliusstraße 3); Studentenstadt Freimann; Max-Bill-Straße; Ludwigskolleg; Biedersteiner Wohnheim; Deutsche Burse; Pater-Rupert-Mayer-Heim; Felsennelkenanger; Uni Apart Zwillingstraße; Uni Apart Schleißheimer Straße; Olympisches Dorf; Marchionini-Stiftung; Apian Aparthaus; Studierendenwohnanlage Oberschleißheim; Wohnanlage Dietersheim.
- **Heilbronn:** Wohnheim Cäcilienstraße 39; Wohnheim Max-Planck-Straße 27; Gustav-Berger-Haus; i Live Campus Living; PaulA; i Live Urban Living; i Live Campus Südbahnhof; RobertA; Studentenwohnheim Lohtor; Apartments Albrecht; Stay4Job; THE PLAZE; Appartmenthaus am Käthchenhof; Mikro-Apartments Stadtsiedlung; E|1 Student Residence; PUROpartment; Rosenberg Quartier; W|27; Meine Studibude; APP one; APP two; Landsmannschaft Rheno-Silesia; Wohnraum Heilbronn; WH|1 Wollhaus Living.
- **Zurich:** any WOKO, JUWO, SSWZ or other student house (for example Bülachhof, Caesar-Ritz-Strasse, Meierwiesenstrasse 62, Freilagerstrasse 90, Bächlerstrasse 44, Alte Landstrasse 98, Student Village, livingscience, Sonneggstrasse 17, Ueberlandstrasse 17, Culmannstrasse 26, Studentenhaus Allenmoos). Give the street when the source names it.

## Rules

- **Only real sources you actually found.** Every item needs a working `url`. If you cannot find anything for a house or question, leave it out (Part A–C) or put `"answer": null` (Part D). Do not guess, do not fill gaps from general knowledge, do not invent quotes.
- **Separate first-hand accounts from facts.** `kind` is `"experience"` when a resident or student describes their own stay (including sublet ads written by a resident), and `"fact"` when the information comes from a provider, a university page, a listing agency or a news article.
- **Date** every item with the year (and month if shown) the post was written or the stay happened. If no date is visible, write `null`.
- **Language**: the language of the source (`"English"`, `"German"`, `"Traditional Chinese"`, `"Simplified Chinese"`, `"Japanese"`, …).
- `text`: your summary **in English**, at most 60 words, plain and specific (numbers, years, what was shared with how many people). Do not repeat the same post twice.
- `quote`: a short snippet in the original language (at most 25 words) copied from the source, so I can verify it.
- Reddit: give the link to the **comment or thread**, plus the subreddit and the date.

## Output format

Answer with **one JSON object only**, in a single code block, no text before or after:

```json
{
  "accounts": [
    {
      "city": "zurich | munich | heilbronn",
      "house": "name from the list above, or the name and street as the source gives them, or \"general\"",
      "kind": "experience | fact",
      "topics": ["rent_paid", "deposit", "rating", "layout", "noise", "cleanliness", "location", "caretaker", "apply_timing", "tip", "other"],
      "text": "English summary, max 60 words",
      "rent_paid": "e.g. CHF 650/month incl. utilities, or null",
      "date": "2024-05 or 2024 or null",
      "source_name": "e.g. Reddit r/ethz, KTH exchange report, Xiaohongshu, Zhihu",
      "language": "English",
      "url": "https://...",
      "quote": "original words, max 25 words"
    }
  ],
  "facts": [
    {
      "question": "D1 … D9 (the number from Part D; use D7/D8/D9 with the house name, e.g. \"D8 THE PLAZE\")",
      "answer": "the answer in English, or null if not found",
      "source_kind": "official | listing | resident | news",
      "date": "2025 or null",
      "url": "https://...",
      "quote": "original words, max 25 words"
    }
  ],
  "searched_without_result": ["short list of houses or questions where you found nothing"]
}
```
