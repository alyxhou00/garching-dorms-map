"""Door-to-door public transport times for the Heilbronn dorms, from the EFA-BW timetable (NVBW).

For every residence in research/heilbronn/details.json this asks for connections leaving the door
between 7:30 and 8:15 on a Monday in the semester and keeps the fastest one to TUM Campus Heilbronn
(Bildungscampus 2). It also records the fastest time to the TUM building at Etzelstraße 38.
Results go to research/heilbronn/transit.json; build_heilbronn.py merges them into the city file.

    python tools/transit_heilbronn.py            # all residences
    python tools/transit_heilbronn.py w27        # only ids containing this text

API: https://www.efa-bw.de/nvbw/ (EFA, rapidJSON output; free, no key; be gentle).
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

RES = Path(__file__).resolve().parent.parent / "research" / "heilbronn"
DATE = "20261207"  # Monday 7 Dec 2026, winter semester
MAIN = ("TUM Campus Heilbronn", "Bildungscampus", 9.21756, 49.14669)
ALSO = [("TUM Etzelstraße 38", 9.21672, 49.15414)]
CET = timedelta(hours=1)  # EFA answers in UTC; December is CET
# EFA product classes: 0 train, 1 S-Bahn, 2 U-Bahn, 3 Stadtbahn, 4 tram, 5 city bus, 6 regional bus, 7 coach, 10 on-demand
KIND = {0: "train", 1: "s", 2: "tram", 3: "tram", 4: "tram", 5: "bus", 6: "bus", 7: "bus", 10: "bus"}


def query(lng, lat, to_lng, to_lat):
    coord = lambda x, y: f"{x}:{y}:WGS84[dd.ddddd]"
    p = {"outputFormat": "rapidJSON", "coordOutputFormat": "WGS84[dd.ddddd]",
         "type_origin": "coord", "name_origin": coord(lng, lat), "type_destination": "coord", "name_destination": coord(to_lng, to_lat),
         "itdDate": DATE, "itdTime": "0730", "itdTripDateTimeDepArr": "dep", "calcNumberOfTrips": 6, "useRealtime": 0}
    url = "https://www.efa-bw.de/nvbw/XML_TRIP_REQUEST2?" + urllib.parse.urlencode(p)
    req = urllib.request.Request(url, headers={"User-Agent": "student-dorms-map/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception:
            if attempt == 2:
                raise
            time.sleep(3)


def t(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ") + CET


def span(j):
    legs = j["legs"]
    return t(legs[0]["origin"]["departureTimePlanned"]), t(legs[-1]["destination"]["arrivalTimePlanned"])


def best(data):
    """Fastest journey that leaves the door between 7:30 and 8:15."""
    js = [j for j in data.get("journeys", []) if "07:30" <= span(j)[0].strftime("%H:%M") <= "08:15"]
    return min(js, key=lambda j: span(j)[1] - span(j)[0]) if js else None


def minutes(a, b):
    return max(1, round((b - a).total_seconds() / 60))


def place(name):
    return name.replace("Heilbronn, ", "").replace("HN ", "").split(" (Heilbronn)")[0]


def steps(j, dest_label):
    out, legs = [], j["legs"]
    for i, l in enumerate(legs):
        dep, arr = t(l["origin"]["departureTimePlanned"]), t(l["destination"]["arrivalTimePlanned"])
        tr = l["transportation"]
        cls = tr.get("product", {}).get("class", 100)
        if cls in (99, 100, 97, 98):  # footpath
            if dep == arr:
                continue
            last = i == len(legs) - 1
            out.append({"kind": "walk", "text": f"to {dest_label}" if last else f"to the stop {place(l['destination']['name'])}", "time": f"{minutes(dep, arr)} min"})
        else:
            line = tr.get("disassembledName") or tr.get("number") or ""
            out.append({"kind": KIND.get(cls, "bus"), "line": line, "text": f"{place(l['origin']['name'])} → {place(l['destination']['name'])}", "time": f"{minutes(dep, arr)} min"})
    return out


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    res = [d for d in json.loads((RES / "details.json").read_text(encoding="utf-8")) if d.get("lat") and not d.get("offmap")]
    out_path = RES / "transit.json"
    out = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}
    for d in res:
        if only and only not in d["id"]:
            continue
        j = best(query(d["lng"], d["lat"], MAIN[2], MAIN[3]))
        if not j:
            print("no connection:", d["id"]); continue
        a, b = span(j)
        st = steps(j, MAIN[1])
        if all(s["kind"] == "walk" for s in st):  # EFA proposes walking: one step, total time
            st = [{"kind": "walk", "text": f"to {MAIN[1]}", "time": f"{minutes(a, b)} min"}]
        also = []
        for label, lng, lat in ALSO:
            x = best(query(d["lng"], d["lat"], lng, lat))
            if x:
                also.append({"to": label, "min": minutes(*span(x))})
            time.sleep(0.5)
        out[d["id"]] = {"conn": {"door": minutes(a, b), "steps": st}, "also": also}
        print(f"{d['id']:32} {minutes(a, b):3} min  " + " | ".join(f"{s.get('line', 'walk')} {s['time']}" for s in st))
        time.sleep(0.5)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
