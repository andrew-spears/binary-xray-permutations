"""General pinned split in shuffle form.  Pins S (|S| = m), U = sorted{e_k + 2#(S before k)}, beta_v = #{U < v}.
Any shuffle tau of m R-steps and m C-steps gives pinned rows r_j = beta_v + j (v = position of the j-th R) and columns likewise;
the pins need bijections to the rows and to the columns with r + c = d_k = e_k + 2k; p[j] = (row index, column index) of pin j.
Canonical (sigma form): tau = RCRC.., p[j] = (j, j)."""
import itertools, sys
sys.path.insert(0, "../pin")
from pin import words
def shuffles(m):
    for pos in itertools.combinations(range(2 * m), m):
        t = ["C"] * (2 * m)
        for p in pos: t[p] = "R"
        yield "".join(t)
def splits(e, m, first=False):
    n = len(e); out = []
    for S in itertools.combinations(range(n), m):
        Ss = set(S); U = []; a = 0
        for k in range(n):
            if k in Ss: a += 1
            else: U.append(e[k] + 2 * a)
        if U and (min(U) < 0 or max(U) > 2 * m): continue
        beta = [sum(1 for u in U if u < v) for v in range(1, 2 * m + 1)]
        d = [e[k] + 2 * (k + 1) for k in S]
        tot = sum(d)
        if sum(beta) + m * (m + 1) != tot: continue
        for t in shuffles(m):
            r = []; c = []
            for v, x in enumerate(t):
                if x == "R": r.append(beta[v] + len(r) + 1)
                else: c.append(beta[v] + len(c) + 1)
            for q in itertools.permutations(range(m)):
                for p in itertools.permutations(range(m)):
                    if all(r[q[j]] + c[p[j]] == d[j] for j in range(m)):
                        out.append((tuple(k + 1 for k in S), t, tuple(zip(q, p))))
                        if first: return out
    return out
def least(e, M=5):
    for m in range(1, M + 1):
        s = splits(e, m)
        if s: return m, s
    return None
