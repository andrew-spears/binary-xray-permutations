"""Canonical S by letter class for letters in [-2,2]: S = {k : e_k in X} for every nonempty X; count words (no tight cut, length N)
where it is an extreme split (any type of ext.crit).  python3 canon.py N"""
import sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../oddsplit"))
from ext import crit
N = int(sys.argv[1]); W = []
def rec(w, s):
    if len(w) == N:
        if s == 0 and any(w) and all(sum(w[:i]) > 0 for i in range(1, N)): W.append(w)
        return
    for e in range(max((w[-1] - 1) if w else 0, -2, -s), 3):
        if s + e - 2 * (N - len(w) - 1) > 0: continue
        rec(w + (e,), s + e)
rec((), 0); res = []
for r in range(1, 5):
    for X in itertools.combinations(range(-2, 3), r):
        c = sum(1 for w in W if 0 < sum(1 << k for k in range(N) if w[k] in X) < (1 << N) - 1 and crit(w, sum(1 << k for k in range(N) if w[k] in X)))
        res.append((c, X))
res.sort(reverse=True); print(len(W), "words;", res[:6])
