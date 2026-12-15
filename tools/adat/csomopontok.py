#!/usr/bin/env python3
"""Motorway exit numbers (csomópontszámok) for the map layer and Szelvény adatai, from OpenStreetMap (ODbL).

NAP has no exit numbers, so they come from the OSM `highway=motorway_junction` nodes (`ref` = the number on the
signs, `name` = the sign text). On its own this script puts only these two tables into the road data already in
index.html (no NAP download needed); build.py makes them too when it is given --jn:

  python3 tools/adat/csomopontok.py [osm/csomopontok.json] [web/index.html]
  python3 tools/adat/csomopontok.py --remove [web/index.html]      # takes the two tables out again

TURNED OFF since V1.5.3.7 (user, 2026-12-15): checked against Street View, the OSM numbers don't match the signs well
enough. The app has JN_ON = false and the road data has no jn / jnn; this script, the export and the app code are
kept for when proper data exists. To turn it back on: JN_ON = true in web/index.html, run this script, and give
build.py --jn osm/csomopontok.json on later builds.

Refreshing the OSM file (by hand, about once a year, or when new motorway sections open): on https://overpass-turbo.eu
run the query below (Futtatás), then Exportálás → Adat → "nyers adat (raw OSM data)" / JSON, and save the file as
tools/adat/osm/csomopontok.json.

  [out:json][timeout:120];
  area["ISO3166-1"="HU"][admin_level=2]->.a;
  node(area.a)[highway=motorway_junction];
  out;

Tables in roaddata:
  jnn  the exit names (sign texts), sorted
  jn   flat, per interchange: road, number, centre chainage, centre E, centre N, node count, then per exit node
       (one per carriageway, where the exit leaves it): pk, chainage, E, N, name index (-1 = no name).
       Every point is on the road line (the OSM node snapped to the nearest M road carriageway).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from geo import wgs_to_eov, project, point_at, chainage, vdist, decode, plen  # noqa: E402

MAX_D = 150        # an exit node further than this from an M road carriageway is not used (m)
GROUP_M = 3000     # exit nodes with the same number on one road within this many metres are one interchange
FIT_KM = 10        # at motorway–motorway interchanges the road whose chainage is within this many km of the number wins
REST = re.compile(r"pihen|súlymérő", re.I)   # rest areas and the axle weight station are motorway_junction nodes too


def junctions(segs, roads, path):
    """segs: dicts with r, pk, kut, pts, an, scale (the built segments); roads: road numbers by index.
    -> (jn, jnn, OSM data date)"""
    O = json.load(open(path, encoding="utf-8"))
    M = []
    for s in segs:
        if roads[s["r"]].startswith("M") and s["kut"] <= 2:
            xs, ys = [p[0] for p in s["pts"]], [p[1] for p in s["pts"]]
            M.append((s, min(xs) - MAX_D, min(ys) - MAX_D, max(xs) + MAX_D, max(ys) + MAX_D))

    def snap(x, y, cand, score=lambda d, s, v: d):
        best = None
        for s, x0, y0, x1, y1 in cand:
            if x0 <= x <= x1 and y0 <= y <= y1:
                d, al = project(s["pts"], x, y)
                if d <= MAX_D:
                    v = chainage(s["an"], s["scale"], al)
                    k = score(d, s, v)
                    if best is None or k < best[0]:
                        best = (k, s, al, v)
        if not best:
            return None
        _, s, al, v = best
        px, py = point_at(s["pts"], al)
        return dict(r=s["r"], pk=s["pk"], v=v, E=round(px), N=round(py))

    nodes = []
    for e in sorted(O["elements"], key=lambda e: e["id"]):
        t = e.get("tags", {})
        if e.get("type") != "node" or t.get("highway") != "motorway_junction":
            continue
        name = re.sub(r"\s+", " ", t.get("name", "")).strip()
        nums = [int(x) for x in re.split(r"[;,/]", t.get("ref", "")) if x.strip().isdigit() and int(x) > 0]
        if not nums or REST.search(name):
            continue
        ref = nums[0]               # "69;70": the first number
        x, y = wgs_to_eov(e["lat"], e["lon"])
        n = snap(x, y, M, lambda d, s, v: d + (0 if abs(v / 10000 - ref) <= FIT_KM else 1000))
        if n:
            n.update(ref=ref, name=name)
            nodes.append(n)
    nodes.sort(key=lambda n: (n["r"], n["v"], n["pk"], n["E"], n["N"]))
    groups = []
    for n in nodes:
        g = next((g for g in reversed(groups) if g["r"] == n["r"] and g["ref"] == n["ref"]
                  and abs(vdist(g["n"][-1]["v"], n["v"])) < GROUP_M), None)
        if g:
            g["n"].append(n)
        else:
            groups.append(dict(r=n["r"], ref=n["ref"], n=[n]))
    names = sorted({n["name"] for n in nodes if n["name"]})
    ni = {x: k for k, x in enumerate(names)}
    jn = []
    for g in groups:
        # the interchange centre: the middle of its exit nodes, on the road (jobb / osztatlan pálya first)
        cx = sum(n["E"] for n in g["n"]) / len(g["n"])
        cy = sum(n["N"] for n in g["n"]) / len(g["n"])
        own = [c for c in M if c[0]["r"] == g["r"]]
        c = snap(cx, cy, [x for x in own if x[0]["pk"] != 2]) or snap(cx, cy, own) or g["n"][0]
        jn += [g["r"], g["ref"], c["v"], c["E"], c["N"], len(g["n"])]
        for n in g["n"]:
            jn += [n["pk"], n["v"], n["E"], n["N"], ni.get(n["name"], -1)]
    return jn, names, O.get("osm3s", {}).get("timestamp_osm_base", "")[:10]


def segs_of(D):
    """the segments of a built roaddata (as build.py has them before writing)"""
    out = []
    for s in D["segs"]:
        pts = decode(s[9])
        out.append(dict(r=s[0], pk=s[1], kut=s[2], scale=s[6], an=s[7], pts=pts, L=plen(pts)))
    return out


def put(D, jn, jnn, date):
    """jn / jnn into roaddata, before meta (the order build.py writes)"""
    meta = D.pop("meta", None)
    D.pop("jn", None)
    D.pop("jnn", None)
    D["jn"], D["jnn"] = jn, jnn
    if meta is not None:
        meta["osm_jn"] = date
        D["meta"] = meta


def main():
    args = [a for a in sys.argv[1:] if a != "--remove"]
    remove = len(args) < len(sys.argv) - 1
    if remove:
        path, html = None, args[0] if args else os.path.join(HERE, "..", "..", "web", "index.html")
    else:
        path = args[0] if args else os.path.join(HERE, "osm", "csomopontok.json")
        html = args[1] if len(args) > 1 else os.path.join(HERE, "..", "..", "web", "index.html")
    tag = '<script type="application/json" id="roaddata">'
    s = open(html, encoding="utf-8", newline="").read()
    i = s.index(tag) + len(tag)
    j = s.index("</script>", i)
    D = json.loads(s[i:j])
    if remove:
        jn, jnn = [], []
        D.pop("jn", None)
        D.pop("jnn", None)
        D.get("meta", {}).pop("osm_jn", None)
    else:
        roads = [r.split("|")[0] for r in D["roads"]]
        jn, jnn, date = junctions(segs_of(D), roads, path)
        put(D, jn, jnn, date)
    js = json.dumps(D, ensure_ascii=False, separators=(",", ":"))
    tmp = html + ".tmp"
    open(tmp, "w", encoding="utf-8", newline="").write(s[:i] + js + s[j:])
    os.replace(tmp, html)
    k = n = 0
    while k < len(jn):
        n += 1
        k += 6 + jn[k + 5] * 5
    print("exit numbers removed from the road data" if remove else
          f"exit numbers: {n} interchanges, {(len(jn) - 6 * n) // 5} exit nodes, {len(jnn)} names (OSM {date})")


if __name__ == "__main__":
    main()
