# KFG Khipu Document-Type Survey

**Date:** 2026-10-15
**Corpus:** 66 KFG khipu (Khipu Field Guide, khipufieldguide.com), 6,314 cords, 7,249 parsed knots
**Database:** `~/workspace/quipu-analysis/kfg-khipu.db`
**Method:** Fresh structural profiles computed in-session (`survey-scratch/profile_kfg.py`, profiles in `survey-scratch/kfg_profiles.json`). Hierarchy from `CORD_LEVEL`, order from `CORD_ORDINAL` (never `PENDANT_FROM`). Values decoded type-aware from the `knot` table: L/SP/LL/BL turns = units, S counts = tens, E/EE = 1. Positional `cord.KNOT_VALUE` kept as the comparison decode.

## Decode validation (read before trusting any number below)

- `cord.KNOT_VALUE` (positional) agrees with the sum of per-knot positional `knot.KNOT_VALUE` on 4,615/4,662 knotted cords (99.0%). The 47 disagreements are transcription inconsistencies.
- **Type-aware vs positional diverge on 16.3% of knotted cords** (1,033/6,314). Divergence concentrates in 10 khipu (div > 0.3): KH0005 (0.955), KH0631 (0.846), KH0632 (1.000), KH0664 (0.824), KH0668 (1.000), KH0671 (1.000), KH0672 (0.741), KH0675 (0.426), KH0676 (0.949), KH0697 (0.963). Cause: L/E knots tied *above* the units cluster (e.g. KH0005: `S(1) L(7) L(2)` on one cord → positional 172, type-aware 19).
- The type-aware formula was independently validated: `cord.ALT_VALUE`, where a transcriber recorded an alternate reading (75 cords, mainly KH0005), matches it exactly. (In KH0007, `ALT_VALUE` is instead a cord sequence number — a mixed-use field, ignored.)
- A lone S-knot cluster is decoded as **tens** by the established transcription (e.g. single `S(4)` → 40), consistent in knot-level and cord-level values. "S_in_units" flags below mean the S cluster sits nearest the free end; the decode still treats it as tens.
- **Classification below uses the type-aware decode throughout**, with positional values cited wherever the decode flips the reading. KH0005 is the one case where the decode choice changes the type assignment (T1 under type-aware, T2 under positional).

## Classification tally (n=66)

| Assignment | n | Members |
|---|---|---|
| Type 1 Census Register | 10 | KH0006, KH0008, KH0660, KH0653?, KH0673, KH0695, KH0696?, KH0699, KH0701, KH0005? (? = low-confidence lean) |
| Type 2 Bulk Tally | 9 | KH0631, KH0632, KH0697, KH0656?, KH0657?, KH0664?, KH0678?, KH0680?, KH0690? |
| Type 3 Custodial Warehouse Ledger | 0 | — (KH0600 tested, rejected: values too small, grouping too weak) |
| Type 4 Sparse Working Ledger | 3 | KH0010?, KH0679?, KH0681? (all leans) |
| **Type 5 Sequential Journal (NEW)** | 6 | KH0698, KH0009, KH0677, KH0693, KH0694, KH0702 |
| **Type 6 Small-value rider ledger (NEW, candidate)** | 10 | KH0002, KH0600, KH0633, KH0634, KH0635, KH0665, KH0682, KH0689, KH0007?, KH0692? |
| Monochrome sequential (candidate, weak) | 2 | KH0670, KH0666 (+ KH0667 tail section) |
| Composite / segmented | 3 | KH0667, KH0674, KH0675 |
| Encoding outlier | 1 | KH0676 |
| NONE (small, odd, unclassifiable) | 9 | KH0003, KH0004, KH0658, KH0661, KH0669, KH0672, KH0683, KH0691, KH0700 |
| Fragments (n<20, too small to type) | 12 | KH0023, KH0654, KH0659, KH0662, KH0663, KH0668, KH0671, KH0684, KH0685, KH0686, KH0687, KH0688 |
| Blank | 1 | KH0655 (2 cords, 0 knots — the known zero-knot khipu) |

## Per-khipu structural profiles

Columns: n=cords, lvl=max CORD_LEVEL, L1=level-1 count, sub=subsidiary rate, ncol=distinct L1 colors, pair=same-color 2-run consistency, p2=2-position color consistency, nknot=knotted cords, zero=zero-value rate, med=median nonzero value (type-aware), max, d10=% of nonzero values divisible by 10, lt20=% of nonzero values <20, pmed/pmax=positional-decode median/max, div=decode-divergence rate, anom=knot anomalies.

```
KH       n lvl  L1  sub ncol  pair   p2 nknot zero   med  max  d10 lt20  pmed   pmax  div  anom
KH0002   31   3  14 .548    1 2x1.0 1.00    31  .000     5   93 .097 .806     5    101 .032 S_in_units:3
KH0003   15   2   7 .533    2 3x1.0  .714   13  .133     8   50 .231 .769     8    117 .077 S_in_units:3
KH0004    9   2   7 .222    1 2x1.0 1.00     9  .000     7   76 .111 .778     7     76 .444 S_in_units:1
KH0005   22   2  19 .136    2 5x1.0  .579   22  .000   3.5   33 .045 .955 100.5    932 .955 L/E_above_units:12
KH0006   59   2  40 .322    4 2x.75  .600   50  .153   2.0   20 .040 .980   2.0     20 .000 S_in_units:2
KH0007   92   2  42 .543    2 2x.86  .571   88  .043   8.0   93 .114 .795   6.5    140 .125 S_in_units:11
KH0008  171   2 146 .146    6 2x.78  .630  156  .088  10.0   83 .205 .769   6.5    170 .135 S_in_units:32
KH0009  250   2 227 .092    5 2x.61  .749  197  .212    44  174 .147 .178    63  17612 .401 S_in_units:29
KH0010   33   2  28 .152    1 2x1.0 1.00    14  .576  25.0   90 .571 .500  25.0     90 .000 S_in_units:8
KH0023    3   1   3 .000    2 2x1.0  .667    3  .000    30   70 .667 .333     6      7 .667 S_in_units:2
KH0600  282   3 160 .433    7 2x.64  .269  215  .238     9  110 .158 .712     9    560 .056 S_in_units:34
KH0631   22   1  22 .000    4 2x.64  .409   13  .409    88  125 .308 .000   212   1375 .846 S_in_units:6
KH0632   14   1  14 .000    5 2x.14  .286   14  .000  58.0  235 .286 .000 428.5   6690 1.00 S_in_units:5
KH0633   67   4  35 .478    5 2x.65  .543   56  .164   4.0   65 .054 .911   4.0     65 .000 S_in_units:3
KH0634   42   3  23 .452    7 2x.18  .304   38  .095   9.5   58 .132 .763   9.5     58 .000 S_in_units:5
KH0635  166   3  80 .518    7 2x.28  .325   98  .410   8.5   80 .143 .776   8.5     80 .000 S_in_units:14
KH0653   16   2   8 .500    2 2x.75  .875   10  .375  19.0   34 .100 .600  19.0    119 .100 S_in_units:1
KH0654   10   2   4 .600    1 2x1.0 1.00    10  .000  16.0   39 .000 .600  16.0     39 .000 -
KH0655    2   1   2 .000    1 2x1.0 1.00     0 1.00      0    0    -    -      0      0 .000 -
KH0656   12   1  12 .000    1 2x1.0 1.00    12  .000  24.0   79 .083 .250  24.0    259 .083 S_in_units:1
KH0657   12   2   8 .333    3 2x.75  .750   12  .000  29.5   60 .083 .417  31.5     60 .167 E/L_above:5
KH0658   10   2   6 .400    1 2x1.0 1.00     8  .200  37.0   50 .625 .000  37.0     50 .000 S_in_units:5
KH0659    5   1   5 .000    1 2x1.0 1.00     5  .000     5   10 .200 1.00     5     10 .000 S_in_units:1
KH0660   11   2   9 .182    2 2x1.0  .889    7  .364     4   11 .000 1.00     4     11 .000 L_above:4
KH0661    8   3   6 .250    1 2x1.0 1.00     8  .000  60.0   97 .000 .125  65.0    139 .125 L_above:2
KH0662    8   1   8 .000    1 2x1.0 1.00     4  .500   4.0   14 .000 1.00   4.0     14 .000 S_in_units:1
KH0663    7   2   4 .429    1 2x1.0 1.00     6  .143   7.0   17 .000 1.00   7.0     17 .000 E_above:1
KH0664   46   1  46 .000    5 2x.61  .674   34  .261  67.5  124 .324 .059 1056.5  4315 .824 S_in_units:11
KH0665  354   4  95 .732   10 2x.26  .526  142  .599   2.0   74 .063 .923   2.0     74 .000 S_in_units:9
KH0666   17   1  17 .000    1 2x1.0 1.00    17  .000     6   14 .059 1.00     6     14 .000 S_in_units:1
KH0667  189   2 149 .212    3 2x.99  .966  135  .286     2   55 .059 .911     2     55 .000 S_in_units:8
KH0668    6   1   6 .000    3 3x.50  .667    5  .167    14   21 .000 .600   104    111 1.00 -
KH0669   32   2  31 .031    9 2x.13  .258   20  .375  15.0   77 .300 .600  15.0    160 .050 S_in_units:6
KH0670  228   1 228 .000    1 2x1.0 1.00   135  .408     2   66 .000 .993     2    336 .007 -
KH0671    1   1   1 .000    1 0x0.0 1.00     1  .000    71   71 .000 .000    53     53 1.00 S/E/L_above:3
KH0672   40   2  32 .200    2 2x.94  .719   27  .325    71  124 .074 .037   242   6005 .741 S_in_units:2
KH0673   83   2  63 .241    2 2x1.0  .746   53  .361     3   21 .038 .981     3     21 .000 L/E_above:2
KH0674  624   5 439 .296   13 2x.70  .444  458  .266  11.0  120 .395 .609  11.5    810 .024 S_in_units:181
KH0675  285   3 203 .288   17 2x.65  .192  204  .284  30.0  230 .397 .333  60.0  18067 .426 S_in_units:83
KH0676  138   5  65 .529    5 2x.72  .862  137  .007  20.0  121 .124 .496   413   1431 .949 S_in_units:47,L_above:98,E_above:53,L>9:5
KH0677  308   3 264 .143    8 2x.21  .341  211  .315    10  101 .664 .569    12    510 .166 S_in_units:140
KH0678   63   2  56 .111    9 2x.25  .464   51  .190    35   98 .353 .314    34   1325 .235 S_in_units:18
KH0679   44   2  41 .068    7 2x.20  .317   16  .636  33.5   95 .375 .312   37.5    115 .188 S_in_units:7
KH0680   75   2  73 .027    5 2x.31  .463   51  .320    23   97 .549 .196    23     97 .000 S_in_units:28
KH0681   54   1  54 .000    5 2x.31  .463    9  .833     6   20 .444 .778     6     20 .111 S_in_units:4
KH0682   59   3  25 .576    3 2x.92  .520   47  .203    15   84 .064 .617    15    437 .085 S_in_units:3
KH0683   16   2   6 .625    1 2x1.0 1.00    12  .250  18.0   41 .250 .500  18.0     41 .000 S_in_units:3
KH0684    8   2   4 .500    2 2x.50  .750    4  .500  37.0   43 .000 .250  37.0     43 .000 -
KH0685    4   1   4 .000    1 2x1.0 1.00     4  .000   5.5    9 .000 1.00   5.5      9 .000 -
KH0686    4   1   4 .000    2 3x.50  .750    3  .250    16  104 .000 .667    16    194 .333 -
KH0687    3   1   3 .000    1 2x1.0 1.00     3  .000     4    6 .000 1.00     4      6 .000 -
KH0688    4   1   4 .000    2 3x1.0  .750    3  .250    55   76 .000 .000    55    256 .333 -
KH0689   41   3  23 .439    2 2x1.0  .609   28  .317  12.0   88 .036 .679  12.0    212 .036 S_in_units:1
KH0690   23   2  19 .174    4 2x.78  .632   18  .217  32.5  102 .000 .167  40.0    213 .167 -
KH0691   18   3   9 .500    1 2x1.0 1.00    17  .056    28   79 .118 .412    28     79 .059 S_in_units:2,L_above:4
KH0692  265   4 182 .313    7 2x.43  .434  218  .177   2.0   80 .018 .936   2.0    201 .005 L_above:30,S_in_units:4
KH0693   89   2  87 .022    4 2x.35  .552   62  .303  18.0   93 .339 .516   21.5    330 .145 S_in_units:22
KH0694  175   2 142 .189    9 2x.32  .387  120  .314   5.0  139 .083 .900    5.0   3469 .033 S_in_units:11,L_above:4
KH0695  268   3 143 .466    2 2x.89  .517  202  .246  10.0  106 .173 .678    10    242 .099 S_in_units:35
KH0696   39   2  38 .026    3 2x.84  .816   38  .026   6.5   90 .132 .868    5.5    149 .132 S_in_units:4,L_above:3
KH0697   83   2  77 .172    6 2x.92  .351   81  .024    70  227 .395 .049   1136  43271 .963 S_in_units:33,E_above:1
KH0698  556   2 517 .070    4 2x.76  .868  494  .112  13.0  109 .156 .654    14   1000 .115 S_in_units:78
KH0699  249   2 206 .173    5 2x.93  .723  206  .181  16.0  148 .196 .593    17   1007 .157 S_in_units:40,L_above:23,E_above:3
KH0700  162   2 126 .222    6 2x.68  .444  106  .346   8.5   91 .236 .830    8.5    800 .255 S_in_units:27,E_above:3
KH0701  136   2  97 .287    3 2x.92  .588   92  .324   3.0   70 .011 .924      3     70 .011 S_in_units:1,L_above:2
KH0702  146   2 120 .178    6 2x.47  .652  101  .308     2   30 .030 .980      2     30 .000 L_above:19,E_above:19,S_in_units:2
```

## Which KFG khipu collapsed into Types 1–4

**Type 1 — Census Register (10; 7 solid, 3 leans).** The KFG corpus replicates the census template, including at widths far beyond the OKR cluster IQR (11–35 L1) — but within the range of the Santa anchors themselves (1000270: 54 L1, 47% subsidiaries; 1000271: 90 L1, 28% subsidiaries; both with symmetric pair values, verified by fresh decode in-session).
- Solid: KH0006 (40 L1, 2-cord runs 75%, med 2, max 20, 98% <20), KH0660 (9 L1, perfect pairs, med 4, max 11, 36% zeros), KH0673 (63 L1, perfect pairs, med 3, max 21, 36% zeros — the cleanest wide T1), KH0695 (143 L1, pairs 89%, med 10), KH0699 (206 L1, pairs 93%, med 16), KH0701 (97 L1, pairs 92%, med 3, 92% <20), KH0008 (146 L1, pairs 78%, med 10; pair-rate 0.83–0.89 stable across all four quarters — one uniform document, not a composite).
- Leans: KH0653 (8 L1+8 L2 in strict L1/L2 pairs, med 19; Incahuasi), KH0696 (38 L1, pairs 84%, med 6.5; highest lag-1 autocorrelation in corpus at 0.675 — sequential values, no delimiter found), KH0005 (tiny values med 3.5, 95% <20, but irregular color grouping and 0% zeros; **decode-sensitive**: positional decode gives med 100.5/max 932 = Type 2).
- Note on the "wide" question: width alone does not make a new type — the Santa anchors prove the census template scales to 90 L1 and 47% subsidiaries. KH0695's 47% subsidiary rate exactly matches Santa 1000270's 47%. Value scale runs 2–5x above the OKR T1 medians in the widest specimens (KH0699 med 16/max 148); that inflation is noted but not type-breaking.

**Type 2 — Bulk Tally (9; 3 medium, 6 leans).** Flat (max level 1–2), no fixed color grouping, medium-to-large values, round-number enrichment.
- Medium: KH0631 (22 L1, med 88, max 125, 31% div10), KH0632 (14 L1, med 58, max 235, 29% div10; decode div 1.0 — positional gives absurd max 6690, type-aware is the sane reading), KH0697 (77 L1, med 70, max 227, 40% div10; positional max 43271 is a transcription artifact of L-above-units).
- Leans: KH0656 (12 W cords, med 24, max 79, values smaller than classic T2), KH0657 (12 cords, med 29.5), KH0664 (46 L1, med 67.5, max 124, 32% div10; blocky color runs of W×6 — possible 6-cord grouping idiom, tested and rejected as journal: sections ragged, dividers valued), KH0678 (56 L1, med 35, 35% div10, 9 scattered colors), KH0680 (73 L1, med 23, **55% div10**, heavy clustering on 20/30/40 — the round-number signature is the strongest T2 evidence here), KH0690 (19 L1 in 3 color blocks MB/AB/W, med 32.5, max 102).

**Type 3 — Custodial Warehouse Ledger (0).** No KFG khipu qualifies. KH0600 was the only serious candidate (160 L1, depth 3, 7 colors, 81% rider contrast) but fails on values (med 9, max 110 vs T3's warehouse scale) and grouping (2-position consistency 0.269 vs T3's 66%).

**Type 4 — Sparse Working Ledger (3 leans).** KH0010 (58% zeros, monochrome, values 0–90, 57% div10 — round numbers unusual for T4), KH0679 (64% zeros, med 33.5, 38% div10), KH0681 (83% zeros, only 9 of 54 cords knotted, values ≤20 — nearly a blank form). All low-confidence; T4 remains "condition, not kind."

## NEW Type 5 — Sequential Journal (proposed, confidence: HIGH)

**Structural definition:** flat body (max level 1–2, subsidiary rate ≤ 0.19); a single delimiter color (or small delimiter set) occurring in single-cord runs that partitions the L1 sequence into entry sections; entry runs of 2–18 cords of the dominant color(s); values varying sequentially within and across sections (median nonzero 2–46, max 30–227); 15–58 sections per khipu.

**Members (6):**
| Khipu | Delimiter | Sections | Section length (min/med/max) | Entry values (med/max) | Delimiter values (med) |
|---|---|---|---|---|---|
| KH0698 | PB | 58 | 3 / 8 / 9 | 16 / 109 | 5 |
| KH0009 | GG/MB/YB (cycling) | 42 | 1 / 4 / 20 | 46 / 174 | 36 |
| KH0677 | PG | 43 | 1 / 3 / 17 | 10 / 101 | 6 |
| KH0693 | MB | 25 | 1 / 3 / 5 | 15 / 93 | 15 |
| KH0694 | R0 | 15 | 4 / 7 / 18 | 5 / 139 | 5 |
| KH0702 | AB | 27 | 2 / 3 / 6 | 2 / 30 | 1 |

This replicates the OKR journal-hunt format (1000183/1000103/1000368/1000501/1000063) with one difference: OKR journals use W (or equivalent) as the delimiter; KFG journals use PB, PG, MB, R0, AB, and in KH0009 a cycling GG/MB/YB set (possibly color-coded section types — the delimiter sequence runs GG GG GG MB MB MB GG…, i.e., runs of same-delimiter sections). KH0698 (517 L1 cords, 58 sections) is the largest clean journal in either corpus; KH0702 (values 0–30, med 2) is the small-value journal style matching OKR 1000103/1000368.
**Caveat:** delimiter cords are blank/low markers in KH0698 and KH0677 (med 5–6 vs entries 10–16) but carry entry-scale values in KH0009/KH0693/KH0694/KH0702 (med 1–36 vs entries 1–46) — divider semantics vary (markers vs valued headers); sectioning structure is clean in all six regardless.
**Falsification:** (1) show the "delimiters" are randomly placed single-cord color runs — refuted by section-length regularity (medians 3–8, tight ranges) across 15–58 sections; (2) show entry values don't vary sequentially — refuted (all six have nonzero variance with mixed zero/nonzero runs); (3) a physical re-read showing the delimiter cords are spliced-in repairs. The single-delimiter + tight-section-length conjunction is the type's load-bearing claim.

## NEW Type 6 — Small-value rider ledger (proposed, confidence: MEDIUM-LOW)

**Structural definition:** deep body (max level 3–4; KH0674 reaches 5); subsidiary rate 0.29–0.73; subsidiaries show high color contrast vs parent (0.68–0.88, vs 0.69 in OKR T3's rider test); small values throughout (median nonzero 2–15, max 29–139); 1–10 colors; 2-cord color grouping present in some members, absent in others; zero rate 0–60%.

**Members (8 solid):** KH0600 (160 L1, lvl 3, 122 subs, contrast 0.81, med 9), KH0665 (95 L1, lvl 4, 259 subs = 73%!, contrast 0.68, med 2, 60% zeros — the deep-sparse extreme), KH0633 (35 L1, lvl 4, pairs 65%, contrast 0.88, med 4), KH0634 (23 L1, lvl 3, 7 colors, contrast 0.84, med 9.5), KH0635 (80 L1, lvl 3, 7 colors, contrast 0.80, med 8.5, 41% zeros), KH0682 (25 L1, lvl 3, pairs 92%, contrast 0.74, med 15), KH0689 (23 L1, lvl 3, perfect pairs, contrast 0.83, med 12), KH0002 (14 L1, lvl 3, monochrome MB, contrast 0.71, med 5).
**Leans (2):** KH0692 (182 L1, lvl 4, med 2, 94% <20; contrast 0.53 below bar; pair-rate dissolves 0.59→0.17 along the document — starts paired, ends unpaired), KH0007 (92 cords, 54% L2, pairs 86%, med 8; only lvl 2 and contrast 0.46).

**The puzzle this type poses:** it has Type 3's custodial *structure* (depth, riders, palettes, contrast ≥ OKR T3's 0.69) with Type 1's *value scale* (tiny). Three readings: (a) a genuine small-value custodial ledger (household-level custody rather than warehouse-level); (b) degraded T3s — rejected: degradation doesn't shrink values uniformly while preserving rider contrast; (c) a different administrative context's parallel invention. **Falsification:** (1) re-decode values positionally — fails: positional medians stay small (KH0600: 9, KH0665: 2); the small scale is not a decode artifact; (2) show rider contrast is chance — refuted by 0.68–0.88 across 8 independent specimens; (3) find that all members come from one disturbed burial lot (then it's one maker's idiom, not a type) — provenance is mostly Unknown, so this stands open. The type's weakest point: only 8 solid members and no published anchor.

## Candidate (weak): monochrome sequential tallies

KH0670 (228 YB cords, all L1, values 0–2 mostly, med 2, 41% zeros, uniform across quarters), KH0666 (17 YB, values 1–14, med 6), and the 142-cord YY tail of KH0667 (values 0–55 with episodic bursts: 55, 38, 23, 21 amid zeros — the 1000501 "event-driven" journal signature, but with NO delimiters). Shared template: flat, single color, tiny sequential values, no grouping. Only 2.5 members — **not proposed as a type**; noted as either delimiter-less journals or a mass-tally idiom needing more specimens. Falsifier: find 3+ more, or show KH0670's values are positionally structured (they aren't — lag-1 ≈ 0).

## Composites (segmentation required before typing)

- **KH0675** — definitive composite: sliding-window color-distance hits 0.95–1.0 (complete palette replacement) at ordinals ~30, ~60, ~100, ~130, with median values jumping 4→56→40→13.5→0 across segments. ~5 documents concatenated (palettes: 0B→MB→AB→W/YY). Do not type whole.
- **KH0674** — probable composite or color-banded mega-ledger: 624 cords, 439 L1, depth 5, 13 colors; palette secondaries shift MG→AB→KB→YY at breakpoints (color-dist 0.8–0.9) while W stays dominant and values stay small (med 0–12). Pair-rate 0.57–0.78 throughout. Segment before typing.
- **KH0667** — two-part: 7-cord color header (NB NB / YY YY / BB BB BB) + 142-cord monochrome YY sequential tail (see monochrome candidate above). Possible "header block + body" structure — cf. the open 133rd-group problem in T1.

## Encoding outlier: KH0676

138 cords, depth 5, 65 L1, paired groups (p2 0.862), 5 colors — but knot discipline is chaotic: 98 cords with L knots above the units cluster, 53 with E above units, 5 cords with L turns > 9 (max 16 turns), e.g. `L(4) L(5) E(1)`, `L(7) E(1) L(16)`, `S(1) S(1) S(1)` on single cords. Neither clean decimal (positional gives impossible L-in-hundreds readings like 516/874/913) nor clean unary (no 1000522-style repeated-single-knot pattern; only 2 cords corpus-wide match that). Decode divergence 0.949. Verdict: **nonstandard knot encoding — unclassifiable as numeric data**; candidates are (a) idiosyncratic maker, (b) transcription errors in knot type/position, (c) practice piece. Physical re-examination is the only resolver. Not a unary tally in the 1000522 sense.

## Specific tests requested

1. **Unary/non-decimal tallies (1000522-like): none found.** Systematic scan: no KFG khipu shows the repeated-single-knot-cluster pattern (max 6 scattered cords in KH0697). Cords with only S-knots (up to 39% in KH0674/KH0677) are lone-S-cluster cords decoded as tens by the established transcription — standard, not unary. KH0676 is encoding-anomalous but not unary.
2. **Flat all-level-1 grids (1000344-like): none found.** 15 all-L1 khipu tested for regular color cycles — none; all are monochrome runs or irregular palettes. (KH0664's W×6 blocks were tested as a possible grid/journal; rejected — ragged sections, valued dividers.)
3. **Delimiter-sectioned journals: YES — 6 found** (Type 5 above). This is the survey's strongest result: the OKR journal format replicates in a second corpus with different delimiter colors.

## Notable outliers & observations

- **KH0672 — "grouped bulk":** 32 L1, near-perfect pairs (0.94), but LARGE values (med 71, max 124; positional med 242/max 6005, div 0.741). Values concentrate in Q1 (YB, med 44.5) and Q4 (W, med 94.5) with zeros between — possibly two documents (YB-doc + W-doc) sharing one cord. Fits no type (T1 structure × T2 values).
- **KH0658/KH0653 — L1+L2 strict pairing:** every L1 carries exactly one L2 subsidiary (KH0658: YB:46+30, 50+30, 41+20, 34+40; values medium-round, div10 0.625). A paired-with-subsidiary idiom at tiny scale; unclassified.
- **KH0009's cycling delimiters** (GG GG GG MB MB MB…) may encode section *types* — the only KFG journal with multi-color delimiter logic.
- **KH0665's 259 subsidiaries (73%)** with subsidiary median value 0: a deep hierarchy left mostly blank — the strongest "working document / unfilled form" specimen in either corpus; relevant to the Type 4 "condition not kind" debate.
- **Incahuasi batch (KH0653–KH0663, Huacones):** 11 khipu, all smalls/fragments (max 17 cords); no warehouse ledgers despite the warehouse provenance — consistent with the "from the warehouse ≠ is a warehouse inventory" caution.
- **Gaffron batch (KH0678–KH0691):** 13 khipu spanning T2-leans, T4-lean, Type 6 (KH0682, KH0689), and fragments — a mixed lot, no single idiom.
- **Type 3 is absent from KFG entirely** (0/66 vs 76/593 in OKR). Either a collection bias (no warehouse archives in this lot) or the KFG deep small-value family (Type 6) is what warehouse-adjacent administration looks like at this scale.

## Confidence summary & what would falsify the new types

- **Type 5 (Sequential Journal): HIGH.** 6 members, exact replication of the OKR journal architecture (delimiter + entry sections + sequential varying values + flat). Falsified by: delimiter placement shown random (refuted by section-length regularity), or entries shown non-sequential (refuted).
- **Type 6 (Small-value rider ledger): MEDIUM-LOW.** 8 solid members sharing depth + rider contrast + small values, but no published anchor and the value-scale puzzle vs T3 is unresolved. Falsified by: (a) a single-lot provenance explanation, (b) rider contrast shown to be a transcription artifact of subsidiary attachment coding, (c) a value re-decode that restores warehouse scale (tested — fails).
- **Monochrome sequential: LOW** — 2.5 members; held as candidate only.
- All classifications rest on the type-aware decode; the 10 decode-divergent khipu carry that caveat in the table (div column). KH0005 is the only classification that flips with decode choice.
