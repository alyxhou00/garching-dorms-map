"""Turn b3_juwo_campus.json plus the facts read with curl (Dec 2026) into details_b3.json."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b3 = json.load(open("b3_juwo_campus.json", encoding="utf-8"))
JUWO_SRC = ["https://www.juwo.ch/de/wohnangebot/", "https://www.juwo.ch/de/faq/faq-portal.php", "https://www.juwo.ch/de/juwo-liegenschaften/"]

out = []
for e in b3:
    if e["group"] != "juwo":
        continue
    eber = "Eber" in e["name"]
    short = "Haus Eber" if eber else re.sub(r"\s*\(.*\)", "", e["name"][5:].replace("strasse", "str."))
    since = re.search(r"since (\d{4})", e.get("special") or "")
    out.append({
        "id": e["id"], "name": e["name"], "short": short[:20], "op": "JUWO", "street": e["address"],
        "url": "https://juwo.ch/de/juwo-liegenschaften/haus-eber/index.php" if eber else "https://www.juwo.ch/de/wohnangebot/",
        "ch": "queue", "ch_why": "Register in the JUWO portal; JUWO sends flat offers to your account in turn.",
        "chips": [["check", "Age 16–28, income under CHF 30,000/yr"], ["check", "Mostly whole flats: apply as a group"]],
        "how": "Create an account in the JUWO portal and upload ID or permit, proof of enrolment and a co-financing form; JUWO then emails flat offers with an online viewing (Teams)",
        "when": "Register any time; offers come only from 3 months before the wanted move-in date",
        "rent": ("≈ CHF 750 gross per place on average · unfurnished room in a WG for 3–6" if eber
                 else "≈ CHF 600 per person incl. utilities (JUWO average) · unfurnished flats and WGs"),
        "wait": "Several months until an offer (JUWO FAQ); free flats are not advertised publicly",
        "note": ("No deposit (a co-financing confirmation instead). Flats are unfurnished. JUWO rarely lets single WG rooms, "
                 "so the best chance is to register as a \"new WG\" with friends. You cannot pick the house: an offer can be any JUWO flat."),
        "rooms": ([{"kind": "wg", "note": "95 unfurnished rooms in 23 flats: 10 × 3-person, 8 × 4-person, 4 × 6-person WGs and more", "bath": None, "kitchen": "shared in the flat (3–6)"}] if eber
                  else [{"kind": "wg", "note": f"{e['places']} places in unfurnished flats", "bath": None, "kitchen": "shared in the flat"}]),
        "places": e["places"],
        "facts_other": [f"JUWO-owned since {since.group(1)} (juwo.ch)"] if since else [],
        "sources": JUWO_SRC,
    })

out += [
    {"id": "campus-student-village-eth-h-nggerberg-hwo", "name": "Student Village ETH Hönggerberg (HWO)", "short": "Student Village", "op": "Livit",
     "street": "Paul-Feyerabend-Hof 1/3/5, 8049 Zürich", "url": "https://studentvillage.ch/",
     "ch": "market", "ch_why": "Rooms are let by the property manager when free; no queue is published.",
     "chips": [["ok", "Yes, ETH students"], ["check", "All rooms let (website, Dec 2026)"]],
     "how": "Apply online on studentvillage.ch when rooms are listed as free",
     "when": "Not published; notice is 2 months to any month end, so rooms free up all year",
     "rent": "Not published by Livit; room ads (2025) show about CHF 775–985 incl. utilities (e.g. 17 m² room CHF 870 + 115) · furnished rooms and studios 12–19 m²",
     "wait": "Website says all rooms are let (Dec 2026); no waiting list shown",
     "note": "On the ETH Hönggerberg campus: three timber buildings, 497 rooms, 2 guest rooms, music rooms and a common room. Notice 2 months to the end of any month.",
     "rooms": [{"kind": "wg", "note": "Rooms 12–19 m² with a shared kitchen", "bath": None, "kitchen": "shared"},
               {"kind": "studio", "note": "Some studios", "bath": "own", "kitchen": "own"}],
     "places": 497, "facts_other": [], "sources": ["https://studentvillage.ch/"]},
    {"id": "campus-livingscience-hww-h-nggerberg", "name": "livingscience (HWW Hönggerberg)", "short": "livingscience", "op": "Luzerner Pensionskasse",
     "street": "Peter-Debye-Weg 13/15/17, 8093 Zürich", "url": "https://livingscience.ch/",
     "ch": "queue", "ch_why": "Online application onto a waiting list.",
     "chips": [["ok", "Yes, ETH students"], ["no", "Waiting list closed (Dec 2026)"]],
     "how": "Online form on livingscience.ch, shown only while the waiting list is open",
     "when": "Waiting list full; the form reopens without a fixed date",
     "rent": "Not published (Dec 2026; not in room ads either) · furnished rooms, each with own bathroom",
     "wait": "Waiting lists full, no new applications (website, Dec 2026)",
     "note": "On the ETH Hönggerberg campus. 404 furnished rooms as one-room studios and rooms in 2- and 6-room WGs; every room has its own shower/WC.",
     "rooms": [{"kind": "studio", "note": "One-room studios", "bath": "own", "kitchen": "own"},
               {"kind": "part", "note": "Rooms in 2- and 6-room WGs", "bath": "own", "kitchen": "shared by 2 or 6"}],
     "places": 404, "facts_other": [], "sources": ["https://livingscience.ch/"]},
    {"id": "other-betahouse-co-living-haus-53-haus-55-57", "name": "betahouse Co-Living", "short": "betahouse", "op": "betahouse",
     "street": "Bergstrasse 53–57, 8032 Zürich", "url": "https://www.betahouse.ch/",
     "ch": "market", "ch_why": "Private co-living, booked like a flat.",
     "chips": [["ok", "Yes, students only"], ["check", "Interim use, until Aug 2027"]],
     "how": "Book through the betahouse website and its marketing team",
     "when": "Stays of one or two semesters; sold out (website, Dec 2026)",
     "rent": "CHF 999–1,299 all-inclusive · furnished rooms 10–33 m²",
     "wait": "Sold out (website, Dec 2026)",
     "note": "Fixed-term contracts that end without notice. Deposit 3 months' rent, guarantor if no own income. Shared kitchens, living rooms, garden, two roof terraces. The buildings are an interim use (stays possible until Aug 2027).",
     "rooms": [{"kind": "room", "note": "10–12 m², shared bathroom · CHF 999", "bath": "shared", "kitchen": "shared"},
               {"kind": "room", "note": "17–19 m², shared bathroom · CHF 1,099", "bath": "shared", "kitchen": "shared"},
               {"kind": "part", "note": "16 m², en-suite bathroom · CHF 1,199", "bath": "own", "kitchen": "shared"}],
     "places": 138, "facts_other": [], "sources": ["https://www.betahouse.ch/"]},
    {"id": "other-empa-eawag-guesthouse-d-bendorf", "name": "Empa/Eawag Guesthouse Dübendorf", "short": "Empa Guesthouse", "op": "Empa & Eawag",
     "street": "Seidenstrasse 14/18/24, 8600 Dübendorf", "url": "https://www.empa.ch/web/s608/guesthouses",
     "ch": "market", "ch_why": "Empa/Eawag people first, then ETH students if rooms are free.",
     "chips": [["check", "ETH students only after Empa/Eawag people"], ["check", "Max. 1 year"]],
     "how": "Booking request through Empa's guesthouse page, with proof of study",
     "when": "Any time, if rooms are free",
     "rent": "Not published online; ask gaestehaus@empa.ch. ETH students pay the external price, which includes all utilities, linen, cleaning of common rooms · furnished rooms and 1.5-room flats",
     "wait": "Depends on Empa/Eawag demand",
     "note": "Priority for Empa/Eawag trainees, interns, PhDs and guests; ETH students pay the external price; stay at most 1 year. Minergie building next to the Empa/Eawag campus.",
     "rooms": [{"kind": "unk", "note": "Furnished rooms and 1.5-room apartments, 116 places", "bath": None, "kitchen": None}],
     "places": 116, "facts_other": [], "sources": ["https://www.empa.ch/web/s608/guesthouses", "https://www.empa.ch/web/s608/terms-of-stay"]},
]
json.dump(out, open("details_b3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "entries")
