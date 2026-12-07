"""G(D) = solutions of D good for every move out of D at once (Claim 3 window: some repair line s1 or s2 in {n, n+1, n+2}).
Terminal D (no move): G = all solutions.  Tests, for every move P -> D:
 L1: every p in G(P) has a repair (s1/s2, start X/Y) lying in G(D);
 L2: some p in G(P) has one;      L3 (per D): some move into D satisfies L2.
python3 gclose.py N"""
import sys, os, io, contextlib, importlib.util
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../hallwalk")
_a = sys.argv; sys.argv = ['x', '2']
with contextlib.redirect_stdout(io.StringIO()):
    spec = importlib.util.spec_from_file_location('refl', os.path.join(H, 'refl.py')); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
sys.argv = _a
N = int(sys.argv[1])
def good(n, sol, mv):
    for i, j in mv:
        (rX, cX), (rY, cY) = sol[i], sol[j]
        if not ({rX + cY - 1, rY + cX + 1} & {n, n + 1, n + 2}): return False
    return True
def repairs(n, sol, i, j):
    (rX, cX), (rY, cY) = sol[i], sol[j]; out = set()
    for s in (rX + cY - 1, rY + cX + 1):
        for st in (0, 1):
            nw = R.repair(n, list(sol), i, j, s, st)
            if nw is not None: out.add(tuple(nw))
    return out
for n in range(int(os.environ.get("NMIN", "4")), N + 1):
    V = R.valid_sets(n); G = {}; MV = {}
    for D in V:
        MV[D] = R.moves(D); G[D] = [tuple(s) for s in R.solutions(D) if good(n, s, MV[D])]
    emptyG = sum(1 for D in V if not G[D]); l1 = l2 = tot = 0; ok3 = {}; ex1 = ex2 = None
    for P in V:
        for i, j in MV[P]:
            Dn = list(P); Dn[i] += 1; Dn[j] -= 1; Dn = tuple(Dn); GD = set(G[Dn]); tot += 1
            hits = [bool(repairs(n, p, i, j) & GD) for p in G[P]]
            if all(hits): l1 += 1
            elif ex1 is None: ex1 = (P, (P[i], P[j]))
            if any(hits): l2 += 1; ok3[Dn] = True
            elif ex2 is None: ex2 = (P, (P[i], P[j]))
            ok3.setdefault(Dn, False)
    l3 = sum(ok3.values())
    print(f"n={n}: {len(V)} D, G empty for {emptyG}; moves {tot}: L1 {l1}, L2 {l2}; L3 {l3} of {len(ok3)} D; first L1 fail {ex1}; first L2 fail {ex2}", flush=True)
