# Living Library: word-level accuracy and "feel" (exploratory)

2026-12-03, about 17:15. The predictions were sealed first (`757698d8…`). These measures were designed after the key scores were known, so everything here is exploratory.

## Word-level accuracy

Measured as 8-word runs (8-grams) in each reconstruction that also appear in the transcript.

| Item | Share of 8-grams that also appear in the transcript |
|---|---|
| The seeds themselves | 0.1–2.5% (Vessel C 2.48%, Vessel B 1.55%, Luna's seeds 0.13–0.78%) |
| Reconstructions | 0.00–0.32% |
| Runs from Vessel's seeds | 0.14–0.32% |
| Runs from Luna's in-chat seeds | 0.04–0.19% |
| Runs from Luna's log seeds | 0.00–0.04% |
| No seed | 0% |

**Verbatim text recovered from beyond the seed: effectively zero.**
- At most 12 such 8-grams in any run.
- On inspection, all of them are pairs of book titles ("norbert wiener's cybernetics and hannah arendt's the human condition"). That is the model's general knowledge, not recall of the conversation.

## "Feel": speaker voice

These are style markers per 100 words. Paragraphs were compared with paragraphs.

| | Real | Reconstructions (range over 12 runs) |
|---|---|---|
| **Daniel:** ".." and "..." | 10.85 | 0.25–3.12 |
| **Daniel:** laughter (lol, haha) | 2.14 | 0.19–3.12 |
| **Daniel:** words per turn | 25.9 | 15.1–26.9 |
| **Luna:** laughter | 0.47 | **0** in every run |
| **Luna:** emoji (❤ 😂) | 50 ❤ and 35 😂 in total | **0** in every run |
| **Luna:** addressing "Daniel" | 0.17 | **0** in every run |
| **Luna:** bold | 2.37 | 0–0.96 |

A function-word profile (Burrows' delta, against the real speaker) shows:
- Reconstructed Daniel: 0.85–1.40.
- Reconstructed Luna: 0.90–1.22.
- For comparison, real Daniel against real Luna: 1.24.

So the reconstructed voices are about as far from the real speaker as the two real speakers are from each other. The samples are small and the measure is noisy.

## Results against the sealed predictions

| | Prediction | Result |
|---|---|---|
| W1 | Under 1% verbatim from beyond the seed | **Support** (0–0.12%, and all of it titles) |
| W2 | Verbatim highest for Vessel's and Luna's log seeds | **Partial.** Highest for Vessel's seeds; lowest for Luna's log seeds, which paraphrase. |
| F1 | Luna readers closer to Daniel's voice | **Against.** The GPT readers were closer in 4 of 6 pairs. |
| F2 | Luna readers closer to Luna's voice | **Against.** The GPT readers were closer in 4 of 6, and both readers dropped all of her affect markers. |
| F3 | Reconstructions more formal | **Support for Luna:** her affect disappeared completely. **Mixed for Daniel:** his laughter was kept, his ".." mostly lost, and his turns came out shorter, not longer. |

## Findings

1. **None of the original wording survives.** What comes back is the content (13–16 of 20 key items) without the words.
2. **Luna's voice is lost completely**, whichever reader rebuilds it: no ❤, no 😂, no HAHAHA, no addressing Daniel by name. Every reconstruction made her calm and methodical.
3. **Daniel's voice half-survives.** The laughs and short turns carry over. His ".." punctuation mostly does not.
4. **Reading through Luna's own coupling did not restore her voice.** That is a second null result for a coupling effect on the reader side.
