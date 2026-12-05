#!/usr/bin/env python3
"""Profile a dataset, measure its dimensionality, and walk the viz-pathfinder decision path.

Usage:
  python pathfind.py data.csv                    # profile + recommendation
  python pathfind.py data.csv --answer quant=part --answer time=cycle
  python pathfind.py data.csv --json             # machine-readable output
  python pathfind.py data.csv --vega             # also print a Vega-Lite spec where one applies
  python pathfind.py --start process --answer process=states   # no data: walk from a node

Reads CSV, TSV or JSON (a list of records, or {"nodes":[], "links":[]}).
Standard library only.
"""
import argparse
import csv
import json
import math
import os
import re
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
TREE_PATH = os.path.join(HERE, "..", "data", "forms.json")
ELEV = re.compile(r"^(elevation|elev|altitude|alt|height_m|depth|z)$")
PLACE = re.compile(r"^(city|place|stop|location|destination|town|site|venue|station|port|stop_name)$")
STAY = re.compile(r"^(nights|days|stay|stay_days|stay_nights|duration_days|duration)$")
EVENT = re.compile(r"^(event|events|annotation|milestone|milestones|note|notes)$")
ORDER = re.compile(r"^(order|seq|sequence|step|stop|stop_no|leg|day|no)$")

TRUTHY = {"true", "false", "yes", "no", "y", "n", "t", "f"}
LIKERT = {"strongly agree", "agree", "somewhat agree", "neutral", "neither agree nor disagree",
          "somewhat disagree", "disagree", "strongly disagree", "very satisfied", "satisfied",
          "dissatisfied", "very dissatisfied", "neither", "always", "often", "sometimes",
          "rarely", "never"}
US_STATES = {"alabama", "alaska", "arizona", "arkansas", "california", "colorado", "connecticut",
             "delaware", "florida", "georgia", "hawaii", "idaho", "illinois", "indiana", "iowa",
             "kansas", "kentucky", "louisiana", "maine", "maryland", "massachusetts", "michigan",
             "minnesota", "mississippi", "missouri", "montana", "nebraska", "nevada",
             "new hampshire", "new jersey", "new mexico", "new york", "north carolina",
             "north dakota", "ohio", "oklahoma", "oregon", "pennsylvania", "rhode island",
             "south carolina", "south dakota", "tennessee", "texas", "utah", "vermont",
             "virginia", "washington", "west virginia", "wisconsin", "wyoming"}
COUNTRIES = {"united states", "usa", "canada", "mexico", "brazil", "argentina", "chile", "peru",
             "colombia", "united kingdom", "uk", "ireland", "france", "germany", "spain",
             "portugal", "italy", "netherlands", "belgium", "switzerland", "austria", "sweden",
             "norway", "denmark", "finland", "poland", "greece", "turkey", "russia", "ukraine",
             "egypt", "nigeria", "kenya", "south africa", "ethiopia", "morocco", "india",
             "pakistan", "bangladesh", "china", "japan", "south korea", "korea", "indonesia",
             "vietnam", "thailand", "philippines", "malaysia", "singapore", "australia",
             "new zealand", "saudi arabia", "iran", "israel", "uae"}
GEO_NAMES = re.compile(r"^(country|country_?name|state|province|county|iso\d?|iso_?code|iso3|fips|zip|zipcode|postcode|postal_code|territory|nation)$")
LAT = re.compile(r"^(lat|latitude|y_coord)$")
LON = re.compile(r"^(lon|lng|long|longitude|x_coord)$")
TIME_NAME = re.compile(r"(date|time|timestamp|year|month|week|day|period|quarter|datetime|^ts$)")
START = re.compile(r"(^|_)(start|begin|from|opened)(_|$|date|time)")
END = re.compile(r"(^|_)(end|finish|to|until|due|closed)(_|$|date|time)")
SOURCE = re.compile(r"^(source|src|from|origin|sender)(_?id)?$")
TARGET = re.compile(r"^(target|tgt|dst|to|destination|dest|receiver)(_?id)?$")
PARENT = re.compile(r"^(parent|parent_?id|manager|reports_?to|ancestor)$")
PATH = re.compile(r"^(path|lineage|ancestry|hierarchy)$")
DEPS = re.compile(r"^(depends_?on|dependencies|depends|prerequisites?|predecessors?|blocked_?by|requires|after)$")
ID = re.compile(r"(^id$|_id$|^id_|uuid|^patient$|^subject$|^record$|^row$)")
DATE_FORMATS = ["%Y-%m-%d", "%Y-%m", "%Y/%m/%d", "%m/%d/%Y", "%d/%m/%Y", "%Y-%m-%dT%H:%M:%S",
                "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%b %Y", "%B %Y", "%Y-Q%q", "%d %b %Y"]


def load_tree():
    with open(TREE_PATH, encoding="utf-8") as f:
        return json.load(f)


# ---------- reading ----------

def read_records(path):
    ext = os.path.splitext(path)[1].lower()
    with open(path, encoding="utf-8-sig", newline="") as f:
        if ext == ".json":
            data = json.load(f)
            if isinstance(data, dict):
                links = data.get("links") or data.get("edges")
                if links:
                    return links
                for v in data.values():
                    if isinstance(v, list) and v and isinstance(v[0], dict):
                        return v
                return [data]
            return data
        sample = f.read(4096)
        f.seek(0)
        delim = "\t" if ext == ".tsv" or sample.count("\t") > sample.count(",") else ","
        return list(csv.DictReader(f, delimiter=delim))


# ---------- column typing ----------

def to_num(v):
    if v is None:
        return None
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v) if math.isfinite(v) else None
    s = str(v).strip().replace(",", "").replace("$", "").replace("%", "").replace("€", "").replace("£", "")
    if s == "" or s.lower() in ("na", "nan", "null", "none", "-"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def is_date(v):
    s = str(v).strip()
    if not s:
        return False
    if re.match(r"^\d{4}-Q[1-4]$", s):
        return True
    for fmt in DATE_FORMATS:
        if "%q" in fmt:
            continue
        try:
            datetime.strptime(s, fmt)
            return True
        except ValueError:
            pass
    return False


MISSING = {"", "na", "n/a", "nan", "null", "none", "-"}


def present(vals):
    return [v for v in vals if v is not None and str(v).strip().lower() not in MISSING]


def type_column(name, vals):
    lname = name.strip().lower().replace(" ", "_")
    vs = present(vals)
    n = len(vs) or 1
    lower = [str(v).strip().lower() for v in vs]
    distinct = set(lower)
    nums = [to_num(v) for v in vs]
    num_ok = sum(x is not None for x in nums) / n

    col = {"name": name, "distinct": len(distinct), "role": "cat"}
    if LAT.match(lname):
        col["role"] = "lat"
    elif LON.match(lname):
        col["role"] = "lon"
    elif SOURCE.match(lname):
        col["role"] = "source"
    elif TARGET.match(lname):
        col["role"] = "target"
    elif PLACE.match(lname) and num_ok < 0.5:
        col["role"] = "place"
    elif EVENT.match(lname) and len(vs) < len(vals):
        col["role"] = "event"
    elif PARENT.match(lname):
        col["role"] = "parent"
    elif PATH.match(lname) and sum("/" in s or ">" in s for s in lower) / n > 0.5:
        col["role"] = "path"
    elif distinct and distinct <= TRUTHY | {"0", "1"} and len(distinct) == 2 and not (distinct <= {"0", "1"} and TIME_NAME.search(lname)):
        col["role"] = "bool"
    elif TIME_NAME.search(lname) and (sum(is_date(v) for v in vs) / n > 0.8 or
                                      (num_ok > 0.9 and all(1000 <= (x or 0) <= 2200 for x in nums if x is not None))):
        col["role"] = "time"
    elif sum(bool(re.match(r"^\d{1,2}:\d{2}(:\d{2})?$", x)) for x in lower) / n > 0.9:
        col["role"] = "quant"     # a clock time (23:40): a measure, in minutes after midnight
        mins = [int(x.split(":")[0]) * 60 + int(x.split(":")[1]) for x in lower if re.match(r"^\d{1,2}:\d{2}", x)]
        col["min"], col["max"], col["sum"], col["clock"] = min(mins), max(mins), sum(mins), True
    elif num_ok > 0.9 and n > 10 and len(distinct) == n and all(x is not None and float(x).is_integer() for x in nums) and \
            (ID.search(lname) or max(nums) - min(nums) == n - 1):
        col["role"] = "id"        # a row number or numeric ID (1, 2, 3, ...), not a measure
    elif num_ok > 0.9:
        col["role"] = "quant"
        good = [x for x in nums if x is not None]
        col["min"], col["max"], col["sum"] = min(good), max(good), sum(good)
    elif sum(is_date(v) for v in vs) / n > 0.8:
        col["role"] = "time"
    elif len(distinct) == n and (n > 10 or ID.search(lname)) and (ID.search(lname) or all(re.match(r"^[a-z]{0,4}[-_]?\d+$", s) for s in lower)):
        col["role"] = "id"
    elif GEO_NAMES.match(lname) or (distinct and sum(d in US_STATES or d in COUNTRIES for d in distinct) / len(distinct) > 0.6):
        col["role"] = "region"
    elif sum(len(s) for s in lower) / n > 60:
        col["role"] = "text"
    if col["role"] == "cat" and distinct and sum(d in LIKERT for d in distinct) / len(distinct) > 0.6:
        col["likert"] = True
    return col


# ---------- profile ----------

def has_cycle(edges):
    graph = {}
    for s, t in edges:
        graph.setdefault(s, []).append(t)
    state = {}

    def visit(u):
        state[u] = 1
        for v in graph.get(u, []):
            if state.get(v) == 1 or (state.get(v) is None and visit(v)):
                return True
        state[u] = 2
        return False

    sys.setrecursionlimit(10000)
    return any(state.get(u) is None and visit(u) for u in list(graph))


def near_whole(x):
    return abs(x - 100) <= 2 or abs(x - 1) <= 0.02


def profile(records):
    if not records:
        return {"rows": 0}, []
    names = list(records[0].keys())
    cols = [type_column(n, [r.get(n) for r in records]) for n in names]
    by = lambda role: [c for c in cols if c["role"] == role]
    quant, cats, times = by("quant"), by("cat"), by("time")
    entities = bool(by("id"))     # one row per person, item or record, so categories describe rows rather than group them
    regions = by("region") + by("place")
    latlon = bool(by("lat") and by("lon"))
    src, tgt = by("source"), by("target")
    edge = bool(src and tgt)
    parent = bool(by("parent") or by("path"))

    cats_sorted = sorted(cats, key=lambda c: -c["distinct"])
    catCard = cats_sorted[0]["distinct"] if cats_sorted else 0
    cat2Card = cats_sorted[-1]["distinct"] if len(cats_sorted) >= 2 else catCard

    # whole-ness: one measure that sums to 100 / 1 overall, per group, or per time point
    sumsToWhole = False
    if len(quant) == 1:
        q = quant[0]["name"]
        groups_by = (times[0]["name"] if times else (cats_sorted[-1]["name"] if len(cats_sorted) >= 2 else None))
        if groups_by:
            totals = {}
            for r in records:
                v = to_num(r.get(q))
                if v is not None:
                    totals[str(r.get(groups_by))] = totals.get(str(r.get(groups_by)), 0) + v
            sumsToWhole = bool(totals) and all(near_whole(t) for t in totals.values())
        if not sumsToWhole:
            sumsToWhole = near_whole(quant[0]["sum"]) and len(records) > 1
        if not sumsToWhole and re.search(r"(share|pct|percent|proportion)", q.lower()) and cats:
            sumsToWhole = True
    elif len(quant) >= 2 and times:
        # wide format: each row (time point) sums to a whole
        row_sums = [sum(to_num(r.get(c["name"])) or 0 for c in quant) for r in records]
        sumsToWhole = bool(row_sums) and all(near_whole(s) for s in row_sums)

    nodes = 0
    cyclic = False
    if edge:
        pairs = [(str(r.get(src[0]["name"])), str(r.get(tgt[0]["name"]))) for r in records]
        nodes = len({p for pair in pairs for p in pair})
        cyclic = has_cycle(pairs)

    interval = len(times) >= 2 and any(START.search(c["name"].lower()) for c in times) and \
        any(END.search(c["name"].lower()) for c in times)
    # Tasks that name the tasks they wait for (a depends_on column of IDs) are a schedule too.
    ids = {str(r.get(c["name"])).strip() for c in by("id") for r in records}
    deps = [c for c in cols if DEPS.match(c["name"].strip().lower().replace(" ", "_"))]
    dependencies = bool(ids and deps and all(t in ids for c in deps for r in records
                                             for t in re.split(r"[;,| ]+", str(r.get(c["name"]) or "").strip()) if t))
    interval = interval or dependencies
    # Category columns that nest (every department sits in one division) make a hierarchy.
    nested = None
    for child in cats:
        for par in cats:
            if par is child or not (2 <= par["distinct"] and par["distinct"] * 2 <= child["distinct"] < len(records)):
                continue
            up = {}
            if all(up.setdefault(str(r.get(child["name"])), str(r.get(par["name"]))) == str(r.get(par["name"])) for r in records):
                nested = (par["name"], child["name"])
                break
        if nested:
            break
    parent = parent or bool(nested)

    qnames = [c["name"].strip().lower() for c in quant]
    xyz_cols = None
    if {"x", "y", "z"} <= set(qnames):
        xyz_cols = [quant[qnames.index(k)]["name"] for k in ("x", "y", "z")]
    elif latlon and any(ELEV.match(n) for n in qnames):
        elev = next(c["name"] for c, n in zip(quant, qnames) if ELEV.match(n))
        xyz_cols = [by("lon")[0]["name"], by("lat")[0]["name"], elev]
    gridded = False
    gx = xyz_cols[:2] if xyz_cols else ([c["name"] for c in quant[:2]] if len(quant) >= 3 else None)
    if gx:
        nx = len({str(r.get(gx[0])) for r in records})
        ny = len({str(r.get(gx[1])) for r in records})
        gridded = nx >= 4 and ny >= 4 and abs(nx * ny - len(records)) <= 0.1 * len(records)

    # data dimensionality: the variables the view must place (lat/lon or a region counts as 2)
    variables = [c["name"] for c in quant + cats + times + by("bool") + by("event")]
    if latlon:
        variables += [by("lat")[0]["name"], by("lon")[0]["name"]]
    for c in regions:
        variables += [c["name"] + " (x)", c["name"] + " (y)"]
    variables += [c["name"] for c in src + tgt + by("parent") + by("path")]
    relational = edge or parent or len(by("bool")) >= 2
    nvar = len(variables) - (1 if interval else 0)  # start + end are one interval variable
    if len(records) <= 1:
        dataDim = "0D"
    elif relational:
        dataDim = "relational"
    else:
        dataDim = ["1D", "2D", "3D"][nvar - 1] if 1 <= nvar <= 3 else "nD"

    places = by("place")
    stay = any(STAY.match(c["name"].strip().lower()) for c in quant)
    ordered = any(ORDER.match(c["name"].strip().lower()) for c in cols)
    other_quant = [c for c in quant if not STAY.match(c["name"].strip().lower()) and not ORDER.match(c["name"].strip().lower())]
    journey = bool((places or latlon) and len(records) >= 2 and not xyz_cols and
                   (stay or interval or (ordered and not other_quant) or (times and not other_quant)))
    events = bool(by("event")) and bool(times) and bool(quant)

    series = (cats_sorted[-1]["distinct"] if cats_sorted else len(quant)) if times else 0
    timePoints = times[0]["distinct"] if times else 0

    p = {
        "rows": len(records),
        "quant": len(quant),
        "entities": entities,
        "cat": len(cats),
        "time": len(times),
        "geo": len(regions) + (1 if latlon else 0),
        "latlon": latlon,
        "region": bool(by("region")),
        "edge": edge,
        "parent": parent,
        "interval": interval,
        "dependencies": dependencies,
        "nested": " > ".join(nested) if nested else False,
        "journey": journey,
        "events": events,
        "setcols": len(by("bool")),
        "catCard": catCard,
        "cat2Card": cat2Card,
        "sumsToWhole": sumsToWhole,
        "negatives": any(c.get("min", 0) < 0 for c in quant),
        "likert": any(c.get("likert") for c in cats),
        "series": series,
        "timePoints": timePoints,
        "nodes": nodes,
        "cyclic": cyclic,
        "lookup": False,
        "xyz": bool(xyz_cols),
        "gridded": gridded,
        "variables": nvar,
        "dataDim": dataDim,
    }
    for c in cols:
        c["xyz"] = xyz_cols
    return p, cols


# ---------- predicates ----------

def evaluate(expr, prof):
    prof = {k: v for k, v in prof.items() if isinstance(v, (int, float, bool))}
    py = expr.replace("&&", " and ").replace("||", " or ")
    py = re.sub(r"!(?!=)", " not ", py)
    py = re.sub(r"\btrue\b", "True", re.sub(r"\bfalse\b", "False", py))
    return bool(eval(py, {"__builtins__": {}}, dict(prof)))


# ---------- walk ----------

def walk(tree, prof, answers, start="root"):
    path, node_id, family = [], start, None
    for _ in range(40):
        node = tree["nodes"][node_id]
        chosen, how = None, None
        if node_id in answers:
            chosen = next((o for o in node["options"] if o["id"] == answers[node_id]), None)
            if chosen is None:
                raise SystemExit(f"Unknown option '{answers[node_id]}' for node '{node_id}'. "
                                 f"Options: {', '.join(o['id'] for o in node['options'])}")
            how = "answered"
        elif node["kind"] == "data":
            chosen = next((o for o in node["options"] if evaluate(o["when"], prof)), node["options"][-1])
            how = "measured"
        else:
            oid = next(o for cond, o in node["default"] if evaluate(cond, prof))
            chosen = next(o for o in node["options"] if o["id"] == oid)
            how = "default"
        family = chosen.get("family", family)
        path.append({"node": node_id, "axis": node["axis"], "question": node["q"],
                     "answer": chosen["label"], "option": chosen["id"], "how": how,
                     "others": [o["id"] for o in node["options"] if o["id"] != chosen["id"]]})
        if chosen["to"].startswith("leaf:"):
            leaf_id = chosen["to"][5:]
            leaf = dict(tree["leaves"][leaf_id], id=leaf_id)
            return path, leaf, family or leaf.get("family")
        node_id = chosen["to"]
    raise SystemExit("Decision tree did not terminate")


def specialists(tree, cols):
    tokens = set()
    for c in cols:
        n = c["name"].strip().lower().replace(" ", "_").replace("-", "_")
        tokens.add(n)
        tokens.update(t for t in re.split(r"[_\W]+", n) if t)
    hits = []
    for s in tree["specialists"]:
        matched = [w for w in s["when"] if w in tokens]
        if len(matched) >= s["need"]:
            hits.append({"form": s["form"], "domain": s["domain"], "matched": matched, "corpusCount": s["count"],
                         "leaf": s.get("leaf")})
    return hits


# ---------- encoding ----------

def encoding(leaf_id, leaf, cols):
    """Map columns to channels for the chosen form: {channel: column}."""
    by = lambda role: [c["name"] for c in cols if c["role"] == role]
    q, t = by("quant"), by("time")
    cats = sorted([c for c in cols if c["role"] in ("cat", "region")], key=lambda c: -c["distinct"])
    c1 = cats[0]["name"] if cats else None
    c2 = cats[-1]["name"] if len(cats) >= 2 else None
    xyz = next((c["xyz"] for c in cols if c.get("xyz")), None)
    r = leaf.get("render")
    e = {}
    if leaf_id in ("route-beads", "strip-map", "space-time-path", "route-flow"):
        pos = by("place") or by("region") or by("lat") + by("lon")
        stay = [n for n in q if STAY.match(n.strip().lower())]
        order = [c["name"] for c in cols if ORDER.match(c["name"].strip().lower())]
        e = {"position": ", ".join(pos), "order": order[0] if order else "row order",
             "beads" if leaf_id == "route-beads" else "duration": stay[0] if stay else (", ".join(t[:2]) or None),
             "labels": ", ".join(t[:2]) or None, "line style": next((c["name"] for c in cols if c["name"].lower() in ("mode", "transport")), None)}
        if leaf_id == "route-flow" and q:
            e["width"] = next((n for n in q if n not in stay), q[0])
    elif leaf_id == "annotated-trend":
        e = {"x": t[0] if t else None, "y": next((n for n in q), None), "annotations": (by("event") or [None])[0]}
    elif leaf_id in ("contour", "terrain", "surface", "scatter-3d") and (xyz or len(q) >= 3):
        x, y, z = xyz or q[:3]
        group = cats[-1]["name"] if cats and cats[-1]["distinct"] <= 3 else z
        e = {"x": x, "y": y, "color": z} if leaf["display_dim"] == "2D" else {"x": x, "y": y, "z": z, "color": group}
    elif r in ("bar", "hbar-topn", "diverging-bar"):
        key = t[0] if t else (c1 or "label")
        e = {"x": key, "y": q[0] if q else "count"} if t else {"y": key, "x": q[0] if q else "count"}
    elif r == "grouped-bar":
        e = {"x": c1, "xOffset": c2 or "measure", "y": q[0] if c2 else ", ".join(q[:4]), "color": c2 or "measure"}
    elif r == "heatmap":
        e = {"y": c1, "x": t[0] if t else c2, "color": q[0] if q else "count"}
    elif r in ("line", "multi-line", "emphasis-line", "stacked-area"):
        e = {"x": t[0] if t else None, "y": q[0] if q else None}
        if cats:
            e["color"] = cats[-1]["name"]
        elif len(q) > 1:
            e["y"], e["color"] = ", ".join(q), "measure (fold)"
    elif r == "scatter":
        e = {"x": q[0] if q else None, "y": q[1] if len(q) > 1 else None}
        if leaf_id == "bubble" and len(q) > 2:
            e["size"] = q[2]
        if cats:
            e["facet" if cats[-1]["distinct"] > 3 else "color"] = cats[-1]["name"]
    elif r in ("histogram", "strip"):
        e = {"x": q[0] if q else None}
    elif r == "box":
        e = {"y": c1, "x": q[0] if q else None}
    elif r in ("stacked-single", "stacked-100", "diverging-stacked"):
        e = {"x": q[0] if q else "count", "color": cats[-1]["name"] if len(cats) >= 2 else c1}
        if len(cats) >= 2:
            e["y"] = c1
    elif r == "dumbbell":
        e = {"y": c1, "x": ", ".join(q[:2])}
    elif r == "gantt":
        e = {"y": c1, "x": t[0] if t else None, "x2": t[1] if len(t) > 1 else None}
        if len(cats) >= 2:
            e["color"] = cats[-1]["name"]
    elif r == "sankey":
        e = {"source": (by("source") or [None])[0], "target": (by("target") or [None])[0], "value": q[0] if q else "count"}
    elif r == "map":
        geo = by("region") or by("lat") + by("lon")
        e = {"position": ", ".join(geo), ("size" if leaf_id == "symbol-map" else "color"): q[0] if q else "count"}
    elif r in ("splom", "parallel", "small-multiples", "table"):
        e = {"axes": ", ".join(q[:8]), "label": c1}
    elif r in ("stat", "kpi"):
        e = {"value": ", ".join(q[:6])}
    return {k: v for k, v in e.items() if v}


def vega_lite(leaf, enc, cols, data_url):
    """A Vega-Lite v5 spec for the common 2D forms; None when no single mark fits."""
    types = {c["name"]: c["role"] for c in cols}

    def f(name, agg=None):
        role = types.get(name)
        out = {"field": name, "type": "quantitative" if role == "quant" else "temporal" if role == "time" else "nominal"}
        if agg and role == "quant":
            out["aggregate"] = agg
        return out

    r = leaf.get("render")
    spec = {"$schema": "https://vega.github.io/schema/vega-lite/v5.json", "data": {"url": data_url}, "width": 560}
    if r in ("bar", "hbar-topn", "diverging-bar") and "x" in enc and "y" in enc:
        key, val = ("x", "y") if types.get(enc["x"]) != "quant" else ("y", "x")
        spec["mark"] = {"type": "bar", "cornerRadiusEnd": 4}
        spec["encoding"] = {key: f(enc[key]), val: f(enc[val], "sum")}
        if types.get(enc[key]) != "time":
            spec["encoding"][key]["sort"] = "-" + val
    elif r in ("line", "multi-line", "emphasis-line") and enc.get("x") and enc.get("y") in types:
        spec["mark"] = {"type": "line", "strokeWidth": 2}
        spec["encoding"] = {"x": f(enc["x"]), "y": f(enc["y"], "sum")}
        if enc.get("color") in types:
            spec["encoding"]["color"] = f(enc["color"])
    elif r == "stacked-area" and enc.get("color") in types:
        spec["mark"] = "area"
        spec["encoding"] = {"x": f(enc["x"]), "y": dict(f(enc["y"], "sum"), stack="zero"), "color": f(enc["color"])}
    elif r == "scatter" and enc.get("y"):
        spec["mark"] = {"type": "circle", "opacity": 0.75}
        spec["encoding"] = {ch: f(enc[ch]) for ch in ("x", "y", "size", "color") if ch in enc}
        if "facet" in enc:
            spec["encoding"]["facet"] = dict(f(enc["facet"]), columns=3)
    elif r == "histogram" and "x" in enc:
        spec["mark"] = "bar"
        spec["encoding"] = {"x": dict(f(enc["x"]), bin={"maxbins": 30}), "y": {"aggregate": "count"}}
    elif r == "box" and "y" in enc:
        spec["mark"] = {"type": "boxplot", "extent": 1.5}
        spec["encoding"] = {"y": f(enc["y"]), "x": f(enc["x"])}
    elif r == "heatmap" and enc.get("x") and enc.get("y"):
        spec["mark"] = "rect"
        spec["encoding"] = {"x": f(enc["x"]), "y": f(enc["y"]),
                            "color": f(enc["color"], "sum") if enc.get("color") in types else {"aggregate": "count"}}
    elif r in ("stacked-single", "stacked-100") and enc.get("color"):
        spec["mark"] = "bar"
        spec["encoding"] = {"x": dict(f(enc["x"], "sum"), stack="normalize"), "color": f(enc["color"])}
        if "y" in enc:
            spec["encoding"]["y"] = f(enc["y"])
    elif r == "gantt" and enc.get("x2"):
        spec["mark"] = {"type": "bar", "cornerRadius": 4}
        spec["encoding"] = {"y": f(enc["y"]), "x": f(enc["x"]), "x2": {"field": enc["x2"]}}
        if "color" in enc:
            spec["encoding"]["color"] = f(enc["color"])
    else:
        return None
    return spec


def roles(cols):
    out = {}
    for c in cols:
        out.setdefault(c["role"], []).append(c["name"])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", nargs="?", help="CSV, TSV or JSON file")
    ap.add_argument("--answer", action="append", default=[], metavar="NODE=OPTION",
                    help="Override a question, e.g. quant=part or time=cycle")
    ap.add_argument("--start", default="root", help="Start at a node (use 'process' when there is no table)")
    ap.add_argument("--json", action="store_true", help="Print JSON")
    ap.add_argument("--vega", action="store_true", help="Include a Vega-Lite spec for the pick where one applies")
    args = ap.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    tree = load_tree()
    answers = dict(a.split("=", 1) for a in args.answer)
    if args.data:
        prof, cols = profile(read_records(args.data))
    else:
        prof, cols = {k: 0 for k in ("rows", "quant", "cat", "time", "geo", "setcols", "catCard",
                                     "cat2Card", "series", "timePoints", "nodes")}, []
        prof.update({k: False for k in ("latlon", "region", "edge", "parent", "interval", "entities", "dependencies",
                                        "sumsToWhole", "negatives", "likert", "cyclic", "lookup",
                                        "xyz", "gridded", "journey", "events")})
        prof.update({"variables": 0, "dataDim": "relational"})
        if args.start == "root" and "root" not in answers:
            answers["root"] = "process"
    path, leaf, family = walk(tree, prof, answers, args.start)
    enc = encoding(leaf["id"], leaf, cols) if cols else {}
    result = {"profile": prof, "columns": roles(cols), "family": family,
              "dimensions": {"data": prof["dataDim"], "variables": prof["variables"],
                             "display": leaf["display_dim"], "channels": leaf["channels"]},
              "path": path, "recommendation": leaf, "encoding": enc, "specialists": specialists(tree, cols)}
    if args.vega and args.data:
        result["vega_lite"] = vega_lite(leaf, enc, cols, os.path.basename(args.data))

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return
    print("PROFILE  " + ", ".join(f"{k}={v}" for k, v in prof.items()
                                  if v not in (0, False) and k not in ("dataDim", "variables")))
    if cols:
        print("COLUMNS  " + "; ".join(f"{r}: {', '.join(n)}" for r, n in result["columns"].items()))
    fam = next((f for f in tree["families"] if f["key"] == family), {"name": family, "covers": ""})
    print(f"FAMILY   {fam['name']}: {fam['covers']}")
    dims = result["dimensions"]
    print(f"DIMS     data {dims['data']} ({dims['variables']} variables) -> display {dims['display']}"
          f" via {', '.join(dims['channels'])}")
    print("PATH")
    for step in path:
        print(f"  [{step['axis']}] {step['question']} -> {step['answer']}  ({step['how']}; "
              f"--answer {step['node']}=<{'|'.join(step['others'])}>)")
    print(f"PICK     {leaf['name']}  [{leaf['tier']} · {leaf['composition']}]")
    print(f"  why    {leaf['why']}")
    print(f"  encode {leaf['encode']}")
    print(f"  alts   {'; '.join(leaf['alts'])}")
    print(f"  avoid  {'; '.join(leaf['avoid'])}")
    print("  corpus " + ", ".join(f"{m} ({n})" for m, n in leaf["corpus"]))
    if enc:
        print("ENCODE   " + " · ".join(f"{k}={v}" for k, v in enc.items()))
    if args.vega:
        spec = result.get("vega_lite")
        print("VEGA-LITE\n" + (json.dumps(spec, indent=2) if spec else
                               "  (no single Vega-Lite mark for this form; follow its build notes)"))
    if "mermaid" in leaf:
        print("  mermaid starter:\n    " + leaf["mermaid"].replace("\n", "\n    "))
    for s in result["specialists"]:
        print(f"SPECIALIST  {s['form']} ({s['domain']}) matched on {', '.join(s['matched'])}"
              f" - check this before the generic pick"
              + (f" (tree leaf '{s['leaf']}')" if s.get("leaf") else ""))


if __name__ == "__main__":
    main()
