import sys
from cl import least
W = [l.split("|")[0] for l in open(sys.argv[1]).read().splitlines() if l.strip()]
for line in W:
    e = tuple(map(int, line.split())); m, s = least(e)
    canon = "RC" * m
    kinds = sorted({(t, p) for _, t, p in s})
    print(line, "| m =", m, "| splits", len(s), "| canonical", sum(1 for _, t, p in s if t == canon and p == tuple((j, j) for j in range(m))))
    for S, t, p in s[:6]: print("    S", S, t, p)
