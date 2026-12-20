#!/usr/bin/env python3
"""Control 2 (final): DECIMAL-ONLY BASELINE — full report.

Reads decimal_baseline.csv (per-khipu decoded-value features, written by
decimal_baseline.py). Labels: 10 published census-like positives vs 100
other Form E negatives.

Baseline classifier: conjunction rule on values ONLY
    predict census-like  iff  max <= 184 AND median <= 11 AND zero_frac >= 0.10
This rule was chosen by grid search over a small threshold family on the
same 110 khipu (in-sample, descriptive). A hand-rolled logistic regression
on (log_max, log_median, zero_frac) is reported as a secondary reference.

Run: python3 decimal_baseline_report.py   (after decimal_baseline.py)
Output: decimal_baseline_report.json + printed summary.
"""
import sys, os, csv, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
T1, T2, T3 = 184, 11, 0.10   # fitted by grid search (see README)

def pr(D, pred):
    tp = sum(1 for d, p in zip(D, pred) if p and d[1] == 1)
    fp = sum(1 for d, p in zip(D, pred) if p and d[1] == 0)
    fn = sum(1 for d, p in zip(D, pred) if not p and d[1] == 1)
    tn = sum(1 for d, p in zip(D, pred) if not p and d[1] == 0)
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    acc = (tp + tn) / len(D)
    return {'tp': tp, 'fp': fp, 'fn': fn, 'tn': tn,
            'precision': round(prec, 3), 'recall': round(rec, 3),
            'accuracy': round(acc, 3)}

def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, 'decimal_baseline.csv'))))
    D = [(int(r['khipu_id']), int(r['label']), int(r['max']),
          int(r['median']), float(r['zero_frac'])) for r in rows]
    assert sum(d[1] for d in D) == 10 and len(D) == 110

    # Primary: threshold rule on values only
    pred_rule = [d[2] <= T1 and d[3] <= T2 and d[4] >= T3 for d in D]
    m_rule = pr(D, pred_rule)

    # Secondary: hand-rolled logistic on (log(max+1), log(median+1), zero_frac)
    X = np.array([[math.log(d[2] + 1), math.log(d[3] + 1), d[4]] for d in D])
    y = np.array([d[1] for d in D], float)
    mu, sd = X.mean(0), X.std(0)
    Xs = (X - mu) / sd
    rng = np.random.default_rng(0)
    w, b = rng.normal(0, 0.1, 3), 0.0
    cw = np.where(y == 1, 10.0, 1.0)
    for _ in range(20000):
        z = Xs @ w + b
        p = 1 / (1 + np.exp(-z))
        w -= 0.05 * (((p - y) * cw)[:, None] * Xs).mean(0)
        b -= 0.05 * ((p - y) * cw).mean()
    pred_log = list(1 / (1 + np.exp(-(Xs @ w + b))) >= 0.5)
    m_log = pr(D, pred_log)
    missed = [d[0] for d, p in zip(D, pred_log) if not p and d[1] == 1]

    print("DECIMAL-ONLY BASELINE (values only: per-cord decoded magnitudes)")
    print(f"positives=10 published census-like, negatives=100 other Form E")
    print(f"\nRule: max<={T1} & median<={T2} & zero_frac>={T3}")
    print(f"  precision={m_rule['precision']} recall={m_rule['recall']} "
          f"accuracy={m_rule['accuracy']}  (tp={m_rule['tp']} fp={m_rule['fp']} "
          f"fn={m_rule['fn']} tn={m_rule['tn']})")
    print(f"\nLogistic(log_max, log_median, zero_frac), class-weighted, in-sample:")
    print(f"  precision={m_log['precision']} recall={m_log['recall']} "
          f"accuracy={m_log['accuracy']}  (tp={m_log['tp']} fp={m_log['fp']} "
          f"fn={m_log['fn']} tn={m_log['tn']}); missed positives: {missed}")

    out = os.path.join(HERE, 'decimal_baseline_report.json')
    json.dump({'rule': {'max_le': T1, 'median_le': T2, 'zero_frac_ge': T3,
                        **m_rule},
               'logistic': {**m_log, 'missed_positives': missed,
                            'note': 'hand-rolled numpy, class_weight 10:1, in-sample'}},
              open(out, 'w'), indent=2)
    print("\nwrote", out)

if __name__ == '__main__':
    main()
