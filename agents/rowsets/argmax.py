"""Candidate potentials F: does every maximiser (all / some) of F over the solutions of D satisfy the Claim 3 window for every
move pair of D at once?  python3 argmax.py n"""
import sys, itertools, collections
n = int(sys.argv[1]); sols = collections.defaultdict(list)
for p in itertools.permutations(range(1, n + 1)):
    D = tuple(sorted(p[r] - (r + 1) for r in range(n)))
    if len(set(D)) == n: sols[D].append(p)
def feats(p):
    rw = {p[r] - (r + 1): r + 1 for r in range(n)}
    t = [r + 1 + p[r] - n - 1 for r in range(n)]
    inv = sum(1 for i in range(n) for j in range(i + 1, n) if p[i] > p[j])
    return rw, {
        "sum r*d": sum(r * d for d, r in rw.items()), "sum t*d": sum((2 * r + d - n - 1) * d for d, r in rw.items()),
        "sum|t|": sum(map(abs, t)), "sum t^4": sum(x ** 4 for x in t), "inv": inv, "lex": tuple(-x for x in p),
        "lexrow": tuple(-rw[d] for d in sorted(rw)), "fixed": sum(1 for r in range(n) if p[r] == n - r),
        "max|t|": max(map(abs, t)), "#t=0": t.count(0), "#|t|<=1": sum(1 for x in t if abs(x) <= 1)}
names = None; res = collections.Counter(); tot = 0
for D, S in sols.items():
    Ds = set(D)
    mp = [(x, y) for x, y in itertools.combinations(D, 2) if x + 1 not in Ds and y - 1 not in Ds and y - x >= 3 and all(z in Ds for z in range(x + 2, y - 1))]
    if not mp: continue
    tot += 1; F = [feats(p) for p in S]
    good = [all(rw[x] + rw[y] in {n + 1 - y, n + 2 - y, n + 3 - y, n - 1 - x, n - x, n + 1 - x} for x, y in mp) for rw, _ in F]
    names = list(F[0][1])
    for nm in names:
        for sgn in (1, -1):
            if nm in ("lex", "lexrow") and sgn == -1: vals = [tuple(-a for a in f[nm]) for _, f in F]
            else: vals = [f[nm] if sgn == 1 else (-f[nm] if not isinstance(f[nm], tuple) else f[nm]) for _, f in F]
            M = max(vals); arg = [g for v, g in zip(vals, good) if v == M]
            res[(nm, sgn, "all")] += all(arg); res[(nm, sgn, "some")] += any(arg)
print(f"n={n}: {tot} D with a move")
for k, v in sorted(res.items(), key=lambda kv: -kv[1])[:12]: print("  ", k, v)
