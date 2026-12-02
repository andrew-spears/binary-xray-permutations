"""Shape statistics of universal cut states. U(s) = I1(s) ∩ I0(s)ᵀ, I_l(s) = ∩ ∅·x over beginnings x with all
slacks ≤ B, slack s, last letter l (display coordinates, as agents/notation/cutstates.py).
For each s: how U, I1, I0ᵀ sit among central patterns by m = largest row/column of either diagram and d = |λ| − |μ|.
Usage: python3 fat.py B"""
import sys, os
from collections import Counter
from functools import lru_cache
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', 'notation')); sys.path.insert(0, os.path.join(H, '..', 'l1sets'))
B = int(sys.argv[1]); sys.argv = sys.argv[:1] + ['1']
from dimfrac import step, name
from l1 import central, c0
@lru_cache(None)
def st(u, e): return frozenset(step(u, e))
T1 = lambda l: tuple(sum(1 for x in l if x > j) for j in range(l[0] if l else 0))
tr = lambda u: (T1(u[0]), T1(u[1]))
start = (frozenset({((), ())}), 0, None); seen = {start}; stack = [start]; sets = {}
while stack:
    S, s, l = stack.pop()
    for e in range(0 if l is None else max(l - 1, -s), B - s + 1):
        T = frozenset().union(*(st(u, e) for u in S)); k2 = (T, s + e, e)
        if e in (0, 1) and s + e > 0: sets.setdefault((s + e, e), set()).add(T)
        if k2 not in seen: seen.add(k2); stack.append(k2)
inter = {k: frozenset.intersection(*v) for k, v in sets.items()}
def parts(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for r in parts(n - k, k): yield (k,) + r
def pats(s):
    for a in range(s + 1):
        for l in parts(a):
            for m in parts(s - a): yield (l, m)
mx = lambda u: max([0] + [p[0] for p in u if p] + [len(p) for p in u])
for s in range(1, B + 1):
    I1 = inter[(s, 1)]; I0T = {tr(c) for c in inter[(s, 0)]}; U = I1 & I0T
    C = [g for g in pats(s) if central(g)]
    print(f"s={s}: |C|={len(C)} |I1|={len(I1)} (central {sum(central(g) for g in I1)}) |I0T|={len(I0T)} (central {sum(central(g) for g in I0T)}) |U|={len(U)}")
    tab = Counter(); tot = Counter()
    for g in C:
        k = (mx(g), abs(sum(g[0]) - sum(g[1]))); tot[k] += 1; tab[k] += g in U
    print("   (m,|d|): U/central  ", "  ".join(f"{k}:{tab[k]}/{tot[k]}" for k in sorted(tot) if tab[k]))
