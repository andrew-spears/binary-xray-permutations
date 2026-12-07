import sys
from cl import splits
def info(e, S):
    n = len(e); Ss = {k - 1 for k in S}; U = []; a = 0
    for k in range(n):
        if k in Ss: a += 1
        else: U.append(e[k] + 2 * a)
    m = len(S); beta = [sum(1 for u in U if u < v) for v in range(1, 2 * m + 1)]
    return beta
e = tuple(map(int, sys.argv[1].split())); m = int(sys.argv[2])
seen = {}
for S, t, p in splits(e, m):
    beta = info(e, S)
    r = []; c = []
    for v, x in enumerate(t):
        if x == "R": r.append(beta[v] + len(r) + 1)
        else: c.append(beta[v] + len(c) + 1)
    cells = tuple((r[j], c[p[j]]) for j in range(m))
    seen.setdefault((S, cells), (t, p, beta))
d = [e[k] + 2 * (k + 1) for k in range(len(e))]
print("d", d)
for (S, cells), (t, p, beta) in seen.items(): print(S, cells, "beta", beta, "canon", [(beta[2*j]+j+1, beta[2*j+1]+j+1) for j in range(m)])
