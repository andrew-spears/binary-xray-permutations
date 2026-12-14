"""Greatest self-sustaining class: H(D) = solutions p of D such that for EVERY move D -> D' some repair of p lies in H(D')
(terminal D: all solutions). Computed from the most central D outwards (moves lower sum d^2).  Variant 'G': start from G(D)
(good for every move) instead of all solutions.  Prints |H| and whether H(evenly spaced) is nonempty.  python3 hfix.py N [G]"""
import sys, os, io, contextlib, importlib.util
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../hallwalk")
_a = sys.argv; sys.argv = ['x', '2']
with contextlib.redirect_stdout(io.StringIO()):
    spec = importlib.util.spec_from_file_location('refl', os.path.join(H, 'refl.py')); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
sys.argv = _a
N = int(sys.argv[1]); USEG = "G" in sys.argv[2:]
def repairs(n, sol, i, j):
    (rX, cX), (rY, cY) = sol[i], sol[j]; out = set()
    for s in (rX + cY - 1, rY + cX + 1):
        for st in (0, 1):
            nw = R.repair(n, list(sol), i, j, s, st)
            if nw is not None: out.add(tuple(nw))
    return out
def good(n, sol, mv):
    return all({sol[i][0] + sol[j][1] - 1, sol[j][0] + sol[i][1] + 1} & {n, n + 1, n + 2} for i, j in mv)
for n in range(4, N + 1):
    V = sorted(R.valid_sets(n), key=lambda D: sum(d * d for d in D)); Hs = {}; tot = keep = 0; emp = []
    for D in V:
        mv = R.moves(D); S = [tuple(s) for s in R.solutions(D)]
        if USEG: S = [s for s in S if good(n, s, mv)]
        out = []
        for p in S:
            ok = True
            for i, j in mv:
                Dn = list(D); Dn[i] += 1; Dn[j] -= 1
                if not (repairs(n, p, i, j) & Hs[tuple(Dn)]): ok = False; break
            if ok: out.append(p)
        Hs[D] = set(out); tot += len(S); keep += len(out)
        if not out: emp.append(D)
    start = V[-1]
    print(f"n={n}{' (from G)' if USEG else ''}: kept {keep} of {tot} solutions; H empty for {len(emp)} of {len(V)} D (first {emp[:2]}); start kept: {bool(Hs[start])}", flush=True)
