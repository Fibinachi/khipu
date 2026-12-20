#!/usr/bin/env python3
"""Control 3: LEAVE-ONE-SITE-OUT for the census rule.

Primary: hold out ALL Santa khipu, re-derive the census rule from the
remaining corpus, then apply it to the held-out Santa set.
  1. Compute six_block_fraction for all non-Santa Form E khipu.
  2. Check the natural break still emerges (report max fraction below the
     gap and min fraction above the gap, Santa excluded).
  3. Apply the >=0.50 rule (kept only if it still falls inside the
     Santa-free gap) to the 6 held-out Santa khipu: report N of 6 recovered.
  4. Report how many non-Santa census-like khipu the Santa-free rule finds.

Fallback (also reported): hold out each site with published census-like
khipu in turn (Santa, Ica, Pachacamac, unknown-provenience), apply the
FIXED >=0.50 rule (derived with Santa), and report per-site recovery
(N of M published census-like at that site) plus the non-held-out
census-like count found.

Sites from khipu_main.PROVENANCE. Published census-like sites:
  Santa: 1000270-1000275 (6); Ica: 1000121, 1000533 (2);
  Pachacamac: 1000315 (1); '': 1000230 (1, unknown provenience).

Run: python3 leave_one_site_out.py
Output: leave_one_site_out.json + printed summary.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import connect, l1_colors, six_block_fraction, form_e_khipu, load_sites, THRESHOLD

PUBLISHED = {
    1000270: 'Santa', 1000271: 'Santa', 1000272: 'Santa', 1000273: 'Santa',
    1000274: 'Santa', 1000275: 'Santa',
    1000121: 'Ica', 1000533: 'Ica',
    1000315: 'Pachacamac',
    1000230: '',
}

def main():
    con = connect()
    sites = load_sites()
    kids = form_e_khipu()
    frac = {}
    for kid in kids:
        cols = l1_colors(con, kid)
        if cols:
            frac[kid] = six_block_fraction(cols)
    con.close()
    print(f"Form E khipu with 6-block data: {len(frac)}")

    # ---------- Primary: hold out Santa ----------
    santa = {k for k in frac if sites.get(k) == 'Santa'}
    rest = {k: v for k, v in frac.items() if k not in santa}
    print(f"\nPRIMARY: held out {len(santa)} Santa khipu; re-derive on {len(rest)} non-Santa")
    vals = sorted(rest.values())
    # The census rule cares about the UPPER-TAIL break: is there still a
    # clean gap separating a high group, with 0.50 inside it, once Santa
    # is removed? Report the top of the distribution directly.
    top = sorted(rest.items(), key=lambda kv: kv[1], reverse=True)[:6]
    print("  top non-Santa 6-block fractions:",
          [(k, round(v, 4)) for k, v in top])
    hi_group = [v for _, v in top if v >= THRESHOLD]
    below_max = max(v for k, v in rest.items() if v < THRESHOLD)
    lo, hi = below_max, min(hi_group)
    g = hi - lo
    print(f"  Santa-free upper-tail break: ({lo:.4f}, {hi:.4f}) width {g:.4f}; "
          f"threshold {THRESHOLD} inside: {lo < THRESHOLD < hi}")
    above = sorted(k for k, v in rest.items() if v >= THRESHOLD)
    print(f"  non-Santa khipu >= {THRESHOLD}: {len(above)} -> {above}")
    pub_nonsanta = [k for k, s in PUBLISHED.items() if s != 'Santa']
    found_nonsanta = [k for k in pub_nonsanta if rest.get(k, 0) >= THRESHOLD]
    print(f"  published non-Santa census-like found by Santa-free rule: "
          f"{len(found_nonsanta)} of {len(pub_nonsanta)} -> {found_nonsanta}")
    missed_ns = [k for k in pub_nonsanta if k not in found_nonsanta]
    if missed_ns:
        print(f"  missed: {[(k, round(rest.get(k, 0), 4)) for k in missed_ns]}")
    rec_santa = [k for k in santa if frac[k] >= THRESHOLD]
    print(f"  HELD-OUT Santa recovery: {len(rec_santa)} of {len(santa)} -> {sorted(rec_santa)}")

    # ---------- Fallback: per-site holdout with fixed rule ----------
    print(f"\nFALLBACK: fixed >={THRESHOLD} rule, hold out each site in turn")
    fb = {}
    for site in ['Santa', 'Ica', 'Pachacamac', '']:
        held = [k for k, s in PUBLISHED.items() if s == site]
        rec = [k for k in held if frac.get(k, 0) >= THRESHOLD]
        others = [k for k, s in PUBLISHED.items() if s != site and frac.get(k, 0) >= THRESHOLD]
        fb[site or '(unknown)'] = {'held_published': held,
                                   'recovered': rec,
                                   'n_recovered': len(rec), 'm_held': len(held),
                                   'non_held_found': len(others)}
        print(f"  site={site or '(unknown)'}: recovered {len(rec)} of {len(held)} "
              f"{sorted(rec)}; non-held-out census-like found: {len(others)}")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leave_one_site_out.json')
    json.dump({
        'threshold': THRESHOLD,
        'primary': {
            'held_out': 'Santa', 'n_held': len(santa), 'n_rest': len(rest),
            'santa_free_upper_tail_gap': [round(lo, 4), round(hi, 4)],
            'gap_width': round(g, 4),
            'threshold_in_gap': bool(lo < THRESHOLD < hi),
            'non_santa_above': above,
            'published_non_santa_found': f"{len(found_nonsanta)} of {len(pub_nonsanta)}",
            'found': found_nonsanta, 'missed': missed_ns,
            'santa_recovered': f"{len(rec_santa)} of {len(santa)}",
            'santa_recovered_ids': sorted(rec_santa)},
        'fallback_per_site': fb}, open(out, 'w'), indent=2)
    print("\nwrote", out)

if __name__ == '__main__':
    main()
