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
