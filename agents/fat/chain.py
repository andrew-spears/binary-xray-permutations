"""Do universal states feed each other?  For each s and letter e: |U(s)·e ∩ U(s+e)|, and how many of U(s+e) are hit.
Usage: python3 chain.py dumpB.txt"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'notation'))
f = sys.argv[1]; sys.argv = sys.argv[:1] + [f]
from ustates import U, show
sys.argv = sys.argv[:1] + ['1']
from dimfrac import step
S = max(U)
for e in (1, 2, 3, -1, 0):
    row = []
    for s in range(1, S + 1):
        if s + e not in U or s + e < 1: continue
        img = set().union(*(step(u, e) for u in U[s]))
        row.append(f"{s}:{len(img & U[s+e])}/{len(U[s+e])}")
    print(f"e={e}:", ' '.join(row))
