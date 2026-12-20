#!/usr/bin/env python3
"""Corpus-wide 6-block fraction computation (supporting the review controls).

Computes six_block_fraction for every Form E khipu (n=110) plus the
cross-form candidates, saving a CSV. Also prints the distribution and the
natural break between census-like and other Form E khipu.

Run: python3 compute_forme_6block.py
Output: forme_6block.csv (khipu_id, form, site, n_l1, six_block_frac)
"""
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import connect, l1_colors, six_block_fraction, form_e_khipu, load_form_labels, load_sites

CROSS_FORM = [1000563, 1000293, 1000345, 1000544]

def main():
    con = connect()
    sites = load_sites()
    form_labels = load_form_labels()
    kids = sorted(set(form_e_khipu()) | set(CROSS_FORM))
    rows = []
    for kid in kids:
        cols = l1_colors(con, kid)
        if not cols:
            continue
        frac = six_block_fraction(cols)
        rows.append({'khipu_id': kid,
                     'form': form_labels.get(kid, '?'),
                     'site': sites.get(kid, ''),
                     'n_l1': len(cols),
                     'six_block_frac': round(frac, 4)})
    con.close()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'forme_6block.csv')
    with open(out, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['khipu_id', 'form', 'site', 'n_l1', 'six_block_frac'])
        w.writeheader(); w.writerows(rows)
    e = [r for r in rows if r['form'] == 'E']
    above = [r for r in e if r['six_block_frac'] >= 0.50]
    below = [r for r in e if r['six_block_frac'] < 0.50]
    print(f"Form E with 6-block data: {len(e)}; >=0.50: {len(above)}; <0.50: {len(below)}")
    print("ABOVE (>=0.50):", [(r['khipu_id'], r['six_block_frac']) for r in above])
    mx_below = max(r['six_block_frac'] for r in below) if below else None
    mn_above = min(r['six_block_frac'] for r in above) if above else None
    print(f"max below = {mx_below}, min above = {mn_above}")
    print("cross-form:", [(r['khipu_id'], r['six_block_frac']) for r in rows if r['khipu_id'] in CROSS_FORM])
    print("wrote", out)

if __name__ == '__main__':
    main()
