import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
import transit_zurich as tz
import urllib.error
_q = tz.query
def slow_query(frm, to):
    for k in range(6):
        try:
            time.sleep(2.5)
            return _q(frm, to)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            print("429, waiting", 60*(k+1), flush=True); time.sleep(60*(k+1))
    raise RuntimeError("still rate limited")
tz.query = slow_query
m = json.load(open("master.json", encoding="utf-8"))
try: out = json.load(open("transit.json", encoding="utf-8"))
except Exception: out = {}
for e in m:
    if e["id"] in out or not e.get("lat"): continue
    frm = f"{e['lat']},{e['lng']}"
    try:
        c = tz.best(tz.query(frm, tz.MAIN[1]))
        r = {"door": round(c["duration"]/60), "steps": tz.steps(c, "CAB")} if c else None
        also = []
        for label, addr in tz.ALSO:
            a = tz.best(tz.query(frm, addr))
            if a: also.append({"to": label, "min": round(a["duration"]/60)})
        out[e["id"]] = {"conn": r, "also": also}
        print(e["id"], r and r["door"], [x["min"] for x in also], flush=True)
    except Exception as ex:
        print("ERR", e["id"], ex, flush=True)
    json.dump(out, open("transit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    time.sleep(0.3)
