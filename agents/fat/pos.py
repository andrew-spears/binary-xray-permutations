"""H1: I1(s) = ∩ ∅·x over POSITIVE legal words x (all letters ≥ 1) ending in 1.  Prints I1pos(s) for s ≤ S, and
with B > 0 compares with I1(s) over all legal beginnings with slacks ≤ B (s ≤ B).
Usage: python3 pos.py S [B]"""
import sys, os
from functools import lru_cache
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'notation'))
S = int(sys.argv[1]); B = int(sys.argv[2]) if len(sys.argv) > 2 else 0; FULL = len(sys.argv) > 3; sys.argv = sys.argv[:1] + ['1']
from dimfrac import step, name
@lru_cache(None)
def st(u, e): return frozenset(step(u, e))
def img(T, e): return frozenset().union(*(st(u, e) for u in T))
Ipos = {}
def dfs(T, s, l):
    if l == 1: Ipos[s] = T if s not in Ipos else Ipos[s] & T
    for e in range(max(1, l - 1), S - s + 1): dfs(img(T, e), s + e, e)
for e in range(1, S + 1): dfs(img(frozenset({((), ())}), e), e, e)
Iall = {}
if B:
    start = (frozenset({((), ())}), 0, None); seen = {start}; stack = [start]
    while stack:
        T, s, l = stack.pop()
        for e in range(0 if l is None else max(l - 1, -s), B - s + 1):
            T2 = img(T, e); k2 = (T2, s + e, e)
            if e == 1: Iall[s + e] = T2 if s + e not in Iall else Iall[s + e] & T2
            if k2 not in seen: seen.add(k2); stack.append(k2)
for s in range(1, S + 1):
    I = Ipos[s]; extra = ''
    if s in Iall: extra = f"  all-words I1: {len(Iall[s])}, equal: {Iall[s] == I}"
    print(f"s={s}: |I1pos|={len(I)}{extra}  ::", ' , '.join(sorted(name(c) for c in I)) if len(I) <= 60 or FULL else '', flush=True)
