"""Domination test: for each legal beginning x (all prefix slacks in [0, B]) ending in 1 with slack s, is there a
POSITIVE legal word x' (all letters >= 1) ending in 1 with slack s and ∅·x' ⊆ ∅·x?  Prints failures.
Usage: python3 dom.py B"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'notation'))
B = int(sys.argv[1]); sys.argv = sys.argv[:1] + ['1']
from functools import lru_cache
from dimfrac import step, name
@lru_cache(None)
def st(u, e): return frozenset(step(u, e))
def img(T, e): return frozenset().union(*(st(u, e) for u in T))
E0 = frozenset({((), ())})
allsets = {}; possets = {}
from collections import deque
start = (E0, 0, None, True, ()); seen = {start[:4]}; stack = deque([start])
while stack:
    T, s, l, pos, w = stack.popleft()
    for e in range(0 if l is None else max(l - 1, -s), B - s + 1):
        T2 = img(T, e); p2 = pos and e >= 1; w2 = w + (e,)
        if e == 1:
            allsets.setdefault((s + 1, T2), w2)
            if p2: possets.setdefault((s + 1, T2), w2)
        k = (T2, s + e, e, p2)
        if k not in seen: seen.add(k); stack.append((T2, s + e, e, p2, w2))
for s in range(1, B + 1):
    P = [T for (t, T) in possets if t == s]; A = [(T, w) for (t, T), w in allsets.items() if t == s]
    bad = [(T, w) for T, w in A if not any(Q <= T for Q in P)]
    print(f"s={s}: {len(A)} sets, {len(P)} positive, {len(bad)} not dominated", ' '.join('['+' '.join(map(str,w))+']' for T, w in bad[:5]), flush=True)
