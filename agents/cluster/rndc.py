"""Random words: does the sub-catalogue 'c<=1' (every offset inside a chain is one window count plus 0 or 1) still suffice,
and how often are chains needed at all?  python3 rndc.py n samples seed"""
import sys, random
from gen import sampler
from gcat import CAT, solver
from sub import F
n, N, seed = map(int, sys.argv[1:4]); smp, _ = sampler(n, random.Random(seed))
A0 = {0: CAT[0]}; A1 = {L: [g for g in CAT[L] if F["c<=1"](L, g)] for L in CAT}
st = {"width0": 0, "c<=1": 0, "full only": 0, "none": 0}
for _ in range(N):
    e = smp()
    if solver(e, A0)(): st["width0"] += 1
    elif solver(e, A1)(): st["c<=1"] += 1
    elif solver(e)(): st["full only"] += 1; print("full only", *e, flush=True)
    else: st["none"] += 1; print("none", *e, flush=True)
print(n, N, seed, st)
