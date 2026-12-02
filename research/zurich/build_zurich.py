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
        x = {k: d[k] for k in ("name", "short", "op", "street", "url", "ch", "chips", "how", "when", "rent", "wait", "note", "rooms") if d.get(k) is not None}
        if d.get("parts"): x["parts"] = d["parts"]
        x["other"] = d.get("facts_other") or []
    else:
        op = e["operator"].split("(")[0].strip()
        op = {"Stiftung Jugendwohnnetz JUWO": "JUWO"}.get(op, op)
        ch = "queue" if e["group"] in ("juwo", "campus") else "market"
        x = {"name": e["name"], "short": short_of(e["name"]), "op": op[:40], "street": addr, "url": e["url"], "ch": ch,
             "chips": [["check", "Details not researched yet"]],
             "how": "See the official page (details not researched yet)", "when": "Not researched yet",
             "rent": e.get("rent_hint") or "Not researched yet", "wait": "Not researched yet",
             "note": " ".join(filter(None, [e.get("eligibility"), e.get("special")]))[:400],
             "rooms": [{"kind": "unk", "note": f"{e['places']} places" if e.get("places") else ""}], "other": []}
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

# order: by area, then travel time
order = [a[0] for a in AREAS]
dorms.sort(key=lambda d: (order.index(d["area"]), d.get("campus", 999)))

offmap = [
    {"name": "JUWO flat network", "url": "https://www.juwo.ch", "note": "about 2,800 rooms in ordinary rented flats across the city; age 16–28, low income"},
    {"name": "wfs – Wohnräume für Studierende", "url": "https://wfss.ch", "note": "private; student houses and flat-shares in Zurich and the agglomeration"},
    {"name": "DACHLADE", "url": "https://www.dachlade.ch", "note": "youth housing association in Winterthur, flats in several places"},
    {"name": "Projekt Interim", "url": "https://www.projektinterim.ch", "note": "cheap temporary rooms in buildings awaiting renovation"},
    {"name": "Intermezzo", "url": "https://www.intermezzo.ch", "note": "furnished interim flat-shares"},
    {"name": "A/NTERIM", "url": "https://anterim.com", "note": "furnished rooms in interim-use buildings, 5+ months"},
    {"name": "Room Estate", "url": "https://roomestate.ch", "note": "managed co-living flats in several districts"},
    {"name": "Apartment24 / WG-Zimmer in Zürich", "url": "https://www.apartment24.ch", "note": "furnished rooms in shared flats, several towns"},
    {"name": "bavivi", "url": "https://www.bavivi.com", "note": "furnishes ordinary flats as WGs; single rooms advertised on flatfox"},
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
