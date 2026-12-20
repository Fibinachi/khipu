"""Screen remaining journal candidates: white-divider value test."""
import sqlite3, sys, statistics
sys.path.insert(0, '/home/hatch/workspace/quipu-analysis/survey-scratch')
from verify_journal import conn, dominant_color, simple_decode

KIDS = [1000586, 1000085, 1000622, 1000148, 1000623, 1000612,
        1000259, 1000342, 1000040, 1000170, 1000375, 1000304]

for kid in KIDS:
    rows = conn.execute(
        'SELECT CORD_ID FROM cord WHERE KHIPU_ID=? AND CORD_LEVEL=1 ORDER BY CORD_ORDINAL',
        (kid,)).fetchall()
    if not rows:
        print(kid, 'no L1')
        continue
    seq = [(dominant_color(r['CORD_ID']), simple_decode(r['CORD_ID'])) for r in rows]
    wruns = []
    cur = 0
    for col, v in seq:
        if col == 'W':
            cur += 1
        else:
            if cur:
                wruns.append(cur)
                cur = 0
    if cur:
        wruns.append(cur)
    wvals = [v for col, v in seq if col == 'W']
    nvals = [v for col, v in seq if col != 'W']
    lv = dict(conn.execute(
        'SELECT CORD_LEVEL, COUNT(*) FROM cord WHERE KHIPU_ID=? GROUP BY CORD_LEVEL',
        (kid,)).fetchall())
    wmed = statistics.median(wvals) if wvals else None
    wmax = max(wvals) if wvals else None
    nmed = statistics.median(nvals) if nvals else None
    nmax = max(nvals) if nvals else None
    print('%d L1n=%d white_runs=%d lens=%s | W: med=%s max=%s | nonW: med=%s max=%s | levels=%s'
          % (kid, len(seq), len(wruns), sorted(wruns)[:14], wmed, wmax, nmed, nmax, lv))
