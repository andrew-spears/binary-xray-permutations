"""Row sets of single stones and row-sum sets of pairs over all solutions of each D (d = c - r, rows 1..n).
T1: for each D and d in D, is {row of the stone on d} an interval?  T2: largest gap in {r_x + r_y} over pairs x < y.
python3 rs.py n"""
import sys, itertools, collections
n = int(sys.argv[1]); sols = collections.defaultdict(list)
for p in itertools.permutations(range(1, n + 1)):
    D = tuple(sorted(p[r] - (r + 1) for r in range(n)))
    if len(set(D)) == n: sols[D].append(p)
t1 = t1bad = 0; gaps = collections.Counter(); ex = {}
for D, S in sols.items():
    row = [{s[r] - (r + 1): r + 1 for r in range(n)} for s in S]
    for d in D:
        R = sorted({rw[d] for rw in row}); t1 += 1
        if R[-1] - R[0] + 1 != len(R):
            t1bad += 1
            if t1bad <= 3: print("T1 gap:", D, d, R)
    for x, y in itertools.combinations(D, 2):
        V = sorted({rw[x] + rw[y] for rw in row}); g = max((b - a for a, b in zip(V, V[1:])), default=1)
        gaps[g] += 1
        if g not in ex: ex[g] = (D, x, y, V)
print(f"n={n}: {len(sols)} D; T1 single-stone row sets: {t1bad} of {t1} not intervals; T2 pair row-sum max gap: {dict(sorted(gaps.items()))}")
for g in sorted(ex):
    if g > 2: print("  gap", g, ex[g])
