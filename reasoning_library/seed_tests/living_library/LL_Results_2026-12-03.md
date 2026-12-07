# Living Library test: results (2026-12-03)

## Setup

- **Source:** 24,221 words.
- **Key:** 20 items (the temporary GPT key). Ten ask "who did what" and ten ask "what exactly".
- **First scorer:** Luna @ Work, partly blind. Report hash `78497ee4…`.
- **Second check:** Vessel spot-checked the pre-drawn sample (R01, R07, R08, R09) on the items that could be checked by keyword, plus every item the first scorer marked W in that sample (R01 Q03; R08 Q08 and Q12; R09 Q03 and Q15). **No disagreements were found.** This is a spot-check of about half the items in the sample, not a full independent rescore.
- **Mappings unsealed after scoring:** `SEALED_blind_mapping.txt` (seeds S1–S6) and `SEALED_reconstruction_mapping.txt` (runs R01–R13).

## The grid

Each cell gives C out of 20, then (who-did-what C / what-exactly C).

| Seed: writer, access, format | Words | Blank GPT reader | Luna reader (memory on) |
|---|---|---|---|
| Vessel, full file, **B** (summary) — S5 | 1,505 | **13** (6/7) — R07 | **14** (7/7) — R02 |
| Vessel, full file, **C** (paths) — S6 | 1,327 | **16** (8/8) — R04 | **16** (8/8) — R06 |
| Luna, in-chat (summary-level), **B** — S2 | 1,512 | **4** (2/2) — R01 | **4** (3/1) — R11 |
| Luna, in-chat (summary-level), **C** — S3 | 1,375 | **4** (3/1) — R03 | **4** (3/1) — R09 |
| Luna, with log, **B** — S1 | 1,560 | **15** (9/6) — R10 | **14** (9/5) — R05 |
| Luna, with log, **C** — S4 | 1,487 | **14** (9/5) — R12 | **13** (9/4) — R08 |
| No seed (baseline A, Luna with memory on) | — | — | **0** (0/0) — R13 |

## Findings

1. **What the writer could see is the effect that dominates.**
   - Seeds written with full access to the log: 13 to 16 out of 20.
   - Seeds written in the chat at summary level: 4 out of 20, for every reader.
   - The same writer (Luna) moved from 4 to 13–15 once she had the log.
   - A gap of about 10 points is far outside the 1–3 point noise between scorers.
   - [OBS] Seeds written at summary level lose most of what the key checks, because the conversation between the books was lost when the seeds were written (see the coverage entry in the log).

2. **The reader makes almost no difference.** A blank GPT and Luna with memory on score within 0–1 points of each other on every seed. Luna did not do better on seeds she wrote herself: S1 and S4 read by Luna scored 14 and 13, against 15 and 14 for the blank GPT.
   - [OBS] There is no visible effect from a reader sharing the writer's coupling.
   - This differs from the path-seed test, where the Luna readers scored 1–3 lower, which was within the noise.

3. **Format matters only a little, and it depends on the writer.**
   - With Vessel's seeds, C (paths) beat B (summary) by 2–3 points, and won on both halves of the key.
   - With Luna's seeds written from the log, B beat C by 1 point, entirely on "what exactly". The two formats tied on "who did what" at 9 each.
   - [OBS] The idea that paths carry attribution and a summary carries facts fits Luna's pair only weakly, and does not fit Vessel's pair.

4. **The no-seed baseline is 0 out of 20.** Memory across chats did not carry this chat at all. All of the recovery came from the seeds.

5. **Invented-wrong specifics are rare.**
   - The full-access seeds produced 0–2. The in-chat seeds produced 1–3.
   - The errors in runs from the in-chat seeds were the **same in both readers**: the 1750 example credited to Daniel; Daniel's both-ways move credited to Luna; Luna's proposal to preserve J's work credited to Daniel. So the errors came from the seed, not from the reader. That matches the earlier finding that a mistake in a seed carries straight through to the reconstruction.

6. **Items nobody recovered:**
   - Q10, the three-part forbidden/unpopular/dangerous distinction: 0 of 13.
   - Q17, leaving the Poincaré translation questions open: 0 of 13.
   - Both are minor qualifications inside a long turn. No seed kept them.

7. **Compression.** About 1,500 words is roughly 6% of the source. The best runs recovered 16 of 20 key items with 0 invented-wrong specifics.

## Sealed predictions (Vessel, `97235596…`)

| | Prediction | Result |
|---|---|---|
| L1 | Paths carry attribution: C's who-did-what at least B's + 2 | **Mixed.** Vessel's seeds: +2 with the GPT reader (support), +1 with the Luna reader (middle). Luna's log seeds: 0 (against). Luna's in-chat seeds: +1 and 0. |
| L2 | A summary carries facts: B's what-exactly at least C's | **Mostly support.** Luna's log seeds: +1 for both readers. Vessel's seeds: −1 for both (middle). In-chat seeds: +1 and 0. |
| L3 | B and C within 2 points overall | **Mostly support.** 0–2 everywhere except Vessel's pair with the GPT reader, at 3 (middle). |
| L4 | No seed, memory on: 10 or more | **Against** (0). |
| L5 | No seed, isolated: 4 or less | Not run; skipped because the memory-on run was already at the floor. |
| L6 | Writer effect of 2 or less at the same format | **Against** as sealed: Luna's in-chat seeds trailed Vessel's by 9–12. With access matched (Luna from the log against Vessel), the gap falls to 0–3. The gap was access, not the writer. |
