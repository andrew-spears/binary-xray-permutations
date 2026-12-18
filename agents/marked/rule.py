import itertools, sys
from marked import tau, words, scores
from band import band
n=int(sys.argv[1]); shown=int(sys.argv[2]) if len(sys.argv)>2 else 25
stats={}
for w in words(n):
    t=scores(w)
    if any(band(t,(p,)) for p in range(n)): continue
    feas=[B for B in itertools.combinations(range(n),2) if band(t,B)]
    if not feas:
        stats["no feasible pair"]=stats.get("no feasible pair",0)+1; continue
    good=[B for B in feas if tau(t,B)]
    for name,B in (("lexfirst",feas[0]),("lexlast",feas[-1])):
        stats[name]=stats.get(name,0)+(B in good)
    stats["words"]=stats.get("words",0)+1
    if shown>0:
        f=lambda L:" ".join(f"{p+1}{q+1}" for p,q in L)
        print(" ".join(f"{e:2d}" for e in w),"| feasible:",f(feas),"| odd:",f(good)); shown-=1
print(stats)
