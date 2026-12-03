"""Check and tidy the city data files.

    python tools/check_data.py          # check every city in data/cities.json
    python tools/check_data.py --fix    # also rewrite the files in one consistent format

Checks that every dorm has the fields the page needs, that area, channel, template, room and
transit-step ids exist, that optional fields (room sharing, apply estimate) are well formed,
and that coordinates lie within 50 km of the city. The format is two-space JSON
with short arrays of plain values (coordinates, chips) kept on one line.
"""
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["short", "name", "area", "ch", "op", "street", "lng", "lat", "rating", "rent", "wait", "rooms", "rev", "url"]
MAX_KM = 50  # a dorm further than this from the city view is probably a typo
ROOM_KINDS = {"studio", "part", "wg", "room", "unk"}
ROOM_KEYS = {"kind", "note", "bath", "kitchen"}  # bath / kitchen: who shares them, e.g. "own", "shared by 4"
STEP_KINDS = {"walk", "bus", "tram", "s", "train", "funi", "boat", "u2", "u3", "u6", "ubahn"}


def dumps(obj):
    s = json.dumps(obj, ensure_ascii=False, indent=2)
    # put arrays that only hold numbers / short strings on one line
    def flat(m):
        items = [x.strip() for x in m.group(1).split(",\n")]
        one = "[" + ", ".join(items) + "]"
        return one if len(one) <= 100 else m.group(0)
    return re.sub(r"\[\n\s*((?:(?:-?[\d.]+|\"[^\"\n]{0,80}\"|true|false|null),\n\s*)*(?:-?[\d.]+|\"[^\"\n]{0,80}\"|true|false|null))\n\s*\]", flat, s) + "\n"


def check(cid, data):
    errs = []
    city = data.get("city", {})
    for k in ["title", "view", "campus", "transitSource", "reviewsRead", "hub"]:
        if k not in city:
            errs.append(f"city: missing {k}")
    (w, s), (e, n) = city.get("view", [[0, 0], [0, 0]])
    clng, clat = (w + e) / 2, (s + n) / 2
    areas = {a["id"] for a in data.get("areas", [])}
    chans = set(data.get("channels", {}))
    temps = set(data.get("templates", {}))
    shorts = set()
    for i, d in enumerate(data.get("dorms", [])):
        tag = f"{cid} #{i} {d.get('short', '?')}"
        for k in REQUIRED:
            if k not in d and not (d.get("offmap") and k in ("lng", "lat")):  # offmap: no fixed address, no marker
                errs.append(f"{tag}: missing {k}")
        if not d.get("template") and not (d.get("how") and d.get("when")):
            errs.append(f"{tag}: needs how and when (or a template)")
        if d.get("short") in shorts:
            errs.append(f"{tag}: duplicate short name")
        shorts.add(d.get("short"))
        if d.get("area") not in areas:
            errs.append(f"{tag}: unknown area {d.get('area')}")
        if d.get("ch") not in chans:
            errs.append(f"{tag}: unknown channel {d.get('ch')}")
        if d.get("template") and d["template"] not in temps:
            errs.append(f"{tag}: unknown template {d['template']}")
        for r in d.get("rooms", []):
            if r.get("kind") not in ROOM_KINDS:
                errs.append(f"{tag}: unknown room kind {r.get('kind')}")
            if set(r) - ROOM_KEYS:
                errs.append(f"{tag}: unknown room fields {sorted(set(r) - ROOM_KEYS)}")
        ap = d.get("apply")
        if ap is not None and not (isinstance(ap, dict) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", ap.get("date", "")) and ap.get("text")):
            errs.append(f"{tag}: apply needs a YYYY-MM-DD date and a text")
        for st in (d.get("conn") or {}).get("steps", []):
            if st.get("kind") not in STEP_KINDS:
                errs.append(f"{tag}: unknown step kind {st.get('kind')}")
        rev = d.get("rev", {})
        if not all(k in rev for k in ("good", "bad", "basis")):
            errs.append(f"{tag}: rev needs good, bad and basis")
        if d.get("offmap") and "lng" in d:
            errs.append(f"{tag}: an offmap entry has no coordinates")
        lng, lat = d.get("lng", clng), d.get("lat", clat)
        km = math.hypot((lng - clng) * 111 * math.cos(math.radians(clat)), (lat - clat) * 111)
        if km > MAX_KM:
            errs.append(f"{tag}: coordinates {lat},{lng} are {km:.0f} km from the city")
        if "note" in d:
            errs.append(f"{tag}: 'note' is now called 'desc'")
        for k in ("facts", "other"):  # facts: official / provider facts; other: first-hand experiences
            if not isinstance(d.get(k, []), list) or not all(isinstance(t, str) and t for t in d.get(k, [])):
                errs.append(f"{tag}: {k} must be a list of texts")
        for c in d.get("chips", []):
            if not (isinstance(c, list) and len(c) == 2 and c[0] in ("ok", "check", "no")):
                errs.append(f"{tag}: bad chip {c}")
    return errs


def main():
    fix = "--fix" in sys.argv
    cities = json.loads((ROOT / "data" / "cities.json").read_text(encoding="utf-8"))
    bad = 0
    for c in cities:
        path = ROOT / c["file"]
        data = json.loads(path.read_text(encoding="utf-8"))
        errs = check(c["id"], data)
        for e in errs:
            print(e)
        bad += len(errs)
        print(f"{c['id']}: {len(data.get('dorms', []))} dorms, {len(errs)} problems")
        if fix:
            path.write_text(dumps(data), encoding="utf-8", newline="\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
