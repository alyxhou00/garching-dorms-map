"""Merge details.json, transit.json and google.json (when present) into data/heilbronn.json. Rerunnable."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "data", "heilbronn.json")
L = lambda f: json.load(open(os.path.join(HERE, f), encoding="utf-8")) if os.path.exists(os.path.join(HERE, f)) else None

details = L("details.json")
transit = L("transit.json") or {}
google = {g["id"]: g for g in (L("google.json") or [])}

DROP = {"pension-heilbronn"}  # a guesthouse, not student housing
CHIP_TEXT = {  # shorter wording for the chips
    "Yes, TUM Campus Heilbronn students (STW Heidelberg handles social services for the campus)": "Yes, TUM Heilbronn students",
    "Yes, open to students of all Heilbronn institutions": "Yes, all Heilbronn students",
    "Yes, any Heilbronn institution": "Yes, all Heilbronn students",
    "Yes in 2024 slide deck": "Yes (TUM list, 2024)",
}
SHARE = {"private": "own", "Private": "own"}
AREAS = [
    {"id": "center", "label": "Centre & Bildungscampus", "style": "solid", "legend": "Solid · centre, walk or short ride to campus", "town": "Heilbronn"},
    {"id": "city", "label": "Rest of Heilbronn", "style": "dashed", "legend": "Dashed · elsewhere in Heilbronn (Sontheim, Böckingen, Neckargartach)", "town": "Heilbronn"},
    {"id": "towns", "label": "Towns next to Heilbronn", "style": "dotted", "legend": "Dotted · towns next to Heilbronn (Weinsberg)", "town": "Weinsberg"},
    {"id": "anywhere", "label": "No fixed address", "style": "none", "legend": "No fixed address · in the list, not on the map", "town": ""},
]

# Best time to apply for moving in on 1 Oct 2027 (TUM winter semester 2027/28). Key: dorm id prefix or operator.
STW = ("2027-01-15", "From January 2027 (applications up to 9 months ahead); places are allocated from 15 July. Apply as early as you can")
PRIVATE = ("2027-06-01", "Estimate: as soon as you are admitted, at the latest in August 2027 (TUM: private dorm places are rare; start two months before the semester)")
APPLY = {
    "Studierendenwerk Heidelberg": STW,
    "i Live": ("2027-03-01", "From March 2027, when the website takes requests for the next term"),
    "Böhringer Creativbau": ("2027-03-01", "Estimate: spring 2027; ask for an apartment whose 'occupied until' date is before October"),
    "lohtor": ("2027-05-01", "Estimate: spring–summer 2027 (winter contracts run from 1 Sep)"),
    "wh1-wollhaus-living": ("2027-08-15", "Any time (1- or 6-month stays); useful as a stopgap while searching"),
    "wohnraum-heilbronn": ("2027-08-01", "Estimate: August–September 2027 (WG rooms let as they come free)"),
    "rheno-silesia": ("2027-06-01", "Ask the fraternity (men only, membership expected)"),
}
def apply_of(e):
    a = APPLY.get(e["id"]) or APPLY.get(e["op"]) or PRIVATE
    return {"date": a[0], "text": a[1]}

dorms = []
for e in details:
    if e.get("id") == "_general" or e.get("offmap") or e["id"] in DROP:
        continue
    x = {k: e[k] for k in ("name", "short", "op", "street", "url", "ch", "how", "when", "rent", "wait", "area", "lng", "lat") if e.get(k) is not None}
    if e.get("noaddr"):  # houses not published: in the list, no marker
        x["offmap"] = True
    if e.get("note"): x["desc"] = e["note"]
    x["chips"] = [[k, CHIP_TEXT.get(t, t)] for k, t in e.get("chips", [])]
    x["rooms"] = [{**{k: v for k, v in r.items() if v is not None}, **({"bath": SHARE.get(r["bath"], r["bath"])} if r.get("bath") else {}),
                   **({"kitchen": SHARE.get(r["kitchen"], r["kitchen"])} if r.get("kitchen") else {})} for r in e.get("rooms", [])]
    if e.get("parts"):
        x["parts"] = e["parts"]
    x["facts"] = e.get("facts_other") or []  # official facts; first-hand experiences come from comments.json
    x["other"] = []
    x["apply"] = apply_of(e)
    g = google.get(e["id"])
    if g and g.get("rating"):
        x["rating"], x["rev"] = g["rating"], g.get("rev") or {"good": [], "bad": [], "basis": "no written reviews."}
        cap = lambda t: t[:1].upper() + t[1:]
        x["rev"] = {**x["rev"], "good": [cap(t) for t in x["rev"].get("good", [])], "bad": [cap(t) for t in x["rev"].get("bad", [])]}
    else:
        x["rating"], x["rev"] = "Not looked up yet", {"good": [], "bad": [], "basis": "not looked up yet (see TODO.md)."}
    t = transit.get(e["id"])
    if t:
        x["conn"] = {"station": "TUM Campus Heilbronn", "door": t["conn"]["door"], "steps": t["conn"]["steps"]}
        x["campus"] = t["conn"]["door"]
        x["also"] = t.get("also", [])
    dorms.append(x)


def newest_year(text):
    years = [int(y) for y in re.findall(r"(?:19|20)\d\d", text)]
    return max(years) if years else 0

# "Elsewhere" order: accounts about this house first, then ones about the whole operator; each newest first
for field, val, text in sorted((L("comments.json") or {}).get("items", []), key=lambda it: (it[0] == "op", -newest_year(it[2]))):
    for d in dorms:
        if d.get(field, "").startswith(val) and text not in d["other"]:
            d["other"].append(text)

dorms.sort(key=lambda d: (d.get("offmap", False), d["apply"]["date"], d.get("campus", 999)))

offmap = [{"name": o["name"], "url": o["url"], "note": re.sub(r"\s+", " ", o.get("note", ""))[:160]} for o in details if o.get("offmap")]
pad = .008
lngs, lats = [d["lng"] for d in dorms if not d.get("offmap")], [d["lat"] for d in dorms if not d.get("offmap")]
city = {
    "title": "Student dorms in Heilbronn",
    "description": "student dorms in Heilbronn, with travel times to TUM Campus Heilbronn",
    "view": [[round(min(lngs) - pad, 4), round(min(lats) - pad, 4)], [round(max(lngs) + pad, 4), round(max(lats) + pad, 4)]],
    "campus": "TUM Campus Heilbronn (Bildungscampus 2)",
    "transitSource": "EFA-BW timetable (HNV), Monday about 8:00",
    "reviewsRead": "Dec 2026",
    "hub": {"name": "TUM Campus", "badge": "TUM", "color": "#3070b3", "section": "Getting to TUM Campus Heilbronn", "legend": "TUM Campus Heilbronn sites"},
    "stops": [["TUM Bildungscampus", 9.21756, 49.14669, "TUM", True], ["TUM Etzelstraße", 9.21672, 49.15414, "TUM", True]],
    "offmap": offmap,
}
data = {
    "city": city,
    "areas": AREAS,
    "channels": {
        "queue": {"legend": "Waiting list · Studierendenwerk Heidelberg"},
        "select": {"legend": "The flat or house chooses"},
        "market": {"legend": "First come, first served · private apartments"},
    },
    "templates": {},
    "dorms": dorms,
}
json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(dorms), "dorms;", sum("conn" in d for d in dorms), "with transit;", len(offmap), "off the map")
