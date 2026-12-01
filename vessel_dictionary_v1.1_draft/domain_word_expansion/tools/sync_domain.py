#!/usr/bin/env python3
"""Copy the domain-word pass (pass 03) into the GitHub clone and update its README progress section."""
import json, glob, os, shutil, re
R = "/home/claude/rrgm-dictionary/vessel_dictionary_v1.1_draft/domain_word_expansion"
W = "/home/claude/rrgm_dict"
for d in ("src", "tools", "by_letter"): os.makedirs(os.path.join(R, d), exist_ok=True)
for p in glob.glob(f"{W}/expansion_domain/src/*.txt"): shutil.copy(p, f"{R}/src/")
for t in ("build_common.py", "build.py", "assign_ids.py", "domain_queue.py", "sync_domain.py"): shutil.copy(f"{W}/tools/{t}", f"{R}/tools/")
shutil.copy(f"{W}/expansion_domain/queue.json", R)
for f in glob.glob(f"{R}/by_letter/*"): os.remove(f)
nrec = 0
for p in sorted(glob.glob(f"{W}/build_v1.2/out/*.jsonl")):
    L = os.path.basename(p).split("_")[2]
    recs = [l for l in open(p) if json.loads(l)["working_id"].startswith("D3-")]
    if not recs: continue
    nrec += len(recs)
    open(f"{R}/by_letter/RRGM_Dictionary_{L}_domain_expansion.jsonl", "w").write("".join(recs))
    with open(f"{R}/by_letter/RRGM_Dictionary_{L}_domain_expansion.md", "w") as f:
        f.write(f"# RRGM Dictionary — {L} — domain-word pass (DRAFT)\n\n")
        for l in recs:
            r = json.loads(l)
            f.write(f"## {r['headword']}\n\n`{r['working_id']}`\n\n{r.get('common_meaning','')}\n\n")
            for d, t in r.get("domain_entries", {}).items(): f.write(f"- **[{d}]** {t}\n")
            f.write(f"\n**Transfer boundary:** {r.get('transfer_boundary','')}\n\n**Status:** {r.get('epistemic_status','')}\n\n---\n\n")
q = json.load(open(f"{W}/expansion_domain/queue.json"))
nb = len({re.search(r"_batch(\d+)", p).group(1) for p in glob.glob(f"{W}/expansion_domain/src/*.txt")})
rp = f"{R}/README.md"; rd = open(rp).read()
new = (f"## Progress\n\n- **Done:** {len(q['done'])} headwords ({nrec} sense records) in {nb} batches.\n"
       f"- **Remaining:** {len(q['remaining'])} candidates. The queue is in `queue.json`.\n"
       f"- **Already present:** {len(q['already_present'])} candidates were already headwords and are listed in `queue.json`.\n")
rd = re.sub(r"## Progress\n\n.*?(?=\n## )", new, rd, flags=re.S); open(rp, "w").write(rd)
print(len(q["done"]), nrec, len(q["remaining"]))
