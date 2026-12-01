#!/usr/bin/env python3
"""Split a batch draft into per-letter source files with fresh C2 IDs.

Draft entries start with "@ | headword" (or "@ | headword | s2 | label" for extra senses,
which reuse the ID of the headword's first sense). Usage: assign_ids.py draft.txt NN
Writes expansion_common/src/{L}_batchNN.txt and refuses to overwrite.
"""
import sys, os, re, glob, collections
draft, nn = sys.argv[1], sys.argv[2]
DOMAIN = len(sys.argv) > 3 and sys.argv[3] == "domain"
W = "/home/claude/rrgm_dict/" + ("expansion_domain/src" if DOMAIN else "expansion_common/src")
PFX = "D3" if DOMAIN else "C2"
top = collections.Counter()
for p in glob.glob(f"{W}/*.txt"):
    for l in open(p):
        m = re.match(rf"@ {PFX}-([A-Z])-(\d+)", l)
        if m: top[m.group(1)] = max(top[m.group(1)], int(m.group(2)))
blocks = [b.strip() for b in re.split(r"\n(?=@ \|)", open(draft).read().strip()) if b.strip()]
out = collections.defaultdict(list); ids = {}
for b in blocks:
    head, rest = b.split("\n", 1)
    parts = [x.strip() for x in head[1:].split("|")][1:]
    hw = parts[0]; L = hw[0].upper()
    if hw not in ids:
        top[L] += 1; ids[hw] = f"{PFX}-{L}-{top[L]:04d}"
    new_head = f"@ {ids[hw]} | " + " | ".join(parts)
    out[L].append(new_head + "\n" + rest)
for L, bs in out.items():
    p = f"{W}/{L}_batch{nn}.txt"
    if os.path.exists(p): sys.exit(f"refusing to overwrite {p}")
    open(p, "w").write("\n\n".join(bs) + "\n")
print(f"{len(ids)} headwords, {len(blocks)} blocks into {len(out)} letter files")
