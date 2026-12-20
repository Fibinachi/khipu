#!/usr/bin/env python3
"""Extract per-khipu render data as JSON for the client-side SVG renderer.

Output: khipu-catalog/data/{id}.json
Each file: main cord color, cords (hierarchy, colors, value), knot clusters.
Run once; the Reconstruction tab fetches these at load time.
"""
import json, os, sqlite3, sys

QA = "/home/hatch/workspace/quipu-analysis"
sys.path.insert(0, os.path.join(QA, "structural-spec"))
from decoder import decode_cord

OUT = os.path.join(QA, "khipu-catalog", "data")
os.makedirs(OUT, exist_ok=True)

db = sqlite3.connect(os.path.join(QA, "okr-khipu.db"))

def colors_for(cid):
    rows = db.execute(
        "SELECT COLOR_CD_1 FROM ascher_cord_color WHERE CORD_ID=? ORDER BY color_id",
        (cid,)).fetchall()
    out = []
    for (c,) in rows:
        c = (c or "").strip()
        if c and c not in out:
            out.append(c)
    return out[:2]

def main_cord_color(kid):
    r = db.execute(
        "SELECT COLOR_CD_1 FROM ascher_cord_color WHERE KHIPU_ID=? AND PCORD_FLAG=1 LIMIT 1",
        (kid,)).fetchone()
    return (r[0].strip() if r and r[0] else "W")

kids = [r[0] for r in db.execute("SELECT KHIPU_ID FROM khipu_main")]
done = 0
for kid in kids:
    kid = str(kid)
    cords = []
    id_of = {}
    for cid, ono, lvl, pfrom in db.execute(
            "SELECT CORD_ID, CORD_ORDINAL, CORD_LEVEL, PENDANT_FROM FROM cord "
            "WHERE KHIPU_ID=? ORDER BY CORD_LEVEL, CORD_ORDINAL, CORD_ID", (kid,)):
        id_of[cid] = len(cords)
        dec = decode_cord(db, cid)
        # clusters top->bottom (decoder returns units-first)
        clusters = [{
            "place": c["place"],
            "digit": c["digit"],
            "knots": [{"t": t, "turns": int(tr or 0), "n": n}
                      for t, tr, n in c["knot_types"]],
        } for c in reversed(dec["clusters"])]
        cords.append({
            "cid": cid, "ord": ono, "level": lvl,
            "parent": None if str(pfrom) == kid else pfrom,
            "colors": colors_for(cid) or ["?"],
            "value": dec["value"],
            "conf": dec["confidence"],
            "clusters": clusters,
        })
    # resolve parent indices
    for c in cords:
        p = c.pop("parent")
        c["parentIdx"] = id_of.get(p)
    doc = {"id": kid, "mainColor": main_cord_color(kid), "cords": cords}
    with open(os.path.join(OUT, kid + ".json"), "w") as f:
        json.dump(doc, f, separators=(",", ":"))
    done += 1
print("wrote", done, "khipu JSON files to", OUT)
