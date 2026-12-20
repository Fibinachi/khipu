# Funerary-Context Khipu: Narrative / Linguistic Survey

**Date:** 2026-10-15
**Corpus:** funerary-context khipu treated as a separate corpus from the 593 admin documents
**Method rules honored:** hierarchy from CORD_LEVEL, order from CORD_ORDINAL, never PENDANT_FROM;
type-aware knot decoding (L-turns=units, S-counts=tens+); every quantitative claim below is from
a check run in this session (labeled "this session") unless explicitly marked as a prior finding.

## 1. Corpus identification

Two sets were pinned down per Charles's 2026-10-15 sharpening:

**Set A — FUNERARY_22 (n=22).** The exact list in `structural-spec/conformance_test_funerary.py`
(`FUNERARY_IDS`). All 22 carry PROVENANCE = "Leymebamba" (Centro Mallqui, Leymebamba, Amazonas —
a chullpa/mummy-bundle funerary context):
1000000, 1000001, 1000002, 1000003, 1000004, 1000005, 1000006, 1000007, 1000008, 1000009,
1000010, 1000011, 1000012, 1000018, 1000019, 1000020, 1000021, 1000022, 1000023, 1000024,
1000025, 1000045. Verified in-session against `khipu_main.PROVENANCE` (all 22 = "Leymebamba").

**Set B — MIS18 (n=18).** The 18 funerary khipu the old two-bucket scheme misassigned as
"inventory" (the claim in `structural-spec/FAILURES.md` ~line 200 and `document-types.md`
cross-cutting finding #4). Identified in-session by intersecting the 26 burial-context IDs
with `CATEGORY == 'inventory'` in `structural-spec/quipu-document-categories.csv`
(the old census/inventory/misc scheme). Result: 1000001, 1000002, 1000003, 1000005, 1000006,
1000007, 1000008, 1000009, 1000010, 1000011, 1000012, 1000018, 1000021, 1000023, 1000024,
1000045 (16 Leymebamba) + 1000235 (Maranga Huaca 1; notes: "found in association with
4 burials") + 1000648 (Monte de Cacatilla, Nazca; notes: "(from burial)"). The remaining
8 burial-context khipu were misc (1000000, 1000004, 1000019, 1000020, 1000022, 1000025,
1000366) or nodata (1000367) in the old scheme — hence 18, not 26.

**Analysis corpus (union): n=24** = FUNERARY_22 ∪ MIS18 (16 overlap; the two non-Leymebamba
burial khipu 1000235 and 1000648 enter via MIS18). Admin baseline per check: the
612 cord-bearing khipu IDs in the DB minus the 26 burial-context IDs = 586
(the Oct-10 directive's "593 non-funerary" counts khipu_main rows, some cordless;
the battery uses cord-bearing IDs).

**Sensitivity note (burial extras):** 1000366 (Musée de l'Homme; Reichlen basket; notes:
"AS74-AS79 are noted as from Inca burials, Ancon") and 1000367 (Rancho San Juan, Ica;
notes: "associated with the same burial") are documented burial-context khipu in neither
the FUNERARY_22 nor the MIS18 set. They are carried as a 2-khipu sensitivity check, not
in the main corpus.

## 2. Grammar battery (2026-10-15 session)

All checks ran in-session against `~/workspace/quipu-analysis/okr-khipu.db` via
`structural-spec/funerary_battery.py`. Admin baselines are either recomputed in-session
on the 593 non-funerary khipu or quoted from the named prior run (labeled).

### B1 — R1–R6 conformance rerun (this session)

Corpus n=24 vs admin n=586 (cord-bearing, non-burial). Logic follows
`conformance_test_funerary.py` exactly.

| Rule | Funerary (24) | Admin (586) | Reading |
|---|---|---|---|
| R1 one primary cord | 24/24 100% | 586/586 100% | khipu-wide |
| R2 pendants at level 1/negative | 24/24 100% | 586/586 100% | khipu-wide |
| R3 subsidiaries not on primary | 24/24 100% | 586/586 100% | khipu-wide |
| R4 every cord has color | 7/24 **29.2%** | 432/586 **73.7%** | genre-divergent |
| R5 ≥1 knotted cord | 24/24 100% | 567/586 96.8% | khipu-wide |
| R6 top-cord tree (naive) | 21/24 87.5% | 569/586 97.1% | — |
| R6 restricted to khipu *with* top cords | 1/4 **25%** | 3/20 **15%** | fails both sides = data artifact |

- R1–R3 confirm as khipu-wide structural rules (funerary holds at 100%), as prior work concluded.
- R4 on the FUNERARY_22 subset alone: 5/22 = **22.7%** — exactly reproducing the prior 22.7%
  figure; the 24-corpus rate (29.2%) is higher only because the two added burial khipu
  (1000235, 1000648) both pass. Failing specimens carry 2–31 uncolored cords each
  (worst: 1000024/31, 1000025/30, 1000023/19, 1000020/14). Asymmetric R4 failure IS the
  finding: funerary khipu are recorded (or were made) with far looser color discipline.
  Caveat from FAILURES.md stands: R4 failures examined previously were incomplete
  database records — but the *asymmetry* (22.7% vs 71.7%) is itself a genre signal,
  whether it lives in the khipu or in how transcribers treated funerary pieces.
- R6 restricted matches the prior report (1/4 funerary, vs 4/25 OKR previously; 3/20 here)
  and fails on both sides wherever top cords exist — the misattributed-PENDANT_FROM
  artifact (1000024's top cords point at 1000023), not grammar. Excluded from verdicts.
- Sensitivity: the 2 burial extras (1000366, 1000367) hold R1–R3/R5, fail R4 (0/2).

### B2 — Quechua syntax battery on funerary (this session; admin baselines published Oct 11)

| Test | Funerary result | Admin baseline | Pop? |
|---|---|---|---|
| T1 NP-internal value order in color groups | 4 khipu w/ period (2,2,3,4), 208 instances; pos0→1: 71 asc / 85 desc / 52 eq | 116 khipu, 1036 inst; 299/301/436 = random | No — NULL replicates |
| T2 boundary blank marking | (period khipu too few to run; folded into B5 divider analysis) | boundary 2.3% vs non-boundary 2.3% | n/a |
| T3 subsidiary color contrast (postpositional) | L2 861/1392 = **61.9%**; L3 125/193 = 64.8%; L4 6/8 = 75% | L2 71.4%, L3 70.1%, L4 75.6% | No — 0.87x admin, *weaker* marking |
| T4 structural profile | cords med 126.5, maxlevel med 2.5, subrate 0.29, colors med 8 | cords med 43, maxlevel med 2, subrate 0.20, colors med 4 | Descriptive: bigger, deeper, more colorful |
| T5b head-final digit order | 1083/1094 = **99.0%** units at free end | 12,223/12,676 = 96.4% | Holds — *stronger* than admin |

No construction hits 2x the admin rate; none fires on funerary with no admin parallel.
The typological mappings that hold on admin (head-final digits, postpositional contrast)
hold on funerary too — slightly weaker contrast, slightly stronger digit order. **The
standard decimal numeral system is fully intact on funerary khipu.** T1's null replicates:
color groups are not ordered head-modifier phrases here either.

### B3 — Marker-sign positional analysis (this session, n=24 corpus)

Sign = figure-eight knot (TYPE_CODE='E') with recorded twist direction on AB/W/B cords.

- **AB:Es: 131 tokens on 13/24 khipu** (1000003, 1000004, 1000006–1000011, 1000018,
  1000020, 1000021, 1000023, 1000648). Levels L1=58 / L2=56 / L3=17 — the sign works
  at depth. L1 positional fractions diffuse across the whole document (median 0.43,
  range 0.08–0.99): **not terminal, not header/footer**. Boundary-adjacent 23/58 = 40%
  vs 64% null for all L1 cords → interior-distributed, avoids boundaries.
- **W:Es: 49 tokens on 10 khipu**, same diffuse profile (median 0.41).
- **AB:Eu: 2 tokens** (1000019, 1000022). **B:Eu: 0 tokens.** The non-funerary marker
  from repeated-signs.md is absent here.
- Plain (Z-twist) figure-eights: AB:EZ 224 tokens (boundary-adjacent 87/112 = 78%
  vs 64% null — modest enrichment of numeral-"1" cords at color boundaries), W:EZ 88.
- **Red co-occurrence:** only 2/58 AB:Es L1 tokens sit within ±2 cords of a red cord;
  khipu-level overlap (7/13 AB:Es khipu also bear red) equals the independence
  expectation (7.6) — **no association between marker signs and red cords**.
- Cross-khipu spread (13 khipu, identical color+direction) with no positional
  anchoring matches a lexical/marker sign better than a structural one. Assessment
  from repeated-signs.md (LIKELY WORD) is **sustained and extended** by this session's
  corpus-wide counts.

### B4 — Twist-direction genre flag, corpus-wide, with the batch confound (this session)

Direction inventory over ALL knots (funerary n=9,230; admin n=100,885):

- **s-twist figure-eight: funerary 4.41% of knots vs admin 1.57%, z = +19.6.**
  Confirmed corpus-wide, stronger than the anomaly-sample z=+14.9.
- **Confound check (the AS-batch artifact):** 120 khipu are 100%-U-twist, and **all 120
  are AS-prefix** (Ascher batch). Excluding them, admin U-twist knots collapse from
  12,355 to 1,161 (−91%). The admin-side U-twist is overwhelmingly a data-entry
  artifact — the "u-twist exclusive to non-funerary" headline does NOT survive as
  stated: funerary carries 13 u-twist fig-8 tokens on 7 UR-batch khipu (genuine
  exceptions, not batch effects).
- **Within-batch control (UR transcriptions only, same transcribers):** UR funerary
  E_S = 407/9,080 = **4.48%** vs UR admin E_S = 869/60,325 = **1.44%** (~3.1x).
  The s-twist enrichment is a **genre signal, not a batch signal**.
- Honest restatement: the genre flag is **s-twist-E enrichment on funerary** (robust);
  u-twist is an AS-batch artifact on the admin side and rare everywhere in UR data.

### B5 — Journal-template structural tests = hypothesis A (this session)

| Feature | Funerary (24) | Admin (586) | Reading |
|---|---|---|---|
| Median max level | 2.5 | 2.0 | deeper, not flat |
| Mean L1 fraction | 0.71 | 0.80 | more hierarchical |
| Median colors | 7 | 4 | richer palette |
| Divider runs present | **17/24 = 70.8%** | 36.2% | **sectioned** |
| Fixed color period ≥0.7 | 4/24 = 16.7% | 39.8% | **no fixed record schema** |
| Mean runs/cord | 0.53 | 0.49 | comparable segmentation |

- The divider-run idiom (minority-color runs ≥2 flanked by the dominant color —
  the 1000368 white-run-divider architecture) is **2x more common on funerary**
  than admin. But the fixed N-cord color-group idiom of admin documents is
  *weaker* here (16.7% vs 39.8%). Free sequences with dividers, not fixed schemas.
- Lag-1 value autocorrelation (decoded L1 values): positive on 7/24 —
  1000024 (0.51), 1000012 (0.49), 1000007 (0.43), 1000008 (0.41), 1000018 (0.41),
  1000011 (0.37), 1000235 (0.31) — sequential value persistence, journal-consistent,
  on a minority of specimens.
- Standout: 1000045 (W 94.7% dominant, period-2 regularity 0.94, runs/cord 0.05)
  is the white-run-divider specimen — the closest funerary analog to 1000368.

### Red check (this session)

14/24 funerary khipu bear red cords (58%) vs 165/586 admin (28%). Heaviest: 1000020
(92 red cords), 1000018 (55), 1000025 (44), 1000235 (18). Red remains a funerary
genre flag (median 0% in every admin cluster per document-types.md), but it does
not co-locate with the AB:Es marker signs (§B3).

### What popped vs baseline

1. **R4 asymmetry** (22.7–29.2% vs 73.7%) — different color discipline. → different-grammar
2. **s-twist-E enrichment, batch-robust** (3.1x within UR, z=+19.6) — direction-marked
   sign system. → linguistic (weak sense)
3. **Divider runs 2x admin** with weak fixed schemas — sectioned free sequences. → narrative-adjacent structure
4. **AB:Es cross-khipu marker**, positional-diffuse, depth-working, red-independent. → linguistic (weak sense)
5. **Standard decimal intact** (99.0% head-final); Quechua typological mappings hold.
   → funerary khipu are literate in the standard system, not a broken register

## 3. Verdicts

**Hypothesis A — Narrative (story/log documents): MEDIUM-LOW.** The divider-run
sectioning (70.8%) and positive lag-1 runs on 7 specimens are journal-consistent,
and the white-run idiom (1000045) directly echoes 1000368's dividers. But funerary
khipu are *deeper and more color-rich* than the flat journal template, lack fixed
record schemas, and their numerals are standard decimal — nothing here requires
story content. Compatible with commemoration logs; not evidence of them.

**Hypothesis B — Linguistic (language/sign encoding): MEDIUM.** The batch-robust
s-twist-E enrichment plus the cross-khipu AB:Es/W:Es marker system (fixed
color×direction identity, positionally free, working at depth, independent of red)
is a systematic non-numerical sign layer — the strongest linguistic-adjacent
signal in the corpus. But the inventory is tiny (a register/direction code, per
repeated-signs.md's own conclusion), and no linear-syntactic tests fire (T1/T2
null). "Sign system" yes; "language encoding" not demonstrated.

**Live alternative — different-admin-grammar (mortuary administration): MEDIUM.**
Leymebamba khipu come from mummy bundles; grave-good lists are administrative
documents of a mortuary context. Red + depth + divider runs + a dedicated marker
sign all fit "inventory of the dead" as well as they fit narrative. The 18
misassigned-as-inventory khipu may have been *correctly* recognized as inventory-like
by the old scheme and wrongly assumed to be *warehouse* inventory. This alternative
is not distinguished from A/B by any check run here.

**Fiber data gap:** OKR does not systematically record fiber species per cord; the
literature claim (camelid wool reserved for narrative khipu, khipu-grammar-rules.md
§2.4) and the Collata epistle parallel cannot be tested from this database. Marked
as untestable, not as evidence.

## 4. Falsification criteria

- **H_A falsified by:** a funerary specimen showing strict accounting closure
  (subsidiary values summing to parent values across the document); physical
  re-examination showing divider runs are post-depositional color loss rather
  than maker intent; or fixed tabular schemas with published commodity constants.
- **H_B falsified by:** AB:Es shown to correlate with cord damage/repair notes
  (knotting habit, not sign); the s-twist enrichment collapsing in a new
  transcription batch independent of Urton/Ascher; or marker positions shown
  random under a cord-length-weighted null.
- **Mortuary-admin alternative falsified by:** knot-value analysis showing no
  countable-quantity semantics at all (values random/decorative); or grave-good
  archaeology from Leymebamba showing bundle contents that don't match cord counts.

## 5. Strip visualizations

`structural-spec/funerary-strips/` (conventions follow `make_*_strip.py`: color
sequence left→right, bar height = decoded value, gold ring = direction-marked
figure-eight sign, red border = red cord):

- [1000018-strip.html](funerary-strips/1000018-strip.html) — AB 95% dominant, period-2
  regularity 0.91, 2 divider runs, 55 red cords, 28 marker signs. Strongest
  journal-format candidate in the funerary corpus.
- [1000020-strip.html](funerary-strips/1000020-strip.html) — deepest funerary khipu
  (max level 5), 8 divider runs, 92 red cords, 13 markers.
- [1000025-strip.html](funerary-strips/1000025-strip.html) — largest (874 cords),
  MB dominant, 9 divider runs, 44 red cords, 12 markers.
- [1000045-strip.html](funerary-strips/1000045-strip.html) — white-run dividers
  (W 94.7%), period-2 0.94; the 1000368 divider-idiom analog.
- [1000023-strip.html](funerary-strips/1000023-strip.html) — deep AB/MB mix, 8
  divider runs; paired with 1000024 (R6-failing top cords).

## 6. AB:Es neighborhood-function and sequence tests (2026-10-16 session)

Charles's hypothesis: the AB:Es marker is a *function* of its neighboring cords
(like a formula cell), or marks a computation over them, or participates in
sentence-like formulaic sequences. Three pre-registered branches, all run
in-session against `okr-khipu.db` via
`structural-spec/abes_neighborhood_test.py` and
`structural-spec/abes_sequence_test.py` (both preserved, deterministic, seed-fixed).
Method rules honored: hierarchy from CORD_LEVEL, order from CORD_ORDINAL, never
PENDANT_FROM; type-aware decoding via `decoder.decode_cord`.

Data note: `ascher_cord_color` carries duplicate/conflicting rows per cord
(multiple transcriptions; 42 cords in this corpus). Analysis uses one entry per
cord (canonical color = most frequent CD_1, tiebreak preferring the sign set
{AB,W,B}); token identification uses any-match on color rows, reproducing §B3
exactly (AB:Es n=131, W:Es n=49). W:Es carried as secondary set throughout.

### 6a. Neighborhood features vs null (branches a–d)

For each token, the ±2 cord neighborhood at the same level (ordered by
CORD_ORDINAL): decoded neighbor values, colors, knot types, derived features.
Null: 15 random cords per token from the same khipu and level, excluding all
marked-sign cords (n=1965 AB:Es nulls, 735 W:Es nulls). Effect sizes reported,
not just p-values.

| feature | AB:Es tok | null | h / d | W:Es tok | null | h / d |
|---|---|---|---|---|---|---|
| neighbor-sum mean | 81.5 | 93.1 | d=-0.03 | 1163.5 | 551.9 | d=0.15 |
| P(any neighbor = 0) | 0.672 | 0.635 | h=0.08 | 0.673 | 0.593 | h=0.17 |
| P(color transition ±2) | 0.634 | 0.709 | h=-0.16 | 0.918 | 0.883 | h=0.12 |
| P(neighbor has S knot) | 0.389 | 0.466 | h=-0.16 | 0.673 | 0.657 | h=0.03 |
| P(neighbor has L knot) | 0.832 | 0.819 | h=0.03 | 0.918 | 0.901 | h=0.06 |
| P(neighbor has E knot) | 0.733 | 0.661 | h=0.16 | 0.510 | 0.574 | h=-0.13 |

No feature distinguishes token neighborhoods at more than a weak level. The
largest signal anywhere is AB:Es neighbors carrying figure-eight knots slightly
more often (h=0.16, z=1.69) — a mild contextual enrichment, not a function.
Branches (a)–(d): nothing here is a function of the neighborhood.

### 6b. Computed-value hypothesis (branch e) — REJECTED

Pre-registered candidates over the ±2 neighborhood's decoded values v1..v4
(cord order), bounded to yupana-level math (no multi-digit hand multiplication,
no crypto; a hit must be visible without a computer): (1) decimal concatenation,
(2) sum, (3) alternating sum v1−v2+v3−v4. Complete neighborhoods only
(AB:Es n=117, null n=1724). Verdict rule: SUSTAINED only on codebook-like
vocabulary restriction or digit structure clearly beyond null.

| candidate | tok vocab ratio | null vocab ratio (1-per-token) | tok range95 | null range95 |
|---|---|---|---|---|
| concat | 0.89 | 0.86 | 4,001,148 | 5,423,490 |
| sum | 0.43 | 0.41 | 372 | 227 |
| altsum | 0.40 | 0.40 | 249 | 88 |

Token neighborhoods are exactly as diverse as ordinary neighborhoods — no
vocabulary collapse, ranges as wide or wider, no digit structure beyond null
(leading-digit homogeneity χ² unremarkable; top values the same small numbers
in both groups). The eye-catching altsum=0 rate at tokens (16/117, 14%) matches
the null rate (13.5%) — it is the arithmetic of small neighbor values, not
steganography. (A naive 15x-null comparison suggested restriction, but that was
window-overlap autocorrelation among the 15-per-token nulls; the 1-per-token
null removes it. Noted as a methods caution.)

Branch (e): REJECTED. No pre-registered computation distinguishes AB:Es sites.

### 6c. Sequential structure (branch f) — REJECTED

Per khipu L1 sign subsequence in cord order (marked = S/U-twist E on AB/W/B;
alphabet at L1: AB:Es ×58, W:Es ×21, AB:Eu ×2; 14/24 khipu carry ≥1 L1 sign).
Bigrams/trigrams mined corpus-wide; null = 1000 within-khipu shuffles each.

No n-gram survives the null. The most frequent bigram, AB:Es→AB:Es (n=44,
7 khipu), has empirical p=0.77 — fully explained by AB:Es's 72% unigram share.
Best trigram p=0.15 (AB:Es→W:Es→AB:Es, n=3). Frame scan finds only degenerate
frames (e.g. AB:Es–*–AB:Es with 36/39 fillers = AB:Es itself: runs, not
[name][verb] formulae). Cap at trigrams honored; nothing to extend.

Branch (f): REJECTED. No sentence-like sequential structure in the sign stream.

### 6d. Verdict

**Function-of-neighbors: REJECTED. Computed-value: REJECTED. Sequential
structure: REJECTED.** AB:Es occurrence is not predicted by local cord features,
encodes no pre-registered neighborhood computation, and participates in no
formulaic sequences beyond unigram frequency. The §B3 independent-sign reading
stands — and is strengthened: the marker fires independently of everything
measured about its surroundings. Falsification of *this* verdict would require
a neighborhood feature, computation, or sequence pattern, drawn from the same
pre-registered family, that separates tokens from level-matched nulls at a
large effect size; three were tried and all failed.
