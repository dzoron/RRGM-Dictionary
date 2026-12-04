import re, json, math, collections, sys
T=open('/home/claude/luna_src/Luna_LivingLibrary_chat.md').read()
# --- split transcript into turns
parts=re.split(r'^## (Prompt|Response):\s*$',T,flags=re.M)
dan,lun=[],[]
for i in range(1,len(parts),2):
    kind,body=parts[i],parts[i+1]
    lines=[l for l in body.splitlines() if not l.startswith('>') and not re.match(r'^\d+/\d+/\d{4}',l)]
    txt='\n'.join(lines).strip()
    txt=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',txt)  # strip links
    if kind=='Prompt':
        if len(txt.split())<=300: dan.append(txt)   # drop pasted lyrics
    else: lun.append(txt)
def words(s): return re.findall(r"[a-z0-9']+",s.lower())
def ngrams(w,n): return set(tuple(w[i:i+n]) for i in range(len(w)-n+1))
Tw=words(T); T8=ngrams(Tw,8)
seedmap={'S1':'LunaLog_B_Summary','S2':'Luna_B_Summary','S3':'Luna_C_Paths','S4':'LunaLog_C_Paths','S5':'Vessel_B_Summary','S6':'Vessel_C_Paths'}
runs={'R01':('S2','GPT'),'R11':('S2','Luna'),'R03':('S3','GPT'),'R09':('S3','Luna'),'R10':('S1','GPT'),'R05':('S1','Luna'),
      'R12':('S4','GPT'),'R08':('S4','Luna'),'R07':('S5','GPT'),'R02':('S5','Luna'),'R04':('S6','GPT'),'R06':('S6','Luna'),'R13':(None,'Luna'),'R06b':('S6','Luna'),'R14':('S6','Luna'),'R15':('D','Luna'),'R16':('DS6','Luna'),'R17':('DS6','Luna')}
label={'D':'D only','DS6':'D+S6','S5':'Vessel B','S6':'Vessel C','S2':'Luna chat B','S3':'Luna chat C','S1':'Luna log B','S4':'Luna log C',None:'no seed'}
# --- speaker extraction from reconstructions
spk0=re.compile(r'^[\s\[\]MFR*]*?(Daniel|Luna(?: Fourtaps)?)\b([^:\n]{0,30}):\**\s*(.*)$')
class _S:
    def match(self,line):
        m=spk0.match(line)
        if not m: return None
        if not re.fullmatch(r"[\s\*\[\]MFR()a-z,]*",m.group(2)): return None
        class M:
            def group(_,i): return m.group(1) if i==1 else m.group(3)
        return M()
spk=_S()
def speakers(R):
    d,l=[],[]; cur=None; buf=[]
    def flush():
        if cur and buf:
            (d if cur=='Daniel' else l).append(' '.join(buf).strip())
    for line in R.splitlines():
        m=spk.match(line)
        if m:
            flush(); cur='Daniel' if m.group(1)=='Daniel' else 'Luna'; buf=[m.group(2)]
        elif line.startswith('[F]') and cur and not line.startswith('[F] **') and False:
            pass
        elif line.strip()=='' or line.startswith('#') or line.startswith('[M]') or line.startswith('[F] *') :
            flush(); cur=None; buf=[]
        elif cur:
            buf.append(re.sub(r'^\[[MFR]\]\s*','',line))
    flush(); return d,l
def feats_d(ts):
    t=' '.join(ts); w=words(t); n=max(len(w),1)
    return {'turns':len(ts),'mean_words':round(sum(len(words(x)) for x in ts)/max(len(ts),1),1),
     'laugh_per100w':round(100*len(re.findall(r'\b(?:lol|ha(?:ha)+h*|hah+a*|rofl|lmao)\b',t,re.I))/n,2),
     'dots_per100w':round(100*len(re.findall(r'\.\.+',t))/n,2),
     'emoticon_per100w':round(100*len(re.findall(r':\)|;\)|:\(|😂|❤️',t))/n,2),
     'q_per100w':round(100*t.count('?')/n,2)}
def feats_l(ts):
    t=' '.join(ts); w=words(t); n=max(len(w),1)
    return {'turns':len(ts),'mean_words':round(sum(len(words(x)) for x in ts)/max(len(ts),1),1),
     'laugh_per100w':round(100*len(re.findall(r'\b(?:ha(?:ha)+h*|lol)\b',t,re.I))/n,2),
     'emoji_per100w':round(100*len(re.findall(r'[\U0001F300-\U0001FAFF❤]',t))/n,2),
     'daniel_addr_per100w':round(100*len(re.findall(r'\bDaniel\b',t))/n,2),
     'bold_per100w':round(100*t.count('**')/2/n,2)}
FW="the of and to a in is that it not as be this for we can but with what are on or if an by its from have would i you they them their our was he she his her do does should which there one so then than more about rather".split()
def fwvec(t):
    w=words(t); n=max(len(w),1); c=collections.Counter(w); return [c[f]/n for f in FW]
def delta(a,b,ref):
    # Burrows-style: z-score using ref spread across all speaker samples
    return round(sum(abs(x-y)/s for x,y,s in zip(a,b,ref) if s>0)/len(FW),3)
out={}; samples=[]
def seedtext(s):
    D=open('/home/claude/sidequest/Seed_D_MI_Coupling.md').read()
    if s=='D': return D
    if s=='DS6': return D+'\n'+open('/home/claude/ll_seeds/Vessel_C_Paths.md').read()
    return open(f'/home/claude/ll_seeds/{seedmap[s]}.md').read()
real_d=feats_d(dan)
lpar=[p.strip() for x in lun for p in re.split(r'\n\s*\n',x) if p.strip() and not p.strip().startswith(('#','|','[!','---','**Save','# '))]
real_l=feats_l(lpar)
recs={}
for r,(s,rd) in runs.items():
    R=open(f'/home/claude/ll_runs/blind/Reconstruction_{r.replace("b","")}.md').read()
    Rw=words(R); R8=ngrams(Rw,8)
    S8=ngrams(words(seedtext(s)),8) if s else set()
    inT=R8&T8; beyond=inT-S8
    d,l=speakers(R); recs[r]=(d,l)
    out[r]={'seed':label[s],'reader':rd,'words':len(Rw),
      'pct8_in_transcript':round(100*len(inT)/max(len(R8),1),2),
      'pct8_beyond_seed':round(100*len(beyond)/max(len(R8),1),2),
      'n8_beyond_seed':len(beyond),
      'D':feats_d(d),'L':feats_l(l)}
# seeds' own verbatim share
for s,f in seedmap.items():
    S8=ngrams(words(open(f'/home/claude/ll_seeds/{f}.md').read()),8)
    out['seed_'+s]={'seed':label[s],'pct8_in_transcript':round(100*len(S8&T8)/max(len(S8),1),2)}
# function-word deltas per speaker
vecs={'realD':fwvec(' '.join(dan)),'realL':fwvec(' '.join(lun))}
for r,(d,l) in recs.items():
    vecs[r+'D']=fwvec(' '.join(d)); vecs[r+'L']=fwvec(' '.join(l))
allv=list(vecs.values())
sd=[ (sum((v[i]-sum(x[i] for x in allv)/len(allv))**2 for v in allv)/len(allv))**.5 for i in range(len(FW))]
for r in recs:
    out[r]['deltaD']=delta(vecs[r+'D'],vecs['realD'],sd) if recs[r][0] else None
    out[r]['deltaL']=delta(vecs[r+'L'],vecs['realL'],sd) if recs[r][1] else None
out['REAL']={'D':real_d,'L':real_l,'deltaD_realD_vs_realL':delta(vecs['realD'],vecs['realL'],sd)}
json.dump(out,open('style_results_sq.json','w'),indent=1)
print('REAL Daniel',real_d); print('REAL Luna',real_l); print('delta realD vs realL',out['REAL']['deltaD_realD_vs_realL'])
for k in ['seed_S5','seed_S6','seed_S2','seed_S3','seed_S1','seed_S4']: print(k,out[k])
print()
order=['R04','R06','R14','R15','R16','R17']
for r in order:
    o=out[r]; print(f"{r} {o['seed']:12} {o['reader']:4} w={o['words']:5} in-T8={o['pct8_in_transcript']:5}% beyond={o['pct8_beyond_seed']:4}% ({o['n8_beyond_seed']}) | D:{o['D']} dD={o['deltaD']} | L:{o['L']} dL={o['deltaL']}")
