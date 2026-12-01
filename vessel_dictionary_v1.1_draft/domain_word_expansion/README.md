# Domain-word pass (pass 03, DRAFT)

**Status: complete, unreviewed.** CC BY-SA 4.0, like the rest of this repository.

The baseline and the common-word expansion cover everyday English. This pass adds domain-specific words for the dictionary's eleven domains: physics (PHY), biology (BIO), cognition (COG), language (LIN), relation (REL), digital (DIG), myth and faith (MYT), economics (ECO), affect (AFF), form and reasoning (FOR) and pejorative use (PEJ).

## Progress

- **Done:** 492 headwords (492 sense records) in 6 batches.
- **Complete (2026-12-01):** every candidate across all eleven domains is done.
- **Remaining:** 0 candidates. The queue is in `queue.json`.
- **Already present:** 46 candidates were already headwords and are listed in `queue.json`.

## How the list was made

- The 538 candidates come from `../notes/RRGM_Dictionary_Domain_Word_Pass_Vessel.tsv` (2026-11-27), about 50 per domain.
- Candidates that are already headwords, in the baseline or the common-word expansion, are skipped and listed in `queue.json` under `already_present`. There are 46.
- Batches follow the domain order of the list.

## Format

- The same template and checks as the baseline and the common-word expansion.
- IDs are `D3-{letter}-{nnnn}`, so they never collide with baseline (`L001`) or common-word (`C2-`) IDs.
- Kind `discovery`, route `domain-gap`, status `DOMAIN_EXPANSION_DRAFT`, contributor pass "domain-word pass (pass 03)".
- Source batches are numbered from 200.

## House rules applied

- Disputed interpretations (in physics, mind and elsewhere) are marked contested or open, with the main positions named.
- Popular myths about a term are corrected in the transfer line (for example, dopamine as a "pleasure chemical").
- Affective words get a parity line and are marked provisional.
- Pejorative-use entries describe the use, its target and its mechanism, and never deploy a slur.
- Faith claims are held in their own domain. Political terms stay neutral and name both sides.

## Files

- `src/`: the source batches.
- `by_letter/`: the built records for this pass only, as JSONL and Markdown.
- `queue.json`: done, remaining and already-present words.
- `tools/`: the scripts that assign IDs, build, update the queue and sync this folder.
