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
