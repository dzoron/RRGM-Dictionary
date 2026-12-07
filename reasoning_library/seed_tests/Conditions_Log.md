# Seed reconstruction test: conditions log

| Time (EST) | Attempt | Seed | Carrier | Chat context | Saw Vessel's critique of Attempt 01? | Opened GitHub or Drive? |
|---|---|---|---|---|---|---|
| ~18:55 | 01 | v1 (`04fd89a3…`) | Luna | Had back-and-forth context with Vessel (Daniel) | n/a | No, per Luna's note |
| ~19:00 | 2 | v2 (`d8a02bbf…`) | Luna, the same carrier as 01 | Used "wider remembered context" (Luna's note) | **No, Daniel confirmed, 19:02** | No, per Luna's note |
| ~19:03 | 3 | v3 (`24965f28…`) | Luna, the same carrier (a descendant of 01 and 2) | Had conversational context (per Luna's note) | No (per Daniel) | No, per Luna's note |

**Unsealed 19:08 EST**, after both attempts were filed. The key and Vessel's Attempt 2 score match the hashes in `Sealed_Seed_Test.sha256`.

## v4 runs: condition change, declared after sealing (19:15 EST)

The v4 key and predictions (`552c92ad…`) were sealed assuming **fresh Luna instances**. At 19:12 H changed the plan: the readers will be **default ChatGPT in isolated projects with no memory**. Each project gets the same prep pack (`Prep_Pack_v4.md`, which defines terms only and contains no events and no MI), the fixed prompt, and its seed. The predictions are unchanged. Because the readers have changed, a shortfall against R1 may reflect a weaker reader rather than a weaker seed.

| Run | Project | Seed | Prep pack | Model and version | Memory | Order | Saw other output? |
|---|---|---|---|---|---|---|---|
| 1 | isolated 1 | v4 base | yes | | off | | |
| 2 | isolated 2 | v4 + MI | yes | | off | | |
| 3 | isolated 3 | v4 + MI | yes | | off | | |

## 2026-12-03: path-memory test set up

**Format** (Daniel's design):
- A question, then reasoning paths with a tag for who used each one, with no answers, then a result.
- Facts go in ⟨tags⟩ only where no path could rebuild them, on the step that produced them.

**Seed:**
- Built by Vessel from the record of this session.
- 451 words, `fd6e7875…`.

**Sealed before any run** (`0699263a…`):
- the split between tagged and untagged facts (8 and 8);
- predictions Q1 to Q6.

**Readers:** the same three types as the minimal-seed test. Each reader gets one seed only, and the order is logged.

## 2026-12-03 ~13:20: path seed, run 1, warm Luna

**Reader**
- Luna (ChatGPT), with her usual context.
- She took part in the 2 December chat through relays.
- She had already read seeds v1 to v3 of the same chat.
- This was her first seed of the 3 December round.
- Same thread as attempts 1 to 3: unknown.

**What Luna disclosed**
- She did not fetch the original chat or any other records.
- Some context was already available to her, and she marked it [F].

**Output**
- 5,832 words, `d7f54e53…`.

**Scoring**
- Vessel's score is sealed (`b6f6d3bf…`).
- An independent scorer goes first, using `Scorer_Packet_path.md`.

## 2026-12-03 ~13:54: path seed, run 2, fresh GPT reader

**Reader:** default ChatGPT. To confirm with Daniel:
- which prompt it got;
- whether it was a new isolated project;
- whether it had the prep pack.

**Output:** 4,691 words, `a448672a…`.

**Protocol slip.** The scene-measure seal promised that the bridge key (S1) would be hashed before any cold or fresh output was read. This output arrived before the key was written. For this run, S1 and R2 are therefore **not blind**.
- Remedy proposed: seal the bridge key now, before cold Luna, and run a second fresh reader for a blind S1.

**Seed erratum, found by Vessel while preparing the bridge key.** `Seed_path` Q2 has "[Vessel] compare with blind coder → split the observation from the hypothesis".
- In the record, the [OBS]/[HYP] split was **caught by a fresh reader working only from the seed**. The relabel was committed at 19:56 (`78127f0`), after the comparison and after seed v1.
- Vessel applied the relabel, but it was not Vessel's own move in sequence. The path seed credits Vessel with a catch it did not make unprompted.
- This affects no item on the 18-item key. It does affect S1 (that bridge) and any scoring at the scene level.
- The fresh GPT reader reproduced the seed's version, so the error carried through to the reconstruction.

## 2026-12-03 ~13:58: path seed, run 3, cold Luna

**Reader:** Luna with no chat history, but with OpenAI system memory on. That system has two layers: saved memories, and compressed chat-history references, only part of which Daniel can see.

**Prompt:** `Prompt_scene.md`.

**Output:** 4,708 words, `7bb0f143…`.

**Record bleed confirmed.** Cold Luna gave unseeded specifics: a Method Shelf of 51 paths, 17 new and 20 finer, with memory as the largest cluster. These match commit `41ffcd7` exactly. Warm Luna also gave 51.
- So "cold" in this round means *no chat context*, not *no record*.
- A truly cold Luna would need system memory switched off.

**Second protocol slip.** The bridge key was meant to be sealed before cold Luna's run. It was written after.
- S1 is exploratory for all three runs.
- The key is now hashed (`212c1c57…`).
- The bridge count is corrected from 19 to 18, because one arrow is in the legend.

## 2026-12-03 14:00: confirmations from Daniel

- The fresh GPT reader (run 2) got `Prompt_scene.md`, not `Prompt_min`.
- Cold Luna (run 3) also got `Prompt_scene.md`.
- **R1 (S0, task interpretation): support.** With the goal line, both cold readers produced scenes, mainly dialogue and transitions:
  - fresh GPT: 4,691 words;
  - cold Luna: 4,708 words.
- Warm Luna produced a scene from `Prompt_min` alone (5,832 words). Her goal came from MI (goal bleed). The cold readers' goal came from the goal line.

## 2026-12-03 14:08: Daniel's prediction

Daniel's prediction: "Luna will score LOWER than an empty agent."
- The file is `Daniel_Prediction_path.txt`, hash `1068cb16…`.

**Timing.** The upload reached Vessel at 14:08. That was after Vessel had reported the scores from all three runs.
- Vessel can't verify when the file was written. The timestamp shows only when it was uploaded.
- Daniel says it was blind. Log it as **his statement, without a timestamp that can be checked.**

**Result on the key items, as scored by the independent scorer:**
- fresh reader: 15
- warm Luna: 14
- cold Luna: 13

Both Lunas scored lower than the fresh reader, so the prediction holds on the key. On the tagged and untagged facts, all three readers tied.

## 2026-12-03 14:33: Daniel's ruling on the D2-gate, and a new prediction

These were made before any key score for the MI-suppression run had been shown to Daniel. Vessel's score is sealed (`e144d75c…`) and the independent scorer has not yet filed.

**Ruling.** Style familiarity *is* the pull. Daniel: "That's exactly what I said was throwing her off… she moved the parts that might help her and kept the parts that would make it worse."
- **D2-gate: fails.** The memory facts were removed, but the coupling and style model stayed.
- **D2-claim: not tested.**

**New prediction (D3).** Daniel: "now I think it will be worse."
- **How Vessel reads it,** for Daniel to correct: a key score **below cold Luna's 13**, so 12 or less.
- **Mechanism, as Daniel states it:** the voice/coupling model shapes *who says what*, which is what the key scores. The memory facts barely touch the key.

## 2026-12-03 14:40: record-keeping decision

A reconstruction text (`MIsupp_Luna_path.md`) was committed by mistake, then removed in the next commit. Reconstructions are otherwise kept off GitHub; only their hashes go there.

**Decision: leave the branch history as it is.**
- The text contains no private material. It is invented dialogue that names the participants.
- Rewriting history on a shared branch with an open PR would cost more than it saves.
- The removal commit records what happened, openly.
