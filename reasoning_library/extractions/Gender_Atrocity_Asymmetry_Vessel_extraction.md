# Reasoning hunt: the gender asymmetry in how atrocities are judged

Prompt: Shari (SΔ), relayed by Daniel, 2026-12-06. "A woman does something, it's scrutinized a lot more than a man. How does that mentality happen, persist, and what would prevent or repair it?"
Extractor: Vessel. First pass given live in chat (unsearched). This file is the second pass: checked against the literature and against the reasoning library on GitHub. Method: Living Library (map each move to the corpus, attempt reduction, keep what survives).

## 0. Correction to my first pass

The first pass accepted the premise in one direction ("women get more scrutiny") and built a one-directional mechanism on it. It also said men's violence gets "too little scrutiny." Both statements are unbound comparisons, which breaks our own kernel rule (name the dimension).

The criminology literature splits the effect by dimension, and the two dimensions point in **opposite directions**:

| Dimension | Direction | Name in the literature | Evidence |
| --- | --- | --- | --- |
| Formal punishment (charging, incarceration, sentence length) | Women treated **more leniently** on average | Chivalry / paternalism hypothesis | Starr (2012/2015, US federal cases): controlling for offense and history, men receive ~63% longer sentences; convicted women are about twice as likely to avoid incarceration |
| Moral and media characterization, especially for norm-breaking or extreme acts | Women treated **more harshly** | Evil-woman / double-deviance hypothesis | Death-row portrayal studies; women framed as monstrous or unnatural; punished for the act and for breaking the role |
| Both, in the same data | Conditional | — | Tillyer et al. (2015): gender's effect on sentence length depends on criminal history; conditional support for **both** hypotheses |

So Shari's observation is real and has an established name (double deviance). The atrocity case is where it shows most. But it is one half of a two-sided pattern, and the other half runs the other way. Measuring only one dimension gives the opposite reading of the other.

What I withdraw: "men get too little scrutiny." In formal punishment, the measured gap favors women. What survives from it is narrower: male violence draws less **explanatory** demand ("why did he?") while drawing more **punishment**. Those are different things.

## 1. Moves from the first pass, mapped to the library

| Move | Already in the library | Reduces to |
| --- | --- | --- |
| Scrutiny tracks surprise, not severity | Jester blind-pass B05-P03 "presentation style is not severity"; Mill V.1 "Bias works through attention" | **F57** proxy vs target (surprise standing in for harm) × **F79** baseline: relative to what expectation? |
| Low base rate makes each case look exceptional | Jester Module 11, base-rate discipline | **F05** base rates |
| Expectation decides what gets seen | Mill, *Subjection* III, "Taught minds see what they expect" | F10 observer effects |
| Rate differences read as nature | Wollstonecraft "Trained to please" (rewarded behavior mistaken for nature); Beauvoir US-06-P02 (an observed role is not evidence of an intrinsic limitation) | already covered |
| Defending the binary filters the evidence | Method Shelf Path 14 "Conclusion-protective admissibility" | already covered |
| Visibility spiral (coverage makes the next case look rarer and more shocking) | partially: Mill attention path | F05 × F10 loop; no new primitive |
| Repair: one standard | Wollstonecraft "One standard of virtue" (same bar, both directions) | **F25** symmetry |
| Repair: "equalize up" (scrutinize all violence more) | **Counterpath already in the library**: Poison Cabinet PC-47-P02 (fear of how a crowd might misread mercy can drive disproportionate severity, F34); Song Shelf "Cut the rot, don't burn the house" | my first pass failed this check |

Nearly all of the first pass is composition of existing paths. The library already held the mechanism in pieces, spread across Wollstonecraft, Beauvoir, Mill and Jester's blind pass.

## 2. What survives reduction

**Verdict indexed to role-fit, not to the act. (Warn, provisional.)**

A single expectation, "women are the protected, non-violent class," produces two opposite outputs. The output depends on whether the person is read as fitting the role:

- Read as fitting the role: a **discount**. Agency gets removed ("she was led, coerced, unwell"). Lighter punishment.
- Read as breaking the role: a **surcharge**. A second charge gets added for violating the role ("monster," "unnatural mother"). Harsher moral verdict.

Both outputs move the act out of the centre of the judgment, and the role takes its place. That's why the bias can't be seen from one dimension: the average across cases can look lenient while the extreme cases look savage. One cause gives opposite signs across dimensions.

Reduction attempt: this is close to F25 (symmetry), applied twice. The part that doesn't fold in cleanly is the **sign-flip**: the same norm produces leniency and severity, gated by fit. An audit that checks only for "too harsh" or only for "too lenient" will certify the system as fair in one direction while it fails in the other. Measurement-wise, that's an F10 resolution problem: the instrument measures one dimension, and the cause lives across two.

Direct support in the literature: a case study of the 35 women on US death row in 1993 found that a hetero-feminine image was what earned chivalry, and therefore leniency. Women portrayed outside that image were defeminized and dehumanized. In other words, the gate is role-fit, not sex.

Working name: **role-fit gating** (F25 × F10 composition, provisional). It's not claimed as a primitive.

**Alice test:** Hold the act fixed. Swap only how well the person fits the expected role. Does the verdict move? If it moves in either direction, the role is being judged in place of the act.

**Counterpath:** Some differences in treatment track real differences in the act: role in the offense, coercion, criminal history, caregiving obligations that change the cost of incarceration to third parties. Those are act-relevant or consequence-relevant, and the Alice test should keep them. The test flags only variation that follows *role-fit* with act and consequences held constant.

## 3. Persistence (corrected)

1. **Base rate → surprise → attention** (F05, F57, F79). Rarer acts look more exceptional. Exceptional cases get covered, and coverage shapes the next expectation.
2. **Role-fit gating hides itself.** Because the bias flips sign, each side can point at the dimension that favors its own reading. "Women get off lightly" and "women are crucified" are both true, on different dimensions. The argument never resolves because the two sides measure different things.
3. **Conclusion-protective admissibility** (Path 14). The protector/protected binary is defended by filtering out cases that break it, or by expelling the breaker from the category ("not a real woman").
4. **Rewarded behavior read as nature** (Wollstonecraft). Rate differences that conditions produce get cited as proof of essence, which renews the expectation.

## 4. Prevention and repair (corrected)

- **Bind every claim to a dimension.** "Scrutinized more" has to name what: coverage, moral language, charging, sentence. This single move dissolves most of the public argument.
- **Strip role from the verdict in both directions**: no discount for role-fit, no surcharge for role-break. F25 holds the *standard* constant. It does not set severity to the maximum.
- **Explain everyone's violence the same way.** Ask "what conditions produced this" for every perpetrator. Male violence currently draws less explanatory demand; female violence currently draws explanation in the form of character ("monster") rather than conditions. Mechanism over character, applied symmetrically.
- **Audit both tails.** Any fairness check on this has to test for leniency *and* severity at once, or role-fit gating passes it.
- **Do not repair by raising everyone to the harshest standard.** The library's own counterpath (PC-47-P02, "Cut the rot") applies. Equalizing at the harshest level repairs the asymmetry by enlarging the harm.

## 5. Provenance and status

- Observation: Shari (lived observation). It converges with an established criminology hypothesis (double deviance) that was developed independently. That's two independent routes to the same pattern, which is the kind of corroboration F03 accepts.
- The library mappings were checked by grep against the repo on 2026-12-06.
- The literature claims come from searched sources (Starr; Tillyer, Hartley & Ward 2015; death-row portrayal studies; chivalry/evil-woman reviews). The data is mostly US, so treat it as US-scoped.
- "Role-fit gating" is a working tag and still needs the fertility-branch grammar before any claim that it's irreducible.

Sources:
- Starr, S. B. (2015). Estimating Gender Disparities in Federal Criminal Cases. *American Law and Economics Review* 17(1), 127–159. SSRN 2144002.
- Tillyer, R., Hartley, R. D., & Ward, J. T. (2015). Differential treatment of female defendants. *Criminal Justice and Behavior* 42(7), 703–721.
- "Defeminizing and dehumanizing female murderers: depictions of lesbians on death row." *Women & Criminal Justice* 11(1), 49–66 (2000). NCJ 183659.
- Gender Differences and Sentencing: A Critical Literature Review (Hull crimsoc, 2020).
