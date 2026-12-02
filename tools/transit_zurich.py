"""Door-to-door public transport times for the Zurich dorms, from the search.ch timetable API.

For every dorm in data/zurich.json this asks for connections leaving between about 7:30 and 8:15
on a Monday in the semester, keeps the fastest one to ETH Zentrum (CAB) and writes `conn` and
`campus`; it also writes `also` with the fastest times to ETH Hönggerberg and UZH Informatik (BIN).

    python tools/transit_zurich.py            # all dorms
    python tools/transit_zurich.py WOKO-xyz   # only dorms whose `short` contains this text

API docs: https://timetable.search.ch/api/help (free, no key; be gentle).
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "zurich.json"
DATE, TIME = "12/07/2026", "07:30"  # Monday 7 Dec 2026, autumn semester
MAIN = ("ETH Zentrum", "Universitätstrasse 6, 8092 Zürich")
ALSO = [("ETH Hönggerberg", "Stefano-Franscini-Platz 5, 8093 Zürich"),
        ("UZH Informatik (Oerlikon)", "Binzmühlestrasse 14, 8050 Zürich")]
KIND = {"tram": "tram", "bus": "bus", "express_bus": "bus", "night_bus": "bus", "strain": "s",
        "train": "train", "funicular": "funi", "cablecar": "funi", "ship": "boat"}


def query(frm, to):
    p = {"from": frm, "to": to, "date": DATE, "time": TIME, "num": 6}
    url = "https://timetable.search.ch/api/route.json?" + urllib.parse.urlencode(p)
    req = urllib.request.Request(url, headers={"User-Agent": "student-dorms-map/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # network hiccup: wait and retry
            if attempt == 2:
                raise
            time.sleep(3)


def t(s):
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S")


def best(data):
    """Fastest connection that leaves the door between 7:30 and 8:15."""
    cs = [c for c in data.get("connections", []) if "07:30" <= c["departure"][11:16] <= "08:15"]
    return min(cs, key=lambda c: c["duration"]) if cs else None


def place(name):
    return name.replace("Zürich, ", "").split(" @")[0]


def steps(c, dest_label):
    out = []
    legs = [l for l in c["legs"] if "exit" in l]
    for i, l in enumerate(legs):
        mins = max(1, round((t(l["exit"]["arrival"]) - t(l["departure"])).total_seconds() / 60))
        if l["type"] == "walk":
            if l["exit"]["arrival"] == l["departure"]:
                continue
            last = i == len(legs) - 1
            to = dest_label if last else place(l["exit"]["name"])
            out.append({"kind": "walk", "text": f"to {to}" if last else f"to the stop {to}", "time": f"{mins} min"})
        else:
            kind = KIND.get(l["type"], "train")
            line = l.get("line") or l.get("*G", "") + l.get("*L", "")
            step = {"kind": kind, "line": line, "text": f"{place(l['name'])} → {place(l['exit']['name'])}", "time": f"{mins} min"}
            if l.get("bgcolor"):
                step["color"] = "#" + l["bgcolor"]
            out.append(step)
    return out


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for d in data["dorms"]:
        if only and only not in d["short"]:
            continue
        frm = f"{d['lat']},{d['lng']}"
        c = best(query(frm, MAIN[1]))
        if not c:
            print("no connection:", d["short"]); continue
        mins = round(c["duration"] / 60)
        d["conn"] = {"station": MAIN[0], "door": mins, "steps": steps(c, "CAB"), **({"alt": d["conn"]["alt"]} if d.get("conn", {}).get("alt") else {})}
        d["campus"] = mins
        also = []
        for label, addr in ALSO:
            a = best(query(frm, addr))
            if a:
                also.append({"to": label, "min": round(a["duration"] / 60)})
        d["also"] = also
        print(f"{d['short']:30} {mins:3} min  " + " | ".join(f"{s.get('line', 'walk')} {s['time']}" for s in d["conn"]["steps"]) + "  also " + str([a["min"] for a in also]))
        time.sleep(0.5)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
