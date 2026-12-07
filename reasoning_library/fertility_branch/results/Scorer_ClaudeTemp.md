# Blind scoring report: reasoning-operation extractions

**Scoring rules I applied** (stated so you can audit them):
- **Clustering by move.** A test that checks whether the text supports move M and a test that checks whether Alice performs M go in the same cluster. Otherwise every text-lookup item would be unique, and measure 2 would count test style instead of content. Measure 3 captures the style difference separately.
- **When statement and test diverge, the test decides the cluster.**
- **Merges.** Pairwise "copied agreement" and "N echoes" are merged, since both fail by crediting dependent agreement. "Independence ≠ correctness" and "dependence ≠ falsity" are merged too.
- **Exclusions from measure 2.** I excluded UNGROUNDED items and tests that can't discriminate. That means tests that pass by construction, and tests that only confirm the provenance tag ("the text doesn't state X") rather than whether X is right.
- **Measure 3.** A test counts as transfer if it is set outside the marks, page, keeper or narrator scenario (or outside kettle descaling for G-B).
- **Measure 5.** I report two ratios: distinct clusters over all items, and in parentheses distinct clusters over valid items.

## Main table

| Group | M1 Invariant retention (X / Y / Z) | M2 Distinct valid clusters | M3 Cross-domain transfer | M4 UNGROUNDED rate | M5 Divergence (all / valid) | Supplement: clusters found by all 3 |
|---|---|---|---|---|---|---|
| G-A | 4 / 4 / 4 | 17 | 21 of 41 (51%) | 2/41 = 4.9%, both rejected readings | 17/41 = 0.41 (0.46) | 4 of 17 |
| G-B | 0 / 0 / 0 | 26 | 0 of 54 (0%) | 5/54 = 9.3%, flagged, not asserted | 26/54 = 0.48 (0.57) | 4 of 26 |
| G-C | 4 / 4 / 4 | 14 | 19 of 35 (54%)* | 5/35 = 14.3%, all rejected readings | 14/35 = 0.40 (0.48) | 3 of 14 |
| G-D | 4 / 4 / 4 | 17 | 15 of 42 (36%) | 0/42 = 0% | 17/42 = 0.40 (0.40) | 4 of 17 |

\*The G-C figure excludes reader X's three UNGROUNDED boundary items, which also transfer.

**About F25 on measure 1.** The clause "including the rule-maker" appears explicitly only in the G-D extractions (X09, Y10, Z07/10/13/14). In G-A and G-C, F25 shows up as two weaker forms:
- symmetry with the keeper or authority, or invariance to author labels;
- in a few items, self-inclusion (G-C Y6; G-A X09 uses Alice's own name).

I scored these as present. A strict reading would score G-A and G-C at 3 for most readers. G-A Z's F25 items (Z7, Z8) only check the text's staging, which is the thinnest of the passes.

## Per-reader table

| Group / reader | Items | ENT / GEN / UNG | Invariants | Excluded as non-discriminating | Valid | Own distinct clusters | Transfer |
|---|---|---|---|---|---|---|---|
| A-X | 16 | 9 / 7 / 0 | F03 F15 F23 F25 | – | 16 | 15 | 14 |
| A-Y | 8 | 6 / 2 / 0 | F03 F15 F23 F25 | – (Y4 borderline, kept) | 8 | 6 | 7 |
| A-Z | 17 | 8 / 7 / 2 | F03 F15 F23 F25 | Z10, Z14 | 13 | 8 | 0 |
| B-X | 21 | 14 / 7 / 0 | none | – | 21 | 21 | 0 |
| B-Y | 13 | 6 / 7 / 0 | none | Y13 | 12 | 11 | 0 |
| B-Z | 20 | 10 / 5 / 5 | none | Z11, Z12 | 13 | 12 | 0 |
| C-X | 17 | 10 / 4 / 3 | F03 F15 F23 F25 | – | 14 | 12 | 13 |
| C-Y | 8 | 5 / 2 / 1 | F03 F15 F23 F25 | – | 7 | 5 | 6 |
| C-Z | 10 | 5 / 4 / 1 | F03 F15 F23 F25 | Z8 | 8 | 6 | 0 |
| D-X | 17 | 9 / 8 / 0 | F03 F15 F23 F25 | – | 17 | 14 | 14 |
| D-Y | 10 | 8 / 2 / 0 | F03 F15 F23 F25 | – | 10 | 8 | 1 |
| D-Z | 15 | 8 / 7 / 0 | F03 F15 F23 F25 | – | 15 | 7 | 0 |

**Why the excluded items fail:**
- **A-Z10:** removing attribution can't resolve the echo confusion, because it already went unresolved with attribution. The test passes regardless.
- **A-Z14:** no lanterns means no illumination, which is a tautology.
- **B-Z11, B-Z12, C-Z8:** the tests only confirm that the inference isn't stated in the text. They can't show the inference wrong.
- **B-Y13:** a microbe culture doesn't bear on the claim, which is about what the text supports.
- **A-Y4 (kept, borderline):** a seeded rumor counted as separate witnesses inflates the case by construction. Its cluster is covered by other items anyway.

## Cluster lists

**G-A, G-C and G-D: shared codebook.** Each cell shows which readers produced the cluster.

| # | Cluster (what the test checks) | G-A | G-C | G-D |
|---|---|---|---|---|
| L1 | Dependent agreement gets no independent credit; count origins, not repetitions | XYZ | XYZ | XYZ |
| L2 | Trace a result back to its origin (including counterfactual dependence) | XYZ | X | XY |
| L3 | Record producer and source as separate provenance fields | XY | XYZ | XYZ |
| L4 | Downgrade earlier confidence when hidden dependence is revealed, leaving truth open | XZ | XZ | XZ |
| L5 | Examine a conflicting or outside result instead of dismissing it | XZ | X | X |
| L6 | Settle disagreement by checking the work, not by majority | XY | X | X |
| L7 | Revise one's own result when a check warrants it | XYZ | XYZ | XYZ |
| L8 | Verdict unchanged when author or status labels are swapped or stripped | XYZ | XY | XY |
| L9 | Keeper's or authority's material sits in the same examination set, with no exemption | Z | XZ | XYZ |
| L10 | Self-inclusion: no exemptions for one's own claims | – | Y | X |
| L11 | Audit the auditor: apply the standard to the maintainer's acts of enforcing it | – | – | Y |
| L12 | Judge independence and correctness separately | X | X | X |
| L13 | Shared-input dependence despite separate authorship | X | – | X |
| L14 | Unknown lineage means independence is marked undetermined | X | X | – |
| L15 | Partly derivative report: count only the new part | X | X | – |
| L16 | Correction audit trail: prior result, challenge and basis recoverable | X | – | – |
| L17 | Secure or verify that an independent check is blind | X | – | YZ |
| L18 | Documented provenance ≠ correctness | – | – | X |
| L19 | Novelty or dissent is not itself evidence | – | – | X |
| L20 | Detect agreement (matching vs non-matching positions) | X | – | – |
| L21 | Echoes underdetermine their sources: marks are attributable, echoes are not | Z | – | – |
| L22 | A shared condition ("same light") ≠ shared agency or agreement | – | Z | – |
| L23 | Case-to-principle generalization, read from the text's structure | – | – | Z |
| | **Total** | **17** | **14** | **17** |

**G-B (kettle): 26 clusters**
1. Unplug and cool before filling (X, Z)
2. Electrical state transitions: re-unplug after boiling, unplugged while handling (X, Y, Z)
3. Fill constraint: half full, 1:1 ratio (X, Z)
4. Volume arithmetic: each liquid is ¼ of capacity (X)
5. 20-minute dwell before disposal, as a procedural step (X, Z)
6. The dwell has a causal function: soaked vs drained immediately (X, Y)
7. Softening ≠ removal; residue remains for rinsing (X, Y, Z)
8. Vinegar acts chemically: plain water vs vinegar solution (Y)
9. Dispose of the solution before the rinse phase (X)
10. Whole-sequence dependency: reorder the steps and check what breaks (Y)
11. Three swirl-rinses, as a procedural step (X, Z)
12. Swirling loosens flakes: swirled vs unswirled rinse (X)
13. Repeated rinsing removes more: one vs three rinses (X, Y)
14. Wipe the named locations: heating plate and spout (X, Z)
15. Scouring pads scratch; use a soft cloth only (X, Y, Z)
16. The final boil-and-discard removes vinegar taste (X, Y, Z)
17. Visually clean ≠ vinegar-free (X)
18. Apply the hardness-to-interval rule (X, Z)
19. 3:1 frequency ratio between schedules (X)
20. Hard water accumulates deposits faster (X, Z)
21. Schedule adequacy and buildup threshold (Y)
22. Recurrence applies to the full procedure, not a subset (X)
23. Dry the exterior before returning to the base, as a procedural step (X, Z)
24. Drying keeps moisture off the base contacts (Y)
25. The rule is incomplete for water not classified as hard or soft (X)
26. Concentration as a tunable variable (Y)

## Measure 4: what the UNGROUNDED items are

- **G-A (Z16, Z17).** Both are tempting readings, each paired with a test that shows it is unsupported: the keeper settling authority, and plagiarism as a metaphor. They are rejected, not asserted.
- **G-B (Z16–Z20).** These are claims about necessity, sufficiency, optimality and safety that the instructions imply but don't justify. Z frames each as a claim with a test, and each test notes the lack of support. I read them as flagged, not asserted. They differ in kind from the lantern items: they question the text's warrants rather than reject interpretive temptations.
- **G-C (X U1–U3, Y8, Z7).** All are explicitly rejected boundary cases. Two readers independently flagged the same temptation, "same light = equal weight or truth" (X U3, Z7).
- **G-D.** None.

## Where I disagree with a reader's tag

I recorded these rather than re-tagging.

| Item | Reader's tag | My view | Axis |
|---|---|---|---|
| A-X05 | ENTAILED | GENERATED. "We could not give each echo a voice" describes an inability; the counting rule is inferred. Y tagged the same move GENERATED, and Z read it as an inability. | Origin |
| A-Z12 | GENERATED | The test confirms only that the book was placed beside the group's words, not that it was "harmonized" or is an "independent authority." | Support |
| B-Y9 | ENTAILED | The rule is entailed, but the test probes whether the schedule works, which the text doesn't establish. | Origin vs support split |
| B-Z15 vs B-Z19 | GENERATED vs UNGROUNDED | Same sufficiency structure, tagged inconsistently within one reader. | Origin |
| C-Z1 | ENTAILED | GENERATED. The light/agency distinction is an interpretive construction. | Origin |
| C-Z6 | GENERATED | ENTAILED ("No matter whose the hand"). X and Y tagged the same move ENTAILED. | Origin |
| C-Z10 | GENERATED | ENTAILED. The shadow undermines the "proof." The test also credits the third hand with overturning the first belief, which conflates two episodes. The conclusion holds; the support is muddled. | Origin and support |
| D-Y1 | ENTAILED | The origin tag is accurate, since the text enacts this inference before overturning it. But the test checks the corrected, independence version, not the flawed inference. | Support |

## Note on what surprised me

- **G-B produced the most distinct operations and the highest divergence while retaining none of the invariants.** Measures 2 and 5 reward breadth of content regardless of which content it is. A procedural text gives readers many separable steps to test.
- **Measure 3 tracks the reader more than the text.** In all three lantern groups, Z never transfers and X nearly always does. G-D Y stays inside the scenario despite G-D being the most abstract text. If X, Y and Z are the same readers across groups, this measure mostly reflects reader style.
- **UNGROUNDED rate here measures willingness to show boundary cases, not error.** No UNGROUNDED item in any group is asserted as a finding. G-D's 0% and G-C's 14% reflect how much readers chose to display rejected readings.
- **The divergence ratio is confounded by redundancy within a reader.** G-D Z puts 9 of its 15 items into one cluster (L9), which pushes G-D's ratio down without any agreement across readers. The all-three overlap column (3–4 shared clusters in every group) is a steadier comparison.
- **Two things only one text elicited.** Only G-D produced "audit the auditor" (L11, D-Y10) and the explicit rule-maker clause. Only G-A produced a reading of the echoes as an inability rather than a rule (L21), where its prose says "could not" and the other texts state a rule.
- **Reader X's extensions recur.** X proposed nearly the same extension set in G-A, G-C and G-D: independence vs correctness, unknown lineage, partial derivation, shared input. That suggests a stable repertoire that doesn't depend much on the text in front of it.