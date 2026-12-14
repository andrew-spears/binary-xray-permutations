# two colours only: B = set of stones coloured omega. F != 0 iff counts N0,N1,N2 of solutions by (sum of rows-1 over B) mod 3 not all same parity.
import itertools, sys
from p1 import valid_words, targets, solutions
for n in range(3,int(sys.argv[1])+1):
    W=[w for w in valid_words(n) if all(sum(w[:k])>0 for k in range(1,n))]
    fail=0; hist={}; ex=None
    for w in W:
        b=targets(w); S=solutions(b); best=None
        for size in range(0,n+1):
            for B in itertools.combinations(range(n),size):
                N=[0,0,0]
                for rows in S: N[sum(rows[k]-1 for k in B)%3]+=1
                if not (N[0]%2==N[1]%2==N[2]%2): best=size; break
            if best is not None: break
        if best is None: fail+=1
        hist[best]=hist.get(best,0)+1
        if best is not None and (ex is None or best>ex[1]): ex=(w,best)
    print("n",n,"words",len(W),"two colours fail",fail,"min |B| histogram",dict(sorted(hist.items(),key=lambda x:(x[0] is None, x[0] or 0))),"hardest",ex,flush=True)
