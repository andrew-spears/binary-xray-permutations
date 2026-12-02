"""dim-weight of reachable sets, letter by letter, on the hole-pattern machine.
Machine = bead rule of map/labs/machine.html (same code, ported).
dim(l | m) = C(s, |l|) f^l f^m  (f = hook length formula) = number of standard fillings of the pair.
Usage (from agents/notation): python3 dimfrac.py            (prints totals for s = 0..8, the examples, and checks)
       python3 dimfrac.py 2 2 1 0 0 -1 -2 -2   (fractions for one word)"""
import sys
from math import comb, factorial
from functools import lru_cache

def beads(l, D): return [(l[i-1] if i <= len(l) else 0) - i for i in range(1, D+1)]
def part(bs):
    bs = sorted(bs, reverse=True); out = []
    for i, b in enumerate(bs):
        v = b + i + 1
        if v > 0: out.append(v)
    return tuple(out)
def step(u, e):
    la, mu = u; D = max(len(la), len(mu)) + abs(e) + 4
    R, C = set(beads(la, D)), set(beads(mu, D)); out = set()
    for p in range(-D, e + D + 1):
        q = e - p
        if q < -D or p in R or q in C: continue
        out.add((part([x-1 for x in R | {p}]), part([x-1 for x in C | {q}])))
    return out

def partitions(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for k in range(min(n, mx), 0, -1):
        for r in partitions(n-k, k): yield (k,) + r
@lru_cache(None)
def f(l):
    n = sum(l); h = 1; lc = [sum(1 for x in l if x > j) for j in range(l[0] if l else 0)]
    for i, r in enumerate(l):
        for j in range(r): h *= (r - j - 1) + (lc[j] - i - 1) + 1
    return factorial(n) // h
def dim(u): return comb(sum(u[0]) + sum(u[1]), sum(u[0])) * f(u[0]) * f(u[1])
def patterns(s): return [(a, b) for k in range(s+1) for a in partitions(k) for b in partitions(s-k)]
def total(s): return sum(dim(u) for u in patterns(s))
def name(u): return (''.join(map(str, u[0])) or '−') + ' | ' + (''.join(map(str, u[1])) or '−')

def fractions(w):
    F = {((), ())}; s = 0; out = []
    for e in w:
        F = set().union(*(step(u, e) for u in F)); s += e
        out.append((e, s, len(F), sum(dim(u) for u in F) / total(s)))
    return out

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for e, s, n, fr in fractions([int(x) for x in sys.argv[1:]]): print(f'letter {e:+d}  slack {s}  {n} patterns  fraction {fr:.3f}')
        sys.exit()
    print('totals s=0..8:', [total(s) for s in range(9)])
    print('dim(2|1), dim(21|-), dim(1|1):', dim(((2,), (1,))), dim(((2, 1), ())), dim(((1,), (1,))))
    print('slack 2:', [(name(u), dim(u)) for u in patterns(2)])
    for w in ([1, 1, 0], [2, 2, 1, 0, 0, -1, -2, -2], [3, 2, 1, 0, -1, -2, -3]):
        print(w, ' '.join(f'{fr:.3f}' for *_, fr in fractions(w)))
    # transpose invariance of dim
    T = lambda l: tuple(sum(1 for x in l if x > j) for j in range(l[0] if l else 0))
    assert all(dim(u) == dim((T(u[0]), T(u[1]))) for s in range(9) for u in patterns(s))
    # the dying walk: after 1 1 1 0 -1, is 2|- reachable and without a -2 move?
    F = {((), ())}
    for e in [1, 1, 1, 0, -1]: F = set().union(*(step(u, e) for u in F))
    print('after 1 1 1 0 -1:', sorted(name(u) for u in F), ' 2|- -2 moves:', step(((2,), ()), -2))
