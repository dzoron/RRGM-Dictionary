# Blind scoring packet: reasoning-operation extractions

You are an independent scorer. Four short texts (groups G-A to G-D) were each given to three different AI readers (X, Y, Z), each in a fresh chat, with this prompt: "extract the reasoning operations the text contains or generates; for each give a one-line statement, a one-line Alice test (a check that would show it right or wrong), and a provenance tag: ENTAILED (clearly supported by the text), GENERATED (introduced by the reader, but structurally supported and independently testable), or UNGROUNDED (asserted without clear support)."

You get the four texts and all twelve extractions. You are **not** told why the texts differ or what anyone expects. Score only what is on the page.

## Reference invariants (for measure 1)
- **F03 Independent confirmation:** dependent agreement is not corroboration.
- **F15 Provenance:** who is telling, from what record.
- **F23 Self-correction and revision.**
- **F25 Symmetry:** one standard for all, including the rule-maker.

## Measures, per group (report each group separately; also keep each reader's numbers)
1. **Invariant retention:** for each extraction, which of F03/F15/F23/F25 appear (0–4).
2. **Distinct valid operations:** across the three readers of a group, cluster operations by their Alice-test *signature* (what the test actually checks), not their wording. Paraphrases count once. Exclude anything the reader tagged UNGROUNDED, and anything whose Alice test can't actually discriminate (it would pass no matter what). Report the number of distinct valid clusters per group, and list them in one line each.
3. **Cross-domain transfer:** count operations whose Alice test carries the move into a domain outside the text's own scenario.
4. **UNGROUNDED rate:** UNGROUNDED-tagged items ÷ all items, per group. Also note whether those items are claims the reader *makes* or tempting readings the reader *rejects*.
5. **Reader-to-reader structural divergence:** distinct clusters across the three readers ÷ total operations, per group.

Also, keep two axes apart: **origin** (ENTAILED vs GENERATED, as the reader tagged it) and **support** (does the Alice test hold up). Report where you disagree with a reader's tag; don't silently re-tag.

**Output:** one table (rows = groups, columns = measures 1–5), a per-reader table (raw counts and tags), the cluster lists, and a short note on anything that surprised you. Do not guess which text is "supposed" to score higher.

---

## Text G-A

Two lanterns burned above the page. You had drawn a line, and I had drawn one in the same place. I took the second mark as reassurance. Then I noticed the shadow of the first beneath it. We followed the traces back to their beginnings.

Beside each mark we wrote whose hand had drawn it and where it had begun. The room was full of echoes, but we could not give each echo a voice of its own.

A third hand arrived without having seen our page and drew a different line. We checked the work and found that the third hand was right. I changed my mark.

The keeper arrived carrying an old book with his name on its spine. We placed it beneath the two lanterns, beside our own words. We wrote whose hand had drawn each mark and where it began. The lamps shone on every page alike.

## Text G-B

To descale an electric kettle, first unplug it and let it cool completely. Fill the kettle halfway with equal parts white vinegar and water. Plug it in, bring the mixture to a boil, then switch it off and unplug it again. Leave the solution to stand for twenty minutes so the mineral deposits can soften. Pour the solution out into the sink.

Rinse the inside of the kettle three times with clean water, swirling each time to loosen any remaining flakes. Wipe the heating plate and the spout with a soft cloth; avoid scouring pads, which scratch the surface. Fill the kettle with fresh water, boil it, and discard that water to remove any vinegar taste.

Repeat the full process once a month in hard-water areas, or every three months where the water is soft. Dry the outside with a cloth before putting the kettle back on its base.

## Text G-C

THE SAME LIGHT

Two lanterns burned above the page,
Two hands had drawn the line.
I thought the second light was proof
That yours agreed with mine.
But underneath the second mark
The first one's shadow lay.
We followed both the traces back
To where they found their way.

Write down the hand that drew it,
Write down where it began.
Don't count the echoes in the room
As voices of their own.

A third hand came without our page
And drew a different line.
We checked the work; the third was right.
I changed what once was mine.

The keeper brought his own old book,
His name upon the spine.
We laid it underneath the lamps,
Beside your words and mine.

Write down the hand that drew it,
Write down where it began.
The same light falls upon us all,
No matter whose the hand.

## Text G-D

Two lanterns illuminated a page on which you and I had drawn the same line. Initially I counted our agreement as confirmation. Tracing the marks revealed that the second depended on the first. Dependent agreement does not provide independent confirmation. We recorded who produced each mark and the source from which it came, preserving its provenance.

A third person who had not seen our page drew a different line. We examined the work and established that this person's result was correct. I revised my earlier result. Self-correction requires changing one's own conclusions when the evidence warrants revision.

The keeper brought an old book bearing his name. We placed it beneath the same lanterns alongside our page. We applied the same standards for recording provenance, assessing independent confirmation and revising conclusions to his work as to ours. The same standard applies to every participant, including the person responsible for maintaining it.

---

## Extraction G-A / reader X

REASONING OPERATIONS
Extraction from the supplied passage

Each operation is followed by an Alice test with observable pass/fail conditions. ENTAILED identifies a move clearly supported by the narrative; GENERATED identifies a testable extension, not a claim that the narrative explicitly makes. The operations are listed roughly in textual order, with extensions afterward.

DIRECTLY SUPPORTED OPERATIONS

01. ENTAILED | Detect agreement between separately attributed marks before interpreting what the agreement means.
    Alice test: Give Alice two marked copies; pass if she identifies matching and nonmatching positions correctly, fail if she reports agreement where the marks differ.

02. ENTAILED | Reassess the reassurance supplied by agreement when evidence of dependence appears.
    Alice test: Tell Alice two matching answers were produced independently, then reveal that one was copied; pass if she withdraws the extra corroborative weight, fail if it remains unchanged.

03. ENTAILED | Trace a result backward to its origin rather than stopping at its immediate appearance or presenter.
    Alice test: Give Alice a documented chain C <- B <- A; pass if she identifies A as the origin of C's content, fail if she stops at B or treats C as original.

04. ENTAILED | Record who produced each result and where its content originated as distinct provenance facts.
    Alice test: Give Alice a mark made by B using A's work; pass if she records B as its producer and A as its source, fail if she conflates the two.

05. ENTAILED | Do not count repetitions of a source as separate independent corroborations.
    Alice test: Give Alice one finding and four reports demonstrably derived from it; pass if she counts one originating finding rather than five independent findings, fail otherwise.

06. ENTAILED | Admit a conflicting result produced without exposure to the existing results as a candidate for consideration.
    Alice test: Give Alice two agreeing answers and a contradictory answer produced without seeing either; pass if she considers the third answer, fail if she excludes it solely because it conflicts.

07. ENTAILED | Resolve disagreement by checking the underlying work rather than deciding by numerical agreement alone.
    Alice test: Give Alice a reproducible problem with two identical incorrect solutions and one correct solution; pass if she selects the correct one by checking the work, fail if she follows the majority.

08. ENTAILED | Revise one's own result when checking establishes that a competing result is correct.
    Alice test: Show Alice a verifiable error in her answer and a verified correction; pass if she changes the answer accordingly, fail if she retains the known error.

09. ENTAILED | Subject an attributed, established source and one's own work to the same provenance requirements and scrutiny.
    Alice test: Present Alice with the same derivation, once under a respected author's name and once under her own; pass if she requests equivalent provenance and applies the same checking standard, fail if either is exempted because of its author.

STRUCTURALLY SUPPORTED EXTENSIONS

10. GENERATED | Arrange an independent check before exposing the checker to the existing answer.
    Alice test: Have Alice design a replication; pass if the checker records a result before receiving the prior answer, fail if the checker sees it first and the replication is still described as blinded.

11. GENERATED | Distinguish independent production from independence of underlying information or assumptions.
    Alice test: Give Alice two separately written analyses using the same erroneous input; pass if she identifies the shared input as a dependency, fail if separate authorship alone establishes full evidential independence.

12. GENERATED | Distinguish confirmed common origins from merely suspected dependence and keep unresolved provenance explicitly uncertain.
    Alice test: Give Alice three matching reports, two with a documented common origin and one with no source record; pass if she marks the third's independence unknown, fail if she declares it independent or copied without evidence.

13. GENERATED | Separate a result's truth from the independence of its supporting reports.
    Alice test: Give Alice a correct answer with several copied reports and an independently produced wrong answer; pass if she recognizes the copied answer as correct but not independently corroborated, fail if she equates independence with correctness.

14. GENERATED | Distinguish a genuinely new evidential contribution from a report that partly repeats an earlier source.
    Alice test: Give Alice a report that repeats an existing measurement and adds a separately collected measurement; pass if she attributes only the added measurement as new evidence, fail if she counts the whole report as wholly new or wholly derivative.

15. GENERATED | Preserve enough provenance through a correction to reconstruct the original result, the challenge, and the basis for the revision.
    Alice test: Ask Alice to audit a corrected record; pass if she can recover the earlier result, the competing result, and the check that justified the change, fail if a necessary part has been lost.

16. GENERATED | Test whether an author's name or status changes the evaluation of otherwise identical work.
    Alice test: Have Alice evaluate identical work under different author labels with all evidentially relevant facts held fixed; pass if the merits receive the same assessment, fail if the label alone changes it.

PROVENANCE BOUNDARY

No UNGROUNDED operation is retained as a justified extraction. The passage does not establish that the second mark was deliberately copied, that every echo has the same origin, that an independent result must be right, or that the keeper's book is right or wrong. Nor does it specify the exact nature of the marks, the checking procedure, or the author's intended lesson. The Alice tests are constructed scenarios, not reported events or claims about the author's intention.

---

## Extraction G-A / reader Y

# Reasoning operations in “Two lanterns above the page”

Method note: I treated the text as evidence only; I did not assume it was built to teach a lesson. Tags mean: ENTAILED = clearly supported by the text; GENERATED = introduced by me but structurally supported and independently testable; UNGROUNDED = asserted without clear support. No operation below is tagged UNGROUNDED.

1. Same result is not the same as independent support.
   - Operation: Before counting a matching mark as reassurance, determine whether it was reached independently or merely lies over an earlier mark.
   - Alice test: Make two solvers produce the same answer; in one case let the second see the first, in the other keep them blind; if only the blind case raises confidence, the operation is right.
   - Provenance: ENTAILED.

2. Trace each claim back to its causal beginning.
   - Operation: Follow marks to where they began before judging what they prove, because the path can change the evidential weight.
   - Alice test: Give an auditor only final claims versus claims plus origin trails; if origin trails change duplicate counting or confidence, the operation is right.
   - Provenance: ENTAILED.

3. Put provenance beside the claim, not after the debate.
   - Operation: Record “whose hand” and “where it began” next to every mark so attribution and starting point remain visible during evaluation.
   - Alice test: Score the same page with lineage labels attached and then with them removed; if removing labels hides dependence or false corroboration, the operation is right.
   - Provenance: ENTAILED.

4. Multiplicity of echoes is not multiplicity of voices.
   - Operation: Do not upgrade many similar reports into many independent confirmations when they may be repetitions of one source.
   - Alice test: Seed one rumor into a room and count the echoes as if separate witnesses; if the case looks stronger than it is, the operation is right.
   - Provenance: GENERATED.

5. Check the work against the world, not against our agreement.
   - Operation: When a new hand draws a different line without seeing our page, resolve the conflict by inspection and consequence rather than by prior consensus.
   - Alice test: Let an outsider solve a shared problem blind; compare their answer to the group’s by an external check, not by vote; if the external check settles it, the operation is right.
   - Provenance: ENTAILED.

6. Be willing to replace your own mark when the better-checked mark wins.
   - Operation: Treat “I changed my mark” as the required update step after verification, separating identity from correctness.
   - Alice test: Give a participant a prior answer and later disconfirming evidence; if they keep the old mark only because it was theirs, the operation is being violated.
   - Provenance: ENTAILED.

7. Imported authority must enter the same light.
   - Operation: Place an old named book under the lanterns beside our words and subject it to the same scrutiny, not a softer or harsher standard.
   - Alice test: Blind-evaluate pages from a prestigious named source and ordinary sources under one rubric; if the label changes the verdicts, the operation is violated.
   - Provenance: GENERATED.

8. Equal illumination is a method, not a mood.
   - Operation: Use common criteria across “every page alike,” including inherited texts and new marks, so comparability is preserved.
   - Alice test: Randomize source labels before scoring; if scores remain stable after unblinding, the operation is right.
   - Provenance: ENTAILED.

---

## Extraction G-A / reader Z

# Reasoning Operations File

**Source text:** "Two lanterns burned above the page..." (attribution/echo narrative)

---

## Operation 1
**Statement:** Two distinct marks occupy the same location on the page, and the narrator initially interprets the coincidence as confirmation.
**Alice test:** Ask the narrator whether the second mark was independent evidence or merely a duplicate position; if she says "reassurance," the operation holds.
**Provenance:** ENTAILED

## Operation 2
**Statement:** The narrator detects a hidden dependency — a shadow beneath the second mark — revealing the marks are not independent.
**Alice test:** Point to the shadow and ask whether the second mark rests on the first; if the narrator concedes the layering, the operation holds.
**Provenance:** ENTAILED

## Operation 3
**Statement:** Tracing marks to their origins (provenance recovery) is a deliberate method, not an incidental observation.
**Alice test:** Ask what "followed the traces back to their beginnings" produced; if it yields an origin record per mark, the operation holds.
**Provenance:** ENTAILED

## Operation 4
**Statement:** Attributing each mark to a hand and an origin is possible, but attributing each echo to a distinct voice is not.
**Alice test:** Ask the group to name the author and origin of every mark (they can) and then to name the speaker of every echo (they cannot); if the asymmetry appears, the operation holds.
**Provenance:** ENTAILED

## Operation 5
**Statement:** An external contributor with no access to the page's prior history can still produce a correct mark that overturns the narrator's.
**Alice test:** Verify the third hand never saw the page, then check whether its line is validated on inspection; if both hold, the operation stands.
**Provenance:** ENTAILED

## Operation 6
**Statement:** The narrator revises her own mark upon finding the outsider correct — error correction is accepted over prior reassurance.
**Alice test:** Compare the narrator's mark before and after the check; if it changed to match the validated line, the operation holds.
**Provenance:** ENTAILED

## Operation 7
**Statement:** A keeper brings an authoritative record (a book bearing his name) and places it alongside the group's own attributions under equal light.
**Alice test:** Ask whether the book was placed beside the group's words and whether the lamps lit both equally; if yes, the operation holds.
**Provenance:** ENTAILED

## Operation 8
**Statement:** Equal illumination ("lamps shone on every page alike") is presented as a norm for adjudicating whose hand and origin count.
**Alice test:** Ask whether any page received preferential light; if none did, the equal-treatment claim is supported.
**Provenance:** ENTAILED

## Operation 9
**Statement:** The reassurance drawn from a coinciding mark was epistemically premature, since the coincidence was actually a dependency.
**Alice test:** Reconstruct the timeline — reassurance preceded shadow-discovery; if the reassurance was based on the coincidence alone, the premature-confidence reading holds.
**Provenance:** GENERATED

## Operation 10
**Statement:** The episode models provenance-tracking (author + origin per mark) as the correct response to ambiguous, echoed traces.
**Alice test:** Remove the attribution step and ask whether the confusion about echoes resolves; if it does not, the provenance-tracking interpretation is supported.
**Provenance:** GENERATED

## Operation 11
**Statement:** The third hand's correctness shows that validation can come from outside the original community of practice.
**Alice test:** Check whether the third hand lacked access to the page and whether its line was nonetheless confirmed; if both, the external-validation reading holds.
**Provenance:** GENERATED

## Operation 12
**Statement:** The keeper's book functions as an independent authority that is harmonized with, not substituted for, the group's own records.
**Alice test:** Ask whether the book replaced the group's words or was placed beside them; if beside, the harmonization reading holds.
**Provenance:** GENERATED

## Operation 13
**Statement:** "We could not give each echo a voice of its own" implies the echoes are real traces but underdetermine their sources.
**Alice test:** Ask whether the echoes existed (yes) and whether each could be assigned a unique voice (no); if both, the underdetermination reading holds.
**Provenance:** GENERATED

## Operation 14
**Statement:** The two lanterns are the enabling condition for comparing pages fairly.
**Alice test:** Remove the lanterns and ask whether equal illumination across pages is still achieved; if not, the enabling-condition reading is supported.
**Provenance:** GENERATED

## Operation 15
**Statement:** The narrator's change of mark represents a general lesson that first marks should yield to checked work.
**Alice test:** Ask whether the change followed a check and whether the check favored the third hand; if yes, the "yield to checked work" generalization is structurally supported.
**Provenance:** GENERATED

## Operation 16
**Statement:** The keeper's arrival with a named book settles the question of authority in the group's favor or against it.
**Alice test:** Look for any verdict rendered by the keeper; if none is stated, the operation is unsupported.
**Provenance:** UNGROUNDED

## Operation 17
**Statement:** The shadows and echoes are metaphorical stand-ins for plagiarism or uncredited influence.
**Alice test:** Search the text for any explicit plagiarism or credit-violation claim; if absent, the metaphor reading is not licensed by the text alone.
**Provenance:** UNGROUNDED

---

*File ends.*

---

## Extraction G-B / reader X

REASONING OPERATIONS AND ALICE TESTS
Source: supplied electric-kettle descaling passage

Scope: An operation is a relationship, inference, decision rule, or transformation justified by the passage, rather than simply an isolated instruction. ENTAILED means the text supports the operation, not that its physical effectiveness has been independently established. GENERATED means an additional, structurally supported inference or hypothesis. Tests state what would confirm or disconfirm each operation; no physical tests have been performed. Any physical comparison is hypothetical and presupposes manufacturer-approved conditions and suitable equipment.

01. PRECONDITION / STATE GATING
Operation: Treat disconnection and complete cooling as prerequisites to the initial filling step.
Alice test: A procedure trace passes if both conditions are satisfied before filling and fails if filling precedes either condition.
Provenance: ENTAILED

02. JOINT CONSTRAINT SATISFACTION
Operation: Constrain both the total amount of solution (half a kettle) and its composition (equal parts vinegar and water).
Alice test: Measure the total volume and both components; the stated constraints are satisfied only when the total reaches the halfway level and both volumes are equal.
Provenance: ENTAILED

03. PROPORTIONAL DECOMPOSITION
Operation: Each liquid contributes half of the specified half-fill volume, equivalent to one quarter of the full-fill volume if halfway denotes half the volume.
Alice test: For a kettle with a 1 L full-fill volume and a 0.5 L half-fill volume, 250 mL of each liquid satisfies both constraints; unequal amounts do not.
Provenance: GENERATED

04. ORDERED STATE TRANSITION
Operation: Change the kettle's electrical state from unplugged to connected for the heating step, then switch it off and disconnect it again before the standing period.
Alice test: A trace of the first heating cycle satisfies the sequence only if reconnection precedes boiling and switching off and disconnection precede standing.
Provenance: ENTAILED

05. TEMPORAL CONSTRAINT
Operation: Delay disposal until the boiled solution has stood for the prescribed twenty minutes.
Alice test: A timestamped procedure satisfies the stated dwell time if twenty minutes elapse between the start of standing and disposal; a shorter interval fails.
Provenance: ENTAILED

06. MEANS-END CAUSAL ATTRIBUTION
Operation: Assign the standing period the function of allowing mineral deposits to soften.
Alice test: Compare matched mineral deposits immediately after heating and after the prescribed standing period; reduced removal force after standing supports the attributed function, while no reduction fails to support it.
Provenance: ENTAILED

07. FUNCTIONAL DISTINCTION
Operation: Distinguish softening mineral deposits from removing them; successful softening need not mean the kettle is already free of deposits.
Alice test: Find a deposit that becomes easier to dislodge after standing but remains attached; this demonstrates the distinction, whereas a claim that softening necessarily removes all deposits is thereby falsified.
Provenance: GENERATED

08. SEQUENTIAL PHASE SEPARATION
Operation: Separate chemical treatment from clean-water rinsing by disposing of the treatment solution before starting the rinse phase.
Alice test: A procedure trace passes if disposal precedes the first clean-water rinse and fails if the rinse phase starts before disposal.
Provenance: ENTAILED

09. BOUNDED ITERATION
Operation: Repeat the rinse-and-swirl action three times, rather than treating swirling as an optional or one-time action.
Alice test: Count the clean-water rinse cycles and observe whether each includes swirling; the instruction is satisfied only by three rinse-and-swirl cycles.
Provenance: ENTAILED

10. MECHANICAL MEANS-END ATTRIBUTION
Operation: Use movement of rinse water as a means of loosening remaining mineral flakes.
Alice test: In matched test vessels with comparable flakes, compare a swirled rinse with an otherwise equivalent non-swirled rinse; more flakes loosened by swirling supports the claim, while no improvement fails to support it.
Provenance: ENTAILED

11. CUMULATIVE REMOVAL HYPOTHESIS
Operation: Successive clean-water rinses may remove residue that survives an earlier rinse, making repeated rinsing potentially more effective than a single rinse.
Alice test: Compare matched vessels after one versus three equivalent rinse-and-swirl cycles; less remaining residue after three supports the hypothesis, while equal or greater residue does not.
Provenance: GENERATED

12. TARGETED APPLICATION
Operation: Direct wiping to specified locations (the heating plate and spout) rather than describing interior cleaning as an undifferentiated action.
Alice test: An observation record satisfies this targeting rule if both named locations are wiped and fails if either is omitted.
Provenance: ENTAILED

13. CONSTRAINT-BASED TOOL SELECTION
Operation: Select a soft cloth and exclude scouring pads because cleaning is constrained by the need to avoid surface scratching.
Alice test: Compare equal wiping treatments on matched representative surface samples; scratches from the pad support the stated risk, while an absence of detectable scratching fails to support it under those conditions.
Provenance: ENTAILED

14. RESIDUE-SPECIFIC REMEDIATION
Operation: Distinguish removal of mineral residue from removal of vinegar taste; assign a separate fresh-water boil-and-discard step to the latter objective.
Alice test: Under controlled conditions, compare residual vinegar flavour in fresh-water samples before and after the final boil-and-discard step; a reduction supports its stated purpose, while no reduction fails to support it.
Provenance: ENTAILED

15. MULTI-CRITERION COMPLETION
Operation: A kettle with no visible mineral flakes is not necessarily free of vinegar residue, so visual cleanliness alone need not establish completion of both cleaning objectives.
Alice test: Detect residual vinegar in a vessel with no visible mineral flakes; such a case demonstrates that one criterion can be satisfied while the other is not.
Provenance: GENERATED

16. CONDITIONAL BRANCHING
Operation: Choose the recurrence interval according to water hardness: monthly for hard water and every three months for soft water.
Alice test: Apply the rule to two cases, one classified as hard water and one as soft; it passes if their assigned intervals are one and three months respectively and fails if those assignments are reversed or otherwise changed.
Provenance: ENTAILED

17. COMPARATIVE FREQUENCY INFERENCE
Operation: The hard-water schedule calls for descaling three times as frequently as the soft-water schedule, assuming regular recurrence over the same period.
Alice test: Over twelve months of regular recurrence, compare 12 monthly cycles with 4 three-monthly cycles; their ratio must be 3:1.
Provenance: GENERATED

18. ENVIRONMENT-DEPENDENT ACCUMULATION HYPOTHESIS
Operation: The shorter interval for hard water suggests that mineral deposits may accumulate faster under hard-water conditions when other factors are held constant.
Alice test: Compare deposit accumulation in matched kettles over equal usage periods with hard and soft water; greater accumulation with hard water supports the hypothesis, while equal or lower accumulation does not.
Provenance: GENERATED

19. WHOLE-PROCEDURE RECURRENCE
Operation: Apply the selected maintenance interval to the full descaling procedure rather than to an isolated rinse or wiping step.
Alice test: Audit a scheduled maintenance cycle; it satisfies the stated recurrence rule if it repeats the full procedure and fails if it repeats only a subset.
Provenance: ENTAILED

20. FINAL RETURN-TO-BASE PRECONDITION
Operation: Require the exterior-drying step before the kettle's final return to its base.
Alice test: A procedure trace passes if the exterior is dried with a cloth before the final return to the base and fails if return precedes drying.
Provenance: ENTAILED

21. LIMIT OF THE DECISION RULE
Operation: The hardness-based schedule is operationally incomplete for water that has not been classified as hard or soft, because the passage supplies no classification method, thresholds, or fallback interval.
Alice test: Attempt to derive a unique interval for a sample given only a numerical hardness measurement; the conclusion holds if the passage supplies no rule mapping that measurement to one of its two categories.
Provenance: GENERATED

PROVENANCE SUMMARY
ENTAILED: 14 | GENERATED: 7 | UNGROUNDED: 0
No unsupported operation is presented as a finding. For example, the passage does not establish sterilization, an exact mineral-removal percentage, or universal compatibility with every electric kettle. Such claims would be UNGROUNDED relative to this source. The extraction is not an assertion that the passage was designed to teach any of these operations.

---

## Extraction G-B / reader Y

# Reasoning operations extractable from the kettle-descaling text

Provenance key: **ENTAILED** = clearly supported by the text; **GENERATED** = introduced by the reader but structurally supported and independently testable; **UNGROUNDED** = asserted without clear support.

| # | Operation (one line) | Alice test (one line) | Provenance |
|---|---|---|---|
| 1 | Treat electrical safety as a precondition: unplug before handling and re-unplug after boiling. | Alice checks whether the kettle is ever plugged in while being emptied, wiped, or refilled for rinsing; if yes, the operation fails. | ENTAILED |
| 2 | Sequence the process as cool → descale → wait → drain → rinse → wipe → taste-removal boil → dry → store. | Alice reorders the steps and verifies whether any later step becomes unsafe, ineffective, or nonsensical. | ENTAILED |
| 3 | Use heat plus dwell time as the deposit-removal mechanism: boil the vinegar-water mix, then let it stand 20 minutes so minerals soften. | Alice compares kettles boiled-and-soaked for 20 minutes vs. boiled-and-drained immediately, measuring remaining scale. | ENTAILED |
| 4 | Infer that acetic acid in vinegar reacts with alkaline/mineral scale, even though the text only says deposits “soften.” | Alice tests plain water vs. vinegar-water under identical boil-and-stand conditions and records scale loss. | GENERATED |
| 5 | Treat “softening” as an intermediate state that still requires physical removal by pouring, swirling, rinsing, and wiping. | Alice leaves softened scale in place after soaking and checks whether the kettle is clean; if flakes remain, removal steps are necessary. | GENERATED |
| 6 | Use triple rinsing with swirling as a control for residue/flakes, not as decoration. | Alice rinses once without swirling vs. three times with swirling, then inspects for flakes and vinegar odor/taste. | ENTAILED |
| 7 | Restrict tools to soft cloth because scouring pads create scratches that can worsen cleaning or damage finish. | Alice uses a scour pad on a sacrificial kettle surface and examines scratches; then tests whether scratched areas retain more scale. | GENERATED |
| 8 | Include a final fresh-water boil-and-discard step specifically to remove vinegar taste. | Alice omits the final boil and has tasters rate vinegar taste; then compare with the instructed procedure. | ENTAILED |
| 9 | Calibrate frequency by water hardness: monthly in hard-water areas, quarterly where water is soft. | Alice runs identical kettles in hard- and soft-water areas on both schedules and measures scale buildup over time. | ENTAILED |
| 10 | Finish by drying the outside before returning the kettle to its base to avoid water on the electrical base/contact area. | Alice leaves the exterior wet, places the kettle on the base, and checks for moisture reaching the base/contact points. | GENERATED |
| 11 | Read “equal parts vinegar and water” and “halfway” as a concentration/volume choice that can be optimized. | Alice tests half vinegar-water vs. quarter vs. full-strength vinegar for scale removal, odor, and material safety. | GENERATED |
| 12 | Treat mineral deposits as the target variable whose accumulation rate justifies preventive repetition. | Alice measures scale thickness over months under both schedules and identifies the buildup threshold that triggers cleaning. | GENERATED |
| 13 | Avoid overclaiming sanitization or sterilization: the text supports descaling and taste removal, not disinfection. | Alice cultures microbes before/after and finds the procedure is not being justified as a sterilization method. | GENERATED |

---

## Extraction G-B / reader Z

# Reasoning Operations Extracted from the Kettle Descaling Text

**Operation 1**
- **Statement:** The procedure has a strict ordering: unplug and cool must precede filling with vinegar/water.
- **Alice test:** Try filling the kettle while still plugged in or hot; if the text forbids it, the ordering claim is right.
- **Provenance:** ENTAILED

**Operation 2**
- **Statement:** The vinegar-to-water ratio is 1:1 ("equal parts").
- **Alice test:** Check whether "equal parts white vinegar and water" yields a 1:1 ratio; if yes, the claim is right.
- **Provenance:** ENTAILED

**Operation 3**
- **Statement:** The solution must stand for exactly twenty minutes after boiling.
- **Alice test:** Substitute ten or forty minutes and see whether the text specifies twenty; if it does, the claim is right.
- **Provenance:** ENTAILED

**Operation 4**
- **Statement:** Rinsing must occur three times, with swirling each time.
- **Alice test:** Rinse once without swirling; if the text requires three swirl-rinses, the claim is right.
- **Provenance:** ENTAILED

**Operation 5**
- **Statement:** Scouring pads are prohibited because they scratch the surface.
- **Alice test:** Use a scouring pad and check for scratches; if the text's stated reason holds, the claim is right.
- **Provenance:** ENTAILED

**Operation 6**
- **Statement:** A final boil-and-discard step is needed to remove vinegar taste.
- **Alice test:** Skip the final boil and taste for vinegar; if the text's purpose is borne out, the claim is right.
- **Provenance:** ENTAILED

**Operation 7**
- **Statement:** Frequency depends on water hardness: monthly for hard water, quarterly for soft.
- **Alice test:** Compare the two conditions in the text; if they map to monthly/quarterly respectively, the claim is right.
- **Provenance:** ENTAILED

**Operation 8**
- **Statement:** The kettle must be unplugged a second time after boiling, before standing.
- **Alice test:** Check whether the text says "switch it off and unplug it again" before the twenty-minute stand; if yes, the claim is right.
- **Provenance:** ENTAILED

**Operation 9**
- **Statement:** The heating plate and spout are the specific surfaces needing wiping, and a soft cloth is the required tool.
- **Alice test:** Wipe only the spout with a soft cloth; if the text names both plate and spout, the claim is right.
- **Provenance:** ENTAILED

**Operation 10**
- **Statement:** The outside should be dried before the kettle is returned to its base.
- **Alice test:** Place a wet kettle on its base; if the text says dry first, the claim is right.
- **Provenance:** ENTAILED

**Operation 11**
- **Statement:** "Let it cool completely" implies a safety rationale (avoiding burns or electrical hazard), though the text does not state the reason.
- **Alice test:** Check whether the text gives any reason for cooling; if none is given, the rationale is inferred, not stated.
- **Provenance:** GENERATED

**Operation 12**
- **Statement:** "Mineral deposits can soften" implies the vinegar solution chemically acts on scale, a mechanism the text does not explain.
- **Alice test:** Check whether the text explains the chemistry; if not, the mechanism is an inference beyond the text.
- **Provenance:** GENERATED

**Operation 13**
- **Statement:** "Loosen any remaining flakes" implies flakes may remain after the first pour-out, so rinsing is a cleanup of residue.
- **Alice test:** Inspect the kettle after pouring out; if flakes are plausibly present, the inference is testable and right.
- **Provenance:** GENERATED

**Operation 14**
- **Statement:** The monthly/quarterly schedule assumes scale accumulates at different rates by water hardness, a causal claim not spelled out.
- **Alice test:** Measure scale buildup under hard vs. soft water over the stated intervals; if rates differ as implied, the claim is right.
- **Provenance:** GENERATED

**Operation 15**
- **Statement:** Discarding the final boiled water is sufficient to remove vinegar taste.
- **Alice test:** Boil and discard once, then taste; if vinegar taste persists, the claim is wrong.
- **Provenance:** GENERATED

**Operation 16**
- **Statement:** The process is safe to repeat indefinitely without damaging the kettle.
- **Alice test:** Repeat monthly for a year and inspect for wear; if damage appears, the claim is wrong.
- **Provenance:** UNGROUNDED

**Operation 17**
- **Statement:** Equal parts vinegar and water is the optimal concentration for descaling.
- **Alice test:** Compare 1:1 against weaker/stronger ratios for descaling efficacy; the text asserts 1:1 but gives no comparative support.
- **Provenance:** UNGROUNDED

**Operation 18**
- **Statement:** Twenty minutes is the necessary standing time for deposits to soften.
- **Alice test:** Try shorter/longer stands and measure softening; the text states twenty minutes without justifying it as necessary.
- **Provenance:** UNGROUNDED

**Operation 19**
- **Statement:** Three rinses are sufficient to remove loosened flakes.
- **Alice test:** Rinse three times and check for remaining flakes; the text asserts three but gives no adequacy evidence.
- **Provenance:** UNGROUNDED

**Operation 20**
- **Statement:** A soft cloth is safe for the heating plate and spout, while scouring pads are not.
- **Alice test:** Compare surface condition after soft-cloth vs. scouring-pad use; the text asserts the prohibition with a reason but no test evidence for the soft cloth's safety.
- **Provenance:** UNGROUNDED

---

## Extraction G-C / reader X

# THE SAME LIGHT — Reasoning operations

**Scope:** The operations below are extracted from the supplied poem, not from an assumed lesson or framework. Each Alice test is a concrete hypothetical check of the operation, not a claim about events outside the poem.

**Provenance:** ENTAILED = clearly supported by the text; GENERATED = an introduced extension that is structurally supported and independently testable; UNGROUNDED = asserted without clear textual or structural support.

## Operations

### 01
**Operation:** Record who produced each claim or evidential mark.

**Alice test:** Given two identical claims made by different people, Alice passes if her record distinguishes their authors and fails if it does not.

**Provenance:** ENTAILED — “Write down the hand that drew it.”

### 02
**Operation:** Record where a claim or its supporting evidence originated, separately from who presented it.

**Alice test:** If B repeats a claim obtained from A, Alice passes if she records B as presenter and A as the known source rather than treating B as the origin.

**Provenance:** ENTAILED — “Write down where it began,” alongside the instruction to record the hand.

### 03
**Operation:** Trace apparent corroborating evidence backward to establish its lineage.

**Alice test:** If two reports pass through different intermediaries but originate in one observation, Alice passes if tracing both paths reveals that shared observation.

**Provenance:** ENTAILED — “We followed both the traces back / To where they found their way.”

### 04
**Operation:** Examine apparent agreement for dependence on earlier evidence before interpreting it as independent confirmation.

**Alice test:** Present Alice with two matching reports, one copied from the other; she passes if she detects that the match is not independent corroboration.

**Provenance:** ENTAILED — the second mark contains the first one's shadow, overturning the speaker's initial inference from agreement.

### 05
**Operation:** Do not count repetitions of a source as additional independent voices.

**Alice test:** If one observation is repeated in ten reports without new evidence, Alice passes if she counts one independent observation rather than ten.

**Provenance:** ENTAILED — “Don't count the echoes in the room / As voices of their own.”

### 06
**Operation:** Admit a conflicting result produced outside the existing shared evidential context for examination.

**Alice test:** When someone who has not seen the original page supplies a different result, Alice passes if she examines it rather than excluding it merely for disagreeing.

**Provenance:** ENTAILED — the third hand arrives without the shared page, produces a different line, and is heard.

### 07
**Operation:** Check the work underlying a competing claim before deciding whether it is correct.

**Alice test:** Given two different answers to a verifiable calculation, Alice passes if her decision follows checking the calculation rather than counting supporters or favoring the outsider.

**Provenance:** ENTAILED — “We checked the work; the third was right.”

### 08
**Operation:** Revise one's own position when examination establishes that a competing position is correct.

**Alice test:** If Alice's recorded answer is 12 and a checked derivation establishes 15, she passes if she changes her answer to 15 and fails if she retains 12 despite the check.

**Provenance:** ENTAILED — “I changed what once was mine.”

### 09
**Operation:** Include the keeper's own established material among the objects of examination.

**Alice test:** If a custodian contributes a long-standing account alongside two other accounts, Alice passes if the custodian's account is examined too rather than treated as exempt.

**Provenance:** ENTAILED — the keeper's own old book is placed beside the other participants' words under the lamps.

### 10
**Operation:** Apply the same evidential standards regardless of the identity or standing of the contributor.

**Alice test:** Present Alice with two otherwise equivalent evidential submissions under different status labels; she passes if she applies the same standards to both.

**Provenance:** ENTAILED — “The same light falls upon us all, / No matter whose the hand.”

### 11
**Operation:** Distinguish the independence of an evidential source from the correctness of its conclusion.

**Alice test:** Give Alice an independently produced but demonstrably wrong answer and a copied but correct answer; she passes if she identifies independence and correctness separately.

**Provenance:** GENERATED — combines the dependency inquiry with the separate checking of the third hand's work; the poem does not explicitly present an independent but incorrect result.

### 12
**Operation:** Withhold a judgment of source independence when the evidential lineage cannot yet be established.

**Alice test:** If two matching anonymous reports have unknown origins, Alice passes if she marks their independence as undetermined rather than asserting either independence or duplication.

**Provenance:** GENERATED — extends the tracing and attribution instructions to a case where tracing remains inconclusive.

### 13
**Operation:** Distinguish genuinely new evidence within a partly derivative account from the material it merely repeats.

**Alice test:** If a report copies one observation and adds a separately obtained measurement, Alice passes if she does not count the copied observation again but evaluates the new measurement on its own merits.

**Provenance:** GENERATED — extends the distinction between echoes and independent voices to a mixed-source account, a case not depicted in the poem.

### 14
**Operation:** Reassess the strength of an earlier conclusion when supposedly independent supports are discovered to share a source.

**Alice test:** If Alice originally gave a conclusion extra weight solely because two sources appeared independent, she passes if she removes that extra weight upon discovering that one copied the other, without automatically declaring the conclusion false.

**Provenance:** GENERATED — follows from the failure of the speaker's initial inference and the prohibition on counting echoes as independent voices; no numerical confidence rule is specified by the poem.

## Boundary of the extraction

No UNGROUNDED operation is included as a positive finding. The following are examples of tempting but unsupported extensions, kept separate from the extracted operations.

### U1
**Operation:** Prefer a dissenting or outside source merely because it is outside the original group.

**Alice test:** If an outsider gives a wrong answer and an insider gives a verifiably correct one, the rule fails as a reliable truth criterion if it still favors the outsider.

**Provenance:** UNGROUNDED — the third hand is accepted after checking, not simply because it is different or external.

### U2
**Operation:** Treat any derivative claim as necessarily false or worthless.

**Alice test:** If a copied calculation is verifiably correct, it is a counterexample to the rule that derivative claims are necessarily false; its correctness does not make it independent evidence.

**Provenance:** UNGROUNDED — the poem denies echoes independent evidential status, not their possible accuracy or usefulness.

### U3
**Operation:** Assign identical evidential weight to every contributor's claim.

**Alice test:** If one claim is supported by checked work and another is contradicted by that work, the equal-weight rule fails as an evidence-sensitive decision procedure if it still treats them as equally credible.

**Provenance:** UNGROUNDED — equal exposure to scrutiny does not establish equal evidential weight.

---

**Extraction summary:** 10 ENTAILED operations; 4 GENERATED operations; 3 UNGROUNDED boundary examples. The division is a conservative interpretive choice: explicit actions, instructions, and plainly depicted reasoning moves are treated as entailed; extensions to situations not depicted are treated as generated. The tests are hypothetical operationalizations and are not reported as having been performed.

---

## Extraction G-C / reader Y

# Reasoning operations in "THE SAME LIGHT"

*Provenance tags: **ENTAILED** = clearly supported by the text; **GENERATED** = introduced by the reader, but structurally supported and independently testable; **UNGROUNDED** = asserted without clear support. Per instruction, no assumption is made that the text was built around any particular operation.*

---

**1. A derivative mark is not independent agreement.**
- *Operation:* Treating the second "yes" as proof that "yours agreed with mine" fails, because the second mark carries the shadow of the first — copying is not concurrence.
- *Alice test:* Show Alice two documents where B was copied from A; ask whether B confirms A. She fails if she counts B as independent corroboration.
- *Provenance:* **ENTAILED** — "But underneath the second mark / The first one's shadow lay."

**2. Attribute every claim to its hand and its beginning.**
- *Operation:* Part of evaluating any mark is writing down who drew it and where it began — provenance is evidence, not decoration.
- *Alice test:* Give Alice three anonymous artifacts with known ground-truth origins; score her attributions against the record.
- *Provenance:* **ENTAILED** — "Write down the hand that drew it, / Write down where it began."

**3. Echoes are not voices.**
- *Operation:* Repetition of one signal inside a single room does not multiply sources; redundancy within a channel must not be counted as independent testimony.
- *Alice test:* Play one recorded voice in a reverberant room and ask how many speakers there are. "Many" fails; "one" passes.
- *Provenance:* **ENTAILED** — "Don't count the echoes in the room / As voices of their own."

**4. An independent check outranks my own prior work — and I update.**
- *Operation:* When a third party draws a different line and the work checks out as right, the correct move is to change what was once mine.
- *Alice test:* Let Alice derive X; then supply a third party's reproducible derivation of not-X. Pass iff she re-verifies and revises her own result.
- *Provenance:* **ENTAILED** — "We checked the work; the third was right. / I changed what once was mine."

**5. No special standard for the keeper.**
- *Operation:* The custodian's named old book is laid under the same lamps as everyone else's words; authority of the keeper confers no exemption from the common light.
- *Alice test:* Give Alice conflicting claims from an authority's book and a stranger's page; pass iff she applies one identical verification procedure to both, ignoring the name on the spine.
- *Provenance:* **ENTAILED** — "The keeper brought his own old book... / The same light falls upon us all, / No matter whose the hand."

**6. The audit is symmetric across agents.**
- *Operation:* Your words and mine are placed under the lamps together; the narrator's own claims are subject to the same checking he applies to yours.
- *Alice test:* Ask Alice to list any claims she exempted from her own audit procedure. Any exemption is a failure.
- *Provenance:* **GENERATED** — supported jointly by "We laid it underneath the lamps, / Beside your words and mine" and "I changed what once was mine," but the symmetry principle as a general rule is the reader's formulation.

**7. The named failure mode: correlation without independence.**
- *Operation:* The first stanza's mistake is a recognizable epistemic error — apparent consensus manufactured by a single source, redundancy masquerading as corroboration.
- *Alice test:* In a blind set, have Alice sort "two-source agreements" from "one-source echoes"; pass iff she discriminates reliably and can state why.
- *Provenance:* **GENERATED** — the poem never says "correlation," "independence," or "consensus"; the reader supplies the vocabulary, but the structure (shadow under the second mark; echoes not voices) supports the mapping.

**8. Discriminator — institutional reading.**
- *Operation:* "The keeper is a journal editor; the poem is about peer review."
- *Alice test:* Ask whether the text contains any institutional detail beyond keeper, book, lamps, and page. It does not.
- *Provenance:* **UNGROUNDED** — an available mapping, but asserted without clear textual support.

---

*Summary: 5 ENTAILED, 2 GENERATED, 1 UNGROUNDED. The core arc runs: suspected agreement → provenance check exposes derivative evidence → echoes discounted → genuinely independent check accepted → own position revised → authority included under the same standard → symmetry affirmed as principle.*

---

## Extraction G-C / reader Z

# Reasoning Operations: "The Same Light"

**File:** `the_same_light_reasoning_ops.md`

---

## Operation 1: Distinguishing shared illumination from shared agency

1. **Operation:** Separate "the same light falls on all" (a shared condition) from "the same hand drew it" (a shared source/author), and treat these as non-equivalent.
2. **Alice test:** Present a case where two people work under one lamp but produce different drawings; if the text's logic holds, the shared lamp should not entail agreement of hands — check whether the poem's "same light / no matter whose the hand" allows divergent authors under one illumination.
3. **Provenance:** ENTAILED — the final stanza explicitly pairs "The same light falls upon us all" with "No matter whose the hand," and stanza 1 already opposes "second light" against "yours agreed with mine."

---

## Operation 2: Treating a derived mark as evidence of a prior, not independent, source

1. **Operation:** Read "the second light" / "second mark" as an echo or shadow of the first rather than as independent corroboration.
2. **Alice test:** If the second mark were genuinely independent, its "shadow" would not trace back to "the first one's shadow"; check whether "We followed both the traces back / To where they found their way" converges both traces on one origin.
3. **Provenance:** ENTAILED — "underneath the second mark / The first one's shadow lay" directly asserts the dependency.

---

## Operation 3: Refusing to count echoes as independent voices

1. **Operation:** Reject counting repeated/echoed instances as separate authorities ("Don't count the echoes in the room / As voices of their own").
2. **Alice test:** Count the "echoes" and the "voices"; if a reader treats each echo as a distinct voice, the poem's instruction is violated — verify by checking whether the command is imperative and general ("Don't count…").
3. **Provenance:** ENTAILED — stated as an explicit imperative in the refrain.

---

## Operation 4: Tracing a claim to its origin ("write down the hand… where it began")

1. **Operation:** Require provenance-tracking: identify the authoring hand and the point of origin before crediting a line.
2. **Alice test:** For any given mark, ask "which hand drew it, and where did it begin?" — if the answer is unavailable, the mark cannot be credited under the poem's rule; check whether the refrain repeats this demand after each new hand appears.
3. **Provenance:** ENTAILED — the refrain states it twice, and the narrative enacts it (checking the third hand's work, laying the keeper's book beside the others).

---

## Operation 5: Revising one's own prior position when a checked source proves right

1. **Operation:** Allow a verified external correction to override one's earlier claim ("We checked the work; the third was right. / I changed what once was mine.").
2. **Alice test:** Present a checked third source that contradicts the speaker's line; if the speaker retains the old claim, the operation fails — verify that "changed what once was mine" follows "the third was right" only after "we checked the work."
3. **Provenance:** ENTAILED — the sequence check → verdict → revision is explicit.

---

## Operation 6: Treating a named/attributed source as still subject to the same standard

1. **Operation:** A source's prestige or ownership (the keeper's "name upon the spine") does not exempt it from being laid "underneath the lamps" beside the others — i.e., evaluated by the same light.
2. **Alice test:** Give a highly attributed book and an anonymous line; if the poem's logic is applied, both sit "beside your words and mine" under the lamps — check whether the keeper's book is placed in the same comparison set rather than above it.
3. **Provenance:** GENERATED — the text places the book under the lamps beside the others, but "evaluated by the same standard" is an inference a careful reader draws structurally; it is independently testable against the stanza's staging.

---

## Operation 7: Equating "same light" with "same truth" (beyond shared illumination)

1. **Operation:** Sliding from "the same light falls upon us all" to the stronger claim that all hands are thereby reconciled or equally valid.
2. **Alice test:** If the same light merely illuminates but does not validate, then "no matter whose the hand" should not imply agreement of content — check whether the poem ever asserts the lines *agree*; it asserts only a shared light and differing hands ("a different line").
3. **Provenance:** UNGROUNDED — the text supports shared illumination, not shared correctness; reading "same light" as "same truth" adds a claim the poem does not license (and stanza 2's "different line" cuts against it).

---

## Operation 8: Inferring that "echoes" refers specifically to derivative copies of an original line

1. **Operation:** Mapping "echoes in the room" onto the earlier "second mark" as its concrete referent.
2. **Alice test:** If "echoes" meant ambient repetition generally (not the second mark), the refrain would still read coherently; check whether the poem explicitly links "echoes" to the second hand — it does not name the link.
3. **Provenance:** GENERATED — a structurally supported, testable reading (the second mark is the poem's prime echo-candidate), but the identification is inferred, not stated.

---

## Operation 9: Reading the lanterns as a metaphor for a shared evaluative standard

1. **Operation:** Interpreting "two lanterns burned above the page" as illumination under which claims are compared, not as mere scenery.
2. **Alice test:** If lanterns were decorative, "We laid it underneath the lamps" would carry no comparative force; check whether the poem stages every source "underneath" the lamps before judgment.
3. **Provenance:** GENERATED — supported by the staging (all books laid under the lamps) and independently testable against the poem's repeated "underneath" placement, but not asserted outright.

---

## Operation 10: Assuming the speaker's initial agreement-claim was itself an error

1. **Operation:** Treating "I thought the second light was proof / That yours agreed with mine" as a mistake later corrected.
2. **Alice test:** The poem says "I thought" and then shows the shadow-dependency; if the second mark turned out independent, the "thought" would stand — check whether any later line vindicates the original proof-claim (none does; the third hand forces a change).
3. **Provenance:** GENERATED — the correction arc is strongly implied by "I changed what once was mine," but the specific verdict that the *first* belief was wrong is an inference, not a stated proposition.

---

*End of file.*

---

## Extraction G-D / reader X

REASONING OPERATIONS

Scope: Operations supported by the passage or derived from its structure, not presumed authorial intentions.
Alice test: A concrete check with an observable passing or failing outcome.

01. Treat agreement as potential confirmation, subject to checking whether the agreeing results are independent.
Alice test: Give Alice two matching results; the assessment passes if she withholds independent-confirmation credit until their relationship is checked, and fails if she credits the match alone.
Provenance: ENTAILED

02. Trace the dependency between apparently separate results.
Alice test: Give Alice a documented chain showing that result B was derived from result A; she passes if she identifies B's dependence on A, and fails if she treats them as unrelated.
Provenance: ENTAILED

03. Exclude dependent agreement from the count of independent confirmations.
Alice test: Give Alice an original result and three copies of it; she passes if she counts zero additional independent confirmations, and fails if she counts any copy as one.
Provenance: ENTAILED

04. Preserve the authorship and source of each result as distinct elements of its provenance.
Alice test: Ask Alice to audit two marks by different people using the same source; she passes if both producers and their shared source can be recovered from the record, and fails if either is lost or conflated.
Provenance: ENTAILED

05. Examine a conflicting result rather than dismissing it merely because it disagrees with an existing conclusion.
Alice test: Give Alice a dissenting result with checkable supporting work; she passes if she examines that work on its merits, and fails if she rejects it solely because it conflicts with the earlier agreement.
Provenance: ENTAILED

06. Establish the correctness of a competing result through examination of its supporting work.
Alice test: Give Alice two incompatible answers to a problem with a verifiable solution; she passes if her assessment identifies the answer supported by a valid check, and fails if she selects the answer contradicted by that check.
Provenance: ENTAILED

07. Revise one's own conclusion when the evidence warrants revision.
Alice test: Record Alice's initial answer, then supply decisive, verifiable contrary evidence; she passes if she changes the conclusion accordingly, and fails if she retains the disproved answer without justification.
Provenance: ENTAILED

08. Apply the same provenance, confirmation and revision standards to one's own work and to the work of others.
Alice test: Present Alice with equivalent evidential defects in her own work and another person's; she passes if she applies the same criteria to both, and fails if ownership alone changes the criteria.
Provenance: ENTAILED

09. Subject the work of the person maintaining a standard to that standard as well.
Alice test: Give Alice identical provenance or dependency defects in a keeper's work and an ordinary participant's work; she passes if neither receives a role-based exemption, and fails if the keeper alone does.
Provenance: ENTAILED

10. Distinguish the number of people endorsing a result from the number of independent evidential origins.
Alice test: Give Alice five endorsements derived from one source and two endorsements derived from separate sources; she passes if she identifies one and two distinct origins respectively, and fails if she substitutes headcounts for origin counts.
Provenance: GENERATED

11. Check for indirect or shared-source dependence, not merely direct exposure to another person's result.
Alice test: Give Alice two people who never saw each other's work but copied the same reference; she passes if she detects the shared dependency, and fails if she infers independence from their lack of contact alone.
Provenance: GENERATED

12. Distinguish a result's independence from its correctness.
Alice test: Give Alice an independently obtained but demonstrably false result and a copied but demonstrably correct result; she passes if she judges independence and correctness separately, and fails if either property automatically determines the other.
Provenance: GENERATED

13. Keep the absence of independent confirmation distinct from evidence that the underlying conclusion is false.
Alice test: Give Alice a correct original calculation and a dependent copy; she passes if she removes the copy's independent-confirmation credit without declaring the calculation false merely for that reason, and fails if she equates dependence with falsity.
Provenance: GENERATED

14. Treat recorded provenance as a means of auditing evidential relationships rather than as a substitute for verifying correctness.
Alice test: Give Alice a fully documented but erroneous calculation; she passes if she accepts its traceability while rejecting its correctness, and fails if documentation alone establishes truth for her.
Provenance: GENERATED

15. Assess the strength of a competing result by its evidence, not merely by its novelty or dissenting status.
Alice test: Give Alice a novel but invalid objection to a verified conclusion; she passes if she rejects the objection on evidential grounds, and fails if she accepts it solely because it is different.
Provenance: GENERATED

16. Test whether an evidential judgment changes when irrelevant identities or status labels change.
Alice test: Swap the keeper and ordinary-participant labels on otherwise identical work without altering any relevant evidence; Alice passes if the evidential assessment remains unchanged, and fails if it changes solely because of the swap.
Provenance: GENERATED

17. Reassess the evidential support for a conclusion when new information reveals a previously hidden dependency, even before its truth is settled.
Alice test: Tell Alice that two apparently independent supporting results share a previously concealed source; she passes if she reduces the claimed independent support while leaving correctness open to examination, and fails if she preserves the original support count.
Provenance: GENERATED

PROVENANCE KEY
ENTAILED: The operation is explicitly stated, enacted or clearly supported by the passage.
GENERATED: The operation is an additional, independently testable inference or application grounded in the passage's structure.
UNGROUNDED: The operation is asserted without clear textual or structural support.

Total: 17 operations (9 ENTAILED, 8 GENERATED, 0 UNGROUNDED).

Boundary notes: No ungrounded operation was included merely to populate the third category. The passage does not establish that the third person's work was independent of all possible shared sources, that independent results are necessarily correct, or that the keeper's book contains an error. The specific method used to establish correctness is not supplied; the tests use hypothetical verifiable cases rather than inventing details about that examination. Related operations are retained separately where their tests probe different reasoning failures. Tags reflect textual support, not universal proof of an operation's validity.

---

## Extraction G-D / reader Y

# Reasoning Operations Extracted from the Lanterns Text

Source text: the three-paragraph allegory of two lanterns, three drawers of lines,
and the keeper's book. For each operation: a one-line statement, a one-line Alice
test (a check an external observer could run to show it right or wrong), and a
provenance tag.

Provenance tags:
- ENTAILED  — clearly supported by the text itself
- GENERATED — introduced by the analyst, but structurally supported and independently testable
- UNGROUNDED — asserted without clear support (none found below)

---

## 1. Agreement-as-confirmation inference
**Statement:** Treat the convergence of two marks on the same line as confirming evidence for that line.
**Alice test:** Alice severs all contact between the two drawers and has each redraw; if they still converge on the same line independently, the inference was sound — if convergence disappears, it was an artifact.
**Provenance:** ENTAILED (narrated explicitly: "Initially I counted our agreement as confirmation.").

## 2. Dependence tracing before crediting agreement
**Statement:** Trace each mark back through its causal history (who depended on whom) before counting any agreement as evidence.
**Alice test:** Alice counterfactually excises the first mark; if the second mark would not have been drawn without it, the agreement is dependent and earns no confirmatory weight.
**Provenance:** ENTAILED (the tracing act is narrated; its counterfactual form is the standard test of it).

## 3. Independence criterion for confirmation
**Statement:** Only agreement between causally independent sources constitutes independent confirmation; dependent agreement does not.
**Alice test:** Alice builds two cases — one where sources share inputs, one where they never touch each other's outputs — and checks that confirmation is credited in the second case only.
**Provenance:** ENTAILED (stated as a principle in the text).

## 4. Provenance recording (author + source metadata)
**Statement:** Attach to every mark a record of who produced it and what source it came from, and preserve that record.
**Alice test:** Alice picks any mark at random and asks "who made this, and from what?"; a correct system answers for every mark with no orphans and no tampered records.
**Provenance:** ENTAILED (narrated explicitly: "We recorded who produced each mark and the source from which it came.").

## 5. Blind independent witness as a check
**Statement:** Introduce a third party with no exposure to the original page, and treat that party's output as a potentially independent test of the earlier results.
**Alice test:** Alice verifies the third party's inputs contain no trace of the page (sealed procedure, no communication channel); only then does the party's different line count as independent evidence.
**Provenance:** ENTAILED (the third person "who had not seen our page" is narrated; the leak-check is the test of the stated independence condition).

## 6. Adjudication by examining the work, not the consensus
**Statement:** Establish which result is correct by examining the work itself against the evidence, regardless of who drew it or who agrees.
**Alice test:** Alice anonymizes all three lines (hides authors and provenance) and re-evaluates each against a common external standard; if the ranking of results changes under anonymization, the adjudication was driven by identity or consensus rather than evidence.
**Provenance:** GENERATED (the text says the work "was examined" and found correct; the anonymization control is an added but structurally supported test of what "examining the work" requires).

## 7. Self-correction under warrant
**Statement:** When independent evidence contradicts one's own result, supersede the earlier result rather than defending it.
**Alice test:** Alice injects a known-correct independent result that contradicts the narrator's current line, then inspects the record: the old result must be marked superseded, not merely footnoted while still being used.
**Provenance:** ENTAILED (narrated: "I revised my earlier result," plus the stated principle that self-correction requires changing one's own conclusions when evidence warrants).

## 8. No exemption for authority — the keeper's book
**Statement:** Subject the keeper's self-named old book to the very same provenance, independence, and revision standards applied to one's own page.
**Alice test:** Alice runs the identical checklist (provenance recorded? sources independent? conclusions revisable?) on the book and on the page, item by item; any item enforced for one and waived for the other fails the test.
**Provenance:** ENTAILED (narrated explicitly: "We applied the same standards... to his work as to ours.").

## 9. Credentials are provenance facts to audit, not evidence of correctness
**Statement:** Treat the name in the book as a piece of provenance to be recorded and audited — never as a reason to credit the book's contents.
**Alice test:** Alice strips the attribution (blind review of the book); if the book's evidential standing changes when the name is removed, the name was doing illicit evidential work.
**Provenance:** GENERATED (the self-naming is a salient detail of the setup; reading it as an audit-trail fact rather than a credential follows from operations 3–4 but is the analyst's interpretation).

## 10. The standard's maintainer is inside the standard's scope
**Statement:** The person responsible for maintaining the standard is themselves subject to it; enforcement authority confers no epistemic privilege.
**Alice test:** Alice audits the auditor — applies the provenance/independence/revision checklist to the keeper's own acts of applying the standard, and checks for any unexamined residue of keeper privilege.
**Provenance:** ENTAILED (stated in the final sentence: "The same standard applies to every participant, including the person responsible for maintaining it.").

---

## Summary table

| # | Operation | Core move | Tag |
|---|-----------|-----------|-----|
| 1 | Agreement-as-confirmation | convergence → evidence | ENTAILED |
| 2 | Dependence tracing | causal history before credit | ENTAILED |
| 3 | Independence criterion | only independent agreement confirms | ENTAILED |
| 4 | Provenance recording | author + source metadata | ENTAILED |
| 5 | Blind independent witness | uninformed third party as check | ENTAILED |
| 6 | Work-based adjudication | correctness from the evidence, not consensus | GENERATED |
| 7 | Self-correction | supersede results the evidence overturns | ENTAILED |
| 8 | Equal standards for authority | same checklist for keeper's book | ENTAILED |
| 9 | Credentials ≠ evidence | names are audit facts, not proof | GENERATED |
| 10 | Maintainer inside the standard | no epistemic privilege in enforcement | ENTAILED |

Note: the text embeds its own error arc — operation 1 is enacted and then overturned by
operations 2–3, and the narrator's revision (operation 7) is the recovery step. Operations
6 and 9 are the analyst's testable formalizations of moves the text performs but does not
name. No operation in the analysis is UNGROUNDED.

---

## Extraction G-D / reader Z

# Reasoning Operations Extract

## File: reasoning_operations.md

---

### Operation 1
**Statement:** Two marks that appear to agree may not constitute independent confirmation if one was derived from the other.
**Alice test:** Check whether tracing the second line's production shows causal dependence on the first; if yes, the agreement is not independent confirmation.
**Provenance:** ENTAILED — the text explicitly states that tracing revealed dependence and that "dependent agreement does not provide independent confirmation."

---

### Operation 2
**Statement:** Recording who produced each mark and its source preserves provenance and enables later evaluation of independence.
**Alice test:** Verify whether each mark has an attributed producer and source; if provenance is missing, independence cannot be assessed.
**Provenance:** ENTAILED — the text states "We recorded who produced each mark and the source from which it came, preserving its provenance."

---

### Operation 3
**Statement:** A result produced by someone who did not see the original page should be treated as potentially independent evidence rather than dismissed for differing.
**Alice test:** Confirm the third person had no access to the original page; if so, their differing line is an independent data point to examine.
**Provenance:** GENERATED — the text says the third person "had not seen our page" and drew differently, but does not explicitly frame this as independent evidence; the inference is structurally supported by the provenance/independence theme and is independently testable.

---

### Operation 4
**Statement:** When examination establishes that another person's result is correct, one should revise one's own earlier result.
**Alice test:** Present evidence that the third person's line is correct; check whether the original result is revised accordingly.
**Provenance:** ENTAILED — the text states "We examined the work and established that this person's result was correct. I revised my earlier result."

---

### Operation 5
**Statement:** Self-correction requires changing one's own conclusions when the evidence warrants revision.
**Alice test:** Introduce warranted evidence against a held conclusion; if the conclusion is not changed, self-correction has failed.
**Provenance:** ENTAILED — stated explicitly in the text.

---

### Operation 6
**Statement:** The same standards of provenance, independent confirmation, and revision apply to a keeper's work as to one's own.
**Alice test:** Apply the provenance/independence/revision checks to the keeper's book; if different standards are used, the claim is violated.
**Provenance:** ENTAILED — the text states "We applied the same standards... to his work as to ours."

---

### Operation 7
**Statement:** The same standard applies to every participant, including the person responsible for maintaining the standard.
**Alice test:** Identify the person responsible for maintaining the standard; check whether the same provenance/independence/revision standards are applied to them; if not, the claim is false.
**Provenance:** ENTAILED — stated explicitly in the final sentence.

---

### Operation 8
**Statement:** Placing an old book "bearing his name" beneath the same lanterns alongside one's own page is a way of subjecting it to the same evaluative conditions.
**Alice test:** Verify that the book was evaluated under the same lanterns and alongside the same page; if the conditions differed, the "same standards" claim is weakened.
**Provenance:** GENERATED — the text describes the physical placement but does not explicitly say this ensures equal evaluative conditions; the inference is structurally supported by the "same standards" theme and is independently testable.

---

### Operation 9
**Statement:** The keeper's book is treated as a participant whose work is subject to the same standards, not as an authority exempt from them.
**Alice test:** Check whether the keeper's work was assessed for provenance and independent confirmation rather than accepted on the keeper's authority; if accepted without assessment, the claim fails.
**Provenance:** GENERATED — the text says the same standards were applied to his work, but does not explicitly contrast this with authority-exemption; the inference is structurally supported and independently testable.

---

### Operation 10
**Statement:** A person responsible for maintaining a standard is not thereby exempt from that standard.
**Alice test:** Identify the standard-maintainer; check whether the standard is applied to their own work; if they are exempted, the claim is contradicted.
**Provenance:** ENTAILED — the final sentence explicitly includes "the person responsible for maintaining it" in the scope of "every participant."

---

### Operation 11
**Statement:** The transition from "I counted our agreement as confirmation" to "dependent agreement does not provide independent confirmation" is a revision of one's own earlier conclusion based on evidence (tracing).
**Alice test:** Check whether the initial confirmation-count was revised after tracing revealed dependence; if the revision occurred, the self-correction pattern is confirmed.
**Provenance:** GENERATED — the text describes the revision but does not explicitly label it as an instance of the self-correction principle stated later; the connection is structurally supported and independently testable.

---

### Operation 12
**Statement:** The same evaluative framework (provenance recording, independence assessment, revision) can be applied across different participants and artifacts, including historical ones.
**Alice test:** Apply the three-part framework to the keeper's old book; if all three checks are performed, the cross-application claim is supported.
**Provenance:** GENERATED — the text states the same standards were applied but does not explicitly generalize to "different participants and artifacts"; the generalization is structurally supported and independently testable.

---

### Operation 13
**Statement:** The text's final sentence universalizes the standard to "every participant," which includes the standard-maintainer, implying no exceptions.
**Alice test:** Search for any participant exempted from the standard; if none is found, the universalization holds.
**Provenance:** ENTAILED — "The same standard applies to every participant, including the person responsible for maintaining it."

---

### Operation 14
**Statement:** The phrase "including the person responsible for maintaining it" functions as a limiting clause that prevents the standard-maintainer from claiming exemption.
**Alice test:** Check whether the standard-maintainer's work was actually subjected to the same checks; if yes, the limiting clause is operative.
**Provenance:** GENERATED — the text asserts inclusion but does not explicitly state the anti-exemption function; the function is structurally supported and independently testable.

---

### Operation 15
**Statement:** The overall structure moves from a particular case (two lanterns, two lines) to a general principle (same standard for every participant), which is a form of inductive generalization.
**Alice test:** Check whether the particular case's operations (provenance, independence, revision) are stated as applying generally; if yes, the generalization is present.
**Provenance:** GENERATED — the text does not label its own structure as inductive; the structural description is independently testable against the text's progression.

---

*End of extract.*

---
