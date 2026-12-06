"""Which beginnings ending in 1 cut I1(s) down. For each s: the inclusion-minimal reachable sets ∅·x (x ending in 1,
all slacks ≤ B), a shortest word for each, a greedy small family of them with the same intersection, and I1(s).
Usage: python3 minimal.py B smin smax"""
import sys, os
from functools import lru_cache
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', 'notation'))
B, s0, s1 = map(int, sys.argv[1:4]); sys.argv = sys.argv[:1] + ['1']
from dimfrac import step, name
@lru_cache(None)
def st(u, e): return frozenset(step(u, e))
start = (frozenset({((), ())}), 0, None); word = {start: ()}; stack = [start]; sets = {}
while stack:
    k = stack.pop(); S, s, l = k
    for e in range(0 if l is None else max(l - 1, -s), B - s + 1):
        T = frozenset().union(*(st(u, e) for u in S)); k2 = (T, s + e, e); w = word[k] + (e,)
        if e == 1:
            d = sets.setdefault(s + e, {})
            if T not in d or len(w) < len(d[T]): d[T] = w
        if k2 not in word or len(w) < len(word[k2]):
            word[k2] = w; stack.append(k2)
W = lambda w: ' '.join(map(str, w))
for s in range(s0, s1 + 1):
    d = sets[s]; Ss = sorted(d, key=len)
    mins = [S for S in Ss if not any(T < S for T in Ss)]
    I = frozenset.intersection(*Ss)
    fam = []; cur = frozenset.union(*Ss)
    while cur != I:
        S = max(mins, key=lambda S: len(cur - S)); fam.append(S); cur &= S
    print(f"s={s}: {len(d)} sets, {len(mins)} minimal, |I1|={len(I)}; greedy family of {len(fam)}:")
    for S in fam: print(f"    |∅·x|={len(S):5d}  x = {W(d[S])}")
    print("    I1 =", ' '.join(sorted(name(c) for c in I)) if len(I) <= 70 else len(I))
