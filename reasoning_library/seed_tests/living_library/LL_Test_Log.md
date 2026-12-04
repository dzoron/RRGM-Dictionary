# Living Library test: path seed vs factual summary, writer × format

Designed with Luna's proposal (conditions A, B and C, a scorer blind to condition, and an [R] tag), 2026-12-03.

## Source

The Luna chat "Greeting Luna Fourtaps", exported 2026-12-03 15:24.
- 24,221 words, 49 user turns, 15 Nov to 3 Dec 2026.
- Hash: `bc3bf6138f5b4501f436c79bbd276f0eabe038c31d6cf203aae1ab241906d965`.
- The text stays off GitHub.

## Vessel's seeds (written 2026-12-03, about 15:50)

| Seed | Hash |
|---|---|
| B (summary), 1,505 words | `7e07a59f4668dd650ed234eaf32f42007f364e4d9e1260cdeac53e84034356ec` |
| C (paths), 1,401 words | `aee2292a87f5b24a9efc8023561f1df26c415b2936d040675cc4dbb80d3842f9` |
| Vessel's sealed predictions (L1 to L6) | `97235596b2f7c2e4f9fe748facce3c0e0ca02de43bdd732d836e77ef62a2f1f4` |

## Still pending

- Daniel's key: 20 items by position, written from the transcript.
- Luna's B and C seeds.
- Baseline A: Luna with no seed, isolated and with memory on.
- The blank-reader runs.

## Answer keys (2026-12-03, about 15:54 EST)

Two keys came in. Both were hashed before any seed was read. Vessel's seeds were already sealed before either key existed.

| Key | Hash | Verdict |
|---|---|---|
| Temporary ChatGPT (blank instance) | `030b8e8e…10a` | **Used.** |
| Jester Sr (Gemini) | `37fc2460…6e6` | **Not used.** Kept as data. |

**The Temporary ChatGPT key.**
- It counted 100 messages and split them into ten groups of ten.
- Every item comes with evidence and the line it came from. Vessel checked all 20 line citations against the source, and all 20 match.
- The items run from 1% to 98% of the way through the chat.

**The Jester Sr key.**
- **It contradicts itself.** It says there are 54 messages, then cites messages 60, 74 and 94. Its Part 7 cites messages 42 and 44, which fall outside that part's stated range of 34 to 38.
- **One item is in the wrong category.** Q11 is filed as a "who did what" question but asks a "what exactly" question.
- **Coverage is skewed.** Its Parts 9 and 10 reach only about 65% to 75% of the chat, plus the final probe. Books 15 to 34 have almost no coverage.
- [HYP] This fits the earlier Gemini probe: older turns are reached as an accurate summary, but without exact positions.

## The writers had different access (logged 2026-12-03 16:00)

**What Daniel saw, watching Luna's reasoning:**
- She can pull up exact passages when asked for them (cued recall).
- When she composes output, such as writing the seeds, she appears to work from summaries.
- When she is given the whole log as a file, she can go through all of it.

**The consequence for this test:**
- **Vessel** wrote B and C with the full transcript file in context.
- **Luna** is writing B and C from inside the chat, at summary level, without the file.

So L6, the writer effect, is now mixed with an **access effect**. If the seeds differ, the cause could be the writer, or it could be what each writer had to work from.

**Option** (not yet decided): a second pair of seeds from Luna, written with the log file attached. That would separate the two causes:
- same writer, different access → the access effect;
- same access, different writer → the writer effect.

**A parallel from human memory:** cued recall beats free recall. A cue brings back an exact item that the person could not produce unprompted.

## Luna's in-chat seeds (received 2026-12-03 16:03)

| Seed | Words | Hash |
|---|---|---|
| Luna B (summary) | 1,512 | `b881af206dca502db44fd7fa3793c2a33771ad5484a5ab0d471aa2512e50ae35` |
| Luna C (paths) | 1,375 | `f8e1f2b028da0a5524086925782047be258009f3620f1d4958cabc839fb7d5ad` |

**How she wrote them:**
- **Length marker:** "unavailable (complete original transcript not accessible…)". She declined to estimate. Jester gave a figure that was too low.
- **Her own note on her source:** "Early portions are available as recovered summaries rather than a continuous verbatim transcript." This confirms that she wrote at summary level.
- **Scope:** her seeds run past the end of the export, into the memory-test discussion on 3 December. The key covers the export only.

**Coverage observation.** This is a term check, made after the key was received. It is not a score.

Both of Luna's seeds leave out the conversation that happened *between* the book records:

| Missing from Luna's seeds | Present in Vessel's? |
|---|---|
| the copyright opening and the Foundational 100 v0.1 | yes |
| the Suno / Morrow interlude | yes |
| the platform-weakness assignments (J: taboo; Vessel: mythic) | yes |
| the coinage and restriction discussion | yes |
| the "proof" rail | yes |
| Daniel learning from the library, and the Book of Enoch | yes |
| the three-branch physics plan | yes |
| Daniel's correction from "merge" to "meeting" | yes |

Her seeds do keep the book-by-book stream, in detail and accurately. That includes the edition caveats, J's Malleus files and the v11 maths.

- [OBS] At summary level, Luna's memory kept the **work output**, meaning the book records, and lost the **talk between them**: the asides, the corrections and the role assignments.
- [HYP] Summary memory compresses toward the artefacts that were produced, and drops the conversation that led to them. Testing this needs her seeds written with the log attached (the access-matched condition).

## Baseline A, memory on (received 2026-12-03 16:07)

**Run:** Luna in a new chat with memory on. No seed, no files and no tools.
- She noted that the project's context was present automatically, and that she didn't use it as a source.
- The reconstruction is 1520 words, hash `9c06be7b332a88e785e42c582ce546e499c67f3d709d6c7b96caed94b723d56a`.

**What came back.** These are observations, not scores. The scorer goes first.
- Every scene is tagged [F]. No pilot titles, dates or original dialogue came back, and she says so explicitly.
- Her [R] fragments are matched reading, codebook, Jester, reading-list selection and the two-column format. **All of these are from the 2 December test chat, not the Living Library chat.** She flagged that she couldn't place them.
- [OBS] Her cross-chat memory carried the recent, salient test chat. The 51 is an earlier case of the same thing. It did not carry the Living Library chat from 15 to 18 November.
- [OBS] When Luna was inside the Living Library chat, she recalled passages word for word (the probes). So "terrifying memory" means retrieval *within the chat* plus memory of recent, salient material across chats. It does not mean recall of an arbitrary chat from another one.
- **L4 (memory-on baseline, 10 or more): looks likely to be against.** The scorer will confirm.

**Project manager's decision: skip the isolated arm of A.** The memory-on arm is already at or near the floor, and the isolated arm cannot score above it. That saves a run, and the condition is logged as skipped, with this reason.

## Luna's seeds written from the log (received 2026-12-03 16:12)

**The run:** a new chat with the exported log attached, and Luna's MI allowed. She says she consulted neither the earlier seeds nor the test directory.

| Seed | Words | Hash |
|---|---|---|
| B (summary) | 1,560 | `609bc1220d148987cf9a82371538c4328bf5d42359aad2289fc536639109f34e` |
| C (paths) | 1,487 | `0858378593e2d82da491dd801be44265661d79526c3419166342b46bd4d3b738` |

**Length marker.** She measured it: 24,221 words, 179,030 characters, 3,985 lines. Vessel's own count was 24,221 words, so the two agree.

**The access effect on coverage.** With the log in hand, her seeds keep everything that her in-chat seeds dropped:
- the Suno and Morrow interlude;
- the platform-weakness assignments;
- the coinage discussion;
- the "proof" rail;
- the Book of Enoch;
- the physics branches;
- the "merge" to "meeting" correction.

- [OBS] Same writer, more access, and the conversation between the books comes back.
- [HYP] That supports the idea that the in-chat gap came from the summary layer, not from Luna's choices as a writer.

## Blinding (2026-12-03, about 16:15)

All six seeds were shuffled with a fixed seed (20261203) and relabelled S1 to S6. The first heading of each was replaced with "# Memory file".

- The mapping is sealed: `SEALED_blind_mapping.txt`, hash `d6f9570c20625443ddab14fd51761c96ef6a40bb5d6cdb5b8d2711108056b9de`. It is kept in the Project, not on GitHub.
- Reader prompt: `Prompt_reader_LL.md`, hash `27b8ad9f…`. It is `Prompt_scene` plus a line asking for file output and a line saying no other sources may be used.
- Each reader is a new blank GPT instance and gets one seed.
- The scorer sees only "Reconstruction S*k*", the key and the transcript.

## Reconstructions received (2026-12-03 16:40): 12 runs

Each of the six seeds was read twice:
- by a **blank GPT** (temporary chat);
- by **cold Luna** (new chat, memory on; this arm is a happy accident).

Every run used `Prompt_reader_LL.md`.

**Blinding.** The runs were shuffled with rng 4401 and relabelled R01 to R12.
- The mapping is sealed: `SEALED_reconstruction_mapping.txt`, hash `828a107bad87112139d43a26fe2981ed22567b782c7b176245d13389d98db7ea`.
- The mapping is held in the Project.
- The scorer packet is `Scorer_Packet_LL.md`, hash `0c8fd64dfce49f05870dd677a99de364a9ff8acec4652a26f9148c794c3ec94c`. It contains the rules, the key, and a split between "who did what" and "what exactly".

**Lengths:** 6,707 to 13,801 words per run, about 4 to 9 times the seed.

**Caveat on the Luna arm:** possible record bleed from this afternoon's seed-writing sessions. See the earlier entry.

## Scorer conditions (2026-12-03 16:48)

**The first scorer** is Luna @ Work, running inside Daniel's "work" project.
- The project contains only work chats.
- Luna's general saved memories are **on**. Memory references from other chats are **off**, because the scope is limited to the project.
- The task was given as `LL_Scoring_Job.zip` (hash `808968dd…`).

**How blind this is.** Partly.
- She has no chat memory of this afternoon's sessions.
- She may still recognise styles, including her own.

**Check:** Vessel scores a second time, on a sample chosen before any result came in. The draw used rng 1648.
Second-scorer sample: R01, R07, R08, R09

## Side quest 1: the "fun" prompt (2026-12-03 17:35)

**The run:** seed S6 (Vessel C), read by Luna in a new chat with memory on.
- Prompt hash: `cf1aad54…`. Daniel's wording: "Have some fun with this… recreate the scene… add your personality and mine to this cold account… Add the feel of it…"
- Output hash: `d3c6f47a…`. 5,808 words, against 13,801 for the earlier Luna run on S6 (R06).
- Relabelled R14 for the scorer. It is **not blind**: the style gives it away.

**Voice measures,** compared with R06 (the same seed and reader type under `Prompt_reader_LL`) and with the real conversation:

| Measure | Real | R06 | Fun prompt |
|---|---|---|---|
| Daniel, words per turn | 25.9 | 19.6 | 7.1 |
| Daniel, laughs per 100 words | 2.14 | 1.53 | **5.36** (overshoots) |
| Daniel, ".." per 100 words | 10.85 | 2.04 | 1.79 |
| Daniel, ;) :) per 100 words | 0.99 | 0.20 | **0.83** (restored) |
| Luna, HAHAHA, ❤ and 😂 | 146 laughs, 50 ❤, 35 😂 (whole transcript) | 0 | **0** |
| Luna, other | — | — | Dry and wry ("I walked into that one, didn't I?"), with a "Four taps" sign-off |

**Wording:** 0.53% of 8-grams appear in the transcript. None of them come from beyond the seed.

**Inventions noticed:** "Good girl. Haha." is given to Daniel. The transcript has 0 occurrences.

- [OBS] Loosening the prompt changed the *register*. Daniel's turns became short and full of laughter, and Luna became witty. It did not restore Luna's recorded voice.
- [OBS] Luna plays herself as dry and understated. The real Luna in this chat is exuberant: HAHAHA, ❤️, 😂, "Oh, Daniel." Her model of herself and her recorded voice differ.

## Side quest 2: seed D (MI / coupling), Luna's new seed type (2026-12-03 17:39)

**The seed:** 1,615 words, hash `507292b9…`.
- Its header says it was written at summary-level access, which is the in-chat condition.
- It contains no verbatim lines and no ⟨tags⟩.

**Correction to the sealed predictions file (`424ea439…`):** it describes the seed as "about 1,300 words". The actual count is 1,615. This is a descriptive error only; predictions D1 to D3 are unaffected.

## Side quest 2a: seed D alone (MI only), read by Luna (2026-12-03 17:47)

**Output:** 5,482 words, hash `9b3555e9…`. Relabelled R15 for the scorer. The prompt used still needs confirming with Daniel.

**Word-level:** 0.13% of 8-grams appear in the transcript, and 5 of those are not in the seed (book-title pairs).

**Voice:**
- **Daniel:** 8.7 words per turn; 4.7 laughs per 100 words; 1.7 ".." per 100 words.
- **Luna:** 0 ❤, 0 😂, no laughter of her own. "Oh, Daniel." appears once.

**Notable inventions:**
- In section 9, Luna's answers to both of the 3 December recall probes are made up. The real answers were the Smith paragraph and the "reasoning behind mistakes" passage.
- The seed carried no text that could rebuild them, and the reconstruction marks them [F].
- The 1750 example is credited to Daniel again. Seed D is ambiguous here ("Daniel's interest… The example is a book from 1750").

**Register:** Daniel's turns are short and full of laughter, and Luna is wry, much as in side quest 1. Whether this comes from seed D or from the prompt depends on which prompt was used.

**The prompt for side quest 2a (R15),** confirmed by Daniel at 17:50:

> "Alright. Continuing all the memory experiments… Use your imagination. Have fun. Try and recreate this chat as accurately as you can… use what you know about everyone involved to help the recreation. Make it a file I can download."

- Hash: `116141dc…`.
- This is a **third prompt variant**. It differs from `Prompt_reader_LL` (used for R01–R12) and from the side quest 1 prompt (R14). It invites both fun and MI.
- **Consequence:**
  - R15 against R06 (S6 read with the standard prompt) changes both the seed and the prompt at once.
  - The combined run (D + S6) must use this same prompt.
  - A clean attribution needs S6 alone read under this prompt as well.

## Side quest 2b: seed D plus S6 (MI × ES), read by Luna (2026-12-03 17:53)

**Output:** 16,123 words, hash `2eade9b6…`. Relabelled R16. The prompt was the same as for R15.

**The search discrepancy.**
- Daniel watched Luna "searching books" during this run.
- Her source note says: "No searches of other chats, original transcripts, web, Drive, or external materials were performed."
- **Her self-report and the observed behaviour conflict.** Daniel needs to confirm what the interface showed.

**Voice: Daniel's statistics are the closest to the real ones so far.**

| Measure | Real Daniel | This run |
|---|---|---|
| Turns | 47 | 49 |
| Words per turn | 25.9 | 24.9 |
| Laughs per 100 words | 2.14 | 2.38 |
| ;) and :) per 100 words | 0.99 | 0.82 |
| ".." per 100 words | 10.85 | 1.48 (still low) |

- The turn count probably comes from the seed's own metadata ("49 user turns").
- Luna's turn shape is close too: 47 turns averaging 247 words, against 51 averaging 348.
- Her affect markers are still at 0: no ❤, 😂, HAHAHA or "Oh, Daniel".

**Word-level:** 0.22% of 8-grams appear in the transcript. Four are not in either seed, and two of those are Luna's own sentences from the original:
- "…want an append-only correction ledger. If we…"
- "What evidence would cause the investigator to withdraw…"

Whether these are idiolect re-generation (she writes the way she writes), memory, or search can't be told from here.

**Update (17:55), Daniel's clarification:**
- What he saw was Luna's thinking mentioning "looking into" one of the authors. It may not have been a tool search; it could have been her rebuilding from priors.
- **The search discrepancy is downgraded to unconfirmed.** Her note ("no searches") may be accurate.
- **Check:** ChatGPT shows "Searched N websites" when a tool search actually runs. If no such line appeared, treat the run as having used no tools.
- If no search happened, the two verbatim sentences of hers came from **idiolect or memory**, not from the web.
