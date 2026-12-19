"""Validate dp.py against cl.py (brute force over S, tau, pi): python3 val.py N"""
import sys, collections
from cl import splits
from dp import solver
sys.path.insert(0, "../pin"); from pin import words
N = int(sys.argv[1]); st = collections.Counter(); bad = 0
for e in words(N, True):
    f, _ = solver(e)
    w = next((W for W in range(4) if f(W)), None)
    br = any(splits(e, m, True) for m in range(1, 5))
    st[w] += 1
    if (w is not None) != br: bad += 1; print("MISMATCH", e, w, br)
print(f"n={N}: width counts {dict(st)}; mismatches {bad}")
