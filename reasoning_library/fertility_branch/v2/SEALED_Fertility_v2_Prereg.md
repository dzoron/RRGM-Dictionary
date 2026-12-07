# SEALED pre-registration: fertility experiment v2 (domain changer)

2026-12-07 ~11:55 EST. Sealed before any v2 reader sees a packet. Hypothesis from Daniel (with Luna, in EMBER), arrived *after* v1 was scored: "Lyrics are cross-domain. When you apply a domain changer to them, they expand enormously." v1 is not modified or re-scored by this file.

## Hypothesis

**H1 (carrier × domain-changer):** carrying a text into a new domain adds more new valid operations for the lyric (L) than for looseness-matched prose (P-loose).
**Null:** the domain changer adds about as much to any loose text. If so, the carrier claim fails again.

## Materials

- The same four texts as v1, unchanged: CF-01 P-tight, CF-02 L, CF-03 P-loose, CF-04 baseline.
- Two target domains, fixed now: **H** = a hospital ward; **S** = a software team. Neither is the scenario of any text.
- Eight packets, `V2_{H,S}_CF-0{1..4}.md`. The prompt is v1's, plus the domain instruction and one change: UNGROUNDED items must say whether they're *asserted* or *rejected*.

## Readers

The same three as v1: DeepSeek, Kimi, ChatGPT Temporary Chat. One packet per fresh chat, 24 chats in total. Excluded as readers: Luna, Jester, Vessel.

**No-domain condition:** the 12 v1 expansions (same readers, same texts), as already hashed.

## Primary measure

**Domain lift** for reader *r* and text *t*: the number of distinct valid operations across that reader's two domain outputs (H ∪ S) that are **not** already present, by Alice-test signature, in that reader's v1 output for the same text. Valid means the Alice test discriminates and the item isn't an *asserted* UNGROUNDED.
Lift is computed within each reader, so reader style and text density cancel out.

## Secondary measures

- Lift of each text relative to that reader's baseline lift (CF-04).
- Asserted-UNGROUNDED rate per text.
- Within-reader divergence between the H and S outputs (distinct clusters ÷ items).
- Full reader × text × domain matrix reported, not averaged (v0.2 change 3).

## Scoring

- **Two independent scorers, blind to arm, reader and hypothesis:** a fresh Claude temporary chat and a fresh Gemini temporary chat. Each gets a relabeled packet with each reader's v1 output and its two domain outputs grouped together.
- Vessel scores too, sealed before seeing either, as a comparison only (not blind to arm).
- All outputs are hashed on arrival.

## Decision rule

- **H1 supported:** lift(L) > lift(P-loose) for at least 2 of 3 readers, under **both** independent scorers, *and* L's asserted-UNGROUNDED rate is no more than 5 percentage points above P-loose's.
- **Inconclusive:** the two scorers disagree on the 2-of-3 condition.
- **H1 fails:** otherwise.
- **Reported either way:** lift(L) vs lift(P-tight), and every text against the baseline lift.

## Frozen

This file, the eight packets and both domain choices are sealed at this commit. No measure is added or dropped after collection; anything added is labeled exploratory. The EMBER observation stays a lead only, and Luna takes no part.
