# Brief: official details for Zurich student residences

You fill in the official facts for a list of student residences in/near Zurich for an interactive map aimed at a
computer-science Master's student (international, about 24-26 years old, enrolled at ETH Zurich or UZH).
The same map already exists for Munich; `munich_examples.json` in this folder shows three finished Munich entries.
Match their tone: short, factual, English, no marketing words; numbers exact as published.

Use WebSearch and WebFetch. Do NOT use any browser tools and do NOT open Google Maps (reviews are a later step).
Prefer the operator's own page for each house; use other sources only to fill gaps, and say which.
If something is not published, say so ("Not published on the website") rather than guessing.

For EACH residence in your batch return one JSON object with exactly these fields:

- id: copy from the input
- name: official name of the house (e.g. "WOKO Bülachhof", "Studentenhaus ALV")
- short: map label, at most 20 characters (e.g. "Bülachhof", "ALV", "Freilager")
- op: operator, short (e.g. "WOKO", "JUWO", "Livit", "Opus Dei (Arbor)")
- street: street and number, postcode and town (e.g. "Bülachhof 1–3, 8057 Zürich")
- url: the official page for this specific house (or the operator page if there is none)
- ch: how places are given out, one of
    "queue"  = waiting list / registration, then the operator offers you a place in turn
    "select" = you apply and the house, the flatmates or a committee choose (application rounds, interviews, WG casting)
    "market" = first come, first served / book it like a flat (commercial)
  plus "ch_why": one short sentence explaining the choice.
- chips: list of 1-2 [kind, text] pairs saying whether our student can apply.
    kind "ok" = yes, "check" = yes but a catch worth knowing, "no" = not possible.
    e.g. [["ok","Yes, ETH/UZH students"],["check","Under 30 only"]] or [["no","Women only"]]
- how: how to apply, one sentence (e.g. "Apply for a specific free room on woko.ch; the flatmates choose")
- when: when / how often (e.g. "Free rooms are posted all year; most for 1 Feb and 1 Sep")
- rent: monthly rent with what it includes and the room type, e.g. "CHF 520–790 incl. utilities · room in a WG (studios CHF 1,050)"
- wait: waiting time or competition, e.g. "No list; many applicants per room", or "Waiting list closed (website, Nov 2026)"
- note: 1-2 sentences of rules worth knowing (age limit, max stay, deposit, furnished or not, gender, internet, whether the room is let only for a limited period, house is temporary, etc.)
- rooms: list of {kind, note}. kind is one of
    "studio" (own kitchen and bath), "part" (own room + own bath, shared kitchen), "wg" (room in a flat, kitchen and bath shared in the flat),
    "room" (corridor room, shared kitchen and bath on the floor), "unk" (not confirmed).
  note: count / size / price if known, e.g. "Room in a flat for 4–6 · 14–18 m² · 180 places"
- parts: optional list of {name, note} if the residence is several buildings
- places: total number of places (integer or null)
- facts_other: list of short facts from non-official sources (student union pages, news, ZHAW/ZHdK housing guides, flatfox/wgzimmer ads by residents)
  each ending with the source in parentheses, e.g. "Residents advertised a 16 m² room for CHF 650 in 2025 (wgzimmer.ch)"
- sources: list of URLs you used

Also return one object {"id": "_general", ...} with the general rules of the operator(s) in your batch
(eligibility, how to apply, deposits, max stay), so they don't have to be repeated per house.

Write the result as a JSON array (UTF-8) to the output file named in your task, then reply with a short summary
of anything uncertain or any residence that turned out to be closed, not for students, or a duplicate.
