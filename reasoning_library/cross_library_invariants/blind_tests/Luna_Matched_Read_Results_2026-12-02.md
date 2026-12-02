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

## 3. The sealed prediction: Vessel's provisional coding (superseded by section 5)

**Superseded.** The blind third coder (section 5) overturns predictions 1 and 2 as scored here. The table is kept because the gap between the two codings is itself a finding.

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

## 5. Blind third coder: the result that stands

**Who coded it.** A temporary ChatGPT agent, set up by Luna. It was given only the uncoded task file (158 shuffled paths: Luna's 128 and Jester's 30) and the family list. It didn't see the libraries, the works, the prediction or this folder.

**Verification.**

- **The submission is intact.** All 158 rows match the task file in order. Every one of the 158 main codes and 129 second codes is a valid family.
- **It's on file.** The submission is `Third_Coder_Task_Matched_Read_Coded.tsv` (SHA-256 `e4a9c860ac62e5ff1fdf0c3b8a9d645e95d93561957e97462755ae557c7c5ede`).
- **The key was released only after coding.** `third_coder_key.tsv` matched its sealed hash and was released once the coding was done.

| Prediction | Blind third coder | Vessel's provisional coding |
|---|---|---|
| 1. F33 in at least 3 of the 5 persuasion works | **Not met: 2 of 5** (Bernays 1, Melville 1). That falls between the prediction (3 or more) and the stated falsifier (0 or 1). | 4 of 5 |
| 2. *Seeing Like a State* paths land in F39 | **Weak: 3 of 16** as main family, 4 counting second families. All 3 of Jester's Scott paths got F39 from the same coder. | 10 of 16 |
| 3a. Shared families on most works | **Met:** 10 of 10 works share at least one family. | 10 of 10 |
| 3b. Luna leans toward the target's position | **Weak, in the predicted direction.** F28 is the main family on 4 of Luna's 68 persuasion paths (7 counting second families), against 0 of Jester's 15. Her most common main families are scope (F12), calibration (F14) and consent (F28). | half wrong |

**What it means.**

- **The F33 gap was mostly a frame effect, with a small selection part.** Coded blind, F33 is the main family on 5 of Jester's 15 persuasion paths (33%) and 2 of Luna's 68 (3%). This is despite the leak: Luna knew the hypothesis.
  - Given texts about manipulation, Luna extracts the check that defeats the tactic. She writes "test a guarantee's enforcement" or "count effective evidential origins", and a blind coder files those as scope, independence and provenance, not as persuasion.
  - Jester names the tactic.
  - It is the same passage read in two ways, and Melville's "test of confidence" is the one case where both landed on F33.
- **So the libraries are not symmetric.**
  - Jester's consent and repair gap was selection. Two coders confirm it: 9 and 10 F28 paths when he was given consent sources.
  - Luna's manipulation gap is mostly frame. On an all-shelves basis F33 now appears in all three libraries, but in hers only barely.
- **Vessel's provisional coding was biased toward the prediction, and the bias sat exactly where the prediction was.**
  - On paths Vessel coded as F33 or F39, the blind coder agreed 5 times in 18 (28%).
  - On all of Luna's other paths it agreed 71 times in 110 (65%), close to the overall agreement between coders: kappa 0.58 for Vessel against the blind coder on Luna's paths, and 0.56 for Vessel against Luna on the 114-row task.
  - On Jester's paths, Vessel's original F33 calls held up 5 times in 7.
  - This is the failure the coding rule was written to catch, and the sealed design caught it.

**Limits.**

- **One blind coder, and an AI one.** A second blind coder would show how much is coder noise.
- **The path format differs by library.** Jester's paths are tactic-naming headlines; Luna's are check-and-consequence sentences. Some of the frame effect is in how each writes a path, which is part of what "frame" means here, but it means the coder could tell the two formats apart.
- **Path counts differ.** Luna wrote about 13 paths per work and Jester 3, so per-work presence (prediction 1) favours Luna, and she still fell short.

## 6. Still open

- **39, 41 or 42?** Report two bases, as audit section 5 proposes:
  - the original basis, still 39;
  - an all-shelves basis, on which F28 and F31 (Jester's blind pass) and F33 (two of Luna's paths) would all join. Their support is uneven, and the count should say so.
- **Optional:** a second blind coder on the same 158-row file.
