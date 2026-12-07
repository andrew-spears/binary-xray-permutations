"""Are the walk-count distributions mu_x(g) = N_x(g)/sum N_x on F(x) spread out like one fixed measure?
For beginnings x (letters >= 0, ending in 1, slack s): TV(mu_x, pi) for pi = dim-normalised and pi = mu_{1^s}.
If max_x TV(mu_x, pi) + max_y TV(nu_y, pi) < 1 (y = mirrored side, last letter 0) the cut 1|0 always meets.
Words are capped at s + 2 letters, so the maxima are lower bounds.
Usage: python3 tv.py s"""
import sys, os, math, collections, functools
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'universal'))
from maya import succ
s = int(sys.argv[1])
def gen(last):
    out = []
    def g(w, S):
        if S == s and w and w[-1] == last: out.append(tuple(w))
        if len(w) >= s + 2: return
        if S == s:
            if w and w[-1] <= 1: g(w + [0], S)
            return
        for a in range(max(0, w[-1] - 1) if w else 0, s - S + 1):
            if a == 0 and S == 0: continue
            g(w + [a], S + a)
    g([], 0); return out
memo = {(): {((), ()): 1}}
def mu(w):
    if w not in memo:
        P = mu(w[:-1]); D = collections.Counter()
        for t, c in P.items():
            for v in succ(t, w[-1]): D[v] += c
        memo[w] = dict(D)
    return memo[w]
def hook(l):
    n = sum(l); c = [sum(1 for x in l if x > j) for j in range(l[0])] if l else []
    h = 1
    for i, r in enumerate(l):
        for j in range(r): h *= r - j - 1 + c[j] - i - 1 + 1
    return math.factorial(n) // h
conj = lambda p: tuple(sum(1 for x in p if x > i) for i in range(p[0])) if p else ()
def dim(u): return math.comb(s, sum(u[0])) * hook(u[0]) * hook(u[1])
def norm(D):
    t = sum(D.values()); return {k: v / t for k, v in D.items()}
def tv(a, b): return 0.5 * sum(abs(a.get(k, 0) - b.get(k, 0)) for k in set(a) | set(b))
W1, W0 = gen(1), gen(0)
ref = {}
allst = set()
for w in W1 + W0: allst |= set(mu(w))
ref['dim'] = norm({u: dim(u) for u in allst})
o = norm(mu(tuple([1] * s))); T0 = lambda u: (conj(u[0]), conj(u[1]))
ref['ones'] = {u: (o.get(u, 0) + o.get(T0(u), 0)) / 2 for u in set(o) | {T0(u) for u in o}}
T = lambda u: (conj(u[0]), conj(u[1]))
for name, pi in ref.items():
    m1 = max((tv(norm(mu(w)), pi), w) for w in W1)
    m0 = max((tv(norm(mu(w)), pi), w) for w in W0)          # pi is transpose-invariant, so this bounds the mirrored side
    print(f"s={s} ref {name}: max TV 1-side {m1[0]:.3f} at {m1[1]}, 0-side {m0[0]:.3f} at {m0[1]}, sum {m1[0] + m0[0]:.3f}")
