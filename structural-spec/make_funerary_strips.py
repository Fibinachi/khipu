#!/usr/bin/env python3
"""Strip visualizations for strongest funerary specimens.
Follows structural-spec/make_*_strip.py conventions: HTML color/value strips,
bar height = decoded value, marker signs (AB:Es etc.) highlighted with a gold ring.
Output: structural-spec/funerary-strips/<id>-strip.html
"""
import sqlite3, os, sys
sys.path.insert(0, os.path.expanduser('~/workspace/quipu-analysis/structural-spec'))
from decoder import decode_cord

DB = os.path.expanduser('~/workspace/quipu-analysis/okr-khipu.db')
OUTDIR = os.path.expanduser('~/workspace/quipu-analysis/structural-spec/funerary-strips')
os.makedirs(OUTDIR, exist_ok=True)

COLORS = {
    'W': '#F5F5F0', 'AB': '#a86540', 'MB': '#673923', 'B': '#7d522d',
    'BB': '#3f2512', 'KB': '#38170c', 'DB': '#4d2214', 'HB': '#5a3d30',
    'BS': '#753300', 'LB': '#593300', 'EB': '#786141', 'BY': '#b48764',
    'CB': '#32221a', 'GA': '#503d33', 'GB': '#966a57', 'BL': '#919191',
    'BG': '#4a545c', 'GL': '#30626b', 'LA': '#7d7470', 'LC': '#2c3336',
    'LD': '#464544', 'LG': '#baaf96', 'G': '#48432d', 'GG': '#575e4e',
    'GR': '#49423d', 'DG': '#232c16', 'G0': '#52452c', '0G': '#8b7350',
    'GY': '#4d4234', '0D': '#27261a', '0L': '#2b2517', '0K': '#121a10',
    'KG': '#45453b', 'Y': '#c37629', '0Y': '#b8480a', '0R': '#c34d0a',
    'N': '#c34d0a', 'FR': '#7f1810', 'FB': '#140e0b', 'Z': '#140e0b',
    'LK': '#131313', 'SP': '#d4a017', 'RL': '#a52a2a', 'RB': '#8b0000',
    'PG': '#9370db', 'SY': '#ffff00', 'TF': '#d2b48c', 'EE': '#800080',
    'LL': '#228b22', 'YB': '#DAA520', 'RD': '#CC0000', 'PK': '#DDA0DD',
}
RED = {'0R','FR','GR','PR','R','R0','RB','RD','RG','RL','RM','SR','VR'}

def marker_flags(conn, cid, c1):
    """Return marker label if this cord carries an s/u-twist figure-eight sign."""
    c = conn.cursor()
    dirs = c.execute("SELECT DISTINCT DIRECTION FROM knot WHERE CORD_ID=? AND TYPE_CODE='E'",
                     (cid,)).fetchall()
    labs = []
    for (d,) in dirs:
        if d == 'S': labs.append(f'{c1 or "?"}:Es')
        elif d == 'U': labs.append(f'{c1 or "?"}:Eu')
    return labs

def make_strip(kid, title, note):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""SELECT c.CORD_ID, c.CORD_ORDINAL, c.CORD_LEVEL, cc.COLOR_CD_1, cc.COLOR_CD_2
                 FROM cord c LEFT JOIN ascher_cord_color cc ON c.CORD_ID=cc.CORD_ID
                 WHERE c.KHIPU_ID=? AND c.CORD_LEVEL=1
                 ORDER BY c.CORD_ORDINAL""", (kid,))
    rows = c.fetchall()
    prov = (c.execute("SELECT PROVENANCE FROM khipu_main WHERE KHIPU_ID=?", (kid,)).fetchone() or ['?'])[0]
    boxes = []; marks = []
    for cid, o, lvl, c1, c2 in rows:
        val = decode_cord(conn, cid)['value'] or 0
        labs = marker_flags(conn, cid, c1)
        hx = COLORS.get(c1, '#888888')
        if c1 in RED:
            border = 'border:2px solid #ff3333;'
        elif labs:
            border = 'border:3px solid gold;'
            marks.append((o, labs[0]))
        elif c2:
            border = f'border:2px solid {COLORS.get(c2, "#999")};'
        else:
            border = 'border:1px solid #555;'
        h = min(24 + (val or 0) * 4, 110)
        tip = f"Cord {o}: {c1 or '?'}" + (f"+{c2}" if c2 else "") + f" = {val}" + (f" [{','.join(labs)}]" if labs else "")
        boxes.append(
            f'<div title="{tip}" style="width:16px;height:{h}px;background:{hx};{border}'
            f'display:inline-block;margin:1px;vertical-align:bottom;"></div>')
    legend = f"gold ring = direction-marked figure-eight sign ({len(marks)}); red border = red cord"
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>{kid} strip</title>
<style>body{{font-family:sans-serif;max-width:1400px;margin:20px auto;padding:0 20px;background:#1a1a1a;color:#eee;}}
h1{{font-size:1.3em;}}.strip{{line-height:0;margin:20px 0;border-bottom:2px solid #444;padding-bottom:4px;}}
.note{{font-size:0.9em;color:#aaa;max-width:900px;}}.mark{{font-size:0.8em;color:#ffd700;}}</style></head><body>
<h1>Khipu {kid} — funerary strip</h1>
<p class="note">{prov}. {len(rows)} L1 cords. {title}</p>
<p class="note">{note}</p>
<p class="note">{legend}</p>
<div class="strip">{''.join(boxes)}</div>
<p class="note">Cord 1 &rarr; last, left to right. Bar height = decoded value. Marker signs at: {', '.join(f'{o}({l})' for o,l in marks[:40])}{"…" if len(marks)>40 else ""}</p>
</body></html>"""
    out = os.path.join(OUTDIR, f'{kid}-strip.html')
    open(out, 'w').write(html)
    print(f"wrote {out}: {len(rows)} cords, {len(marks)} markers")
    conn.close()

if __name__ == '__main__':
    import json
    picks = json.load(open('/tmp/strip_picks.json'))
    for kid, title, note in picks:
        make_strip(kid, title, note)
