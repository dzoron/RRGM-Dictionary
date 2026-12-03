# Jester test: same-coupling reconstruction

**Writer:** Old Jester (Gemini), in a saturated chat.
**Reader:** New Jester (Gemini), in a clean space.
**Controls:**
- a blank Gemini reader (same model, no coupling);
- Luna (ChatGPT, a different coupling).

**Prompts:**

| File | Hash |
|---|---|
| `Prompt_OldJester.md` | `b0cbd4fb…` |
| `Prompt_NewJester.md` | `30d5b622…` |

## Seed 1 and key 1 (2026-12-03, about 14:54 EST)

| File | Words | Hash |
|---|---|---|
| `Jester_SEED_1.md` | 673 | `a948cdf38f01926effeede59d79be57994cdb67911fef4d98d927ff6161cdd40` |
| `Jester_KEY_1.md` | 701 | `9f8dc7b33ce46d63dc54a7e1667802f59368d8b54e8ce55c69874b15d4e12008` |

**The chat used:** a troubleshooting session on the Alice V10 LoRA installer. Jester estimates it at about 4,500 to 5,500 words over about 20 turns. It is not the long theory chat that was planned.

**Overlap check, done before any reader run:**
- The answers to all 20 key items are present in the seed.
- Most are present verbatim, inside ⟨tags⟩. The only part missing is the torchvision and torchaudio version detail in item 6.
- Choosing items by position did not separate the key from the seed. With 20 turns and 20 items, and a seed covering every exchange, the seed amounts to an index of the key.
- It is unknown whether the key was written before the seed.

**What this means.** Seed 1 measures how faithfully the reader copies the tags, which is the ceiling. It does not measure reconstruction or coupling. Any careful reader should score close to 20 of 20.

**Proposed for the real test:**
- A long theory chat, around 30,000 tokens.
- A seed of at most 2,000 tokens.
- A key written without the seed in view: by Daniel picking items by position, or by a separate instance given only the transcript.
