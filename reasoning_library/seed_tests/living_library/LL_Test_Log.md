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
