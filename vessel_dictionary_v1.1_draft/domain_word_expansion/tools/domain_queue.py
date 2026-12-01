#!/usr/bin/env python3
"""Recompute the domain-word queue: candidates minus headwords already present minus words done in pass 03."""
import csv, glob, json, re
W = "/home/claude/rrgm_dict"
TSV = "/home/claude/rrgm-dictionary/vessel_dictionary_v1.1_draft/notes/RRGM_Dictionary_Domain_Word_Pass_Vessel.tsv"
def norm(h): return re.sub(r"[\s\-']+", "", h.lower())
def heads(globpat):
    s = {}
    for p in glob.glob(globpat):
        for l in open(p):
            if l.startswith("@ "): hw = l.split("|")[1].strip(); s[norm(hw)] = hw
    return s
base = heads(f"{W}/build_v1.1/src/*.txt"); common = heads(f"{W}/expansion_common/src/*.txt")
done = heads(f"{W}/expansion_domain/src/*.txt")
rows = list(csv.DictReader(open(TSV), delimiter="\t"))
present, rem = {}, []
for r in rows:
    w, n = r["candidate_headword"], norm(r["candidate_headword"])
    if n in done: continue
    if n in base or n in common: present[w] = "baseline" if n in base else "common-word expansion"; continue
    rem.append([w, r["domain"], r["note"]])
json.dump({"done": sorted(done.values()), "remaining": rem, "already_present": present}, open(f"{W}/expansion_domain/queue.json", "w"), indent=0)
print(len(done), "done;", len(rem), "remaining;", len(present), "already present")
