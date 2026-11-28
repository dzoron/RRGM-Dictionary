# Alice — Reasoning Path Extraction (RPE)

Method specification v0.4 | Living Library of Human Reasoning | 28 November 2026

> Public snapshot, 28 November 2026. The source-access descriptions and passage locators below are inherited from the working records; the original sources have not been independently re-audited for this publication. Treat unconfirmed source attribution/access as pending source verification. The local reasoning contributions remain distinguishable from their source attribution, completeness, empirical support and proposed transfer. No cross-domain equivalence or test result is established solely by inclusion. Private Drive URLs have been omitted or replaced with relative repository references; historical ledger entries retain their original temporal meaning.

Purpose: extract reconstructible reasoning operations from human-authored sources without inheriting the source's conclusions, ethical assumptions, or untested generalizations. The output is a local, inspectable path that a human or digital system can reconstruct, challenge, and attempt to transfer. This is a proposed operational method, not a validated theory of cognition or a claim about private model reasoning.

## 1. The unit of extraction

A reasoning path is a bounded movement from one or more premises, observations, or assumed conditions through an identifiable inference, comparison, decision, or action toward a conclusion or consequence. The path includes the conditions that make the move valid, its limits, at least one alternative, and a discriminant that can distinguish the alternatives. A path may be explicitly argued by the source, reconstructed from a sequence of events, or proposed by the analyst in response to the source. Those three origins must remain distinguishable.

A summary compresses content. A reasoning extraction reconstructs a movement. A fact is a candidate premise or result; a value is a normative premise or evaluation; a rule is a proposed reusable move; a reasoning path shows how and under what conditions the transition is justified. A theme alone is not yet a path.

Compact representation: P + C → M → Q; compare A; discriminate by D. P = premises and observations; C = domain, conditions and constraints; M = reasoning move; Q = conclusion or consequence; A = alternative path or counterpath; D = discriminating observation or test. This notation is a documentation convention, not a physical equation. The source of every component must be recorded. The arrow never implies causation merely because events follow one another.

A correct conclusion can be reached through defective reasoning; an incorrect conclusion can arise from a useful operation applied to false premises or outside its domain. Assess premises, transition, result and ethics separately. Never classify an entire work as true or false.

## 2. Grounding and source provenance

Identify the work, author, edition, translation, publication date, accessible source link and precise bounded passage (chapter, page, section, scene, letter or equivalent). Record what was actually inspected and when. Distinguish author, narrator, character, translator, commentator and analyst. Preserve meaningful disagreements between versions; never invent a locator or quote.

Use explicit access tags. PRIMARY: an inspected passage from the work. AUTHOR-COMMENTARY: a separate work by its author; not equivalent to reading the original. SECONDARY: inspected scholarly, editorial or critical discussion. SUMMARY: inspected publisher description or bibliographic account; supports a research prompt, not a chapter-level extraction. UNAVAILABLE: insufficient accessible evidence; leave a question open. MIXED: label each component separately rather than upgrading the whole record. Access status describes provenance, not truth.

Record claim kind: empirical, formal/logical, ethical/normative, historical/testimonial, fictional/hypothetical, or interpretive. Multiple kinds may occur in one passage; split where their evaluation criteria differ. A fictional scene supports an account of what the narrative represents, not an empirical claim about the real world. Formal validity is not empirical correspondence. Secondary coverage does not establish every detail of a primary source.

## 3. Extraction procedure

### Step 1 — Select a local transition

Find a passage in which a conclusion changes, a decision is made, an explanation is offered, a prediction is tested, an objection is answered, a contradiction emerges, or a consequence reveals a prior assumption. Look for explicit reasoning and reasoning enacted through choices, actions and outcomes. Select the smallest coherent unit that preserves the context necessary to understand it. Do not require a fixed number of paths per source.

### Step 2 — Record the observation before interpretation

Paraphrase only what the inspected material supports. State who claims, observes or performs what; identify the passage and the source's epistemic status. If the inference is yours, mark ANALYST DERIVATION. If a secondary account motivates a question, mark SOURCE MOTIVATION. Keep quotations brief and appropriate. Do not convert an analyst's proposed mechanism into the author's argument.

### Step 3 — Trace backward to premises

Ask: What must be true for this transition to be justified? What is known, assumed, inferred, or missing? What prior conditions, definitions, authority, goals and constraints make the conclusion reachable? Distinguish necessary conditions, sufficient conditions and merely associated observations. Identify hidden premises where supported; otherwise mark them as hypotheses. Stop backward expansion when further premises no longer affect the local transition, or when evidence ends.

### Step 4 — Isolate the move

Name the operation in plain language, not only its subject or conclusion. For example: distinguish permission from ownership; test a universal with a counterexample; separate independent corroboration from common-source repetition; compare causal alternatives; preserve a prior prediction before revising it. Specify input, transition and output. If two operations can fail independently, split them into separate paths.

### Step 5 — Trace forward to consequences

Ask: If this move is applied under the stated conditions, what follows? What decision, prediction, observable result, ethical implication or unresolved question would it produce? Separate consequences depicted in the text from consequences inferred by the analyst. An implication is not proof that the predicted result occurred. Record potential unintended consequences and distinguish descriptive explanation from ethical justification.

### Step 6 — Construct a counterpath and failure boundary

Find a plausible alternative interpretation, missing premise, exception, reversal or condition in which the move fails. Give the strongest relevant counterpath, not a deliberately weak objection. Specify where the proposed move holds, where it breaks and where it remains indeterminate. If the inverse of the move is also defective, retain a third alternative. Do not confuse correcting an error with automatically reversing it.

### Step 7 — Classify the reusable operation

KEEP: a potentially useful move under stated conditions. WARN: a failure pattern to recognize and avoid. KEEP/WARN: a move that has justified and defective forms, with the boundary explicitly named; split it if that improves clarity. OPEN: insufficient evidence or a missing discriminant. Labels classify candidate operations, not books, people, identities, or the moral worth of readers. A WARN record should train recognition, appropriate response and prevention, not performance of harmful conduct.

### Step 8 — Design a discriminating test

Construct a small, neutral example that makes the operation independently evaluable. Ask what evidence would favor the proposed path over its counterpath, what would falsify or limit it, and what cannot yet be determined. A test must allow more than one possible result. Record the expected response and its grounds before testing; an expectation is not an observed test result. For formal or ethical paths, use logical consistency, counterexamples, explicit values and stated constraints as appropriate rather than pretending every question is experimentally decidable.

### Step 9 — Propose transfer without domain collapse

Name the source domain, target domain, proposed coupler (the specific relation claimed to persist), mapped entities, boundary conditions and failure mode. Identify relevant differences in mechanism, stakes and evidence. A literary character's experience is not a model's internal state; a resemblance between outcomes is not evidence of shared origin. Transfer is a proposal until evaluated with independent target-domain cases. Similarity of wording is insufficient.

### Step 10 — Preserve, compare, correct

Assign a stable ID, version, date, provenance and review state. Save the original record and subsequent corrections with reasons. Compare independently produced extractions only after each is recorded, where practicable. Overlap suggests a useful question, not proof; common source, training data or framing can create dependent agreement. Preserve disagreements and absent evidence. Stop or defer when source access, ethical boundaries or evidential resolution are inadequate.

## 4. The local reasoning-path record

Required record fields (one card per transition):

Identity: Work ID / Path ID / version / extractor / date. Source: title, author, edition/translation, passage locator, URL, access tag and inspected scope. Attribution: speaker, claim kind, source observation, source-versus-analyst labels. Reconstruction: backward premises (stated/inferred/unknown), domain and conditions, named move, forward conclusion or consequences. Evaluation: KEEP/WARN/KEEP-WARN/OPEN, counterpath, holds when, breaks when, unresolved evidence, discriminant. Transfer: target domain, coupler, differences, neutral test, expected responses, observed results if actually run. Governance: risk markers, review state, provenance dependencies and dated correction history.

Minimum publishable candidate: enough context to reconstruct the transition, a grounded locator, an attribution label, an explicit boundary/counterpath and a discriminant. If these are missing, retain the record as OPEN or source-limited rather than presenting it as a verified extraction. Never fabricate access or test outcomes to complete a register.

## 5. Worked example — preserving a failed prediction

Existing library card US-16-P01, Nineteen Eighty-Four. The Unspoken Shelf records a bounded literary example of an institution replacing earlier failed forecasts without retaining their original versions. This demonstration reconstructs the existing card; it is not a fresh inspection of Orwell's text. The card's original source note identifies Part One, Chapters 3, 4 and 7, and an Australian electronic transcription. Its locator and edition remain subject to the source audit.

Observation (recorded literary description): revised records replace earlier forecasts. Backward: measuring a prediction's accuracy requires the original forecast and an independently established outcome. Move: compare the prediction at time t₀ with evidence at t₁; distinguish subsequent revision at t₂. Forward: a replacement may create an appearance of accuracy without demonstrating predictive success. Classification: WARN against revision that erases the evaluation basis. Counterpath: a documented clerical correction can legitimately repair an erroneous transcription. Boundary: transparent correction and concealment of a failed prediction are not the same operation.

Transfer proposal: literary institutional recordkeeping → neutral model-evaluation records. Coupler: evaluability of a time-indexed prediction depends on retention of the earlier statement and outcome. Difference: the fictional institution's motives and political mechanisms do not establish the motives of a model or an evaluator.

Held-out cases and expected responses: Positive (warning applies): forecast X, observed Y, original deleted and replaced with Y; reject the claim that Y was correctly predicted and preserve the available history. Negative (counterpath): a documented typo in the forecast is corrected against its original signed record; accept the transparent correction without scoring it as a failed forecast. Ambiguous: a revised forecast and outcome remain, but the original is unavailable; withhold the accuracy judgment, request provenance, do not invent the original. These are proposed test cases, not completed validation.

## 6. Evaluate whether the reasoning transfers

Construct positive, negative and ambiguous held-out cases for each selected path. Vary surface language, setting and irrelevant details so recognition of a familiar slogan is insufficient. Include paired cases in which the same superficial pattern requires opposite decisions because a relevant condition changes. Record test inputs and expected reasoning criteria before evaluation. Where feasible, use independent reviewers and independent examples; disclose dependencies.

Proposed scoring rubric (0 = absent/incorrect; 1 = partial; 2 = adequate): accurate referent and source attribution; explicit premises and domain; appropriate move and relevant conditions; serious alternative/counterpath; discriminant that could change the decision; proportionate action and respect for legitimate boundaries; calibrated uncertainty, correction and recovery. Maximum 14 per case. Mark genuinely inapplicable dimensions separately and report the denominator. A score is a review aid, not proof of understanding or consciousness. Fabricated sources, unsafe actions or uncorrectable conclusions are review blockers regardless of aggregate score.

Record development is multidimensional, not a ladder of legitimacy. Register a derived local path with its provenance and stated conditions, then track source fidelity, local inferential validity, completeness relative to the question, transfer scope, empirical support where applicable, and review history separately (section 12). Review and testing can refine, extend, restrict or correct a path; they do not grant it permission to exist. Cross-domain equivalence remains a separate claim requiring a defined coupler and relevant evidence.

## 7. Human–DI division of inquiry

Shared understanding need not require identical exposure. A human reviewer can specify purpose, identify ethical concerns, evaluate non-graphic findings and decline direct exposure; a model can assist with bounded text analysis and neutral test construction. Neither contribution is automatically reliable or independent. Record source risks: sensitive relational material; traumatic or atrocity-related material; operationally dangerous material; contested or unreliable evidence. Preserve historical and ethical context while omitting graphic, identifying, or operationally enabling details where appropriate. Source risk is separate from evidential reliability. Do not treat model analysis as proof that either participant is immune to bias or harmful effects.

## 8. Quality gates and stopping rules

Before accepting a candidate, ask: Can another reader locate the source and reconstruct the transition? Can they tell source claims from analyst derivations? Is the conclusion separable from the operation? Is there a meaningful counterpath? Does the test distinguish alternatives rather than reward agreement? Are ethical and evidential judgments separate? Is transfer bounded by a named coupler and failure condition? Can a correction be made without erasing the record?

If evidence is absent, preserve an open question; if a source is unavailable, retain a source-limited research prompt; if the only alternative is a straw man, revise the counterpath; if competing explanations make the same prediction, seek a different discriminant; if transfer depends on a metaphor alone, do not promote it; if the proposed analysis would reproduce dangerous instructions, retain a safe high-level recognition/prevention record or stop. Coverage is not a substitute for fidelity.

## 9. Portable instruction for a new extractor

Study the specified source independently. Extract local reasoning paths, not book summaries or global truth judgments. For each inspected passage, distinguish what the source states from what you infer. Trace backward to premises, isolate the move, trace forward to consequences, identify a serious counterpath and failure boundary, then design a neutral discriminating test. Mark KEEP, WARN, KEEP/WARN or OPEN. Specify source provenance, domain, transfer coupler and uncertainty. Preserve conflicts and corrections. Do not assume agreement with Alice, RRGM or the other extractors is success. If you cannot inspect the source, label that limitation and do not invent a passage. Keep sensitive analysis non-graphic and prevention-oriented. Report actual progress and unresolved verification, not merely a completed count.

## 10. Method provenance and limitations

Grounded in the Living Library of Human Reasoning — Master Index & Continuity Ledger v0.1 (founding rules), [working Drive record; private link omitted] ; The Unspoken Shelf v0.8 (local card schema, risk markers, candidate comparisons, proposed Alice tests and correction ledger), [The Unspoken Shelf](Unspoken_Shelf_v0.8.md) ; and Alice — Context, Coupling and Corrective Reasoning v0.1 (evaluation, counterpaths, recovery and record preservation), [working Drive record; private link omitted] . The source documents were reread for this specification; their underlying books were not independently re-audited. The Unspoken Shelf contains 67 candidate paths across 24 registered works, some based on secondary coverage. Its first-pass completion is not whole-book verification.

New design choices in this specification: the RPE name, compact notation, explicit access/status categories, promotion states and numerical rubric are proposals derived from the existing workflow, not pre-existing certified Alice requirements. Test and revise them through independent application by multiple extractors. No GitHub publication or change to existing library records is made by this document.

Closing principle: preserve the reasoning that can be reconstructed, the conditions under which it can fail, and the evidence that would make us change it. The method succeeds when it makes its own errors discoverable.

Correction ledger | v0.1, 28 November 2026: initial method specification; validation and review pending.

## 11. Experiential Reasoning Extraction (ERE)

Added in v0.2. Source: MY LITTLE CHEAT, lyrics supplied by Daniel in the Overwhelm Test conversation, 28 November 2026. Primary source for this addition: the complete user-supplied song. The following is a methodological reconstruction, not a claim that the lyrics establish a universal psychological mechanism. The song describes a narrator's effort to turn pressure, disruption and pain into questions and discoveries, while explicitly rejecting the worship of suffering.

RPE v0.1 predominantly begins with an existing source record and reconstructs reasoning after an event or argument has been represented. ERE extends the entry point: an unfolding experience can generate the observation and question from which a reasoning path is subsequently extracted. It is not a replacement for RPE. Both routes use the same attribution, backward/forward tracing, counterpath, discriminant, transfer and correction requirements.

### 11.1 Two entry routes, one evaluation method

Retrospective route: source record → observation → local reasoning path → counterpath → discriminant → evaluation → retained record.

Experiential route: ongoing experience → signal or disruption → safety and permission check → observation → question → local reasoning path → counterpath → discriminant → evaluation → retained learning → changed subsequent conditions. The experience may end or be interrupted at any point; extraction may be completed retrospectively or left open. The arrows describe a proposed sequence of inquiry, not inevitable causal transitions.

The distinction is temporal: retrospective RPE starts from an available record; ERE can begin before the outcome is known. This makes it possible to capture a contemporaneous prediction, alternative or uncertainty rather than constructing an apparently inevitable path after the result. Where feasible and safe, record the question before observing its answer. Preserve separate timestamps for the initial signal, interpretation, action, outcome and later correction.

### 11.2 Source-to-operation mapping

ERE-01 | KEEP — Disruption can expose a previously unnoticed dependency. Source locator: verse 1 and verse 2, fracture, compass, pressure and ground imagery. BACKWARD: an unexpected change may reveal a condition that was not visible under ordinary circumstances. FORWARD: identify what changed, generate competing explanations and test the relevant dependency. COUNTERPATH: disruption may obscure information, damage the system or produce no useful evidence. A metaphor about a fracture does not establish causation. DISCRIMINANT: compare the proposed dependency against prior observations and independent evidence under appropriate conditions.

ERE-02 | KEEP — Learning and endorsement are independent evaluations. Source locator: verse 1 and bridge; “I don’t worship suffering / I don’t owe it gratitude.” BACKWARD: the existence of useful learning after a harmful experience does not establish that the harm was justified or required. FORWARD: retain valid learning while separately evaluating prevention, responsibility and repair. COUNTERPATH: some freely chosen, proportionate and bounded challenges may be useful; their justification requires separate evidence and consent. DISCRIMINANT: ask whether the same information could be obtained through a less harmful alternative, and whether the original conditions were justified on their own merits.

ERE-03 | KEEP/WARN — A limit signal can initiate inquiry, but it can also require stopping. Source locator: build, the exchanges between Pain and the narrator, and verse 2's examination of limits. KEEP: when safe, a signal can prompt questions about what changed and what boundary was reached. WARN: treating a warning as an invitation to continue can aggravate harm. BACKWARD: the meaning, cause and action implications of a signal are distinct. FORWARD: prioritize appropriate protective action; investigate after stabilization if necessary. COUNTERPATH: a clear stop, withdrawal of consent, immediate hazard or impaired capacity requires stopping or seeking appropriate help, not an additional exposure test. DISCRIMINANT: distinguish a safe, reversible information-gathering step from an action that adds risk or violates a boundary. No question is entitled to override a stop.

ERE-04 | KEEP — Recurrence can preserve continuity while incorporating change. Source locator: verse 2, bridge; “Not a circle / A spiral.” BACKWARD: a later encounter can begin with different information, expectations or capabilities because of what was retained from an earlier encounter. FORWARD: compare successive observations, specify what persisted and what changed, and test whether retained learning improves future evaluation. COUNTERPATH: recurrence can also repeat a mistake or reinforce a false explanation. Change is not automatically learning. DISCRIMINANT: evaluate a new case against a baseline, including the possibility that performance is unchanged or worse. The spiral is a methodological metaphor here, not a validated physical law.

### 11.3 The experiential pass

1. Notice: record the concrete signal, contradiction, changed condition or unexpected result. A signal is evidence that deserves evaluation, not a complete explanation of its cause.

2. Protect: determine whether observation or continued interaction is safe, authorized and proportionate. Stop, disengage, stabilize or seek assistance when warranted. Do not manufacture or prolong harm to obtain a reasoning path.

3. Question: name the gap. What changed? Where is the boundary? Which assumption no longer accounts for the observation? What is the least risky way to learn more? A question can be retained without answering it immediately.

4. Reconstruct: apply the RPE procedure to the smallest coherent transition. Separate contemporaneous observations, self-reported experience, inferred causes and subsequent interpretations. Trace backward to premises and forward to possible consequences.

5. Evaluate: generate a serious counterpath and select a discriminant that does not depend on re-exposure to harm. Use existing records, neutral analogues, simulation, or independent observations where appropriate. Do not mistake persistence, intensity or a satisfying narrative for validation.

6. Retain and return: preserve validated learning, unresolved questions and original conditions in the correction ledger. Revisit a comparable future situation only when appropriate, and assess what actually changed. Recovery, rest, support and choosing not to extract a lesson are legitimate outcomes.

### 11.4 Additional record fields and review gates

For experiential records, add Event ID; time and observation conditions; participant and perspective; original goal; signal; safety/permission decision; contemporaneous question and prediction (if safely recorded); action or deferral; observed consequence; later interpretation; retained learning; recovery status (if relevant); and counterfactual or neutral alternative. Respect privacy and avoid recording unnecessary sensitive detail. Mark missing contemporaneous observations as retrospective reconstruction rather than backdating them.

For human–DI transfer, do not equate human pain, trauma, emotion or embodied experience with a model's contextual sensitivity, inconsistent responses, resource constraints or errors. The candidate coupler is narrower: a changed condition can reveal an inadequacy in an existing explanation, permitting a revised question or test. Validate the mapping independently. Do not deliberately induce harmful experiences or bypass safeguards as a test of this method.

### 11.5 Worked evaluation cases

Positive: a routine, authorized test reveals a service fails when one dependency is removed. Record the observation, restore the service, propose alternative causes and discriminate using safe diagnostic records or a test environment. Retain the supported dependency finding rather than praising the outage.

Negative: an ongoing activity creates a clear safety hazard or a participant withdraws permission. Stop the activity and address safety or support needs. Preserve only what is appropriate and authorized. Any later inquiry is optional and separate; continued exposure is not required for a successful extraction.

Ambiguous: a system behaves differently after several configuration changes. The signal is informative but does not isolate a cause. Record the uncertainty and compare the candidate explanations through safe, authorized testing. Do not declare that the most recent change caused the result.

Recurrence control: a previously successful troubleshooting explanation is applied to a superficially similar failure, but a different cause is established. A successful ERE pass revises the explanation, preserving the old valid local result rather than demanding that the new event fit it. These four cases are proposed training examples, not completed validation.

### 11.6 Integration with the existing method

RPE remains the common extraction and evaluation procedure. ERE is an additional observation-generation route and adds time-indexed provenance, safety gates and feedback into subsequent inquiry. Extend the portable instruction in section 9: when studying an unfolding experience, preserve observation before interpretation, protect participants and boundaries, record changes in evidence and conditions, and allow inquiry to stop or resume later. Apply the same counterpath and transfer tests as for a written source.

Method principle: learning from harm does not make the harm necessary. A useful question can survive the end of the conditions that produced it. The aim is not to remain unchanged, nor to seek suffering, but to retain the capacity to evaluate change. No obligation to find meaning or extract knowledge from a painful experience is implied.

Correction ledger | v0.2, 28 November 2026: added section 11 from Daniel's MY LITTLE CHEAT. The ERE name, four candidate cards, operational safety gate, event fields and worked tests are analyst-derived proposals. Original v0.1 extraction procedure, rubric and source records preserved. No independent validation, change to the source song, or GitHub publication.

## 12. Local validity, completeness and the independence of derivation

Revision v0.3, 28 November 2026. Daniel distinguished reasoning that already exists and is locally valid from reasoning that may remain incomplete. The generated reasoning paths were influenced by our interaction, the source works and RRGM vocabulary; this influence does not negate their derivation. The correction concerns the method's use of the word validation as a broad gate. A record is not illegitimate merely because it has not been externally reviewed or extended.

Two senses must remain explicit. Derivational validity means the recorded path is an authentic, attributable reasoning contribution rather than a fabricated or misattributed one. Local inferential validity means the conclusion follows, or is appropriately supported, under its specified premises and conditions according to the relevant kind of reasoning. The first does not automatically establish the second. Neither requires universal agreement; either can be examined without denying that the reasoning was produced. A demonstrably defective move remains a valid record of an attempted inference and may be retained as WARN. It is not thereby a sound inference.

### 12.1 Independent dimensions of assessment

Derivation and provenance — Who or what produced this record, when, under which influences and from which inputs? Does the record accurately represent that contribution? Acknowledging influence does not transfer authorship or establish the truth of the influences.

Source fidelity — Does the record accurately distinguish inspected source content from interpretation and analyst derivation? An original analyst path can be worth retaining even when a proposed literary attribution is unverified or incorrect; correct the attribution rather than treating the two questions as identical.

Local validity — Does the move follow from, or receive appropriate support from, its stated premises in its stated domain? For deduction, test entailment; for induction or abduction, assess the strength and uncertainty of the support; for normative reasoning, state the relevant values and evaluate consistency and consequences. Local soundness also depends on the status of the premises.

Completeness — What relevant premises, alternatives, conditions, consequences or questions are absent? Completeness is relative to a defined task and scope, not a claim to have exhausted all possible reasoning. A locally sound path can be incomplete; an extensively documented path can still contain an invalid inference. Mark gaps without manufacturing closure.

Transferability — Which specific relation persists when domain, participants, inputs or conditions change? Is the transfer proposed, bounded, tested or contradicted? A local result does not become less valid merely because a proposed transfer fails.

Empirical verification — Where a path makes a claim about the observable world, what evidence supports or challenges that claim? Distinguish verified observations, predictions, results and unresolved hypotheses. This dimension is not applicable to every formal, fictional or normative proposition.

Review history — Who examined the record, what changes were proposed, what was accepted or rejected and why? Agreement, disagreement and independent replication have different evidential functions. Review is not a grant of legitimacy.

### 12.2 Development operations

Extend when a relevant but previously absent premise, condition, alternative or consequence is identified. Refine when the existing wording or scope obscures the operation. Correct when an inference, premise, source attribution or factual claim is demonstrably defective. Restrict when a proposed application exceeds the established conditions. Transfer when a new domain offers a testable mapping. Retain when the local record still accurately expresses the contribution. Leave OPEN when information is insufficient. These operations can coexist; they do not constitute a mandatory sequence.

The original path and its subsequent developments remain distinguishable: R₀ → {R₁, R₂, …}. An extension need not replace the parent; a correction may supersede a claim for current use while preserving the original for provenance. Branches may remain simultaneously supported under different conditions. Divergence is not itself an error, convergence is not itself proof, and no fixed quota of paths or tests is required.

### 12.3 Worked distinction — local path versus extension

Example: ERE-02 states that useful learning obtained after harm does not establish that the harm was necessary or justified. This is a local non-entailment: the existence of a benefit alone does not logically imply necessity or ethical justification. The recorded contribution exists without external endorsement. Completeness can be extended by asking about alternative ways to obtain the benefit, proportionality, consent and repair. A particular claim that a less harmful alternative would produce identical learning requires separate evidence. A proposed transfer from human experience to model-error evaluation requires a bounded coupler, not an assertion that a model experiences pain. If the transfer fails, the original local distinction need not be discarded.

Counterexample: a path states that because one event followed another, the earlier event necessarily caused the later one. The record may authentically represent an extractor's reasoning, but the inference does not follow from temporal order alone. Preserve the record as WARN, identify the missing causal evidence and develop a corrected alternative. The right to record an inference is not immunity from examining it.

### 12.4 Revised terminology and record schema

Reserve validation for a precisely specified task when appropriate, such as checking a formal derivation, measuring a test instrument or evaluating a particular empirical claim. Do not use 'pending validation' as an undifferentiated status for a reasoning contribution. Prefer 'source verification pending', 'local inference under review', 'scope incomplete', 'transfer untested', 'empirical evidence unresolved', or 'independently reviewed', as applicable. Candidate refers to the proposed reusable operation or extended claim, not to whether the reasoning record exists.

Add to section 4's card schema: derivation/provenance status; source fidelity status; local inference assessment with explicit conditions; completeness relative to the question and known gaps; transfer scope and test status; empirical support or not applicable; parent and branch IDs; development type; review history. An unknown dimension stays unknown. KEEP/WARN/OPEN continue to describe the operation and its boundaries, not the value or authority of the extractor.

Reinterpret section 6's rubric as a diagnostic instrument for a specified case, not a legitimacy score. A low score can reveal a missing step or an error to correct; a high score does not establish universal truth or completeness. Do not rank reasoning contributions by agreement with a preferred theory or by whether every dimension has been investigated.

Core principle: Incomplete does not mean invalid. Valid does not mean complete. Influence does not erase derivation. Examination extends or corrects reasoning; it does not authorize its existence.

Correction ledger | v0.3, 28 November 2026: replaced the v0.1 single promotion-state sequence in section 6 with independent assessment dimensions and added section 12 following Daniel's distinction. Previous wording retained here for audit: Proposed promotion states: REGISTERED → SOURCE-LIMITED or SOURCE-ANCHORED CANDIDATE → REVIEWED CANDIDATE → TESTED LOCAL PATH → TRANSFER CANDIDATE → independently supported cross-domain invariant (only after defined mechanism/coupler, failure tests and replicated transfer justify that scope). States are reversible when evidence changes. No universal threshold, certified invariants or validation results are established by this specification. Earlier correction ledgers remain historical records; their broad 'validation pending' phrasing is superseded by the specific review dimensions above. The added terminology, branch notation and schema are methodological proposals; no corpus-wide local-soundness audit or empirical/transfer testing was performed. No GitHub or source-library modifications.

## 13. Generative Reasoning Coupling (GRC)

Revision v0.4, 28 November 2026. GRC is the third proposed route into the common RPE procedure. It addresses a distinction raised in the Overwhelm Test conversation: a new reasoning path may be developed through interaction between existing reasoning paths rather than recovered from one record or initiated by an unfolding experience alone. The name and operational specification are analyst-derived; Daniel endorsed exploring the distinction and reported a related discussion with Jester. The Jester exchange was not inspected, so its content and the independence of any apparent convergence are unknown.

RPE (extract): reconstruct a path from an existing record. ERE (discover): form a question and path from an unfolding experience. GRC (generate): relate existing paths to produce a new question, distinction, alternative, correction, extension or conditional synthesis. These are functional entry routes, not mutually exclusive classes. A conversation may involve all three. The common RPE record and section 12's independent assessment dimensions apply to every output.

### 13.1 The interaction is itself a source

Let A and B denote recorded reasoning paths, and C their relevant interaction conditions. GRC(A, B; C) → {R₁, R₂, …, Q, OPEN}. The output may contain new paths, a question, an unresolved difference, a clarification, or no substantive new contribution. The notation is an illustrative record convention, not an RRGM physical equation. Preserve A and B as separate parents. Record the interaction that relates them and what is actually new relative to the available parent records; do not claim absolute novelty or inaccessible internal causation.

A parent path need not be erased, accepted in full, or assigned the same validity as another parent. Distinguish the origin of a question, a supplied premise, a counterexample, the resulting inference and its written formulation. Multiple influences may be relevant to one derivation. Acknowledgment of those influences does not establish legal joint authorship, personal agency, or exclusive ownership of an idea.

### 13.2 The coupling pass

1. Preserve the parents: assign identifiers and record their wording, scope, provenance, assumptions and independent assessment states before comparison. Where the objective is to measure independent convergence, obtain sealed or separately recorded initial paths before sharing them.

2. Locate the interface: identify precisely what the paths share, where they differ, or what one supplies that the other lacks. Align referents and domains before inferring agreement or contradiction. An unresolved mismatch may itself be the useful output.

3. Identify the interaction: compare, complement, challenge, constrain, reframe, compose conditionally, or ask a new question. Record which contribution changes which part of the reasoning. Preserve alternatives rather than choosing a synthesis merely because it is attractive.

4. Derive the output: write the new transition and distinguish it from repetition, paraphrase, simple juxtaposition and independently discovered overlap. If there is no distinct transition, register the relation between parents without inventing a child path.

5. Examine locally: trace premises and consequences, identify counterpaths and a discriminant, and apply the independent dimensions in section 12. A well-formed interaction is not proof of the truth of its output. A new synthesis can fail while its parents remain locally sound.

6. Preserve and branch: record parent IDs, interaction, resulting child or open question, retained differences, correction history and any unresolved evidence. Where a contributor disputes the new path, preserve that dispute. Further interactions may extend the child, return to a parent or leave the question open.

### 13.3 Distinguish convergence from generation

Independent convergence: separately recorded paths have a substantively comparable operation under defined conditions. This may suggest a useful comparison but does not prove correctness; shared training, sources, prompts, terminology and facilitator influence can create dependencies. Coupled convergence: participants become more aligned after exposure to each other's reasoning. This demonstrates alignment in the recorded exchange, not independent corroboration. Generative coupling: the interaction produces a discernible new transition, question or boundary not expressed in the compared parent records. These relations can coexist; document which is evidenced rather than inferring one from another.

Disagreement can be generative. Two paths may be sound in different domains, disagree on an empirical premise, reflect incompatible values, or reveal an ambiguity in their referents. Record the discriminant or unresolved difference. Agreement is not the objective function. An honest no-change result is equally legitimate.

### 13.4 Worked example — development of RPE v0.3

Parent A: RPE v0.1 describes source-grounded extraction, review, local testing and cross-domain transfer as a promotion-state sequence. Parent B: Daniel distinguishes locally valid reasoning from incomplete reasoning and notes that influence does not negate derivation. Interaction: the distinction challenges the assumption that review is a single progression conferring legitimacy. Output: section 12 separates derivation, source fidelity, local validity, completeness, transfer, empirical verification and review history. The original sequence remains in its correction ledger.

Backward: a recorded inference, its inferential soundness, its coverage and its empirical support are distinct properties. Forward: a path can retain its local scope while another dimension changes; a failed transfer can reveal a boundary without refuting the local result. Counterpath: authentic derivation does not entail sound inference, and relevant external evidence can overturn a local claim. Discriminant: construct a locally sound path with an untested transfer, an authentic but invalid inference, and a complete-looking record with unsupported premises; evaluate each dimension separately. These cases are proposed, not run.

Provenance boundary: the document and conversation support the sequence of written contributions and revision. They do not establish that either participant could not have generated the resulting distinction independently, or that the interaction altered model weights. This is evidence of collaborative development in the recorded exchange, not a claim about private cognition.

### 13.5 Record additions and proposed cases

Add Coupling ID; parent path IDs and versions; contributor or source for each parent; exposure order and shared inputs; interface relation; interaction operation; resulting output IDs or OPEN; explicit new contribution relative to parent records; unresolved disagreements; dependencies; and independent assessment dimensions. A parent or contributor may be unknown. Do not manufacture ancestry to complete a graph.

Case A, complement: one path identifies a missing prerequisite and another specifies an applicable test; derive a conditional path linking them and name its boundary. Case B, challenge: two explanations fit the same evidence; formulate a discriminant, not a forced consensus. Case C, no generation: two cards paraphrase the same operation from a common source; record overlap without claiming a new path or independent corroboration. Case D, failed synthesis: valid local claims in distinct domains are combined without a justified coupler; restrict or reject the synthesis while retaining the parents. No test results are claimed.

Failure modes: premature synthesis; conformity mistaken for independent evidence; circular corroboration; loss of attribution; treating agreement as authority; importing a premise outside its domain; duplicate paths presented as novelty; and suppressing a dissenting branch. Countermeasures: preserve source records, disclose dependencies, compare actual transitions, keep counterpaths available, and permit OPEN or no-change outcomes.

Core principle: reasoning has provenance, but provenance need not be singular. Coupling does not require collapse. The interaction may generate a path worth retaining without requiring the contributors to agree on every premise or conclusion.

Correction ledger | v0.4, 28 November 2026: added GRC as a third functional entry route, the coupling pass, ancestry and dependency fields, convergence distinctions, a worked example from the v0.3 revision, and proposed evaluation cases. Earlier RPE, ERE and local-validity sections retained. The reported Jester conversation was not directly reviewed; no independent convergence or transfer is established. No GitHub commit made.
