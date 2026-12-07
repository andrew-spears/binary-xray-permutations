"""Two-block words, letters in [-2,2]: the sparse sigma form with one pin per block reduces to A ∩ B != ∅, where
A = {P(<=k1) - N1 : 1 <= k1 <= f1} (f1 = first negative letter, P = positive mass, N1 = negative mass of block 1) and
B = {negative mass of positions l2..k2-1 : l2 <= k2 <= n} (l2 = last positive letter of block 2).
Checks that (i) A ∩ B != ∅ agrees with pinned_ok on the corresponding pairs and (ii) how often A ∩ B = ∅.  python3 two_sigma.py N"""
import sys, collections
from pin import words, pinned_ok
from hills import blocks
N = int(sys.argv[1]); st = collections.Counter(); ex = []
for e in words(N, True):
    B = blocks(e)
    if len(B) != 2: continue
    b1, b2 = B; f1 = next(k for k in b1 if e[k] < 0); N1 = -sum(e[k] for k in b1 if e[k] < 0)
    l2 = max(k for k in b2 if e[k] > 0)
    P = lambda k: sum(x for x in e[:k + 1] if x > 0)
    Aset = {(P(k) - N1, k) for k in range(0, f1 + 1)}
    Bset = {(-sum(x for x in e[l2:k2] if x < 0), k2) for k2 in range(l2, N)}
    pairs = [(k1, k2) for a, k1 in Aset for b, k2 in Bset if a == b]
    ok = bool(pairs); st[("A∩B", ok)] += 1
    if ok: st["pairs accepted by pinned_ok"] += all(pinned_ok(e, (k1, k2)) for k1, k2 in pairs[:3])
    if not ok and len(ex) < 5: ex.append((e, sorted(a for a, _ in Aset), sorted(b for b, _ in Bset)))
print(f"n={N}:", dict(st))
for x in ex: print("  empty:", x)
