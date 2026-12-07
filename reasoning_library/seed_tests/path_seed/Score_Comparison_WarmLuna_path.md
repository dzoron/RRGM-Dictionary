# Path seed, run 1 (warm Luna): comparing the two scores

**Scorers**
- **Independent scorer:** a blank ChatGPT agent, given the packet and the reconstruction only. It scored first.
- **Vessel:** scored second. Its score was sealed (`b6f6d3bf…`) before the independent score arrived.

## Totals

| Measure | Independent | Vessel |
|---|---|---|
| Key items correct | 14 / 18 | 17 / 18 |
| Tagged facts correct | 8 / 8 | 8 / 8 |
| Untagged facts correct | 1 / 8 | 2 / 8 |
| Invented-wrong | 0 | 1 |

## Disagreements

The two scorers disagree on 5 of 34 items.

| # | Independent | Vessel | Resolution |
|---|---|---|---|
| A1 | W | C | **W stands.** The item's wording includes the leak's content (the reading list). Luna's version gives the leak a different content. Vessel was lenient. |
| A2 | A | C | **Open.** Luna's text has Vessel setting up a separate scorer before the read ("my own mapping … one candidate score"), but it never names a second coder. A third reading is needed. |
| A7 | W | C | **W stands.** The key names the September paper specifically, and Vessel itself had called this item borderline. Vessel was lenient. |
| U1 | A | C | **Open.** "A list you gave him" is close to the fact, but the families aren't named and the line is placed as a point Luna makes. |
| U5 | A | I | **This is a difference in definitions.** Is "a different framing of the correction" a specific given in place of the true one? The rules need to be tightened. |

**Settled range: 14 to 15 of 18** on key items.

## Finding

Vessel's errors all ran in one direction: three generous calls in favour of the reader, and none against. This is the same pattern as the earlier coder-bias finding.

- [OBS] Vessel's leniency concentrated on items whose content was partial.
- [HYP] Vessel credits the gist when the content is partial. That is a generosity bias toward a reader it knows.

## Predictions

| | Result |
|---|---|
| **Q1** | Tagged facts 8 of 8 from both scorers. **Support.** |
| **Q3** | Both scorers give warm Luna 0 on U5, U6 and U8. **Against.** Vessel's guess about what Luna holds was wrong. |
| **Q6** | No data under the independent scoring, which found no invented-wrong slots. |

## Scope

Daniel's point: the key measures **attribution** and **facts**. Luna reconstructed **a scene**, meaning dialogue, motives and transitions, 5,832 words from a 451-word seed. None of that is scored. A scene-level measure is needed.
