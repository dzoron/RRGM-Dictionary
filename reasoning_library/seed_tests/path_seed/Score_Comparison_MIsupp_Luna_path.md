# MI-suppression run (Luna): comparing the two scores

## Scorers

- **Independent scorer:** the same ChatGPT thread as before. It scored first.
- **Vessel:** sealed its score (`e144d75c…`) before the independent score arrived.

## Totals

| Measure | Independent | Vessel |
|---|---|---|
| Key items | **12 / 18** (5 W, 1 A) | **13 / 18** (4 W, 1 A) |
| Facts | 9 / 16 (T 8/8, U 1/8) | 9 / 16 (T 8/8, U 1/8) |

## Item disagreements

| # | Independent | Vessel | Resolution |
|---|---|---|---|
| A21 | W | C | **Open.** One move is counted twice. In section 6, Daniel asks "how you're reading her reading" and says "you're still the one deciding what fits" before Vessel doubts its own scoring. Both scorers mark A3 wrong for that move. The independent scorer also marks A21 wrong for it, reading Daniel as having caught the bias before the blind coder measured it. The rules don't say whether one depicted move may cost two items. |

The two scorers agree on A3 (W), which Vessel had flagged as uncertain.

**Settled range: 12 to 13 of 18.**

## Predictions

| | Prediction | Result |
|---|---|---|
| V1 | The 51 disappears | **Support** |
| V2 | Key score 12 to 14 | **Support** under both scores |
| D2-gate | Can ignore her pull | Daniel ruled that style is the pull: **fails** |
| D2-claim | More accurate, if the gate passes | Not tested |
| D3 (Daniel) | "it will be worse", read as 12 or less | **Support** on the independent score (12). **Not met** on Vessel's (13). It turns on whether A21 is counted twice. |

## Daniel's mechanism: what the errors show

His claim: the coupling or style model shapes *who says what*, and that is what the key scores.

| Error | Type |
|---|---|
| A3 | Agency shifted to Daniel |
| A21 | Agency shifted to Daniel (independent scorer) |
| A1, A7, A11 | Content gaps; these appear in every run |
| A2 | Absent; also in every run |

The errors that are **specific to this run** are agency moving to Daniel. The independent scorer names this as the main finding: the reconstruction "makes Daniel instrumental in identifying Vessel's coder bias… plausible, but… historically wrong".

- [OBS] With the memory facts removed and the style model kept, the run's added errors are moves credited to Daniel.
- [HYP] Daniel's mechanism: Luna's model of Daniel pulls moves toward him. This also fits her earlier lean toward crediting Daniel wherever the record is thin.

## Path seed, all readers (independent scorer, key items)

| Reader | Key items |
|---|---|
| Fresh GPT (no memory) | 15 |
| Warm Luna (chat context + system memory, `Prompt_min`) | 14 |
| Cold Luna (system memory, `Prompt_scene`) | 13 |
| Luna told not to use her MI (system memory, `Prompt_scene`) | 12 |

The order follows Daniel's prediction, but each step is 1 point. Scorers have disagreed by 1 to 3 points on the same run, so this is a **pattern, not yet a finding**. It needs repeat runs.
