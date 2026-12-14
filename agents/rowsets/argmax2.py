"""F = sum over stones of r*c (= sum r*d + const): for each D with a move, the maximisers / minimisers of F, how many there are,
and whether all / some satisfy the Claim 3 window for every move pair at once.  python3 argmax2.py n"""
import sys, itertools, collections
n = int(sys.argv[1]); sols = collections.defaultdict(list)
for p in itertools.permutations(range(1, n + 1)):
    D = tuple(sorted(p[r] - (r + 1) for r in range(n)))
    if len(set(D)) == n: sols[D].append(p)
st = collections.Counter(); ties = collections.Counter(); ex = []
for D, S in sols.items():
    Ds = set(D)
    mp = [(x, y) for x, y in itertools.combinations(D, 2) if x + 1 not in Ds and y - 1 not in Ds and y - x >= 3 and all(z in Ds for z in range(x + 2, y - 1))]
    if not mp: continue
    st["D"] += 1
    def good(p):
        rw = {p[r] - (r + 1): r + 1 for r in range(n)}
        return all(rw[x] + rw[y] in {n + 1 - y, n + 2 - y, n + 3 - y, n - 1 - x, n - x, n + 1 - x} for x, y in mp)
    F = {p: sum((r + 1) * p[r] for r in range(n)) for p in S}
    for nm, M in (("max", max(F.values())), ("min", min(F.values()))):
        arg = [p for p in S if F[p] == M]; ties[nm, len(arg)] += 1; g = [good(p) for p in arg]
        st[nm, "all"] += all(g); st[nm, "some"] += any(g)
        if not any(g) and len(ex) < 4: ex.append((nm, D, mp, arg))
print(f"n={n}:", dict(st)); print("  tie sizes", dict(sorted(ties.items())))
for e in ex: print("  fail", e)
