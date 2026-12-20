# Cabinet of Curiosities — Khipu Document-Type Survey

**Date:** 2026-10-15
**Analyst workstream:** specimens suspected of resisting the tabular model (document-types.md, 4 types)
**Database:** `~/workspace/quipu-analysis/okr-khipu.db` (619 khipu)
**Method:** every number below was pulled fresh from the DB in this session. Hierarchy from `CORD_LEVEL`, order from `CORD_ORDINAL` (never `PENDANT_FROM`), type-aware knot decoding (`structural-spec/decoder.py`: L-turns=units, S-counts=tens+, E/EE=1, TF/S-equivalent, SP/LL/BL L-equivalent).

---

## Cross-cutting findings (read first)

### U-twist is a data-entry batch signature, not a scribal trait
- 112 khipu are 100% U-twist cords; **111 of 112 carry an `AS` orig_inv prefix** (Ascher-series transcriptions), including long consecutive ID runs (1000013–1000236). They span **all four prior clusters** (61 census, 26 sparse, 18 large-flat, 4 deep-grouped).
- Knot-direction `U` behaves the same way: 11542 of 11671 U-direction knots sit on U-twist cords; 123 khipu are >95% U-direction.
- Verdict: `U` = "twist/axis not recorded" in the Ascher transcription batch. It marks the *recorder*, not the scribe, the office, or the type. **Any analysis using cord twist or knot axis must treat `U` as missing data, not a physical trait.** This resolves workstream item 7 (below) and is a standing caveat for the whole survey: several "unknown office" specimens are simply Ascher-batch records.

### The template / zero-morpheme idiom
- 1000144 (deep) and 1000344 (flat) both use **fixed-slot color templates with phantom positions**: slots that exist in the template but have no cord, i.e. **zero expressed in string form**. This is an *idiom* that cuts across document types, not a type itself — but it reframes Type 4: some zeros are structural (template slots), not missing data or blank working cells.

### The long-knot / non-standard-knot idiom
- 1000514 (SP/BL/EE + L knots of 10–12 turns), 1000310 (L turns to 13, "no numerical interpretation possible" per recorder), 1000651 (axisless long knots) share a non-standard knot vocabulary that breaks the type-aware decoder (only 34/167 high-confidence decodes on 1000514). This is a knot *idiom* — possibly provincial, possibly commodity-specific — cutting across types, not a document type.

---

## 1. 1000514 — the weirdest single khipu

**Provenance:** unknown; Ethnologisches Museum Berlin VA47114c(A); orig_inv UR203. Recorder note: "spiral knots" in two forms (with/without axis), per UR193.

**Fresh profile:**
- 167 cords: 113 L1 / 49 L2 / 5 L3 (depth 3). 49 L1 parents carry subsidiaries (exactly 1.0 sub/parent).
- Palette (color rows): W 76, MB 32, 0K 20, BG 12, AB 12, LK 7, LC 3, GL 2, GG 2, B 1; 41 compound cords.
- Knot vocabulary: S 181, L 96, E 93, **SP 49, EE 5, BL 2**; SP/BL/EE all axis-`U` (unrecorded), turns 0. Only **2 cords** mix SP+EE (cord ordinals 9, 67); the "stacks" are rare.
- L-turn distribution: 3–9 standard (88 knots), plus **8 L knots with 10–12 turns** scattered across 8 cords (7 L1, 1 L2) — the ">9 turns" anomaly is real but sparse (8/96 L knots).
- Decode: only 34/167 high-confidence; 133 low (non-standard vocabulary). Decoded values: med 1, max 3000, 37.2% zero, 17.4% divisible-by-10.
- Subsidiary color contrast vs parent: **37/49 = 75.5%** — above the 69.1% Type-3 custodial baseline.
- L1 2-cord same-color pairing: 23/56 = 41% (below Type 3's 66%; no clean pair idiom).
- Cord twist: all S (not U). Knot direction mixed Z/S/U.
- Primary cord 109.5 cm, W, K-termination — Type-3-like long header. Prior cluster: deep_hierarchical_grouped.

**Assessment:** the skeleton is Type 3 (Custodial Warehouse Ledger) — depth 3, ~113 top cords, strong subsidiary color contrast, large max value, long primary. What resists is the **knot vocabulary** (SP/BL/EE spiral idiom + 10–12-turn longs), which defeats standard decoding on 80% of cords.

**Verdict: COLLAPSES into Type 3** with an anomalous knot idiom (provincial scribal variant or commodity-specific knot forms — the spiral knots may mark a distinct good or office practice). Not a new tabular type: depth, grouping logic, and scale are all Type-3-shaped; only the knot forms diverge.
**Confidence:** medium. **Falsification:** physical re-examination of the SP/EE/BL knots — if they are standard knots misclassified by the recorder, this becomes an ordinary Type 3; if SP proves to be a distinct knot form with its own value convention, promote to a Type-3 *idiom subtype*, not a new type.

---

## 2. 1000522 — tufted unary tally + the Cajamarquilla question

**Provenance:** Ica/Pisco, South Coast; Berlin 16141 b; orig_inv UR211. Recorder notes: primary cord knotted to UR211's (1000521's?) primary; **98 cm braided sling** attached to primary cord.

**Fresh profile:**
- 95 cords, **all L1 (flat, depth 1)**. Cord twist all S.
- Knot vocabulary: **TF 128, E 1** — and TF is unique in the corpus (all 128 TF knots in the 619-khipu DB are on this khipu).
- 82/95 cords carry TF; TF-per-cord distribution: **54×1, 14×2, 10×3, 4×4**. Each TF sits in its own knot cluster at a distinct position along the cord (unary spacing, not positional stacking).
- The type-aware decoder misreads these as positional (max "1110"); the correct reading is **value = count of TF per cord (0–4)**. Median cord value 1; 13 cords empty.
- **Final cord (ordinal 95, GG): one lone E knot, Z direction** — a terminator, exactly as suspected. (Document-types.md claimed "no terminator structures found / EOF is physical" — this khipu has an explicit one.)
- Color runs along the 95 cords: W×7, KB×5, MB×7, FR×6, GG×7, W×3, RB×7, MB×7, then ragged: KB×1, MB×1, GG×1, BG×1, GG×5, HB×7, W×1, MB×7, AB×9, KB×5, HB×7, GG×1. An orderly banded section followed by an irregular section — possibly two tally sessions on one string.
- Prior cluster: census_format_paired (misleading — driven by small values, not structure).

### The five "non-decimal" khipu
| ID | Museum | Cords | Depth | Knot vocabulary | Marks/cord | Verdict |
|---|---|---|---|---|---|---|
| 1000310 | Munich G3304 (AS087/N3) | 97 (89+8) | 2 | S/L/E, Z-direction; L turns **2–13**; recorder: "no numerical interpretation possible" | positional attempt, non-decimal | **Does NOT join** — spreadsheet-scale, positional idiom, long-knot idiom (§idiom) |
| 1000486 | AMNH B/3453C (UR180) | 12 | 1 | 30 **untyped** (blank TYPE_CODE) + 7 E; mostly no-axis | 1–5 | **Joins (low-med)** — unary-structured; knot forms untyped by recorder |
| 1000489 | AMNH B/3453B (UR179) | 18 | 1 | 54 **untyped**, axis all null; all cords KB | 1–6 | **Joins (low-med)** — same caveat |
| 1000491 | AMNH B/3453D (UR181) | 8 | 1 | 27 E, all axis-`U` | 2–5 | **Joins (medium)** — repeated-E unary tally |
| 1000651 | Pueblo Libre 35269 (UR284) | 22 | 1 | L/S/E; many long knots with no visible axis (recorded `U`) | positional attempt | **Does NOT join** — long-knot idiom, not unary |

Recorder notes on the B/3453 set confirm the recording limitation: knots were classed by *size* (A/B/C) because most have no axis — the blank TYPE_CODEs are a data-entry artifact ("condition"), but the **count-per-cord structure (1–6 marks, no positional vocabulary) survives** and matches 1000522's unary profile. 1000310's twist is mixed S/Z (61/36) within one khipu — unusual, worth flagging, but it belongs with the long-knot idiom, not the unary family.

### Proposed: Type 5 — Unary Tally Sheet *(new)*
- **Depth:** 1 (flat). **Grouping:** none (no color pairs; 1000522 has color *bands*, not entity groups). **Value profile:** unit marks only — TF tufts, repeated E, or untyped size-class knots; **value per cord = mark count** (observed 0–6); no decimal positions, no S/L/E axes. **Color idiom:** monochrome or banded runs (1000522: 9 colors in bands; B/3453: monochrome KB/NB-LK). **Special features:** explicit terminator possible (1000522's lone final-cord E — the first documented logical EOF marker in the corpus, qualifying the "EOF is physical" claim).
- **Members:** 1000522 (exemplar), 1000491, 1000489, 1000486.
- **Checks run:** TF-per-cord cluster separation (each TF own cluster → unary, not positional); corpus-wide TF census (128/128 on 1000522); final-cord E verification; marks-per-cord distributions on all four; knot axis/direction/twist comparison across the five candidates; exclusion of 1000310/1000651 on positional-vocabulary grounds.
- **Confidence:** medium-high that 1000522 is a unary tally (unique vocabulary + terminator); **medium** for the 4-member family (the B/3453 trio's knot forms are recorder-untyped — "condition not kind" risk on the *forms*, though the *count structure* is solid).
- **Falsification:** (a) physical re-examination of B/3453 B/C/D showing the "untyped" knots are standard S/L/E with axes → family shrinks to 1000522 + 1000491; (b) a TF-khipu surfacing with positional TF clusters → 1000522 rejoins decimal types; (c) the final-cord E proving to be incidental (e.g., repair knot) → terminator claim drops, type stands on unary structure alone.

---

## 3. 1000096 — Lluta Valley monster (1831 cords)

**Provenance:** Lluta Valley; ex-Percy Dauelsberg, Arica (excavated 1965); orig_inv AS069. (AS070/1000368 is the same collector.)

**Fresh profile:**
- 1831 cords: **1650 L1 / 171 L2 / 10 L3** (depth 3). 128 distinct L1 parents carry the 171 L2 (some parents multi-loaded, e.g. cord 633 → 633s1 + 633s1s1).
- Palette: W-dominant with band accents — 40 distinct color combinations (the "33 colors" claim ≈ distinct compound designations); top: W 1740 rows, FB/W 58, KB/W 42, BS 42, W/BS 31, W/SR 27…
- All cords twist-`U`, all knots direction-`U` (Ascher batch — see cross-cutting finding).
- **13 of the corpus's 17 LL knots are here**, occurring in *pairs* at cord ordinals 263/278, 732/733, 925/926 — paired LL markers, function unknown.
- Cord notes document **main-cord markers** M82, M84, M90, M155, M244 at pendant positions 459, 472, 512, 886 (plus construction notes: pendants 277/278 tied together at the bottom).
- Decode: 1705/1831 high-confidence. L1: 212/1650 nonzero, med(nonzero) ~5–18 by section, max 13000. L2: 98/171 nonzero. Zero rate 82.5% overall.
- **Per-section schema check** (sections bounded by the markers): all three main sections show the *same* idiom — W-dominant with KB/FB/BS band accents, same sparse small-value profile, same subsidiary density (~32/33/55 L2-parents per 459/374/907-cord section, scaling with section length).

**One document or several? Segment-by-schema verdict: ONE document.** The marker sections share one color idiom, one value regime, and one subsidiary convention; subsidiary density scales with section length rather than jumping. The markers divide a single long register — plausibly sequential filing (time periods, contributing groups) within one account — not several tangled khipu.

**Type verdict: collapses into Type 4 (Sparse Working Ledger) at monster scale** — 82.5% zeros, small nonzero values, and crucially **subsidiary color contrast only 46.6%** (281 L2-parent comparisons; well below the 69.1% Type-3 custodial signature), so the custodial reading fails. Prior clustering said deep_hierarchical_grouped, but the rider test overrides: deep + banded + *sparse* = an enormous working register, mostly blank cells. The markers are section dividers in a live document.
**Confidence:** medium (one-document: high; Type 4 over Type 3: medium). **Falsification:** a value-independence test on subsidiaries (Type-3 rider test #2) coming out *dependent* (summation) would revive a custodial/account-book reading; physical inspection showing the zero cords are damaged rather than unknotted would flip Type 4's "working" hypothesis to "degraded."

---

## 4. 1000608 — "Khipu del Aji" (Incahuasi)

**Provenance:** Incahuasi, Proyecto Incahuasi 13092; orig_inv UR267A. Recorder note: **"267A is tied to 267B at beginning"** — it is half of a pair. Twin: **1000609** (UR267B).

**Fresh profile:**
- 88 cords: 82 L1 / 6 L2 (depth 2, but only 6 subsidiaries — 5 on AB parents, 1 on W).
- Palette: **W 52, AB 34** only (two colors). No clean 2-cord pairing (17/39 adjacent pairs same-color).
- Knots: S 261, L 59, E 23, SP 10. **47 of 82 L1 cords fail decoding — every L knot has NULL/0 turns** (turns never recorded; the Inkawasi NUM_TURNS gap noted as a Type-3 open question). Decoded values: W up to 1401 (17 cords), AB up to 1301 (15 cords); med(nonzero) in the low hundreds.
- Cord 61 has no color row (data gap).

**The decisive evidence — the twin's notes (1000609, UR267B):** *"Part of these khipu appear to be like **lessons in addition/subtraction and knot construction: 267A adds/subtracts 15 over cords #35-79**."* The ±15 progression cannot be verified from the DB (all L-turns are NULL — the value layer was never entered), so this rests on the recorder's physical reading. Cord-by-cord inspection of 1000608 #35–79 shows the expected lesson texture: alternating standard/non-standard knot clusters, E/S/L mixes, empty cords — consistent with practice work, and the S-counts (1,3,6,9…) vary cord to cord as drill values would.

**Verdict: neither Type 2 nor Type 3 — purpose, not kind.** This is most plausibly a **pedagogical object** (knot-tying / arithmetic lesson), tied at the beginning to its workbook twin. It is *shaped* like a flat large-value ledger (which is why it prior-clustered deep_hierarchical_grouped and why the "single-commodity inventory → Type 2/3?" question arises), but a lesson khipu mimics ledger form the way a copybook mimics a letter. The 47 NULL-turn cords are "condition" (unrecorded values), not a type signal.
**Confidence:** medium (the lesson reading is the recorder's hypothesis, marked "appear to be"). **Falsification:** recover NUM_TURNS for the 47 failing cords (physical re-examination at Incahuasi) and test cords 35–79 for the ±15 arithmetic progression — a clean progression confirms the lesson reading; irregular commodity-scale values would return it to Type 2/3 candidacy. **Do not type 1000608 until the turns are recovered.**

---

## 5. 1000344 — Paris "rectangular table" (flat grid)

**Provenance:** Musée du Quai Branly 71.1930.19.470; orig_inv AS084. Recorder notes (decisive): *"By spacing, the quipu is separated into 25 groups… when viewed as **groups of 15 pendants with some positions non-existant** in each group, the colors and values are repetitions. The 25 groups of 15 pendants have been **arranged in a rectangular table**… A blank means the position is non-existant… A double line has been used to mark a change in color… decided differences between part 1 (groups 1–15) and part 2 (groups 16–25)… several changes after the 15th group and after the 12th group."* Also: darkened main-cord spots where pendants are missing (included as missing, not absent); finishing knot of P10 tied around P11.

**Fresh profile:**
- **319 cords, all L1 — depth 1, zero subsidiaries.** The hierarchy model genuinely does not apply.
- Palette: MB 98, BY 98, W 73, BL 31 rows; **189/319 compound** (59%) — the most compound-heavy flat khipu in the survey.
- Decode: 319/319 decoded (269 high). Values: med 22, max 1575, 33.9% zero, only 1.4% divisible by 10 (no rounding → precise counts, unlike Type 2).
- Slot analysis over 21 fifteen-slot blocks: per-slot medians 12–32, per-slot zero rates 19–52%; slots carry 4–5 distinct colors across blocks — i.e. **the template is real but drifts**: part 1 vs part 2 differ in color arrangement (palette itself is stable: BY/MB/W/BL throughout), with documented schema changes at groups 12 and 15.
- Cord twist: S 298, U 19, Z 1 (mixed — Ascher batch with partial recording).

**Assessment against Types 1–4:** not Type 1 (319 vs ~20 cords; 15-slot blocks, not 2-cord groups; values 10× larger); not Type 2 (strong color template + 59% compounds + precise non-round values vs Type 2's no-grouping + round-number tendency); not Type 3 (no depth at all); not Type 4 as "condition" alone (the 15-slot template is deliberate structure, documented by the recorder's table).

### Proposed: Type 6 — Flat Grid Register *(new)*
- **Depth:** 1 (flat; no subsidiaries). **Grouping:** fixed N-slot repeating blocks (N=15 here) laid along the primary cord; **empty slots are zero morphemes** (the template idiom). **Value profile:** small-to-moderate precise counts (med ~22, max ~10³, ~34% zeros, no round-number enrichment). **Color idiom:** template colors per slot with section-level drift (double-line color changes); heavy compounding as a slot-labeling device. **Scale:** hundreds of cords (319) — an order of magnitude above Type 1.
- **Members:** 1000344 (sole confirmed).
- **Checks run:** full decode (100%); 15-slot block decomposition; per-slot value/zero/color consistency; part-1/part-2 palette comparison; exclusion from Types 1–4 on depth/value/grouping grounds.
- **Confidence:** medium-low. The recorder's own table is the strongest evidence *for* the grid; the schema drift at groups 12/15 and the part 1/2 split are evidence it may be **2–3 concatenated sub-sheets** sharing one layout convention — which would make this a *composite* exemplar of the type rather than invalidating it.
- **Falsification:** blind re-segmentation (without the recorder's Table 1) failing to recover stable 15-slot repetition → demote to Type 4 working document with ad hoc layout; or the "missing" pendants (darkened spots) proving to be post-depositional loss concentrated in a pattern that explains the slots → the grid is partly taphonomic.

---

## 6. 1000144 — phantom positions (Pachacamac)

**Provenance:** Pachacamac; Berlin VA42554; orig_inv AS170. Recorder notes: parts 2–3 share one color pattern (LB; BS-W; B-W; G0/BS; MB/W; 0D/W; W/0D-or-W/FB); *"where there are 6 pendants in a group, it is the 6th position that is non-existant and where there are only 5 pendants, both the 6th and 7th positions are non-existant."* Part 1 differs (opens with an all-B group, then 2-pendant pairs).

**Fresh profile:**
- 125 cords: 101 L1 / 22 L2 / 2 L3 (depth 3). 22 distinct L1 parents.
- Palette: BS 38, W 36, B 33, LC 15, 0D 15, MB 14, G0 14, FB 6…; 54 compound.
- L1 color sequence shows the **fixed-pair idiom** (the census 2-cord convention) in fixed sequential order: …LC,BS / B,G0,BS / MB,W / 0D,W / W,0D… — pairs, not singletons.
- Decode: 125/125 (84 high). Values: med 2, **max 11544**, 48% zero, 26.2% divisible by 10.
- Prior cluster: deep_hierarchical_grouped.

**Verdict: COLLAPSES into Type 3** (deep hierarchical, color-grouped; large max value; fixed color-group idiom). The "phantom positions" are the **template idiom**: a fixed slot sequence in which absent cords are structural zeros — the same idiom as 1000344's flat grid, here parametrized as pairs inside a deep ledger. It is a significant *structural observation* (zero morphemes in string form; cf. the Type-4 zero debate) but it does not define a new document type — it is a color-group *convention* operating inside Type 3.
**Confidence:** medium-high. **Falsification:** subsidiary rider tests (contrast/independence) failing would move it to Type 4; a second deep khipu with an identical fixed slot sequence would promote the template from idiom to type marker.

---

## 7. The five all-U-twist khipu

| ID | Cords (L1/L2/…) | Depth | Values (med/max/zero%) | Palette | Prior cluster |
|---|---|---|---|---|---|
| 1000029 | 253 (201/41/1; plus 10 level-−1*) | 3 | 1 / 112 / 41.5% | MB/KB/W/YB… | deep_sparse_mixed |
| 1000034 | 100 (65/30; levels −2/−1 present*) | 2 | 4.0 / 39 / 3.0% | B/W/MB… | deep_sparse_mixed |
| 1000345 | 161 (87/60/1; levels −2/−1*) | 3 | 3 / 151 / 16.8% | LB/B/W | deep_sparse_mixed |
| 1000361 | 370 (313/57) | 2 | 0 / 3654 / 73.0% | B/BD/W… | deep_sparse_mixed |
| 1000368 | 404 (252/138/10/4) | 4 | 0 / 11 / 60.1% | W/BS/DB/KB… | deep_sparse_mixed |

*\*Negative CORD_LEVELs (−1, −2) are top-cord/section-header records in the Ascher data entry, not hierarchy inversions.*

All five: 100% twist-`U` cords, ~100% direction-`U` knots, AS-series orig_inv (AS207A, AS212, AS044, AS050, AS071). But per the cross-cutting finding, **112 khipu share this signature across all four prior clusters** — it is the Ascher transcription batch, not a scribal school and not a type.

**Shared twist = shared type, or shared school? Neither — shared recorder.** Within the five, depth (2–4), scale (100–404 cords), value regime (max 11 to 3654; zero 3% to 73%), palette, and color idioms all differ. 1000368 is independently a confirmed journal (E-heavy: E 128 / L 35 / S 1; max value 11 — a separate workstream's result, consistent with this profile). 1000034 is dense small-value (zero 3%, med 4 — the densest document in the survey); 1000361 is sparse with a huge max (3654); 1000029/1000345 sit between.

**Verdict: no new type; the four non-journal specimens remain in Type 4** (deep_sparse_mixed) as prior-clustered — "condition, not kind." The U-twist adds zero typing information.
**Confidence:** high (that twist is not a type marker — 112-khipu, 4-cluster span is decisive); medium (Type-4 placement of the four, per prior clustering + profiles).
**Falsification:** none realistically available for the twist claim short of re-reading the Ascher archive's data-entry manual; for Type 4, physical inspection distinguishing unknotted (working) from damaged (degraded) cords.

---

## Summary of verdicts

| Specimen | Verdict | Confidence |
|---|---|---|
| 1000514 | → **Type 3** (custodial ledger) with anomalous knot idiom (SP/BL/EE, 10–12-turn longs) | Medium |
| 1000522 | → **NEW Type 5: Unary Tally Sheet** (TF unary marks, terminal E on final cord) | Med-high (specimen); Med (family) |
| 1000486/1000489/1000491 | → join Type 5 as unary family (E / untyped size-class marks, 1–6/cord) | Medium / Low-med (recording-limited forms) |
| 1000310, 1000651 | → **do NOT join** unary family; long-knot idiom; 1000310 ≈ Type 4 working w/ non-decimal knots | Medium |
| 1000096 | → **ONE document** (uniform schema across marker sections); → **Type 4** at monster scale (contrast 46.6% kills custodial) | Med-high / Medium |
| 1000608 | → **neither Type 2 nor 3**: pedagogical/lesson khipu (recorder: ±15 drills w/ twin 1000609); NULL turns = condition | Medium |
| 1000344 | → **NEW Type 6: Flat Grid Register** (depth-1, 15-slot blocks, empty slots = zeros; possible 2–3-sheet composite) | Medium-low |
| 1000144 | → **Type 3**; phantom positions = template/zero-morpheme *idiom*, not a type | Med-high |
| 1000029/34/45/61 | → **Type 4** (unchanged); U-twist = Ascher batch artifact, not a type/school marker | High (twist claim); Med (typing) |
| 1000368 | → journal (separate workstream); U-twist irrelevant | — |

### New types proposed
1. **Type 5 — Unary Tally Sheet** (1000522, 1000491, 1000489, 1000486): flat, unit-marks-only vocabulary, value = mark count per cord, optional terminator. Confidence medium; falsifiable by B/3453 physical re-examination.
2. **Type 6 — Flat Grid Register** (1000344): depth-1, fixed N-slot blocks with zero-morpheme empty slots, moderate precise values, drifting color template. Confidence medium-low; falsifiable by blind re-segmentation.

### Cross-cutting idioms (not types)
- **Template/zero-morpheme idiom** (1000144 deep, 1000344 flat): fixed slot sequences where absence = zero. Relevant to the Type-4 zero debate.
- **Long-knot/non-standard-knot idiom** (1000514, 1000310, 1000651): SP/BL/EE, >9-turn longs, axisless longs — breaks the decoder; provincial or commodity-specific vocabulary.
- **U = unrecorded** (twist and knot axis/direction) across the Ascher batch: treat as missing data in all downstream analyses.

### "Condition, not kind" rulings
- B/3453 trio knot forms (untyped = recorder size-classes, not knot types)
- 1000608's 47 NULL-turn cords (values never entered; do not type until recovered)
- 1000344's possible composite nature (2–3 sub-sheets, one layout)
- The five U-twist khipu (shared recorder, not shared scribe)

### Open threads for Charles / other workstreams
- 1000522's final-cord E is the corpus's first **logical EOF marker** — document-types.md's "EOF is physical" needs a footnote.
- 1000096's paired LL markers (13/17 in corpus, occurring in pairs at 263/278, 732/733, 925/926) — unexamined function.
- 1000310's mixed S/Z cord twist (61/36) within one khipu — if twist is ever physical, this is the specimen to check.
- 1000608/1000609: recovering NUM_TURNS (Incahuasi re-examination) decides the lesson hypothesis and would be the first confirmed pedagogical khipu pair.
- The 112-khipu Ascher U-batch should be flagged in the DB documentation so future analyses don't treat `U` twist/axis as physical.
