import sys
from marked import tau, words, scores
from hillrule import hillstarts
n=int(sys.argv[1]); rules={}
def cand(w):
    n=len(w); fneg=next(k for k in range(n) if w[k]<0); lastpos=max(k for k in range(n) if w[k]>0)
    mx=max(w); return {"first":0,"lastpos":lastpos,"lastpos+1":lastpos+1,"fneg":fneg,"fneg-1":fneg-1,
        "firstmax":w.index(mx),"lastmax":max(k for k in range(n) if w[k]==mx),"last":n-1}
for w in words(n):
    if max(w)>2 or min(w)<-2 or len(hillstarts(w))!=1: continue
    t=scores(w); good=[p for p in range(n) if tau(t,(p,))]
    for k,v in cand(w).items(): rules[k]=rules.get(k,0)+(v in good)
    rules["words"]=rules.get("words",0)+1
    if n<=8: print(" ".join(f"{e:2d}" for e in w),"| stones that work:",[p+1 for p in good])
print(rules)
