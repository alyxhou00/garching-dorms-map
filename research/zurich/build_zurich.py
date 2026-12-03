"""Merge master list + details + Google + transit into data/zurich.json (rerunnable)."""
import json, re, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "zurich.json")
L = lambda f: json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []

master = L("master.json")
details = {d["id"]: d for f in sorted(glob.glob("details_b*.json")) for d in L(f) if d.get("id") != "_general"}
google = {g["id"]: g for f in sorted(glob.glob("google_g?.json")) for g in L(f)}
transit = L("transit.json") or {}
city = L(OUT)["city"]

DROP = {"coliving-tomodomo-domo-central", "coliving-bavivi-z-rich"}
AREAS = [
    ("zentrum", "Zentrum & university quarter", "solid", "Solid · near ETH/UZH Zentrum", "8001 8006 8032 8044 8092 8008"),
    ("north", "Oerlikon & the north", "dashed", "Dashed · elsewhere in the city of Zurich", "8037 8050 8051 8052 8057 8046"),
    ("hongg", "Hönggerberg & Höngg", "dashed", "Dashed · elsewhere in the city of Zurich", "8049 8093"),
    ("west", "Kreis 4/5, Altstetten & the west", "dashed", "Dashed · elsewhere in the city of Zurich", "8003 8004 8005 8047 8048 8055 8064"),
    ("south", "Enge, Wiedikon, Wollishofen & Witikon", "dashed", "Dashed · elsewhere in the city of Zurich", "8002 8038 8041 8045 8053"),
    ("towns", "Towns next to Zurich", "double", "Double · towns next to Zurich", "8702 8600 8953 8302 8152"),
    ("winterthur", "Winterthur", "dotted", "Dotted · further out, by S-Bahn", "8400 8404 8406 8408 8483"),
    ("lake", "Wädenswil & Rapperswil", "dotted", "Dotted · further out, by S-Bahn", "8820 8645 8640"),
    ("baden", "Baden", "dotted", "Dotted · further out, by S-Bahn", "5400"),
    ("zug", "Zug & Rotkreuz", "dotted", "Dotted · further out, by S-Bahn", "6300 6343 6330 6340"),
]
def area_of(addr):
    for aid, *_, pcs in AREAS:
        if any(re.search(rf"\b{p}\b", addr) for p in pcs.split()):
            return aid
    return "north" if "Oerlikon" in addr else "zentrum"

def short_of(name):
    s = re.sub(r"^(WOKO|JUWO|SSWZ|Ref\.|Reformiertes?) ", "", name)
    s = s.replace("strasse", "str.").replace("Strasse", "Str.")
    return re.sub(r"\s*\(.*\)", "", s)[:20].strip()

dorms, shorts = [], set()
for e in master:
    if e["id"] in DROP:
        continue
    d, g, t = details.get(e["id"]), google.get(e["id"]), transit.get(e["id"])
    addr = (d or {}).get("street") or e["address"]
    x = {}
    if d:
        x = {k: d[k] for k in ("name", "short", "op", "street", "url", "ch", "chips", "how", "when", "rent", "wait", "rooms") if d.get(k) is not None}
        if d.get("note"): x["desc"] = d["note"]
        if d.get("parts"): x["parts"] = d["parts"]
        # facts_other in the detail files are official facts (provider pages, ZHdK/ZHAW lists, press, ads);
        # first-hand experiences come only from comments.json and go to "other"
        x["facts"] = d.get("facts_other") or []
        x["other"] = []
    else:
        op = e["operator"].split("(")[0].strip()
        op = {"Stiftung Jugendwohnnetz JUWO": "JUWO"}.get(op, op)
        ch = "queue" if e["group"] in ("juwo", "campus") else "market"
        x = {"name": e["name"], "short": short_of(e["name"]), "op": op[:40], "street": addr, "url": e["url"], "ch": ch,
             "chips": [["check", "Details not researched yet"]],
             "how": "See the official page (details not researched yet)", "when": "Not researched yet",
             "rent": e.get("rent_hint") or "Not researched yet", "wait": "Not researched yet",
             "desc": " ".join(filter(None, [e.get("eligibility"), e.get("special")]))[:400],
             "rooms": [{"kind": "unk", "note": f"{e['places']} places" if e.get("places") else ""}], "facts": [], "other": []}
    x["area"] = area_of(addr)
    x["lng"], x["lat"] = e["lng"], e["lat"]
    if e.get("approx"):
        x["chips"] = x["chips"][:1] + [["check", "Address not published; marker is approximate"]]
    # Google
    if g and g.get("rating") and g["rating"] != "not checked":
        x["rating"] = g["rating"]
        x["rev"] = g.get("rev") or {"good": [], "bad": [], "basis": "no listing for the house itself, so no reviews."}
    else:
        x["rating"] = "Not looked up yet"
        x["rev"] = {"good": [], "bad": [], "basis": "not looked up yet (see TODO.md)."}
    x["rev"].setdefault("good", []); x["rev"].setdefault("bad", []); x["rev"].setdefault("basis", "")
    x["rev"] = {**x["rev"], "good": [t[:1].upper() + t[1:] for t in x["rev"]["good"]], "bad": [t[:1].upper() + t[1:] for t in x["rev"]["bad"]]}
    # transit
    if t and t.get("conn"):
        steps = [dict(s, time=s["time"].replace("0 min", "1 min") if s["time"] == "0 min" else s["time"]) for s in t["conn"]["steps"]]
        x["conn"] = {"station": "ETH Zentrum", "door": t["conn"]["door"], "steps": steps}
        x["campus"] = t["conn"]["door"]
        x["also"] = t.get("also", [])
    # unique short label
    s = x["short"]; n = 2
    while x["short"] in shorts:
        x["short"] = f"{s} {n}"; n += 1
    shorts.add(x["short"])
    dorms.append(x)

# Best time to apply for moving in on 1 Sep 2027 (ETH admission end of March 2027, semester start
# 20 Sep 2027). Providers without fixed dates get an estimate. Checked in order; first match wins.
APPLY = [
    # (match on name, match on operator, date, text)
    ("Allenmoos", None, "2027-02-15", "From 15 Feb 2027, when applications for Sept 2027 open"),
    (None, "Opus Dei", "2027-03-01", "Estimate: spring 2027, as early as possible (semester starts 1 Sep)"),
    (None, "HSLU", "2027-12-31", "Not for ETH students: HSLU books these rooms for its own students"),
    (None, "JUWO", "2027-03-31", "Register right after admission (end of March); offers come from June for 1 Sep"),
    (None, "ALV", "2027-03-31", "Join the waiting list right after admission (end of March)"),
    (None, "Luzerner Pensionskasse", "2027-03-31", "Right after admission (end of March), if the waiting list has reopened"),
    (None, "Livit", "2027-03-31", "Ask right after admission; rooms for 1 Sep free up from June (2 months' notice)"),
    (None, "Hillel", "2027-03-31", "Ask right after admission; usually full"),
    ("Hillel", None, "2027-03-31", "Ask right after admission; usually full"),
    (None, "Alumni-Stiftung", "2027-03-31", "Window opens in March; deadline 15 May 2027"),
    (None, "PH Zug", "2027-03-31", "Right after admission (end of March): rooms go in order of binding registration; PH Zug students first"),
    (None, "OST", "2027-04-01", "With the OST exchange application (OST students only)"),
    (None, "Josefverein", "2027-04-01", "April 2027 (registration for the autumn semester)"),
    (None, "St-Justin", "2027-04-15", "15 Apr – 15 May 2027"),
    (None, "Stiftung Ref.", "2027-05-01", "May 2027 (application period for the autumn semester)"),
    (None, "PRO FILIA", "2027-05-15", "Estimate: May–June 2027 (no dates published)"),
    (None, "Wintimmo", "2027-06-01", "About June 2027: contracts end only on 31 Aug with 3 months' notice"),
    (None, "Rotary", "2027-06-01", "From June 2027 (requests for the winter semester)"),
    (None, "WOKO", "2027-06-15", "Mid-June to about 21 July 2027: rooms for 1 Sep are posted in summer; the proposal is due 6 weeks before move-in"),
    (None, "SSWZ", "2027-06-15", "Like WOKO, mid-June to July 2027, if the house is finished"),
    (None, "Titania", "2027-06-15", "Estimate: June–July 2027, when a flat comes free"),
    ("Turicerhaus", None, "2027-06-15", "Estimate: ask the house head in spring; rooms come free for the autumn semester"),
    (None, "Danho", "2027-07-01", "Estimate: July–August 2027 (rooms let as they come free)"),
    (None, "Private", "2027-07-01", "Estimate: July–August 2027 (1–3 months' notice)"),
    (None, "Rudolf Scherrer", "2027-07-01", "Estimate: July–August 2027 (rooms let as they come free)"),
    (None, "Empa", "2027-07-15", "Estimate: July–August 2027, if Empa/Eawag leave rooms free"),
    (None, "City Pop", "2027-08-01", "August 2027, as a fallback (bookable any time)"),
    (None, "TomoDomo", "2027-08-01", "August 2027, as a fallback (move-in often immediate)"),
    (None, "THE FLAG", "2027-08-01", "August 2027, as a fallback (bookable any time)"),
    (None, "betahouse", "2027-08-31", "Interim use ends Aug 2027, so probably not available for Sept 2027"),
]
def apply_of(d):
    for name, op, date, text in APPLY:
        if (name and name in d["name"]) or (op and op in d["op"]):
            return {"date": date, "text": text}
    return {"date": "2027-12-31", "text": "No estimate yet"}

COMMENTS = L("comments.json") or {}

def newest_year(text):
    years = [int(y) for y in re.findall(r"(?:19|20)\d\d", text)]
    return max(years) if years else 0

# "Elsewhere" order: accounts about this house first, then ones about the whole operator; each newest first
for field, val, text in sorted(COMMENTS.get("items", []), key=lambda it: (it[0] == "op", -newest_year(it[2]))):
    for d in dorms:
        if d.get(field, "").startswith(val) and text not in d["other"]:
            d["other"].append(text)

ROOM_SHARING = {k: v for k, v in (L("sharing_rooms.json") or {}).items() if not k.startswith("_")}
SHARING = {k: v for k, v in L("sharing.json").items() if not k.startswith("_")}
for d in dorms:
    d["apply"] = apply_of(d)
    share = next((v for k, v in SHARING.items() if d["street"].startswith(k)), None)
    for r in d["rooms"] if share else []:
        if r.get("kind") == "studio" and "own" not in share:
            continue
        for key, val in zip(("bath", "kitchen"), share):
            if val and not r.get(key):
                r[key] = val
    for r, (b, k) in zip(d["rooms"], ROOM_SHARING.get(d["name"], [])):
        if b and not r.get("bath"): r["bath"] = b
        if k and not r.get("kitchen"): r["kitchen"] = k
    for r in d["rooms"]:  # drop empty values left by the detail files
        for key in ("bath", "kitchen"):
            if not r.get(key):
                r.pop(key, None)

# order: earliest application window first, then provider, then travel time (sets the pager)
dorms.sort(key=lambda d: (d["apply"]["date"], d["op"], d.get("campus", 999)))

offmap = [
    {"name": "JUWO flat network", "url": "https://www.juwo.ch", "note": "about 2,800 rooms in ordinary rented flats across the city; age 16–28, low income"},
    {"name": "wfs – Wohnräume für Studierende", "url": "https://wfss.ch", "note": "private, since 2005; flats and rooms in Zurich and the agglomeration for students and PhDs; bed, desk and linen on request; rents not published"},
    {"name": "DACHLADE", "url": "https://www.dachlade.ch", "note": "youth housing association in Winterthur; age 18–26 in training or study, income up to CHF 30,000/year; rooms about CHF 530–690 incl. CHF 90 service fee; apply online; 3 months' notice (Dec 2026)"},
    {"name": "Wohnen für Hilfe (Pro Senectute Kanton Zürich)", "url": "https://pszh.ch", "note": "a room in an older person's home in the canton; no rent, help around the house agreed instead; student questionnaire, then personal matching; contact wfh@pszh.ch"},
    {"name": "Student flats in the city's care centres", "url": "https://www.stadt-zuerich.ch/gesundheitszentren/de/wohnen-im-alter.html", "note": "Gesundheitszentren für das Alter; e.g. Rebwies: 3-person WG, CHF 700 each, paid as neighbourly help; ask on +41 44 412 11 55 or at the houses"},
    {"name": "Projekt Interim", "url": "https://www.projektinterim.ch", "note": "cheap temporary flats in buildings awaiting renovation, with fixed end dates (listings ran to spring 2027 in Dec 2026); online request form"},
    {"name": "Intermezzo", "url": "https://www.intermezzo.ch", "note": "furnished interim flat-shares"},
    {"name": "A/NTERIM", "url": "https://anterim.com", "note": "furnished rooms, studios and flat-shares in interim-use buildings, 5+ months; from about CHF 800–1,350/month; booked online (Dec 2026)"},
    {"name": "Room Estate", "url": "https://roomestate.ch", "note": "managed co-living flats in several districts"},
    {"name": "Apartment24 / WG-Zimmer in Zürich", "url": "https://www.apartment24.ch", "note": "furnished rooms in shared flats, several towns; no debt extract or salary proof needed, address registration possible; a Zurich room listed at CHF 1,200/month (Dec 2026)"},
    {"name": "bavivi", "url": "https://www.bavivi.com", "note": "furnishes ordinary flats as WGs on flexible leases; single rooms advertised on flatfox; its own example: CHF 1,500 + CHF 100 utilities"},
    {"name": "ariv Apartments (Cham, Zug)", "url": "https://www.ariv.ch", "note": "boutique serviced rooms by Lake Zug with co-working, gym and shared kitchen; one night to a few months, booked online; hotel prices"},
    {"name": "Blueground", "url": "https://www.theblueground.com", "note": "furnished apartments, not student-priced"},
    {"name": "VISIONAPARTMENTS", "url": "https://www.visionapartments.com", "note": "serviced apartments, not student-priced"},
    {"name": "LivingTown", "url": "https://livingtown.ch", "note": "serviced micro-lofts, about CHF 3,000+/month"},
]
city["offmap"] = offmap
city["view"] = [[8.44, 47.33], [8.62, 47.43]]
data = {
    "city": city,
    "areas": [{"id": a, "label": l, "style": s, "legend": lg, "town": "Zürich"} for a, l, s, lg, _ in AREAS],
    "channels": {
        "queue": {"legend": "Waiting list or offers in turn · JUWO, campus"},
        "select": {"legend": "The flat or house chooses · WOKO, foundations"},
        "market": {"legend": "First come, first served · private, co-living"},
    },
    "templates": {},
    "dorms": dorms,
}
json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(dorms), "dorms;", sum(1 for d in dorms if "conn" in d), "with transit;", sum(1 for d in dorms if d["rating"] != "Not looked up yet"), "with Google;", sum(1 for d in dorms if d["how"].startswith("See the official")), "placeholders")
