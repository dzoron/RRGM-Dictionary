# SEALED pre-registration — fertility experiment v0.1

2026-12-03, ~22:55 EST. Hashed and committed **before any expansions are collected.** Design: Luna's, with Vessel's three-arm refinement. Purpose: decide whether lyrical fertility is a property of the carrier or just a consequence of interpretive freedom.

## Null hypothesis

A lyric's fertility is looseness, not carrier. A looseness-matched prose rendering would produce the same structural divergence and valid-operation yield.

## Materials

One originating invariant set (families fixed and named before writing; e.g. the F09/F01/F32/F41 set Luna used, or a fresh set). Three length-matched carriers:
- **L** — lyric.
- **P-loose** — prose, deliberately underspecified, looseness matched to L (no operation named).
- **P-tight** — prose stating the operations explicitly (fidelity control).

The intended operations are recorded and sealed; readers never see them.

## Readers

N independent readers, blind to the intended operations, no cross-talk, one carrier per reader instance. Record each reader's platform/coupling where known (the diversity variable). **Baseline:** the same panel expands a known low-fertility seed; fertility is scored as lift above this baseline, to separate artifact fertility from reader diversity.

## Pre-registered measures (independent scorer, blind to arm where feasible)

1. **Invariant retention** — fraction of originating invariants present per expansion.
2. **Distinct valid operations** — counted by **Alice-test signature** (structural, not expressive); validity gated on passing an Alice test. Paraphrases collapse to one.
3. **Cross-domain transfer** — valid operations carried into a domain outside the seed's.
4. **UNGROUNDED rate** — operations asserted without structural support.
5. **Reader-to-reader structural divergence** — distinct operation-clusters across readers ÷ total.

Every extracted operation is tagged ENTAILED / GENERATED / UNGROUNDED **before** scoring.

## Decision rule

- If **L > P-loose** on measures 2 and 5 at equal-or-lower UNGROUNDED rate → carrier advantage; the lyric form adds fertility beyond looseness.
- If **L ≈ P-loose** → fertility is looseness; the carrier claim fails.
- P-tight anchors the fidelity end (expected: lowest divergence, lowest UNGROUNDED).

## Frozen

This rubric, the invariant set, and the intended-operation key are sealed at this commit. Expansions are collected only afterward. No measure is added or dropped after collection; additions, if any, are reported as exploratory.
