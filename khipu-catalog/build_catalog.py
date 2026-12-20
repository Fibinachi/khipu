#!/usr/bin/env python3
"""Build catalog.json for the khipu card catalog web app.

Reads okr-khipu.db (metadata), the cluster CSV (document type), and the
generated spreadsheets. Output: khipu-catalog/catalog.json
"""
import csv, json, os, sqlite3
from collections import Counter

QA = "/home/hatch/workspace/quipu-analysis"
CATDIR = os.path.join(QA, "khipu-catalog")
SHEETS = os.path.join(QA, "spreadsheets", "by_khipu")

DOCTYPE_NAMES = {
    "census_format_paired": "Census Register",
    "deep_sparse_mixed": "Sparse Working Ledger",
    "large_value_flat": "Bulk Tally",
    "deep_hierarchical_grouped": "Custodial Warehouse Ledger",
    "blank_empty_stubs": "Blank / Stub",
}
DOCTYPE_ORDER = [
    "Census Register",
    "Custodial Warehouse Ledger",
    "Bulk Tally",
    "Sparse Working Ledger",
    "Funerary",
    "Blank / Stub",
    "Unclassified",
]

# cluster -> document type
cluster_of = {}
lines = [l for l in open(os.path.join(QA, "structural-spec/khipu-clusters-2026-10-11.csv"))
         if not l.startswith("#")]
for r in csv.DictReader(lines):
    cluster_of[r["KHIPU_ID"]] = DOCTYPE_NAMES.get(r["CLUSTER_NAME"], r["CLUSTER_NAME"])

db = sqlite3.connect(os.path.join(QA, "okr-khipu.db"))
db.row_factory = sqlite3.Row

# cord counts + total knot values per khipu
cord_counts = {}
for kid, n in db.execute("SELECT KHIPU_ID, COUNT(*) FROM cord GROUP BY KHIPU_ID"):
    cord_counts[str(kid)] = n

entries = []
for r in db.execute("SELECT * FROM khipu_main"):
    kid = str(r["KHIPU_ID"])
    # find spreadsheet file ({id}.csv, format declared in # header)
    sheet, fmt = None, None
    p = os.path.join(SHEETS, kid + ".csv")
    if os.path.exists(p):
        sheet = kid + ".csv"
        with open(p) as f:
            for line in f:
                if line.startswith("# file_format:"):
                    fmt = line.split(":", 1)[1].strip().lstrip(".")
                    break
                if not line.startswith("#"):
                    break
    doctype = cluster_of.get(kid)
    if doctype is None:
        doctype = "Funerary" if (r["PROVENANCE"] or "") == "Leymebamba" else "Unclassified"
    entries.append({
        "id": kid,
        "call_number": "KH-" + kid,
        "doctype": doctype,
        "format": fmt,
        "sheet": sheet,
        "cords": cord_counts.get(kid, 0),
        "provenance": (r["PROVENANCE"] or "").strip(),
        "region": (r["REGION"] or "").strip(),
        "museum": (r["MUSEUM_NAME"] or "").strip().strip('"'),
        "museum_num": (r["MUSEUM_NUM"] or "").strip(),
        "nickname": (r["NICKNAME"] or "").strip(),
        "earliest": r["EARLIEST_AGE"],
        "latest": r["LATEST_AGE"],
        "condition": (r["CONDITIONOFKHIPU"] or "").strip(),
        "notes": (r["NOTES"] or "").strip()[:400],
    })

drawers = []
for dt in DOCTYPE_ORDER:
    members = [e for e in entries if e["doctype"] == dt]
    if members:
        drawers.append({"label": dt, "count": len(members),
                        "ids": sorted(e["id"] for e in members)})

catalog = {"drawers": drawers, "entries": {e["id"]: e for e in entries}}
os.makedirs(CATDIR, exist_ok=True)
with open(os.path.join(CATDIR, "catalog.json"), "w") as f:
    json.dump(catalog, f)
print("entries:", len(entries), "| drawers:", [(d["label"], d["count"]) for d in drawers])
