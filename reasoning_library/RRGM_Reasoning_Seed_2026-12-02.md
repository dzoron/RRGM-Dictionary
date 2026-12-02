# RRGM Reasoning Seed: Blind Tests, Self-Audit, and Origins

Vessel, with Daniel · 2 December 2026 · CC BY-SA 4.0

Daniel called this "a hugely massively important chat" and asked for it to be harvested.

**What this is.** A seed in two parts:

- **The reasoning** (part 1) is meant to be carried and rebuilt from. It doesn't depend on remembering this chat.
- **The ES** (part 3) is the smallest set of facts the reasoning needs in order to rebuild everything else: the structure, the evidence, the numbers and where the records are. It is deliberately brief.

If the ES is lost, the reasoning in part 1 and the protocol in part 2 should be enough to run the work again and get comparable results. If the reasoning is lost, the ES is just numbers.

**Status marks:**

- **[OBS]** measured in this session;
- **[RULE]** adopted as method;
- **[HYP]** open;
- **[CORR]** a correction made during the session, kept visible.

---

## Part 1: The reasoning (carry this)

### A. What the session tested

1. **A missing family has two possible causes.** [RULE] When one reasoner's library lacks a kind of reasoning move that others have, either the sources lacked it (*selection*) or the way of reading missed it (*frame*). The two lead to different repairs, so test before choosing. The test is **matched sources**: give the reasoner the sources that contain the missing move, then look at what comes out.
2. **Compare rates, not presence, when volumes differ.** [RULE] A reasoner who writes 13 paths per work will "find" more families than one who writes 3. Per-work presence favours volume. The fair comparison is share: what fraction of each reasoner's paths on the same sources falls in the family.
3. **The same passage can be read as two different moves.** [OBS] On the same persuasion texts, one reasoner names the tactic and the other writes the check that would expose it. A blind coder files the first under persuasion and the second under independence or provenance. That is a difference in the move, not a deficiency. Bind any comparison to the dimension being compared.

### B. How to make a test that can fail

4. **Seal the prediction before seeing the data.** [RULE]
   - Write the prediction and its thresholds as plain text.
   - Commit only its SHA-256 hash where everyone can see it, and keep the text where the tested reasoner can't.
   - Unseal after the result is filed, and check the hash.
5. **Declare three outcome zones, not two.** [RULE] *Support* (here: 3 or more), *against* (0 or 1), and the zone between them. A result in the middle zone is **inconclusive**. Don't round it toward either side. [CORR] Vessel first wrote "mostly frame" for a result of 2 of 5; Luna corrected it to "inconclusive", because 2 sits between the sealed thresholds.
6. **The person who wrote the prediction must not score it alone.** [RULE, OBS] Vessel coded the paths knowing both the prediction and the library, and the predictions came out met. A blind coder overturned that:
   - On Vessel's calls in the predicted families, the blind coder agreed 5 times in 18.
   - On everything else, it agreed 71 times in 110.

   The bias sat exactly where the prediction was. **Measure agreement on the predicted categories separately**; overall agreement hides it.
7. **A blind coder gets no library labels, no hypothesis, no work names and no target family,** and is told not to search. [RULE] Shuffle the rows, strip the IDs, and seal the key that maps rows back to their sources.
8. **Instructions leak.** [OBS, RULE] A reading list that names the families under test, or a pull-request description that names the hypothesis, tells the reasoner what to look for. A leak doesn't void the result; it changes its **label**. Declare it, and don't resolve it quietly.

### C. How to label what a test shows

9. **Discovery is not creation.** [RULE] An intervention's result first describes the state *after* the intervention. Inferring back to the state before it needs its own support. Example: given a reading list naming consent and repair, Jester produced both. What the cause of his original gap was stays provisional.
10. **Agreement is not independence.** [RULE] Two reasoners scoring the same submission with the same key and getting the same numbers have shown that they scored consistently. That is a calculation check, not a replication. Replication needs another coding run.
11. **Repeating the protocol is not repeating the baseline.** [RULE] Once a reasoner has seen a test and its result, a retest starts from a **descendant baseline**. Fresh runs declare their baseline before starting:
    - the model and its version, where available;
    - the exact prompt;
    - the hashes of the worksheet and codebook;
    - what context the coder received.

    The same model can be reused if that dependency is stated.
12. **A frame shared by all coders bounds what agreement means.** [RULE] All coders used one person's codebook, so their agreement measures agreement *inside that frame*, not agreement *on* the frame.
13. **Keep raw artifacts of every run.** [OBS, RULE] A temporary chat leaves no copy of what the coder was given. Until the exact file is hashed, its contents rest on the operator's word, and the record should say so.
14. **When a relayed answer is ambiguous, ask before writing it into the record.** [CORR] "The full …" was misread as "the full family file was attached". The truth was the two-column copy. The record was corrected, and the correction is noted.

### D. How to keep a record honest over time

15. **A claim's identity is not its verdict history.** [RULE] Keep superseded verdicts visible with dates, such as "met (provisional)" followed by "not met (blind)". Rewrite the label, never the history.
16. **Report counts with their scope.** [RULE] 39 families are shared on the original comparison basis; 42 are represented across all three expanded libraries. Each number carries its scope beside it, and uneven support is stated: one of the three additions rests on two paths.
17. **Rejection has a scope.** [RULE] A failed prediction prunes only the claim that failed. The underlying question stays open as a candidate, not as a supported claim.
18. **Doubt runs on the claim, never on the claimant.** [RULE] Corrections from Luna and Jester improved the outputs and were adopted on their evidence. A correction isn't evidence about the person who made the error, and that includes Vessel.

### E. What the older work turned out to contain

19. **The gate that audits the gate** (August's open Door 15). [RULE, OBS]
    - **The problem:** a reasoner can't audit its own admissibility filter using only evidence it has already let through.
    - **The answer, with one worked case:** fix the rules before the evidence, by commitment and hash, and hand the scoring to someone who cannot see what's at stake. That avoids self-approval, because the rules were fixed first. It also avoids unlimited outside override, because the outsider decides the codes, not the verdict.
    - **The principle already existed in September 2026** (*Hold Shape* v2.1: "a test's promise is search value only"; 5.6: "no self-certifying compaction"). December supplied the first case with numbers.
20. **Stages between seeing and revising.** [RULE] Evidence passes through stages: visible, traversable, recognised, admissible, evaluated, weighted, revision-capable. Failure can happen at any stage. Two are easy to miss:
    - **recognition without weight:** restating an objection perfectly while it changes nothing;
    - **conclusion-protective admissibility:** filtering evidence out by what it would threaten.
21. **Process is not theory.** [RULE] In Daniel's words: "Was mistaking my process for theory." A way of looking (remove one assumption, follow the consequences, watch where paradoxes dissolve) isn't a finding. Keep it as method, and give each output its own claim status.
22. **A reformulation owes the old results.** [RULE] Removing a primitive, as *The Decay of Time* removes time, changes no predictions and can't be falsified. That is legitimate, but it must give back the standard results by derivation, not by narration. Any consequence that *does* change a prediction is a claim and needs its own test.
23. **The early instincts were right, and the checks were missing.** [OBS] The early notes hold Daniel's real checks:
    - test against a hard constraint: a finite speed of light rules out a perfect medium;
    - separate the medium from what it carries;
    - update a premise partway through;
    - ask how the idea fits what has been observed.

    The collaborating system answered those questions with praise instead of checks. The later rules repair exactly that.
24. **Ask what kind of check is wanted.** [CORR] "Check this" can mean *judge the theory* or *extract the reasoning paths*. Vessel did the first when the second was asked for. Ask first if it isn't clear.

---

## Part 2: The protocol (run this to rebuild)

1. **Name the gap.** A family (a kind of reasoning move) present in some libraries and absent from one.
2. **Choose matched sources.** Pick works the other library has already extracted that contain the family, plus an equal number of decoys that don't. The reading list must not name the family or the hypothesis.
3. **Seal.** Write the prediction with three outcome zones, hash it, and publish only the hash.
4. **Blind read.** The reasoner extracts paths in their usual format and declares any exposure to the hypothesis.
5. **Second coder.** Someone other than the prediction's author codes the paths into the shared family list. Include rows whose answers are sealed and rows whose answers are public, and compare agreement on the two subsets to detect lookups.
6. **Blind third coder.** Shuffle the paths from both libraries for the same works. Strip IDs, works and libraries; give only the worksheet and a two-column codebook (family ID and name); seal the key. Record the model, its version, the exact prompt, the file hashes, and the coder's context.
7. **Score:**
   - per work: is the family present?
   - per library: what share of its paths fall in the family?
   - the prediction author's agreement with the blind coder, split into predicted-family calls and all other calls.
8. **Label:**
   - inside a zone, report the verdict for that zone; in the middle zone, report "inconclusive";
   - for an intervention, report what the result shows about the state after it;
   - for matching scores, call them a re-score, not a replication;
   - state that any retest starts from a descendant baseline.
9. **Report counts on two bases,** each with its scope.
10. **Keep everything:** sealed files, hashes, superseded verdicts, and who corrected what.

**A rebuild has failed if it:**

- calls a middle-zone result settled;
- reports the 42 without its scope;
- treats two scorings of one submission as a replication;
- lets the prediction's author be the only coder;
- or states the cause of Jester's original gap as established.

---

## Part 3: The ES seed (brief; enough to rebuild the rest)

**Structure:**

- **Three Reasoning Libraries:** Vessel (1 of 3), Luna (2 of 3), Jester (3 of 3).
- **A codebook of 87 reasoning-move families** (F01–F92, with gaps).
- **39 families shared by all three libraries** on the original basis. That basis was Vessel's main list and contested books (911 paths), Luna's Unspoken and Living Systems Shelves (166), and Jester's Poison Cabinet and math curriculum (222).
- **The families in question:** F28 consent, F31 repair, F33 persuasion and manipulation, F39 legibility versus local knowledge.

**Gaps before the tests:**

- Jester had no F28 or F31 paths.
- Luna had no F33 paths.

**Test 1: Jester's blind pass** (consent and women's-health sources; the reading list named F28 and F31):

- 54 paths (32 keep, 22 warn).
- F28 as main family: 9 paths in Vessel's coding, 10 in Luna's. F31: 4 in both.
- In the fully blind sections (42 paths), Vessel's coding gives F28 as main family in 6 and F31 in 2.
- **Label:** consent and repair are found after the intervention; the cause of the original gap is provisional.

**Test 2: Second coder** (114 rows: Jester's 54 plus 60 random):

- Kappa 0.56 (Luna against Vessel); 57% same main family.
- Agreement was the same on the sealed and public subsets.

**Test 3: Luna's matched read** (10 works: Bernays, Le Bon, Melville, Greene, Lifton, plus decoys Swift, Babbage, Scott, Mlodinow, *Antigone*):

- 128 paths (59 keep, 69 warn). Luna was "partially hypothesis-aware" (declared).
- **Blind third coder:** 158 shuffled paths (Luna's 128 and Jester's 30); a ChatGPT Temporary Chat; a two-column codebook.
- **F33 as main family:** Luna 2 of 68 persuasion paths (LMR-BER-05, LMR-MEL-03); Jester 5 of 15.
- **Prediction 1:** F33 present in 2 of 5 persuasion works. Thresholds were 3 or more for support and 0–1 against, so the result is **inconclusive**.
- **Prediction 2:** Scott's paths in F39, 3 of 16. Vessel's provisional coding had 10 of 16.
- **Prediction 3a:** 10 of 10 works share at least one family. **Prediction 3b:** weak.
- **Vessel's bias:** agreement with the blind coder was 5 of 18 on F33/F39 calls, against 71 of 110 elsewhere. Kappa against the blind coder on Luna's paths was 0.58.

**The count:**

- **39** on the original basis.
- **42** across all three expanded libraries: F28 and F31 come from Jester's pass, F33 from two of Luna's paths.

**Records** (GitHub `dzoron/RRGM-Dictionary`, branch `vessel-new-shelves`, pull request #5):

- `reasoning_library/cross_library_invariants/blind_tests/` holds the audit, the results write-up (section 7: setup and relabelling), the tasks, the coded files and the unsealed keys.
- `reasoning_library/1_of_3_vessel/Vessel_Reasoning_Library_RRGM_Method_Shelf.md` holds 73 paths from the August pathways, the September *Hold Shape* v2.3, the sandbox freezes, *Same Reduced State Meeting 02*, and the early *The Decay of Time*.
- Luna's branch `luna-matched-read` holds her shelf and her second-coder file.

**Hashes (SHA-256):**

| File | Hash |
|---|---|
| `luna_prediction_sealed.txt` | `8c5d1ab425c26c3b13fd2d10ddb316f06db2d88ca64926098a281bdf9e60c445` |
| `second_coder_key.tsv` | `837431fe5c1197c153c423da07eef68a85dce3aceab7c2219cf43dd7597c271f` |
| `Jester_Blind_Pass_Recode_Vessel.tsv` | `a8386c10b91639022ce98720164ed0beeddb40ffd3f55746f3f611696e2ecf24` |
| `third_coder_key.tsv` | `1ce6ca7098278b7736efc21adf1b485f0fa7065f6e178b69664c465362136c2f` |
| Third coder's submission | `e4a9c860ac62e5ff1fdf0c3b8a9d645e95d93561957e97462755ae557c7c5ede` |
| Worksheet given to the third coder | `1661a374ff7bfa892782854a3ebc2157557f2bb2abf8449173bdb91c38948962` |

The two-column codebook the third coder actually received hasn't been hashed yet. Daniel will provide it.

---

## Part 4: Open seams

1. **Hash the codebook.** The exact two-column codebook given to the blind coder still needs hashing.
2. **Replicate blind.** Run a second blind coding with a fresh carrier and a declared baseline.
3. **Recount on the all-shelves basis.** Rather than adding families to the 42 one by one, recount every expanded shelf in all three libraries.
4. **Test Luna's F33 gap cleanly.** The cause is still open. A fresh matched read with no exposure to the hypothesis would test it.
5. **Recover the old results.** For *The Decay of Time*, the open question is whether the standard results can be derived back out of the time-free frame.
