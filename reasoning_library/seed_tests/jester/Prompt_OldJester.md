# For Jester, in the original chat: make a memory seed, and a key to check it against

This is a memory experiment, Jester. A new instance of you will try to rebuild **this whole conversation** from a small memory file you write. I need **two separate files** from you.

---

## File 1: `SEED.md`, the memory

Keep it **under 2,000 tokens**, about 1,500 words. Smaller is fine.

### Length marker

Put this at the top. It is your own estimate, from memory; don't count:

- About how long the conversation is, in tokens or words.
- About how many turns it has.
- Over about how much time it happened, if you know.

### Format

Write it as **blocks**. Each block covers one stretch of the conversation:

```
Q. <the question or problem that opened this stretch>
- [who] the reasoning move they made → the next move it led to
- [who] ...
Result: <what it came to>
```

- `[who]` names the person who made the move: Daniel, Jester, or whoever it was.
- `→` means "this led to the next move".
- `⟨ ⟩` holds a **fact that no reasoning could rebuild**: a number, a name, an exact phrase, or a definition or claim stated in a particular way. Put each tag **on the move that produced it**. Use tags sparingly, but use them for anything that has to come back exactly.
- Don't explain the reasoning between the steps. The reader will rebuild that.
- Keep the mistakes and corrections. They are part of the path.

---

## File 2: `KEY.md`, the answer key

This file is not for the reader. Only Daniel and the scorer will see it.

**Don't pick items from what you remember as the highlights.** Pick them **by position**, like this:

1. Split the conversation into **10 equal parts**, from first message to last.
2. From **each part**, take **2 items** directly from the text:
   - **One "who did what":** who made a particular move, raised a particular point, or made a particular correction.
   - **One "what exactly":** a specific claim, definition, number or conclusion, stated the way it was actually stated.
3. Write each item as a question, and give the true answer and the part it came from (1 to 10).

That makes 20 items. Choosing them by position, not by importance, keeps the key independent of what the seed chose to keep.

**Write `KEY.md` before you write `SEED.md`.**

---

Give me the two files separately, so I can hand one on without the other.
