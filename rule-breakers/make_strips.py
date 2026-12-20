#!/usr/bin/env python3
"""SVG strip visualizations for the rule-breakers gallery.
Follows structural-spec/make_*_strip.py conventions:
  - cord order by CORD_ORDINAL, hierarchy from CORD_LEVEL
  - bar height = decoded value (type-aware: L-turns=units, S-counts=tens+)
  - fill = COLOR_CD_1 via lookup; compound cords (COLOR_CD_2 present)
    render as a barber pole: diagonal stripes of both colors, since a
    compound is two colors plied/mottled along the whole cord, not a
    color change along its length
  - tooltips with cord detail; legend with color counts; dark theme
Output: strips/<KHIPU_ID>.svg
"""
import sqlite3, os, sys, math, json
from collections import Counter
sys.path.insert(0, "/home/hatch/workspace/quipu-analysis/structural-spec")
from decoder import decode_cord

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "strips")
os.makedirs(OUT, exist_ok=True)
OKR = "/home/hatch/workspace/quipu-analysis/okr-khipu.db"
KFG = "/home/hatch/workspace/quipu-analysis/kfg-khipu.db"

COLORS = {
    '0B': '#64400E',  # moderate olive brown
    '0D': '#26251A',  # dark grayish olive green
    '0G': '#8B734A',  # light grayish olive
    '0K': '#12180F',  # olive black
    '0L': '#2A2517',  # dark grayish olive
    '0R': '#C24D09',  # deep orange
    '0Y': '#C27629',  # dark orange yellow
    'AB': '#A76540',  # light brown
    'B': '#7D512D',  # moderate yellowish brown
    'BB': '#3F2512',  # dark yellowish brown
    'BD': '#3C2A1F',  # dark grayish yellowish brown
    'BG': '#4A535C',  # grayish blue
    'BL': '#9CC3E5',  # pale blue, OVERRIDDEN 2026-10-30: ascher_color_dc gives #909092, which reads as gray, not blue; Charles asked that the blue in BL:W read as blue
    'BS': '#743312',  # strong brown
    'BY': '#B48664',  # light grayish yellowish brown
    'CB': '#32211A',  # dark grayish brown
    'D0': '#362C12',  # dark olive
    'DB': '#4D210D',  # deep brown
    'DG': '#232C16',  # dark olive green
    'EB': '#785840',  # grayish yellowish brown
    'FB': '#130E0A',  # brownish black
    'FR': '#7E180D',  # strong reddish brown
    'G': '#48442D',  # grayish olive green
    'G0': '#52442C',  # grayish olive
    'GA': '#4F3C33',  # brownish gray
    'GB': '#956A57',  # light grayish reddish brown
    'GG': '#575D4E',  # grayish green
    'GL': '#2F616A',  # moderate greenish blue
    'GR': '#49413C',  # dark green
    'GY': '#4D4133',  # olive gray
    'HB': '#593C2F',  # grayish brown
    'KB': '#37170C',  # dark brown
    'KG': '#45433B',  # dark greenish gray
    'LA': '#7D736D',  # bluish gray
    'LB': '#583315',  # deep yellowish brown
    'LC': '#2C3337',  # dark grayish blue
    'LD': '#454544',  # dark bluish gray
    'LG': '#B9AF95',  # light greenish gray
    'LK': '#121212',  # black
    'MB': '#663823',  # moderate brown
    'MG': '#816F66',  # medium gray
    'NB': '#944F0C',  # strong yellowish brown
    'PB': '#002E54',  # deep blue
    'PG': '#8C9079',  # pale green
    'PK': '#ED8F86',  # unknown Urton color
    'PR': '#490004',  # deep reddish brown
    'R': '#9A2E1F',  # dark reddish orange
    'R0': '#B85C42',  # gray reddish orange
    'RB': '#702E25',  # moderate reddish brown
    'RD': '#5D372F',  # grayish reddish brown
    'RG': '#797666',  # greenish gray
    'RL': '#AA6651',  # light reddish brown
    'RM': '#AB343A',  # moderate red
    'SB': '#B05124',  # brownish orange
    'SR': '#BE2233',  # strong red
    'SY': '#E49D1F',  # strong yellow
    'TG': '#003A33',  # dark bluish green
    'VB': '#012026',  # vivid dark greenish blue
    'VG': '#16251B',  # vivid dark green
    'VR': '#4E0013',  # vivid deep red
    'W': '#F4F4F4',  # white
    'YB': '#BA8B53',  # light yellowish brown
    'YG': '#31372F',  # dark grayish green
    'YY': '#FFDA8B',  # pale yellow
    '?': '#CCCCCC', '': '#CCCCCC',
}

# per-specimen annotations: {khid: {ordinal: 'mark'}}
MARKS = {}   # filled below after data load

def load_okr(khid):
    conn = sqlite3.connect(OKR); c = conn.cursor()
    c.execute("""SELECT c.CORD_ID, c.CORD_ORDINAL, c.CORD_LEVEL,
                        cc.COLOR_CD_1, cc.COLOR_CD_2
                 FROM cord c LEFT JOIN ascher_cord_color cc ON c.CORD_ID = cc.CORD_ID
                 WHERE c.KHIPU_ID = ? ORDER BY c.CORD_ORDINAL""", (khid,))
    seen = {}
    for cid, o, lvl, c1, c2 in c.fetchall():
        if o not in seen:
            seen[o] = {"cid": cid, "lvl": lvl or 1,
                       "c1": (c1 or "?").strip() or "?",
                       "c2": (c2 or "").strip()}
    # knot info per cord
    knots = {}
    c.execute("""SELECT k.CORD_ID, k.TYPE_CODE, k.NUM_TURNS FROM knot k
                 JOIN cord c ON k.CORD_ID = c.CORD_ID WHERE c.KHIPU_ID = ?""", (khid,))
    for cid, t, nt in c.fetchall():
        knots.setdefault(cid, []).append(((t or "").strip(), nt or 0))
    conn.close()
    return seen, knots

def bar_height(v):
    if not v: return 8
    return min(10 + 7 * math.sqrt(v), 84)

def strip_svg(khid, seen, knots, value_fn, title, subtitle, marks=None,
              zero_dash=False, db_label="OKR", row_breaks=None):
    ords = sorted(seen.keys())
    n = len(ords)
    vals = {}
    for o in ords:
        vals[o] = value_fn(seen[o]["cid"], knots.get(seen[o]["cid"], []))
    maxh = max(bar_height(v) for v in vals.values()) if vals else 84
    per_row, bw, gap = 100, 11, 3
    row_w = per_row * (bw + gap) + 90
    # rows: cut after every per_row cords, or after a row_breaks ordinal
    breaks = set(row_breaks or [])
    chunks = []
    cur = []
    for o in ords:
        cur.append(o)
        if o in breaks or len(cur) >= per_row:
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    rows = len(chunks)
    row_h = maxh + 46
    W = row_w + 20
    H = rows * row_h + 96
    base = H - 60
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    parts.append(f'<rect width="{W}" height="{H}" fill="#141414"/>')
    # barber-pole patterns for compound (plied) cords; ids prefixed with
    # the khipu id so inlined strips in one page never collide
    pairs = sorted({(seen[o]["c1"], seen[o]["c2"]) for o in ords if seen[o]["c2"]})
    if pairs:
        parts.append('<defs>')
        for c1, c2 in pairs:
            h1 = COLORS.get(c1, '#CCCCCC'); h2 = COLORS.get(c2, '#CCCCCC')
            parts.append(f'<pattern id="bp{khid}-{c1}-{c2}" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                         f'<rect width="10" height="10" fill="{h1}"/>'
                         f'<rect width="5" height="10" fill="{h2}"/></pattern>')
        parts.append('</defs>')
    parts.append(f'<text x="14" y="26" fill="#eee" font-family="sans-serif" font-size="15" font-weight="bold">{title}</text>')
    parts.append(f'<text x="14" y="44" fill="#999" font-family="sans-serif" font-size="11">{subtitle}</text>')
    # legend of colors; compound cords get their barber-pole swatch
    cc = Counter((seen[o]["c1"] + ":" + seen[o]["c2"]) if seen[o]["c2"] else seen[o]["c1"] for o in ords)
    lx = 14; ly = 62
    for code in sorted(cc):
        if ":" in code:
            c1, c2 = code.split(":")
            swatch = f'url(#bp{khid}-{c1}-{c2})'
        else:
            swatch = COLORS.get(code, '#CCCCCC')
        parts.append(f'<rect x="{lx}" y="{ly-10}" width="12" height="12" fill="{swatch}" stroke="#666"/>')
        parts.append(f'<text x="{lx+15}" y="{ly}" fill="#bbb" font-family="sans-serif" font-size="10">{code}({cc[code]})</text>')
        lx += 15 + 8 * (len(code) + len(str(cc[code])) + 2)
        if lx > W - 120:
            lx = 14; ly += 16
    ly += 10
    for ri, chunk in enumerate(chunks):
        y0 = ly + ri * row_h
        parts.append(f'<line x1="10" y1="{y0+maxh+4}" x2="{row_w}" y2="{y0+maxh+4}" stroke="#444" stroke-width="2"/>')
        for i, o in enumerate(chunk):
            d = seen[o]; v = vals[o]
            h = bar_height(v)
            indent = (d["lvl"] - 1) * 6 if d["lvl"] > 1 else 0
            w = bw - (2 if d["lvl"] > 1 else 0)
            x = 14 + i * (bw + gap) + indent
            y = y0 + maxh - h
            if d["c2"]:
                fill = f'url(#bp{khid}-{d["c1"]}-{d["c2"]})'
            else:
                fill = COLORS.get(d["c1"], '#CCCCCC')
            mk = (marks or {}).get(o)
            stroke = "#555"; sw = 1
            if mk == "zero":
                stroke = "#FF0000"; sw = 2; dash = ' stroke-dasharray="4,2"'
            elif mk == "term":
                stroke = "#FFD700"; sw = 2.5; dash = ""
            elif mk == "hot":
                stroke = "#FF6600"; sw = 2.5; dash = ""
            elif mk == "nocolor":
                stroke = "#999"; sw = 1.5; dash = ' stroke-dasharray="2,2"'
            else:
                dash = ""
            kt = ",".join(sorted({t for t, _ in knots.get(d["cid"], []) if t})) or "no knots"
            tip = f"Cord ord {o} (L{d['lvl']}): {d['c1']}{'+'+d['c2'] if d['c2'] else ''} val={v} knots=[{kt}]"
            parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
                         f'stroke="{stroke}" stroke-width="{sw}"{dash}><title>{tip}</title></rect>')
            if mk == "term":
                parts.append(f'<text x="{x+w/2}" y="{y-4}" fill="#FFD700" font-size="9" text-anchor="middle" font-family="sans-serif">▼</text>')
        parts.append(f'<text x="14" y="{y0+maxh+22}" fill="#777" font-family="sans-serif" font-size="10">ord {chunk[0]} → {chunk[-1]}</text>')
    parts.append(f'<text x="14" y="{H-14}" fill="#666" font-family="sans-serif" font-size="10">Bar height = decoded value · deeper CORD_LEVEL offset right · barber-pole = compound (plied) cord · hover bars for detail · {db_label}</text>')
    parts.append('</svg>')
    out = os.path.join(OUT, f"{khid}.svg")
    with open(out, "w") as f:
        f.write("".join(parts))
    print(f"wrote {out} ({n} cords)")

def std_value(cid, klist):
    conn = std_value.conn
    try:
        return decode_cord(conn, cid).get("value") or 0
    except Exception:
        return 0

SPECIMENS = {
    1000111: dict(title="1000111 — connected khipu (R1 audit specimen)",
                  note="3 duplicate primary_cord rows; distinct PCORD_ID = 1"),
    1000344: dict(title="1000344 — rectangular table, Quai Branly",
                  note="23/319 cords uncolored/unknown"),
    1000522: dict(title="1000522 — tufted tally, Berlin 16141 b",
                  note="128 tuft knots; lone figure-eight on final cord"),
    1000514: dict(title="1000514 — Berlin VA47114c(A)",
                  note="long knots to 12 turns; SP+BL+EE mix"),
    1000144: dict(title="1000144 — Pachacamac, phantom positions",
                  note="6-slot color template; zero = empty slot"),
    1000331: dict(title="1000331 — Museo Amano R4248, scribal school",
                  note="AB+BG section terminators"),
    1000310: dict(title="1000310 — Munich G3304",
                  note="264 S/L/E knots, zero axis records"),
    1000486: dict(title="1000486 — AMNH B/3453C, Cajamarquilla",
                  note="30 untyped knots of 37"),
    1000489: dict(title="1000489 — AMNH B/3453B, Cajamarquilla",
                  note="54/54 knots untyped"),
    1000491: dict(title="1000491 — AMNH B/3453D, Cajamarquilla",
                  note="27/27 knots figure-eight only"),
    1000651: dict(title="1000651 — Armatambo 35269",
                  note="S/L/E present, axes mixed/missing"),
}

def main():
    conn = sqlite3.connect(OKR); std_value.conn = conn
    meta = {}
    for khid, sp in SPECIMENS.items():
        seen, knots = load_okr(khid)
        marks = {}
        breaks = None
        if khid == 1000522:
            # bar = tuft count; mark final-cord E as terminator
            def vf(cid, klist, _knots=knots):
                tf = sum(1 for t, _ in klist if t == "TF")
                return tf
            for o in seen:
                kl = knots.get(seen[o]["cid"], [])
                if any(t == "E" for t, _ in kl):
                    marks[o] = "term"
            title = sp["title"]; sub = sp["note"] + " · bar height = tuft count"
        elif khid == 1000514:
            def vf(cid, klist):
                return std_value(cid, klist)
            for o in seen:
                kl = knots.get(seen[o]["cid"], [])
                if any(t == "L" and (nt or 0) > 9 for t, nt in kl):
                    marks[o] = "hot"
            title = sp["title"]; sub = sp["note"] + " · orange = long knot >9 turns"
        elif khid == 1000144:
            def vf(cid, klist):
                return std_value(cid, klist)
            for o in seen:
                if vf(seen[o]["cid"], knots.get(seen[o]["cid"], [])) == 0:
                    marks[o] = "zero"
            title = sp["title"]; sub = sp["note"] + " · red dashed = zero/phantom slot"
        elif khid == 1000331:
            def vf(cid, klist):
                return std_value(cid, klist)
            for o in seen:
                if seen[o]["c1"] == "BG":
                    marks[o] = "term"
            title = sp["title"]; sub = sp["note"] + " · gold = BG terminator cord"
        elif khid == 1000344:
            def vf(cid, klist):
                return std_value(cid, klist)
            for o in seen:
                if seen[o]["c1"] in ("?", ""):
                    marks[o] = "nocolor"
            # every BL:W cord ends a line: 30 of them, spread through the khipu
            # plus an extra split after cord 71 (Charles, 2026-10-30; corrected from 72)
            breaks = {o for o in seen if seen[o]["c1"] == "BL" and seen[o]["c2"] == "W"}
            breaks.add(71)
            title = sp["title"]; sub = sp["note"] + " · gray dashed = uncolored/unknown · line break after each BL:W cord and after cord 71"
        else:
            def vf(cid, klist):
                return std_value(cid, klist)
            title = sp["title"]; sub = sp["note"]
        strip_svg(khid, seen, knots, vf, title, sub, marks, row_breaks=breaks)
        meta[str(khid)] = {"n_cords": len(seen)}
    conn.close()

    # KFG 2000655: 2 cords, values from KNOT_VALUE
    kc = sqlite3.connect(KFG); k = kc.cursor()
    k.execute("SELECT CORD_ID, CORD_ORDINAL, CORD_LEVEL, KNOT_VALUE FROM cord WHERE KHIPU_ID=2000655 ORDER BY CORD_ORDINAL")
    krows = k.fetchall()
    k.execute("SELECT CORD_ID, COLOR_CD_1 FROM cord_color WHERE KHIPU_ID=2000655")
    kcols = dict(k.fetchall())
    seen = {}
    for cid, o, lvl, kv in krows:
        seen[o] = {"cid": cid, "lvl": lvl or 1,
                   "c1": (kcols.get(cid) or "?").strip(), "c2": ""}
    kvals = {cid: int(kv or 0) for cid, o, lvl, kv in krows}
    strip_svg(2000655, seen, {},
              lambda cid, kl: kvals.get(cid, 0),
              "KH0655 / 2000655 — Incahuasi, Huacones",
              "2 white pendants, both recorded value 0, zero knots · bar height = KNOT_VALUE",
              db_label="KFG")
    meta["2000655"] = {"n_cords": len(seen)}
    kc.close()
    with open(os.path.join(HERE, "strip_meta.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print("done")

if __name__ == "__main__":
    main()
