#!/usr/bin/env python3
"""Shared feature helpers for the census-form review controls (2026-10-18).

- L1 color sequence: CORD_LEVEL=1 cords in CORD_ORDINAL order, COLOR_CD_1 normalized.
- six_block_fraction: fraction of L1 pendants that fall in same-color runs of
  EXACTLY 6 in CORD_ORDINAL order. Method matches census-search.md and
  six-block-check.md (same definition as funerary_battery.color_runs/runs_of).
- Form labels: structural-spec/quipu-classification.csv (FORM_TYPE).
- Site labels: khipu_main.PROVENANCE.
- Decoded decimal values: structural-spec/decoder.py decode_cord
  (type-aware: L-turns = units, S-counts = tens+).

Method rules honored: hierarchy from CORD_LEVEL, order from CORD_ORDINAL,
never PENDANT_FROM.
"""
import sqlite3, csv, os, sys

DB = os.path.expanduser('~/workspace/quipu-analysis/okr-khipu.db')
SPEC = os.path.expanduser('~/workspace/quipu-analysis/structural-spec')
sys.path.insert(0, SPEC)
from decoder import decode_cord  # noqa: E402

BLOCK_SIZE = 6
THRESHOLD = 0.50

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def norm_color(col):
    return col.strip() if col else 'BLANK'

def l1_colors(con, khipu_id):
    """COLOR_CD_1 sequence of CORD_LEVEL=1 cords in CORD_ORDINAL order.

    Dedupes by CORD_ID: some cords carry 2 color rows (range-split artifacts);
    keeps the first (lowest color_id) row per cord so each pendant contributes
    exactly one color.
    """
    c = con.cursor()
    rows = c.execute("""
        SELECT co.CORD_ORDINAL, MIN(acc.COLOR_CD_1) AS cd1, MIN(acc.color_id) AS cid
        FROM cord co
        LEFT JOIN ascher_cord_color acc ON acc.CORD_ID = co.CORD_ID
        WHERE co.KHIPU_ID = ? AND co.CORD_LEVEL = 1
        GROUP BY co.CORD_ID
        ORDER BY co.CORD_ORDINAL""", (khipu_id,)).fetchall()
    return [norm_color(r[1]) for r in rows]

def runs_of(colors):
    if not colors:
        return []
    out, cur, n = [], colors[0], 1
    for x in colors[1:]:
        if x == cur:
            n += 1
        else:
            out.append((cur, n)); cur, n = x, 1
    out.append((cur, n))
    return out

def six_block_fraction(colors, block=BLOCK_SIZE):
    """Fraction of pendants in same-color runs of exactly `block`."""
    if not colors:
        return 0.0
    in_block = sum(n for _, n in runs_of(colors) if n == block)
    return in_block / len(colors)

def load_form_labels():
    """khipu_id -> FORM_TYPE letter (A-F), from quipu-classification.csv."""
    out = {}
    with open(os.path.join(SPEC, 'quipu-classification.csv')) as f:
        for row in csv.DictReader(f):
            out[int(row['KHIPU_ID'])] = row['FORM_TYPE'].split(':')[0].strip()
    return out

def form_e_khipu():
    return sorted(k for k, f in load_form_labels().items() if f == 'E')

def load_sites():
    """khipu_id -> PROVENANCE (site)."""
    con = connect()
    rows = con.execute("SELECT KHIPU_ID, PROVENANCE FROM khipu_main").fetchall()
    con.close()
    return {r[0]: (r[1] or '').strip() for r in rows}

def l1_cord_ids(con, khipu_id):
    c = con.cursor()
    rows = c.execute("""
        SELECT CORD_ID FROM cord WHERE KHIPU_ID=? AND CORD_LEVEL=1
        ORDER BY CORD_ORDINAL""", (khipu_id,)).fetchall()
    return [r[0] for r in rows]

def decoded_l1_values(con, khipu_id):
    """Type-aware decoded decimal values for L1 cords (decode_cord).
    Returns (values list, n_und) — und = undecodable (value None)."""
    vals, und = [], 0
    for cid in l1_cord_ids(con, khipu_id):
        r = decode_cord(con, cid)
        if r['value'] is None:
            und += 1
        else:
            vals.append(r['value'])
    return vals, und

if __name__ == '__main__':
    # smoke test: reproduce the census-search.md 6-block fractions
    con = connect()
    expected = {1000270: 0.67, 1000271: 1.00, 1000272: 1.00, 1000273: 0.84,
                1000274: 0.72, 1000275: 0.84, 1000121: 0.71, 1000315: 0.64,
                1000230: 0.59, 1000533: 0.55}
    print("khipu   computed  published")
    for kid, exp in expected.items():
        got = six_block_fraction(l1_colors(con, kid))
        flag = 'OK' if abs(got - exp) < 0.02 else '*** MISMATCH'
        print(f"{kid}  {got:.3f}     {exp:.2f}  {flag}")
    con.close()
