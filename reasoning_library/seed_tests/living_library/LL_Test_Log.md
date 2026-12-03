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
