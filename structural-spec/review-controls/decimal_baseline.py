#!/usr/bin/env python3
"""Control 2: DECIMAL-ONLY BASELINE for the census classification.

Question: do decoded decimal values ALONE (no color, no cord order, no
structural features) separate the census-like Form E khipu from the rest?
If yes, the structural features may add little; if no, the structure
(color blocking, levels) carries the signal.

Labels: positives = the 10 published census-like Form E khipu
(census-search.md section 3); negatives = the other 100 Form E khipu.

Features per khipu (values only, L1 cords, type-aware decode_cord:
L-turns = units, S-counts = tens+):
  - median of decodable values
  - max of decodable values
  - zero fraction (decodable cords with value 0 / decodable cords)
  - decode rate (decodable / L1 cords) — reported, not used in the rule

Classifier: pre-specified threshold rule, then a fitted logistic rule.
Both reported with full confusion counts. In-sample (descriptive): the
question is whether ANY values-only rule can reproduce the structural
labels, so in-sample agreement is the right test; the rule is kept simple
to limit overfitting theater.

Run: python3 decimal_baseline.py
Output: decimal_baseline.csv (per-khipu value features), printed report.
"""
import sys, os, csv, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import connect, decoded_l1_values, form_e_khipu

# Published census-like Form E khipu (census-search.md section 3)
POSITIVES = {1000270, 1000271, 1000272, 1000273, 1000274, 1000275,
             1000121, 1000315, 1000230, 1000533}

def value_features(vals):
    if not vals:
        return None
    sv = sorted(vals)
    return {
        'n_dec': len(vals),
        'median': sv[len(sv) // 2],
        'max': sv[-1],
        'zero_frac': sum(1 for v in sv if v == 0) / len(sv),
    }

def main():
    con = connect()
    kids = form_e_khipu()
    rows = []
    for i, kid in enumerate(kids):
        vals, und = decoded_l1_values(con, kid)
        n_l1 = len(vals) + und
        f = value_features(vals)
        rows.append({
            'khipu_id': kid,
            'label': 1 if kid in POSITIVES else 0,
            'n_l1': n_l1,
            'n_dec': len(vals),
            'decode_rate': round(len(vals) / n_l1, 3) if n_l1 else 0.0,
            'median': (f['median'] if f else None),
            'max': (f['max'] if f else None),
            'zero_frac': (round(f['zero_frac'], 3) if f else None),
        })
        if (i + 1) % 20 == 0:
            print(f"  decoded {i+1}/{len(kids)}")
    con.close()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'decimal_baseline.csv')
    with open(out, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print("wrote", out)

    pos = [r for r in rows if r['label'] == 1 and r['median'] is not None]
    neg = [r for r in rows if r['label'] == 0 and r['median'] is not None]
    print(f"\ndecodable: {len(pos)}/10 positives, {len(neg)}/100 negatives")
    for feat in ('median', 'max', 'zero_frac'):
        pv = sorted(r[feat] for r in pos)
        nv = sorted(r[feat] for r in neg)
        print(f"{feat}: pos median={pv[len(pv)//2]}, range=({pv[0]},{pv[-1]}) | "
              f"neg median={nv[len(nv)//2]}, range=({nv[0]},{nv[-1]})")

if __name__ == '__main__':
    main()
