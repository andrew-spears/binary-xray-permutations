"""2-cores and 2-quotients of the diagrams in U(s).  Usage: python3 quot.py dumpB.txt SMAX [k]"""
import sys
sys.argv, A = sys.argv[:2], sys.argv[2:]
from ustates import U, show
SMAX = int(A[0]); K = int(A[1]) if len(A) > 1 else 2
def cq(l, k=K):
    n = k * (len(l) // k + 3); beads = [l[i] - i - 1 + n if i < len(l) else n - i - 1 for i in range(n)]   # beads at positions
    runners = [sorted([b // k for b in beads if b % k == r], reverse=True) for r in range(k)]
    cnts = [len(r) for r in runners]; quot = []
    for r in runners: m = len(r); quot.append(tuple(x for x in (r[i] - (m - 1 - i) for i in range(m)) if x))
    base = min(cnts); charge = tuple(c - base for c in cnts)
    return charge, tuple(quot)
for s in range(1, SMAX + 1):
    rows = []
    for a, b in sorted(U[s]):
        (ca, qa), (cb, qb) = cq(a), cq(b)
        rows.append(f"{show(a)}|{show(b)} core{ca}{cb} q[{' '.join(map(show,qa))}][{' '.join(map(show,qb))}]")
    print(f"s={s}:", ' ; '.join(rows))
