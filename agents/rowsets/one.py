"""Is there, for every D, ONE solution with the Claim 3 window for every move pair (x, y) of D at once?
Window: r_x + r_y in {n+1-y, n+2-y, n+3-y} or {n-1-x, n-x, n+1-x}.  Prints D with no such solution, and the share of good solutions.
python3 one.py n"""
import sys, itertools, collections
n = int(sys.argv[1]); sols = collections.defaultdict(list)
for p in itertools.permutations(range(1, n + 1)):
    D = tuple(sorted(p[r] - (r + 1) for r in range(n)))
    if len(set(D)) == n: sols[D].append(p)
bad = 0; shares = []
for D, S in sols.items():
    Ds = set(D)
    mp = [(x, y) for x, y in itertools.combinations(D, 2) if x + 1 not in Ds and y - 1 not in Ds and y - x >= 3 and all(z in Ds for z in range(x + 2, y - 1))]
    if not mp: continue
    good = 0
    for p in S:
        rw = {p[r] - (r + 1): r + 1 for r in range(n)}
        if all(rw[x] + rw[y] in {n + 1 - y, n + 2 - y, n + 3 - y, n - 1 - x, n - x, n + 1 - x} for x, y in mp): good += 1
    shares.append(good / len(S))
    if not good:
        bad += 1
        if bad <= 3: print("none:", D, "moves", mp, "solutions", len(S))
print(f"n={n}: D with a move {len(shares)}; no single good solution {bad}; min share {min(shares):.3f}")
