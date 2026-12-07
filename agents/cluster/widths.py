"""Least width of a pinned split (dp.py) for every valid word with letters in [-2,2], no tight cut: python3 widths.py N"""
import sys, collections
from dp import solver
sys.path.insert(0, "../pin"); from pin import words
N = int(sys.argv[1]); st = collections.Counter(); ex = {}
for e in words(N, True):
    f, _ = solver(e); w = next((W for W in range(5) if f(W)), None); st[w] += 1
    if w != 0: ex.setdefault(w, []).append(e)
print(f"n={N}: least width {dict(st)}")
for w, L in ex.items():
    for e in L[:int(sys.argv[2]) if len(sys.argv) > 2 else 12]: print("  width", w, " ".join(map(str, e)))
