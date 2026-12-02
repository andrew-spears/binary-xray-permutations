# dim-weight share of central pairs, via per-size charge distributions of f^λ.
import sys
N=int(sys.argv[1])
from math import comb, factorial
from collections import defaultdict
from central_frac import parts, f, charge
A=[defaultdict(int) for _ in range(N+1)]
for n in range(N+1):
    for l in parts(n): A[n][charge(l)]+=f(l)
out=[]
for s in range(1,N+1):
    tot=0; byc=defaultdict(int)
    for i in range(s+1):
        for ca,va in A[i].items():
            for cb,vb in A[s-i].items():
                w=comb(s,i)*va*vb; byc[ca+cb]+=w; tot+=w
    out.append((s, round(byc[s%2]/tot,4), round((byc[s%2]+byc[s%2-2 if s%2 else 2])/tot,3)))
print(" ".join(f"{s}:{c}" for s,c,_ in out))
