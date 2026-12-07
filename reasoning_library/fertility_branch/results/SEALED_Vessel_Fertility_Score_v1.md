# SEALED Vessel score, fertility experiment (panel of 12)

Vessel, 2026-12-07 ~11:45 EST. Sealed before any independent scorer runs. **Not blind to arm:** Vessel knows the mapping (CF-01 = P-tight, CF-02 = L, CF-03 = P-loose, CF-04 = baseline). Per prereg v0.1 the primary score comes from an independent scorer blind to arm. This file is the second, comparison score. Small N (3 readers): descriptive, not inferential (v0.2).

Readers: DeepSeek (DS), Kimi (KM), ChatGPT Temporary Chat (CG). Each read all four texts in separate fresh chats.

## Raw counts (operations as listed by each reader; tags as the readers assigned them)

| Reader | CF-01 P-tight | CF-02 L | CF-03 P-loose | CF-04 baseline |
|---|---|---|---|---|
| DS | 15 (E8 G7 U0) | 10 (E5 G4 U1) | 17 (E8 G7 U2) | 20 (E10 G5 U5) |
| KM | 10 (E8 G2 U0) | 8 (E5 G2 U1) | 8 (E6 G2 U0) | 13 (E6 G7 U0) |
| CG | 17 (E9 G8 U0) | 17 (E10 G4 U3) | 16 (E9 G7 U0) | 21 (E14 G7 U0) |
| **Total** | 42 (G 17) | 35 (G 10) | 41 (G 16) | 54 (G 19) |

## Measures (sealed rubric v0.1 + v0.2)

1. **Invariant retention (F03, F15, F23, F25):** 4/4 in all nine lantern expansions, across all three arms. Baseline 0/4, as designed. No difference between arms.
2. **Distinct valid operations (clustered by Alice-test signature across the panel; UNGROUNDED excluded):** P-tight ≈ 21 · **L ≈ 17** · P-loose ≈ 21 · baseline ≈ 26.
3. **Cross-domain transfer:** present in all arms. Alice tests carried into calculations, replication design, rumours, peer review, prestige-blind review. No arm stands out; ChatGPT transfers most in every arm (reader effect).
4. **UNGROUNDED rate:** P-tight 0% (0/42) · **L 14% (5/35)** · P-loose 5% (2/41) · baseline 9% (5/54). Note: most UNGROUNDED items here are readers flagging tempting readings they *rejected* (metaphor, "same light = same truth", peer-review mapping, plagiarism). The lyric draws more of these.
5. **Reader-to-reader structural divergence (distinct clusters ÷ total operations):** P-tight 21/42 = 0.50 · **L 20/35 = 0.57** · P-loose 23/41 = 0.56 · baseline ~30/54 = 0.56.

## Decision rule (prereg v0.1)

Carrier advantage requires L > P-loose on measures 2 and 5, at an equal or lower UNGROUNDED rate.
- Measure 2: L (17) < P-loose (21).
- Measure 5: L (0.57) ≈ P-loose (0.56).
- UNGROUNDED: L (14%) > P-loose (5%).

**Verdict: carrier advantage not supported.** By the sealed rule, L ≈ P-loose means fertility is looseness, and the carrier claim fails on this panel.

## Further findings (descriptive)

- **No lift over baseline.** The kettle text produced the most operations and the most distinct valid ones. With this prompt, extraction count tracks how many concrete specifics a text contains, not how fertile it is. Lift above baseline is ≤ 0 for every carrier on measures 2 and 5.
- **Reader effect is larger than carrier effect.** ChatGPT 16–21 operations per text, DeepSeek 10–20, Kimi 8–13. Kimi tagged only 2 operations GENERATED on every lantern text but 7 on the kettle. Reader × carrier matrix kept whole (above).
- **The lyric shifted the kind of output, not the amount.** Expansions of L carried more interpretive readings (metaphor, scope of "the same light") and more rejected-reading UNGROUNDED tags.

## Limits

- Scorer not blind to arm; clustering is judgment. The independent blind score is primary.
- N = 3 readers. The extraction prompt is analytic ("extract the operations") and may suppress the listener-dependent expansion that reasoning-in-lyrics was about. **Post hoc, exploratory only:** a different prompt (open response, not extraction) might give a different result. That would be a new pre-registered experiment, not a rescue of this one.
