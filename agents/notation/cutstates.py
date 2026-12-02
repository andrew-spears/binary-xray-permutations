"""Universal cut states inside a slack bound B, on the machine of map/labs/machine.html (display coordinates).
U(s) = patterns c with c in every reachable set 0·x (x legal, all slacks in [0, B], slack s, last letter 1)
       and c^T in every 0·x' (same, last letter 0); by the mirror law c^T in 0·x' <=> c in y·0 for y = reversed x'.
So U(s) at bound B contains the true U(s) (more beginnings only remove patterns).
Usage: python3 cutstates.py B [pattern ...]   e.g. python3 cutstates.py 12 "-|3333" "-|444"
Prints |U(s)|, U(s) when small, and for each given pattern a beginning ending in 1 / 0 whose reachable set misses it."""
import sys
from functools import lru_cache
from dimfrac import step, name
B = int(sys.argv[1])
@lru_cache(None)
def st(u, e): return frozenset(step(u, e))
T1 = lambda l: tuple(sum(1 for x in l if x > j) for j in range(l[0] if l else 0))
tr = lambda u: (T1(u[0]), T1(u[1]))
start = (frozenset({((), ())}), 0, None)
word = {start: ()}; stack = [start]
sets = {}   # (s, l) -> {reachable set: a beginning}
while stack:
    k = stack.pop(); S, s, l = k
    for e in range(0 if l is None else max(l - 1, -s), B - s + 1):
        T = frozenset().union(*(st(u, e) for u in S)); k2 = (T, s + e, e)
        if e in (0, 1) and s + e > 0: sets.setdefault((s + e, e), {}).setdefault(T, word[k] + (e,))
        if k2 not in word: word[k2] = word[k] + (e,); stack.append(k2)
inter = {k: frozenset.intersection(*v) for k, v in sets.items()}
print(len(word), 'situations at bound', B)
for s in range(1, B + 1):
    U = sorted(name(c) for c in inter[(s, 1)] if tr(c) in inter[(s, 0)])
    print(f's = {s}: {len(U)} universal cut states', U if len(U) <= 14 else '')
P = lambda t: () if t in '-−' else tuple(int(c) for c in t)
for arg in sys.argv[2:]:
    c = tuple(P(t.strip()) for t in arg.split('|')); s = sum(c[0]) + sum(c[1])
    m1 = [w for S, w in sets[(s, 1)].items() if c not in S]; m0 = [w for S, w in sets[(s, 0)].items() if tr(c) not in S]
    print(name(c), f'(slack {s}): missed by', len(m1), 'sets ending in 1, e.g.', min(m1, key=len, default=None),
          '| transpose', name(tr(c)), 'missed by', len(m0), 'sets ending in 0, e.g.', min(m0, key=len, default=None))
