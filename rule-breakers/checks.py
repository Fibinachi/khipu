#!/usr/bin/env python3
"""Rule-breaker gallery: corpus-wide conformance checks, session of 2026-10-15.
Runs against okr-khipu.db and kfg-khipu.db. Hierarchy from CORD_LEVEL,
order from CORD_ORDINAL; PENDANT_FROM never used for structural claims.
Results -> rule-breakers/checks_results.json
"""
import sqlite3, json, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
OKR = "/home/hatch/workspace/quipu-analysis/okr-khipu.db"
KFG = "/home/hatch/workspace/quipu-analysis/kfg-khipu.db"
res = {"db": {}, "rules": {}, "specimens": {}}

def okr_ids(cur):
    cur.execute("SELECT DISTINCT KHIPU_ID FROM cord WHERE KHIPU_ID IS NOT NULL")
    return [r[0] for r in cur.fetchall()]

# ---------------- OKR ----------------
conn = sqlite3.connect(OKR); cur = conn.cursor()
ids = okr_ids(cur)
res["db"]["okr_n_khipu"] = len(ids)

# R1: exactly one primary cord per khipu
r1 = {"pass": 0, "fail": [], "n": len(ids)}
for kid in ids:
    cur.execute("SELECT COUNT(*) FROM primary_cord WHERE KHIPU_ID=?", (kid,))
    n = cur.fetchone()[0]
    if n == 1: r1["pass"] += 1
    else: r1["fail"].append((kid, n))
res["rules"]["R1_okr"] = r1

# R2/R3 via CORD_LEVEL chain integrity (no PENDANT_FROM):
#   chain_ok: positive levels contiguous 1..max; no subsidiary layer without pendant layer
r23 = {"pass": 0, "fail": [], "n": len(ids), "neg_level_khipu": 0,
       "level0_khipu": [], "top_cord_khipu": 0}
for kid in ids:
    cur.execute("SELECT DISTINCT CORD_LEVEL FROM cord WHERE KHIPU_ID=?", (kid,))
    lvls = {r[0] for r in cur.fetchall() if r[0] is not None}
    pos = sorted(l for l in lvls if l >= 1)
    neg = [l for l in lvls if l < 0]
    zero = [l for l in lvls if l == 0]
    if neg: r23["neg_level_khipu"] += 1
    if zero: r23["level0_khipu"].append(kid)
    bad = []
    if pos and pos != list(range(1, max(pos) + 1)):
        bad.append(("gap", pos))
    if bad: r23["fail"].append((kid, bad))
    else: r23["pass"] += 1
res["rules"]["R2R3_levelchain_okr"] = r23

# R4: every cord has a color (row in ascher_cord_color AND non-blank COLOR_CD_1)
# Aggregated single-query version (per-khipu joins were too slow).
r4 = {"pass": 0, "fail": [], "n": len(ids), "total_bad_cords": 0,
      "dist_bad_per_khipu": []}
cur.execute("""SELECT c.KHIPU_ID, COUNT(*) FROM cord c
               LEFT JOIN ascher_cord_color cc ON c.CORD_ID = cc.CORD_ID
               WHERE c.KHIPU_ID IS NOT NULL
               AND (cc.CORD_ID IS NULL OR TRIM(COALESCE(cc.COLOR_CD_1,''))='')
               GROUP BY c.KHIPU_ID""")
badmap = dict(cur.fetchall())
for kid in ids:
    nbad = badmap.get(kid, 0)
    if nbad == 0: r4["pass"] += 1
    else:
        r4["fail"].append((kid, nbad)); r4["total_bad_cords"] += nbad
        r4["dist_bad_per_khipu"].append(nbad)
r4["dist_bad_per_khipu"].sort()
# corpus-wide totals for the rate denominator
cur.execute("SELECT COUNT(*) FROM cord WHERE KHIPU_ID IS NOT NULL")
r4["total_cords"] = cur.fetchone()[0]
res["rules"]["R4_okr"] = r4

# R5: at least one knotted cord (aggregated)
r5 = {"pass": 0, "fail": [], "n": len(ids)}
cur.execute("""SELECT c.KHIPU_ID, COUNT(DISTINCT k.CORD_ID) FROM knot k
               JOIN cord c ON k.CORD_ID = c.CORD_ID
               WHERE c.KHIPU_ID IS NOT NULL GROUP BY c.KHIPU_ID""")
knotmap = dict(cur.fetchall())
for kid in ids:
    if knotmap.get(kid, 0) > 0: r5["pass"] += 1
    else: r5["fail"].append(kid)
res["rules"]["R5_okr"] = r5
conn.close()

# ---------------- KFG ----------------
conn = sqlite3.connect(KFG); cur = conn.cursor()
cur.execute("SELECT DISTINCT KHIPU_ID FROM cord WHERE KHIPU_ID IS NOT NULL")
kids = [r[0] for r in cur.fetchall()]
res["db"]["kfg_n_khipu"] = len(kids)

r1k = {"pass": 0, "fail": [], "n": len(kids)}
for kid in kids:
    cur.execute("SELECT COUNT(*) FROM primary_cord WHERE KHIPU_ID=?", (kid,))
    n = cur.fetchone()[0]
    if n == 1: r1k["pass"] += 1
    else: r1k["fail"].append((kid, n))
res["rules"]["R1_kfg"] = r1k

r23k = {"pass": 0, "fail": [], "n": len(kids), "neg_level_khipu": 0, "level0_khipu": []}
for kid in kids:
    cur.execute("SELECT DISTINCT CORD_LEVEL FROM cord WHERE KHIPU_ID=?", (kid,))
    lvls = {r[0] for r in cur.fetchall() if r[0] is not None}
    pos = sorted(l for l in lvls if l >= 1)
    if any(l < 0 for l in lvls): r23k["neg_level_khipu"] += 1
    if 0 in lvls: r23k["level0_khipu"].append(kid)
    if pos and pos != list(range(1, max(pos) + 1)):
        r23k["fail"].append((kid, ("gap", pos)))
    else: r23k["pass"] += 1
res["rules"]["R2R3_levelchain_kfg"] = r23k

r4k = {"pass": 0, "fail": [], "n": len(kids), "total_bad_cords": 0}
cur.execute("""SELECT c.KHIPU_ID, COUNT(*) FROM cord c
               LEFT JOIN cord_color cc ON c.CORD_ID = cc.CORD_ID
               WHERE c.KHIPU_ID IS NOT NULL
               AND (cc.CORD_ID IS NULL OR TRIM(COALESCE(cc.COLOR_CD_1,''))='')
               GROUP BY c.KHIPU_ID""")
badmapk = dict(cur.fetchall())
for kid in kids:
    nbad = badmapk.get(kid, 0)
    if nbad == 0: r4k["pass"] += 1
    else: r4k["fail"].append((kid, nbad)); r4k["total_bad_cords"] += nbad
cur.execute("SELECT COUNT(*) FROM cord WHERE KHIPU_ID IS NOT NULL")
r4k["total_cords"] = cur.fetchone()[0]
res["rules"]["R4_kfg"] = r4k

r5k = {"pass": 0, "fail": [], "n": len(kids)}
cur.execute("SELECT KHIPU_ID, COUNT(DISTINCT CORD_ID) FROM knot GROUP BY KHIPU_ID")
knotmapk = dict(cur.fetchall())
for kid in kids:
    if knotmapk.get(kid, 0) > 0: r5k["pass"] += 1
    else: r5k["fail"].append(kid)
res["rules"]["R5_kfg"] = r5k

# KH0655 / 2000655 deep check
cur.execute("SELECT KH_NUM, PROVENANCE, MUSEUM_NAME, MUSEUM_NUM FROM khipu_main WHERE KHIPU_ID=2000655")
res["specimens"]["2000655_meta"] = cur.fetchone()
cur.execute("SELECT COUNT(*) FROM cord WHERE KHIPU_ID=2000655"); res["specimens"]["2000655_n_cords"] = cur.fetchone()[0]
cur.execute("SELECT COUNT(*) FROM knot WHERE KHIPU_ID=2000655"); res["specimens"]["2000655_n_knots"] = cur.fetchone()[0]
cur.execute("SELECT COUNT(DISTINCT CORD_ID) FROM knot WHERE KHIPU_ID=2000655"); res["specimens"]["2000655_n_knotted_cords"] = cur.fetchone()[0]
cur.execute("SELECT CORD_ID, KNOT_VALUE, CORD_LEVEL FROM cord WHERE KHIPU_ID=2000655 LIMIT 6")
res["specimens"]["2000655_cord_sample"] = cur.fetchall()
conn.close()

with open(os.path.join(HERE, "checks_results.json"), "w") as f:
    json.dump(res, f, indent=2, default=str)

print("=== R1 one primary cord ===")
print("OKR:", r1["pass"], "/", r1["n"], "fail:", r1["fail"][:10])
print("KFG:", r1k["pass"], "/", r1k["n"], "fail:", r1k["fail"][:10])
print("=== R2/R3 level-chain integrity ===")
print("OKR:", r23["pass"], "/", r23["n"], "fail:", r23["fail"][:10])
print("  neg-level khipu:", r23["neg_level_khipu"], " level0 khipu:", r23["level0_khipu"][:10])
print("KFG:", r23k["pass"], "/", r23k["n"], "fail:", r23k["fail"][:10])
print("  neg-level khipu:", r23k["neg_level_khipu"], " level0:", r23k["level0_khipu"][:10])
print("=== R4 color coverage ===")
print("OKR:", r4["pass"], "/", r4["n"], " bad cords:", r4["total_bad_cords"])
print("  worst 10:", sorted(r4["fail"], key=lambda x: -x[1])[:10])
print("  distribution (bad per khipu, sorted):", r4["dist_bad_per_khipu"][:20], "...")
print("KFG:", r4k["pass"], "/", r4k["n"], " bad cords:", r4k["total_bad_cords"])
print("  worst 5:", sorted(r4k["fail"], key=lambda x: -x[1])[:5])
print("=== R5 at least one knotted cord ===")
print("OKR:", r5["pass"], "/", r5["n"], "fail:", r5["fail"])
print("KFG:", r5k["pass"], "/", r5k["n"], "fail:", r5k["fail"])
print("=== KH0655 (2000655) ===")
print(res["specimens"]["2000655_meta"], "cords:", res["specimens"]["2000655_n_cords"],
      "knots:", res["specimens"]["2000655_n_knots"],
      "knotted cords:", res["specimens"]["2000655_n_knotted_cords"])
