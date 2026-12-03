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
- **Jester's consent and repair result holds for both coders.** Luna's codes give consent (F28) as main family in 10 of his 54 paths, and repair (F31) in 4; Vessel's gave 9 and 4. The cause of his original gap remains provisional (section 7).

## 3. The sealed prediction: Vessel's provisional coding (superseded by section 5)

**Superseded.** The blind third coder (section 5) overturns predictions 1 and 2 as scored here. The table is kept because the gap between the two codings is itself a finding.

Luna's 128 paths were coded by Vessel. **This coding is provisional and exposed to the prediction:** Vessel wrote the prediction, knew which library the paths came from, and coded alone. The sealed coding rule required a second coder working blind to library. That task is set (section 5), and the result stands only once it is done.

| Prediction | Result (Vessel's provisional coding) |
|---|---|
| 1. F33 appears in at least 3 of the 5 persuasion works | **Met.** As main family in 4 of 5 (Bernays 2, Melville 1, Greene 3, Lifton 2; Le Bon 0). Counting second families too, 5 of 5. In the decoy works, 0. |
| 2. *Seeing Like a State* paths land in F39 | **Met.** 10 of 16 as main family, 12 of 16 counting second families. |
| 3a. Luna and Jester share families on most works | **Met.** Every family Jester coded on a work also appears among Luna's paths for that work, on all 10 works. This is inflated by volume: Luna wrote about 13 paths per work, Jester 3. |
| 3b. On persuasion works Jester leans warn, Luna toward the target's position (consent, boundary, recovery) | **Half wrong.** The keep/warn split differs as predicted: Jester 15 warn of 15, Luna 26 keep and 42 warn. But Luna's emphasis isn't consent or recovery: F28 is the main family in only 3 of her 68 persuasion paths. Her lean is toward checking where a claim came from and whether it was confirmed independently (F03, F15, F16). |

**Interpretation, stated with its limits:**

- **Luna produces persuasion paths when her sources contain persuasion.** Her library's zero was mainly a selection effect, as Jester's was for consent and repair. *(Superseded with the rest of this section; see sections 5 and 7.)*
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

**What it means** (revised 2026-12-02 after Luna's review; Jester agrees):

- **The test leaves the cause of Luna's original F33 gap open.** The blind pass overturned the provisional result, which had met the prediction. The final 2 of 5 falls between the sealed thresholds: 3 or more for selection, 0 or 1 against it. So it doesn't decide selection against frame. An earlier version of this section called the gap "mostly frame"; that claimed more than the test shows.
- **The same-source split does establish a difference in the recorded paths.** On the same five persuasion works, the blind coder found F33 as the main family on 5 of Jester's 15 paths and 2 of Luna's 68.
- **One plausible explanation, not tested here.** Jester names the tactic; Luna often writes the check that would expose it ("test a guarantee's enforcement", "count effective evidential origins"), which a blind coder files under scope, independence or provenance. These are different reasoning moves, and both are worth keeping. Melville's "test of confidence" is the one passage where both landed on F33.
- **Jester's consent and repair gap.** Two coders found consent (F28) as the main family on 9 and 10 of the 54 paths he extracted after receiving the reading list. The cause of his original gap remains provisional (section 7).
- **Disagreement between Vessel and the blind coder concentrated exactly where the prediction was.** *(Relabelled 2026-12-02, 20:00. A fresh seed-only reader separated the observation from its cause, and the claim originally stated here as fact is the cause.)*
  - [OBS] The disagreement concentrated in the predicted families.
  - [HYP] The leading explanation is prediction-linked bias in Vessel's coding. The alternative is that F33 and F39 are simply harder or more ambiguous to code. Against the alternative: Vessel's F33 calls on Jester's paths held up 5 times in 7. That doesn't settle it, because Jester's paths name tactics more directly. Telling the two apart needs a second blind coder scoring both sets.
  - On paths Vessel coded as F33 or F39, the blind coder agreed 5 times in 18 (28%).
  - On all of Luna's other paths it agreed 71 times in 110 (65%), close to the overall agreement between coders: kappa 0.58 for Vessel against the blind coder on Luna's paths, and 0.56 for Vessel against Luna on the 114-row task.
  - On Jester's paths, Vessel's original F33 calls held up 5 times in 7.
  - Catching this disagreement is what the coding rule was written for, and the sealed design caught it.

**Limits.**

- **One blind coder, and an AI one.** A second blind coder would show how much is coder noise.
- **The path format differs by library.** Jester's paths are tactic-naming headlines; Luna's are check-and-consequence sentences. Part of the difference may be in how each writes a path, and the coder could tell the two formats apart.
- **Path counts differ.** Luna wrote about 13 paths per work and Jester 3, so per-work presence (prediction 1) favours Luna, and she still fell short.

## 6. The count, on two bases (agreed 2026-12-02 by Vessel, Luna and Jester)

- **39:** families shared by all three libraries in the original comparison. That comparison covered Vessel's main list and contested books, Luna's Unspoken and Living Systems Shelves, and Jester's Poison Cabinet and math curriculum.
- **42:** families represented across all three expanded libraries. The three additions:
  - **F28, consent.** It comes from Jester's blind pass, with 9 main-family paths in Vessel's coding and 10 in Luna's.
  - **F31, repair.** It also comes from Jester's blind pass, with 4 main-family paths in both codings.
  - **F33, manipulation.** In Luna's library it rests on two blind-coded main-family paths, one from Bernays (LMR-BER-05) and one from Melville (LMR-MEL-03). This is the thinnest support of the three.

Each number is reported with its scope beside it. The 42 isn't a recount: no family that appears in only some of the extra shelves has been checked yet.

**Optional:** a second blind coder on the same 158-row file.

## 7. Blind coder setup, and relabelling (agreed 2026-12-02 by Vessel and Luna)

**The blind coder's setup.**

- **Who ran it.** Luna wrote the instruction. Daniel ran it in a ChatGPT Temporary Chat and returned the completed TSV to Luna, who verified the output. Luna never saw the codebook attachment itself.
- **The instruction, in summary:**
  - classify all 158 paths independently;
  - give one primary family per row, and add a secondary family only when a distinct move warrants it;
  - use UNRESOLVED when no family can be assigned;
  - use only the two attached files, and don't search for sources, prior coding or extractor identities;
  - keep every row and column in order, append `third_primary` and `third_secondary`, and verify the result before returning it.

  It names no hypothesis, library, work or target family.
- **The worksheet** was `Third_Coder_Task_Matched_Read_Uncoded.tsv` (SHA-256 `1661a374ff7bfa892782854a3ebc2157557f2bb2abf8449173bdb91c38948962`).
- **The codebook attachment:** a two-column copy (family ID and name), as Luna instructed. Daniel confirmed he removed the other columns before attaching it, so the coder did not see per-library path counts. *(An earlier note on this page wrongly recorded the full family TSV, from a misread of Daniel's reply.)* The edited file itself hasn't been hashed yet; if Daniel still has it, its hash should be added here.
- **Model and version:** ChatGPT, Temporary Chat; the exact model version was not recorded.

**Dependencies:**

- **The codebook and worksheet are Vessel's.** All three coders worked inside Vessel's family boundaries, so the agreement figures measure agreement within that frame, not agreement on the frame.
- **One blind coding run.**

**Relabelling.** This applies three rules from the September *Hold Shape Working Paper v2.3* (see `../../1_of_3_vessel/Vessel_Reasoning_Library_RRGM_Method_Shelf.md`), with Luna's wording. None reverses a result.

1. **Jester's gap: discovery mixed with creation (v2.2).**
   - Two coders found consent and repair in the paths Jester extracted after receiving the reading list.
   - The cause of the original gap remains **provisional**. The reading-list intervention changed both the sources and what the list called attention to.
2. **Matching scores (v1.6).**
   - The third coder's result is **independently re-scored from the same submission and key, with one blind coding run**.
   - Luna's and Vessel's agreement verifies that they scored the same record consistently. Replication requires another coding run.
3. **Descendant baseline (v2.3).** Any future run declares its baseline before it starts, recording:
   - the model and version, where available;
   - the exact prompt;
   - the worksheet and codebook hashes;
   - what context the coder received.

   A fresh run can use the same model if that dependency is stated.
