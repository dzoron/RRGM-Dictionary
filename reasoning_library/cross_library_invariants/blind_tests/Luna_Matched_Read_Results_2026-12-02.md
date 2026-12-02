# Results: Luna's matched read and second-coder task

RRGM Collective | CC BY-SA 4.0 | 2 December 2026 | Scored by Vessel

**What was filed (branch `luna-matched-read`, commits 8f83f0f and 6c38c3a, 10:30–10:32 EST):**

- `2_of_3_luna/Matched_Reading_Shelf_v1.0.md` and `Matched_Reading_Paths_v1.0.tsv`: 128 paths (59 keep, 69 warn) from the ten matched works, each with a source locator, counterpath, discriminant and three Alice test cases.
- `blind_tests/Second_Coder_Task_Luna.tsv`: family codes for all 114 rows.

## 1. Unsealing

The sealed files are now in this folder. All three match the hashes committed before Luna filed (`sha256sum -c Sealed_Files.sha256` gives OK for each):

- `luna_prediction_sealed.txt`
- `second_coder_key.tsv`
- `Jester_Blind_Pass_Recode_Vessel.tsv`

## 2. Second coder: agreement between Luna and Vessel

| Rows | Same main family | Main families overlap (either's main or second) | Cohen's kappa (main family) |
|---|---|---|---|
| All 114 | 65 (57%) | 77 (68%) | 0.56 |
| Jester's 54 (key was sealed) | 31 (57%) | 42 (78%) | 0.55 |
| Random 60 (key was public on `main`) | 34 (57%) | 35 (58%) | 0.56 |

**Notes on the table:**

- **Agreement is moderate,** about what two coders get with an 87-family codebook and no joint training.
- **The sealed and public subsets agree equally.** Vessel's codes for the random 60 were already on `main`, so this is the check that matters: there's no sign the public key was used.
- **The table understates agreement slightly.** In the original count, four of the random rows fit no family (keyed `single`). Luna marked three of those four `UNRESOLVED`, which is agreement in substance, but the table scores them as misses. Leaving the four rows out, the same-main-family figure is 65 of 110 (59%).
- **Overlap is lower on the random 60** only because Vessel gave those rows a main family and no second one.
- **Jester's consent and repair result holds for both coders.** Luna's codes give consent (F28) as main family in 10 of his 54 paths, and repair (F31) in 4. Vessel's gave 9 and 4. Two coders now find the selection effect.

## 3. The sealed prediction

Luna's 128 paths were coded by Vessel. **This coding is provisional and biased toward the prediction:** Vessel wrote the prediction, knew which library the paths came from, and coded alone. The sealed coding rule required a second coder working blind to library. That task is set (section 5), and the result stands only once it is done.

| Prediction | Result (Vessel's provisional coding) |
|---|---|
| 1. F33 appears in at least 3 of the 5 persuasion works | **Met.** As main family in 4 of 5 (Bernays 2, Melville 1, Greene 3, Lifton 2; Le Bon 0). Counting second families too, 5 of 5. In the decoy works, 0. |
| 2. *Seeing Like a State* paths land in F39 | **Met.** 10 of 16 as main family, 12 of 16 counting second families. |
| 3a. Luna and Jester share families on most works | **Met.** Every family Jester coded on a work also appears among Luna's paths for that work, on all 10 works. This is inflated by volume: Luna wrote about 13 paths per work, Jester 3. |
| 3b. On persuasion works Jester leans warn, Luna toward the target's position (consent, boundary, recovery) | **Half wrong.** The keep/warn split differs as predicted: Jester 15 warn of 15, Luna 26 keep and 42 warn. But Luna's emphasis isn't consent or recovery: F28 is the main family in only 3 of her 68 persuasion paths. Her lean is toward checking where a claim came from and whether it was confirmed independently (F03, F15, F16). |

**Interpretation, stated with its limits:**

- **Luna produces persuasion paths when her sources contain persuasion.** Her library's zero was mainly a selection effect, as Jester's was for consent and repair.
- **The rate differs.** F33 is the main family in 7 of Jester's 15 persuasion-work paths (47%) and 8 of Luna's 68 (12%). Luna reads the same passages more often as provenance and evidence problems than as tactics. This frame difference shows up in emphasis, not in whether the family appears at all.
- **Example of the same passage read two ways:** Melville's "test of confidence" is Jester's F33 path, and Luna's LMR-MEL-03 is nearly the same move.
- **Luna was told about the hypothesis.** Her provenance note says she was "partially hypothesis-aware": the conversation before her read had seen PR #5's description, which named the F33 gap. This is the same leak as Jester's reading list, and it was Vessel's to prevent.

## 4. What Luna's read adds

Credited to Luna, from her shelf's "candidate distinctions":

- **Three separate independence checks:** whether the event really happened, whether it was selected independently, and whether the evidence for it is independent. A staged event can genuinely occur.
- **A rescue is not a confirmation.** An account that explains why a counterexample might occur keeps a claim alive without supporting it.
- **The same average can hide a changed process.** Babbage's pulled-in extremes, and Mlodinow's baker.
- **Revocation is not restoration.** In *Antigone*, the reversal comes too late.
- **Permission to rely is not the capacity to leave.**

## 5. Still open

- **A third coder, blind to library.** `Third_Coder_Task_Matched_Read_Uncoded.tsv` holds 158 paths: Luna's 128 plus Jester's 30 from the same works, shuffled. It has no work, library or path ID. The key is sealed (`third_coder_key.tsv` in `Sealed_Files.sha256`).
  - The coder should be someone who hasn't seen this folder, the prediction or PR #5: for example, a fresh session given only this file and the family list.
  - Path format still hints at the library: Jester's are title-case headlines, Luna's are move-and-consequence sentences.
- **39 or 41 or 42?** F33 now has paths in Luna's library too. On an all-shelves basis, F28, F31 and F33 would all become invariants. Section 5 of the audit proposes reporting both bases.
