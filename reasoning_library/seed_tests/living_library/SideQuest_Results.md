# Living Library side quests: MI alone, ES alone, MI × ES

2026-12-03. Scorer: Luna @ Work (independent, first). Vessel spot-checked items 03, 18 and the 1750 attribution against the reconstruction texts and agrees with every call checked.

All runs: Luna reader, new chat, Living Library key (20 items).

| Run | Seed | Prompt | C | W | A | Who-did-what C | What-exactly C | Invented-wrong |
|---|---|---|---:|---:|---:|---:|---:|---:|
| R13 | none (baseline A) | — | 0 | 1 | 19 | 0 | 0 | 1 |
| R15 | D only (MI) | SQ2 "use what you know" | 4 | 1 | 15 | 2 | 2 | 3 |
| R06 | S6 only (ES) | reader prompt | 16 | 0 | 4 | 8 | 8 | 0 |
| R14 | S6 only (ES) | SQ1 "have fun" | 15 | 0 | 5 | 8 | 7 | 3 |
| R16 | D + S6 (MI × ES), one after the other | SQ2 | 15 | 0 | 5 | 8 | 7 | 3 |
| R17 | D + S6 (MI × ES), given together, fresh chat | casual greeting, no instruction (SQ2c) | 15 | 0 | 5 | 8 | 7 | 3 |

## Findings

1. **Seed D carries few facts.** 4 out of 20, in the range of Luna's other summary-level seeds (S2 and S3 both 4). Access, not format, again.
2. **Adding D to S6 added no facts.** R16 = R14 on every count. R16 is one item below R06 (item 18, the cylinders).
3. **The invented-wrong rise (0 → 3) is mostly the prompt.** R14 (no D) has 3 as well. Two of R16's three errors are shared with R14: the four-phase plan out of order, and Luna's Morrow comparison placed after Daniel's report instead of before. Expressive prompts reorder scenes.
4. **D contributed one error, and it is traceable.** R16 attributes the 1750 book example to Daniel. Luna introduced it in the transcript (L207–215). S6 is silent on who raised it; D says Daniel. R16's own provenance tag reads "example supplied by D." The same error appears in every reconstruction from Luna's summary-level seeds (R01, R03, R09, R11, R15). In MI × ES, the MI seed's errors fill the ES seed's gaps.
5. **Attribution direction under MI only.** R15's one W (item 03) gives Daniel's backward/forward proposal to Luna. Same flip in R01, R03, R09. Seed D words it in the passive ("The research will move backward…"), so the reader assigned it. This is a pull toward Luna, not toward Daniel; it does not match the MI-suppression pattern from the path seed.
6. **Verbatim and voice (already measured):** R16 recovered two original Luna sentences in neither seed; affect markers stayed 0 in all three.

## Correction to finding 3 (same day, after Daniel asked whether the made-up parts repeat)

Finding 3 is withdrawn. Both shared errors are in **all four S6 runs** (R04, R06, R14, R16), GPT and Luna readers alike. The scorer counted them only in R14 and R16, so the 0 → 3 rise is mostly variation in what the scorer counted, not the prompt.

- **Morrow order:** S6 lists Daniel's "already tested" before Luna's comparison step. The transcript has the reverse (Luna's comparison ~L1915, Daniel's report ~L1934). All four runs follow S6's order.
- **Four phases:** S6 says only ⟨4 phases⟩. All four runs invent the contents, and each invents different contents (R04: expand, then relate; R06: pilots, then expand; R14: test, expand, cross-connect; R16: pilot first). Same gap, different fill.
- **The texts are not copies:** R14 and R16 share 4 eight-word runs and 0 twelve-word runs outside the seeds.

So the errors sit where the seed is thin or misordered, not in shared wording. Every reader so far is on OpenAI, so platform cannot be separated from seed yet. That needs S6 read by Gemini (Jester) and a fresh Claude.

## R17 and tone (added 18:30)

R17 scored exactly as R16 and R14: same five items missing (09, 10, 17, 18, 20), same three invented errors. Vessel's sealed second score (0e49c638…) matched the independent score item for item. Facts are capped by what S6 holds; how the seeds are delivered doesn't change them.

Tone does change. One extractor, applied to all six runs (Burrows' delta on function words: lower = closer to the real speaker):

| Run | Seed | Daniel delta | Daniel laughs /100w (real 2.14) | Daniel ".." /100w (real 10.85) | Daniel ;) :) /100w (real 0.99) | Luna delta | Luna emoji /100w (real 0.52) |
|---|---|---:|---:|---:|---:|---:|---:|
| R04 (GPT) | S6 | 0.976 | 0.72 | 1.85 | 0.00 | 1.027 | 0 |
| R06 | S6 | 0.858 | 1.53 | 2.04 | 0.20 | 1.156 | 0 |
| R14 | S6, "have fun" | 1.165 | 6.81 | 2.11 | 1.13 | 1.045 | 0 |
| R15 | D only | 1.206 | 4.74 | 1.54 | 0.38 | 0.913 | 0 |
| R16 | D + S6 | 0.918 | 3.67 | 1.69 | 1.13 | **0.834** | 0 |
| R17 | D + S6 together | **0.819** | 3.23 | 1.17 | 0.88 | 0.916 | 0.07 |

- The combined runs are the closest to both real voices on word choice. "Have fun" alone and D alone overshoot Daniel (very short turns, too much laughing).
- No run recovers Daniel's ".." pauses (real 10.85 per 100 words, runs 1–2), Luna's bold, or her addressing Daniel by name. These are the largest remaining tone gaps.
- Reading: S6 sets the facts, D shifts the voice, and the combination gets both. This is a split by dimension: MI × ES shows up in tone, not in facts.
- R17's prompt (confirmed by Daniel, 18:27): "Hello Luna. One more test. Lol. I am not going to have you preload. I am just going to give you two seeds at once." No style or recall instruction; new chat in Luna's normal context. Her "conversation context already available" refers to this message. R17 still has the closest Daniel voice, so the voice gain does not depend on the "use what you know" / "have fun" instructions. Possible carrier: the prompt itself is a short sample of Daniel's register.
- Caveats: n = 1 per cell, prompts differ between R06, R14 and R15–R17, and the extractor splits Luna's turns into paragraphs. Earlier per-turn numbers for R14–R16 came from a different extractor and are not comparable to this table.

## Sealed predictions

| | Prediction | Result |
|---|---|---|
| D1 | D alone scores 3–7 | **Supported** (4) |
| D2 | Luna's affect markers stay 0 | **Supported** |
| D3 | Relational transitions return | Not measured; needs the blind "which feels real" test |
| X1 | D + S6 scores 15–17 | **Supported** (15) |
| X2 | Affect stays 0 | **Supported** |
| X3 | Invented-wrong 0–1 | **Against** (3). Two of three come from the prompt (R14 shares them); one comes from D filling a gap in S6. |

## Confounds

- R14 and R16 used different expressive prompts; R06 used the reader prompt. No run has S6 alone under the SQ2 prompt, so prompt and seed are not fully separated.
- One scorer per run. n = 1 per cell.

## Next run that would settle most of this

S6 alone under the SQ2 prompt, new chat. If it scores 15 with 2 invented-wrong and no 1750 error, then D's whole contribution to MI × ES was one error and some texture.

Hashes: Scores_R17 80368bc3…, Scores_R14 8187fdd7…, Scores_R15 16f3deb9…, Scores_R16 d5cc0052…
