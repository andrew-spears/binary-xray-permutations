"""For every D != start: which parents P (opening a run of D) satisfy L2 (some p in G(P) has a repair in G(D))?
Reports how often the 'first run' parent (tree.py rule) works, and lists D where it fails / where no parent works.
python3 gfirst.py N  (env NMIN)"""
import sys, os, io, contextlib, importlib.util
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../hallwalk")
_a = sys.argv; sys.argv = ['x', '2']
with contextlib.redirect_stdout(io.StringIO()):
    spec = importlib.util.spec_from_file_location('refl', os.path.join(H, 'refl.py')); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
sys.argv = _a
N = int(sys.argv[1])
def good(n, sol, mv): return all({sol[i][0] + sol[j][1] - 1, sol[j][0] + sol[i][1] + 1} & {n, n + 1, n + 2} for i, j in mv)
def repairs(n, sol, i, j):
    (rX, cX), (rY, cY) = sol[i], sol[j]; out = set()
    for s in (rX + cY - 1, rY + cX + 1):
        for st in (0, 1):
            nw = R.repair(n, list(sol), i, j, s, st)
            if nw is not None: out.add(tuple(nw))
    return out
for n in range(int(os.environ.get("NMIN", "4")), N + 1):
    V = R.valid_sets(n); Vs = set(V); MV = {D: R.moves(D) for D in V}
    G = {D: [tuple(s) for s in R.solutions(D) if good(n, s, MV[D])] for D in V}
    first_ok = 0; anyok = 0; tot = 0; fails = []
    for D in V:
        par = []
        k = 0
        while k < n:                                   # runs of D, lowest first
            m = k
            while m + 1 < n and D[m + 1] == D[m] + 1: m += 1
            if m > k:
                P = list(D); P[k] -= 1; P[m] += 1; P = tuple(P)
                if P in Vs: par.append((P, k, m))
            k = m + 1
        if not par: continue
        tot += 1; GD = set(G[D]); res = [any(repairs(n, p, i, j) & GD for p in G[P]) for P, i, j in par]
        first_ok += res[0]; anyok += any(res)
        if not res[0]: fails.append((D, res))
    print(f"n={n}: {tot} D; first-run parent works {first_ok}; some parent works {anyok}; first-run failures {fails[:3]}", flush=True)
