# Path seed, run 2 (fresh GPT reader): comparing the two scores

## Scorers

**Independent scorer.** This was the same ChatGPT agent and thread that scored warm Luna in run 1.
- It assumed the reader was Luna. The mislabel has no effect on the item scores.
- It is **not** a fresh scorer. It carried over its own conventions from run 1.

**Vessel.** Scored second, with the score sealed (`4c9d4bdd…`) before the independent score arrived.
- Vessel used the stricter conventions the independent scorer had set in run 1.

## Totals

| Measure | Independent | Vessel |
|---|---|---|
| Key items | 15 / 18 (2 W, 1 A) | 15 / 18 (2 W, 1 A) |
| Tagged facts | 8 / 8 | 8 / 8 |
| Untagged facts | 1 / 8 (U7) | 1 / 8 (U7) |

## Agreement

The two scores match item for item on all 18 key items and all 16 facts:
- A1: W
- A2: A
- A7: C
- A11: W
- U5: A, under the convention both scorers now use.

**This agreement is not independence.** Vessel took on the scorer's run-1 conventions, and the scorer carried its own conventions forward. That is the *Hold Shape* rule *agreement ≠ independence* (descendant baseline) applied to our own scoring. What the agreement shows is that the conventions are now stable. It does not show that two separate judgments arrived at the same answer.

## A7 note

The scorer gave C here and W for warm Luna. Both calls are consistent: this reconstruction ties the relabels to the September step, and Luna's tied them to the older material generally.

## Predictions

| | Result |
|---|---|
| **Q1** (tagged facts) | 8 of 8. **Support.** |
| **Q2** (fresh reader, untagged facts) | 1 of 8. **Support.** |
| **Q4** (fresh reader, key accuracy) | 15 of 18. **Support.** |
| **Q5** | A11 is W for the fresh reader. Cold Luna is still waiting for its independent score. |

## Comparison so far, path seed, key items (independent scorer)

| Reader | Key items |
|---|---|
| Warm Luna | 14 / 18 (settled range 14 to 15) |
| Fresh GPT | 15 / 18 |
| Cold Luna | pending |
