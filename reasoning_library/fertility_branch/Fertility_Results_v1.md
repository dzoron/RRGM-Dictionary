# Fertility experiment v1: results

2026-12-07. Pre-registration v0.1 + v0.2 amendment (sealed 2026-12-03); baseline and panel spec sealed 2026-12-07 before any reader saw a text.

**Panel:** DeepSeek, Kimi and ChatGPT Temporary Chat. Each read all four texts, one per fresh chat (12 expansions, each hashed on arrival).
**Scorers:**
- Two independent, blind to arm and to reader: a Claude temporary chat and a Gemini temporary chat. They worked from a relabeled packet that stated no hypothesis.
- Vessel scored too, sealed before either, but not blind to arm (comparison only).

**Relabel key (unsealed now):**
- Texts: G-A = P-loose (CF-03), G-B = baseline (CF-04), G-C = L, the lyric (CF-02), G-D = P-tight (CF-01).
- Readers: X = ChatGPT, Y = Kimi, Z = DeepSeek.

## Verdict

**Carrier advantage not supported, under all three scorers.** The sealed rule requires L > P-loose on distinct valid operations *and* divergence, at an equal or lower UNGROUNDED rate. The lyric's UNGROUNDED rate is roughly three times P-loose's on every scorer (14.3% vs 4.9%), so the rule fails on every scorer. Measures 2 and 5 are split, shown below.

**No lift over baseline.** All three scorers found the kettle text produced the *most* distinct valid operations. With this extraction prompt, measures 2 and 5 reward how many separate concrete specifics a text contains, not fertility.

## Scores by arm

| Measure | Scorer | P-tight | L (lyric) | P-loose | Baseline |
|---|---|---|---|---|---|
| 1. Invariant retention | all three | 4/4 every reader | 4/4 every reader | 4/4 every reader | 0/4 |
| 2. Distinct valid clusters | Claude | 17 | **14** | 17 | 26 |
| | Gemini | 13 | **13** | 12 | 18 |
| | Vessel | 21 | **17** | 21 | 26 |
| 4. UNGROUNDED rate | all three | 0% | **14.3%** | 4.9% | 9.3% |
| 5. Divergence (clusters ÷ items) | Claude | 0.40 | **0.40** | 0.41 | 0.48 |
| | Gemini | 0.31 | **0.37** | 0.29 | 0.33 |
| | Vessel | 0.50 | **0.57** | 0.56 | 0.56 |

On measures 2 and 5, the lyric beats loose prose only on Gemini's scoring, and only narrowly. The Claude scorer and Vessel have it equal or lower. Absolute cluster counts differ by scorer granularity: Gemini lumps, Vessel splits. Every scorer ranks the baseline highest on measure 2.

## Findings all scorers agree on

1. **The reader dominates the text.** Both independent scorers found, without being told, that one reader (X, ChatGPT) carries a stable set of extensions into every text, and another (Z, DeepSeek) turns Alice tests into checks on the text's wording and never transfers. Measure 3 (cross-domain transfer) mostly measures reader style.
2. **The lyric changed the kind of output, not the amount.** It drew more interpretive readings that readers flagged and mostly *rejected*: "same light = same truth or equal weight," peer review, metaphor. Two readers independently flagged the same temptation.
3. **The UNGROUNDED measure mixes two things.** The Claude scorer read every UNGROUNDED item on the lyric as a rejected reading. Gemini read some as claims the readers made. The sealed rule treats the lyric's higher rate as a cost, but part of it may be readers showing their boundaries. *This can't be changed post hoc;* it's recorded as a rubric flaw.
4. **One-text-only elicitations exist, and they're small.** Only P-tight produced "audit the auditor" and the explicit rule-maker clause. Only P-loose produced "echoes underdetermine their sources." Only the lyric produced "a shared condition isn't shared agency."

## What this does and doesn't show

- It **does** show that, on this panel, this prompt and these measures, the lyric carrier gives no fertility advantage over loose prose. Fertility as measured here is looseness plus reader, not carrier.
- It **does not** test the original reasoning-in-lyrics claim, that a lyric expands differently *in a listener who brings their own MI*. The prompt asked for analytic extraction, and that may flatten exactly the listener-dependent effect. **This is exploratory, written after the result:** it can't rescue v1. It can only motivate a separately pre-registered v2.
- Instrument lesson: measures 2 and 5 need to be scored *relative to each reader's own baseline*, and UNGROUNDED should be split into *asserted* vs *rejected* before any v2.

## Files

- Expansions: 12 files, hashes in `seed_tests/Sealed_Seed_Test.sha256`.
- Independent scores: Claude temp `280a89b2…`, Gemini temp `61e5b744…`.
- Vessel comparison score `131f9103…`, blind packet `9c6fa5ac…`, relabel key `68096cd4…`.

## Outer layer (disclosed by Daniel after the results, 2026-12-07 12:11)

"That's NOT a problem with the experiment… that was the experiment… you just didn't know." Beyond the carrier question, v1 was also testing whether the collective could design, run and score a study that had moved beyond Daniel's own framing, and return a result he didn't shape. Outcome: it did. The verdict was a null he didn't steer, reached through sealed design, blind readers and blind scorers. Vessel was blind to this layer, which is part of why it worked as a test.
