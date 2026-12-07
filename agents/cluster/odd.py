"""Independent check of width-1 words: brute-force pinned splits (cl.py, m <= 4) exist, and for one of them the number of
completions (free stones on the free rows/columns with their own sums d_k) is odd.  python3 odd.py file"""
import sys, functools
from cl import splits
def cells_of(e, S, t, p):
    n = len(e); Ss = {k - 1 for k in S}; U = []; a = 0
    for k in range(n):
        if k in Ss: a += 1
        else: U.append(e[k] + 2 * a)
    m = len(S); beta = [sum(1 for u in U if u < v) for v in range(1, 2 * m + 1)]
    r = []; c = []
    for v, x in enumerate(t):
        if x == "R": r.append(beta[v] + len(r) + 1)
        else: c.append(beta[v] + len(c) + 1)
    return [(r[j], c[p[j]]) for j in range(m)]
def completions(e, S, cells):
    n = len(e); R = {x for x, _ in cells}; C = {y for _, y in cells}
    rows = [x for x in range(1, n + 1) if x not in R]; cols = [y for y in range(1, n + 1) if y not in C]
    D = sorted(e[k] + 2 * (k + 1) for k in range(n) if k + 1 not in S); idx = {d: i for i, d in enumerate(D)}
    @functools.lru_cache(maxsize=None)
    def go(i, cm, dm):
        if i == len(rows): return 1
        tot = 0
        for j, c in enumerate(cols):
            if cm >> j & 1: continue
            s = rows[i] + c
            if s in idx and not dm >> idx[s] & 1: tot += go(i + 1, cm | 1 << j, dm | 1 << idx[s])
        return tot
    return go(0, 0, 0)
for line in open(sys.argv[1]):
    if line.startswith("n="): continue
    if "width" in line: line = line.split("width 1")[1]
    if not line.strip() or "=" in line: continue
    e = tuple(map(int, line.split())); found = None
    for m in range(1, 5):
        s = splits(e, m, True)
        if s: found = (m, s[0]); break
    if not found: print("NO BRUTE SPLIT", line.strip()); continue
    m, (S, t, p) = found; cells = cells_of(e, S, t, p); cnt = completions(e, S, cells)
    print(" ".join(map(str, e)), "| S", S, "cells", cells, "| completions", cnt, "ODD" if cnt % 2 else "EVEN")
