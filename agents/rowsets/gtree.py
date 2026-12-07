"""Carry only universally good solutions: A_G(start) = its one solution; A_G(D) = G(D) ∩ repairs of A_G(parent).
Variants: 'first' (first-run parent, as in hallwalk/tree.py) and 'all' (union over every parent).  Prints empty counts and, over the nonempty non-start sets only,
average |A_G| / |G|.   python3 gtree.py N [all]   (env NMIN)"""
import sys, os, io, contextlib, importlib.util
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../hallwalk")
_a = sys.argv; sys.argv = ['x', '2']
with contextlib.redirect_stdout(io.StringIO()):
    spec = importlib.util.spec_from_file_location('refl', os.path.join(H, 'refl.py')); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
sys.argv = _a
N = int(sys.argv[1]); ALL = "all" in sys.argv[2:]
def good(n, sol, mv): return all({sol[i][0] + sol[j][1] - 1, sol[j][0] + sol[i][1] + 1} & {n, n + 1, n + 2} for i, j in mv)
def repairs(n, sol, i, j):
    (rX, cX), (rY, cY) = sol[i], sol[j]; out = set()
    for s in (rX + cY - 1, rY + cX + 1):
        for st in (0, 1):
            nw = R.repair(n, list(sol), i, j, s, st)
            if nw is not None: out.add(tuple(nw))
    return out
for n in range(int(os.environ.get("NMIN", "4")), N + 1):
    V = sorted(R.valid_sets(n), key=lambda D: sum(d * d for d in D), reverse=True); Vs = set(V)
    start = V[0]; s0 = tuple((r, n + 1 - r) for r in range(n, 0, -1)); A = {start: {s0} if good(n, s0, R.moves(start)) else set()}
    empty = []; ratio = []
    for D in V[1:]:
        par = []; k = 0
        while k < n:
            m = k
            while m + 1 < n and D[m + 1] == D[m] + 1: m += 1
            if m > k:
                P = list(D); P[k] -= 1; P[m] += 1; P = tuple(P)
                if P in Vs: par.append((P, k, m))
            k = m + 1
        if not ALL: par = par[:1]
        mv = R.moves(D); S = set()
        for P, i, j in par:
            for p in A[P]: S |= {q for q in repairs(n, p, i, j) if good(n, q, mv)}
        A[D] = S
        if not S: empty.append(D)
        else:
            g = sum(1 for s in R.solutions(D) if good(n, s, mv)); ratio.append(len(S) / g)
    print(f"n={n} ({'all parents' if ALL else 'first run'}): start good {bool(A[start])}; empty {len(empty)} of {len(V)} (first {empty[:2]}); mean |A_G|/|G| over the nonempty non-start sets {sum(ratio)/max(1,len(ratio)):.2f}, min {min(ratio) if ratio else 0:.3f}", flush=True)
