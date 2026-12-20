# Khipu survey workstream: 1000588 divider architecture + Sparse Working Ledger probe

**Date:** 2026-10-15
**DB:** ~/workspace/quipu-analysis/okr-khipu.db (619 khipu)
**Method rules honored:** hierarchy from CORD_LEVEL, order from CORD_ORDINAL, type-aware knot decoding (L-turns=units, S-counts=tens+); all quantitative claims from checks run in this session; no existing files rewritten.

---

## PART A — 1000588 (MNAAHP 29934, HP055, provenance unknown; cluster: deep_sparse_mixed; school: SCH11)

### A.0 Critical data-quality finding (frames everything below)

**NUM_TURNS is NULL for every knot on this khipu.** The type-aware decoder therefore returns low-confidence/None for ~85% of cords — not because the khipu is anomalous, but because the transcription recorded knot types and cluster positions without turn counts. Exact values are unrecoverable from the database; positional digit structure (S-counts per decimal place, L/E presence in units, cluster counts) is fully intact. All value statements below are digit-profile estimates (S-count = digit, L = unknown units digit u ∈ 1..9), not decoded values.

Consequence: 1000588's membership in `deep_sparse_mixed` (Type 4) is a **classification artifact of decode failure**, not true sparsity. Cords with zero knots: 27/189 = **14.3%** (white cords only: 17/158 = 10.8%) — nowhere near the 56% zero-rate defining the sparse cluster. The clustering features (decode_rate, val_median) collapsed because the decoder returned None.

### A.1 Divider map (fresh query, no restoration)

Color sequence by CORD_ORDINAL (1–189): 151 W, 31 MB, 4 PG, 3 AB, 1 unrecorded (ord 86, blank cord with no color entry).

**24 MB divider runs** at ordinals: (12,13), (23), (25,26), (38,39), (49), (51), (63), (73), (75,76), (88), (98), (100,101), (111), (113), (123), (125), (135), (149), (159), (163), (173), (175,176), (186), (188,189).

These delimit **24 white sections** (all-W except PG accents in the 11-sections and AB intrusions in the tail):

| # | ords | n | # | ords | n | # | ords | n | # | ords | n |
|---|------|---|---|------|---|---|------|---|---|------|---|
| 0 | 1–11 | 11 | 6 | 52–62 | 11 | 12 | 102–110 | 9 | 18 | 150–158 | 9 |
| 1 | 14–22 | 9 | 7 | 64–72 | 9 | 13 | 112 | 1 | 19 | 160–162 | 3 |
| 2 | 24 | 1 | 8 | 74 | 1 | 14 | 114–122 | 9 | 20 | 164–172 | 9 |
| 3 | 27–37 | 11 | 9 | 77–87 | 11 | 15 | 124 | 1 | 21 | 174 | 1 |
| 4 | 40–48 | 9 | 10 | 89–97 | 9 | 16 | 126–134 | 9 | 22 | 177–185 | 9 |
| 5 | 50 | 1 | 11 | 99 | 1 | 17 | 136–148 | 13 | 23 | 187 | 1 |

Macro-rhythm: **(11, 9, 1) × 4**, then **(9, 1, 9, 1, 9)**, then tail **(13, 9, 3, 9, 1, 9, 1)**. No cords were inserted, moved, or emended to obtain this — every divider is present in the data as recorded. This supersedes the prior seven-cord/13-block restoration attempts (which inserted "restored" MB cords and swapped ordinals 162/163).

### A.2 Section homogeneity test (the "dividers = category labels" hypothesis)

**The 9-cord record schema** (10 instances: §1,4,7,10,12,14,16,18,20,22). Position-wise signature agreement across all 10:

- pos 1: variable — 8 distinct (3-place heads: E1|S9|S1, L1|S7|S1, L1|S6|S1, L1|S8|S1, L1|S1|S9, L1|S2|S9…)
- pos 2: near-constant — E1|S1 / L1|S1 / E1|S2 (3 distinct)
- pos 3: blank spacer (2 distinct: empty vs one L1|S2)
- pos 4: **[S1]** (9/10; 1 blank in degraded tail record)
- pos 5: **[S4]/[S5]** (2–3 distinct)
- pos 6: **[L1|S2|S2]** (9/10)
- pos 7: **[L1|S2]** (9/10)
- pos 8: **[L1|S3]** (9/10)
- pos 9: **[L1|S6]/[L1|S7]** (tens digit varies 2/3/6/7)

**The 11-cord record schema** (4 instances: §0,3,6,9) = the same 9-schema (positions 4–9 identical: S1, S4/S5, L1|S2|S2, L1|S2, L1|S3/S2, L1|S5/S6 — 1–2 distinct signatures per position) **plus 2 tail cords**: pos 10 = PG-accented cord (L1|S4 / S2 / S3 / blank), pos 11 = W (L1|S1 / L1|S3).

**The 1-cord sections** (§2,5,8,11,13,15 = ords 24,50,74,99,112,124): all **[L1|S3]** — identical. Tail 1-cords (174: L1|S6; 187: L1|S7) differ slightly.

**The dividers themselves**: all MB (color-homogeneous); mixed blank/knotted. Knotted dividers carry small digit-profiles: L1|S3 (~30+u), S5|S4 (~54), S2|S1 (~21), S3 (~30), L1|S4 (~40+u), S1 (~10), L1|S3|S4 (~430+u). Whether any divider encodes a section total is **untestable** — NUM_TURNS is NULL.

**Verdict on "dividers = category labels": FALSIFIED.** Dividers do not separate categories with distinct content profiles. Every multi-cord section instantiates one repeated record schema (3 variable head cords + 6 near-constant core cords); the 1-cord sections are copies of one cord. There is one category, repeated ~14 times — dividers are **record separators**, not category labels.

### A.3 Value scale (digit-profile estimates)

- Record heads: ~10–200 (E1|S9|S1 = 191 confirmed by decoder; L1|S7|S1 ≈ 170+u; L1|S1|S9 ≈ 190+u)
- Constant core: S1 ≈ 10; S4/S5 ≈ 40/50; L1|S2|S2 ≈ 220+u; L1|S2 ≈ 20+u; L1|S3 ≈ 30+u; L1|S6/S7 ≈ 60/70+u
- Overall range tens to low hundreds. Above Type 1's envelope (median 2, max ~22, 99% < 20), below Type 2's (median 80, max ~981). Div-by-10 tendency untestable (turns NULL).

### A.4 Composite segmentation

Two segments, same scribal system, different execution:

- **Main body, ords 1–135 (§0–16):** clean (11,9,1)×4 + (9,1,9,1,9) rhythm; 9-records have ≤1 blank; constant core intact.
- **Tail/addendum, ords 136–189 (§17–23):** same divider idiom and 9-record schema, but (a) AB color accents appear (137, 148, 161 — the only AB on the khipu); (b) a 13-cord record (§17: 9-schema + doubled head/tail cords) and a 3-cord fragment (§19: 160–162); (c) the three tail 9-records (§18,20,22) each have exactly 3 blanks at positions 3, 4, 7 — including normally-constant core positions (pos 4 = [S1], pos 7 = [L1|S2] elsewhere). Either unfinished records (template laid out, fields un-knotted → "working document" signature) or localized knot loss; the database cannot distinguish.

Type the main body; the tail is the same schema with degradation/unfinished fields — not a second document type.

### A.5 Is the divider idiom a one-off? (SCH11 check)

No. Flat, MB-rich SCH11 co-members show the same "colored divider cords separating white record blocks" idiom: **1000312** (89 cords, 23 MB; white runs separated by MB/KB dividers, incl. terminal MB×12 run + 13 W) and **1000544** (98 cords, 18 MB; white runs of 6–8 cords separated by MB+KB divider pairs). Record widths differ (6–8 vs 9/11) and they use KB (black) alongside MB, but the architectural idiom — colored separator cords between fixed white record blocks — is a **school-level scribal convention**, not a 1000588 idiosyncrasy.

### A.6 PART A VERDICT

**1000588 is NOT a distinct document type. It collapses toward the Type 1 (register) family with dividers as a local/school scribal habit — and it was never a Type 4.**

1. **Not Type 4:** 14.3% blank (10.8% on white cords) vs 56% defining the sparse cluster; its Type-4 membership is a decode-failure artifact (NUM_TURNS NULL → decoder None → collapsed features).
2. **Not a "divided/category ledger" type:** the section-homogeneity test falsifies category labeling — one record schema repeated, dividers are record separators.
3. **Not Type 2 or 3:** depth 1 (no hierarchy), no color-grouping, value scale tens-to-hundreds (no warehouse scale, no round-number signal testable).
4. **Type-1-family:** flat, small-value, fixed-width entity records (9/11 fields per record vs Type 1's 2-cord groups — more fields per entity, same document kind). The divider architecture (colored separator cords) is functionally equivalent to Type 1's fixed color groups — both are record-delimitation idioms — and is attested as a scribal convention in SCH11 co-members.
5. **Composite:** segment before typing — main body (ords 1–135) + tail addendum (136–189, same schema, unfinished/degraded). Whole-khipu labels are valid only after this segmentation; the tail's blank-core pattern is the one part of 1000588 that genuinely resembles the "working document" condition.

The prior seven-cord restoration (unresolved 195/196 contradiction) is **superseded and should be retired**: the divider structure it tried to reconstruct by inserting MB cords is fully present in the un-emended data.

---

## PART B — Sparse Working Ledger (deep_sparse_mixed, n=172): subset probe

### B.0 Method

Pulled the 172 IDs from `khipu-clusters-2026-10-11.csv` (CLUSTER_NAME=deep_sparse_mixed). Fresh per-khipu features computed this session on a scratch copy of the DB (`/tmp/okr-work.db`, throwaway indexes only; production DB untouched): cord counts, max CORD_LEVEL, blank-cord rate (zero knots), NUM_TURNS coverage on L/E-type knots, knot-cluster place counts, color-run counts along L1 ordinals. Then a purpose-built bulk type-aware decoder (same rules as `decoder.py`: L-turns=units, S-counts=tens+, E/EE=1) decoded all 19,230 cords → per-khipu decoded zero-rate, value median/max, div-by-10 rate, cord-level decode-failure rate.

### B.1 Journal overlap

Cross-check against `structural-spec/journal-hunt/journal_candidates.csv` (20 candidates): **8 overlap**, IDs: **1000040, 1000103, 1000183, 1000259, 1000331, 1000342, 1000368, 1000586**.

Per the journal hunt's own sub-grouping: true journals = 1000103, 1000368, 1000183 (flat/sectioned, values 0–6/0–11/0–145); small/ambiguous = 1000259, 1000342, 1000040; wide-range = 1000586; symbol candidate = 1000331 (not a journal — see B.2). Independent structural check this session: the flat ones (1000259, 1000342: max level 1; 1000103: level 2) show high color-run counts (106–119) consistent with delimiter-sectioned layouts.

**Cross-workstream flag:** 1000586 is a journal candidate by MI (sequential dependency) but has decode_fail = 0.767 — 100% of its L/E knots lack NUM_TURNS, so its *value sequence* (0–231 in the candidate table) is unreliable. The journal workstream should treat 1000586's sequentiality as structural (color/order-based) only, or re-derive values with digit profiles.

### B.2 Symbol string — 1000331 (non-tabular, n=1 confirmed)

Structure (fresh queries): 171 cords, max level 2, 5 colors (AB 104, W 49, MB 27, BG 13, PK 6), 112 color runs. Knot inventory: 157 L, 14 E, 21 S. **114/141 knotted L1 cords carry exactly one L knot; 136/157 L knots have exactly 2 turns** (mode dominance 80%). Decoded values are near-constant (median 2, max 42, zero-rate 0.141 — it is *not* sparse in values). The information is carried by the **color sequence**, not the knot values — a color-sequence symbol string, consistent with the journal hunt's "language candidate" note. This is a genuine non-tabular type, but currently a singleton in this corpus (no second member found: a corpus-wide mode-dominance + color-variety screen returned only journals-with-E=1 and decode-failures besides 1000331).

- Structural definition: flat, multi-color, ≥70% of knotted cords single-knot, ≥70% of L/E knots sharing one turn count, decoded value variance ≈ 0, color runs ≈ n/1.5.
- Members: 1000331 only.
- Confidence: medium (structure is unambiguous; function — linguistic vs tallied symbols — is not).
- Falsification: find a second member with the same signature; or show the color sequence is random (runs test on color order).

### B.3 Transcription artifacts — decode-failures (n=13)

Khipu with cord-level decode-failure rate ≥ 0.5 under the type-aware decoder, caused by **NUM_TURNS missing on essentially all L/E knots** (verified 100% NULL for 1000564, 1000593, 1000586; 1000588 in Part A): **1000310, 1000486, 1000489, 1000563, 1000564, 1000570, 1000575, 1000586, 1000588, 1000591, 1000593, 1000628, 1000633**.

These are not sparse documents — they are *undecodable transcriptions*. Their "56% zeros" cluster signature is the decoder returning None/0 on missing data. 1000588 (Part A) proves the point: dense Type-1-family register, 14% truly blank, misclustered. The other 12 cannot be typed from the database at all; physical re-examination (or re-transcription with turns) is the only fix. This is a *data* condition, not a document condition — distinct from both "type" and "working/degraded."

### B.4 Data-entry artifacts — near-blank khipu (n=4 core + 6 marginal)

Cords and colors recorded, essentially no knots — the sparse-cluster analogue of the 17 excluded Dallas stubs:

- Core (blank-cord rate ≥ 0.9): **1000056** (42 cords, 4 colors, exactly **1 knot** in the entire khipu), **1000077** (281 cords, 3 colors, 25 knots), **1000241** (86 cords, 2 colors, 27 knots), **1000571** (55 cords, 6 colors, 20 knots, turns also NULL).
- Marginal (blank 0.7–0.9, could be extreme degradation instead): 1000231, 1000321 (1227 cords/35 colors — the largest khipu in the set, mostly blank), 1000407, 1000567, 1000615, 1000616.

Cannot distinguish "blank form" from "knots not entered" from the database — same epistemic status as the Dallas stubs. Excluded from typing either way.

### B.5 Probed and absent

- **Unary tallies** (single-S-knot dominant): no coherent family. S-heavy members (1000615, 1000616) are mostly-blank with scattered small values — degraded sparse, not tallies.
- **Flat grids** (regular 2-D cord lattice): none found; no member shows row×column regularity.
- **Constant-value strings beyond 1000331**: none (screen in B.2).
- **Second divider-idiom family beyond SCH11**: not probed corpus-wide (out of scope); 1000588's idiom attested in SCH11 co-members only.

### B.6 The residual: 142/172 remain "condition, not kind" (82.6%)

After removing the 8 journal-overlap, 12 net-new decode-failures, and 10 near-blanks (30 unique), **142 khipu (82.6%)** remain genuinely sparse tabular documents: median decoded zero-rate 0.49, value max median 73, mostly level 2 (88/142) with 35 reaching level 3–5. Their profile — sparse, small values, mixed depth — is consistent with the document-types.md reading: active working documents (unfilled fields) or degraded Types 1–3 (deep ones like 1000340 with 149 subsidiaries read as degraded Type 3; flat small-value ones as degraded Type 1). 47 of the 142 have zero-rate < 0.3 (not sparse at all — mild misclassification within the cluster); 36 have zero-rate ≥ 0.7 (the genuinely sparse core). No further non-tabular family was found in the residual.

### B.7 Fraction summary

| Bucket | n | % of 172 | Status |
|---|---|---|---|
| Sequential journals (journal-hunt overlap) | 7 | 4.1% | Non-tabular type (separate workstream verifying) |
| Symbol string (1000331) | 1 | 0.6% | Non-tabular type candidate (singleton) |
| Decode-failure transcription artifacts | 13 | 7.6% | Unclassifiable from DB (data condition) |
| Near-blank entry artifacts | 10 | 5.8% | Unclassifiable from DB (cf. Dallas stubs) |
| Residual: sparse tabular ("condition not kind") | 142 | 82.6% | Working documents or degraded Types 1–3 |
| **Unique resolved out of "condition"** | **30** | **17.4%** | |

Note: 1000586 appears in both journals and decode-failures; 1000331 in both journals-overlap and symbol. Unique counts used above.
