"""L1 failures: move P -> D (x, y -> x+1, y-1), p in G(P) none of whose repairs is in G(D).  For each such p and each repair q,
which moves (u, v) of D does q violate; classify: 'old' (a move of P too, neither end moved), 'new' (otherwise).
python3 l1fail.py n"""
import sys, os, io, contextlib, importlib.util, collections
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../hallwalk")
_a = sys.argv; sys.argv = ['x', '2']
with contextlib.redirect_stdout(io.StringIO()):
    spec = importlib.util.spec_from_file_location('refl', os.path.join(H, 'refl.py')); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
sys.argv = _a
n = int(sys.argv[1])
def repairs(sol, i, j):
    (rX, cX), (rY, cY) = sol[i], sol[j]; out = []
    for s in (rX + cY - 1, rY + cX + 1):
        for st in (0, 1):
            nw = R.repair(n, list(sol), i, j, s, st)
            if nw is not None: out.append((s, st, tuple(nw)))
    return out
def bad(sol, mv): return [(i, j) for i, j in mv if not ({sol[i][0] + sol[j][1] - 1, sol[j][0] + sol[i][1] + 1} & {n, n + 1, n + 2})]
V = R.valid_sets(n); MV = {D: R.moves(D) for D in V}
G = {D: [tuple(s) for s in R.solutions(D) if not bad(s, MV[D])] for D in V}
cls = collections.Counter(); shown = 0; nrep = collections.Counter()
for P in V:
    for i, j in MV[P]:
        D = list(P); D[i] += 1; D[j] -= 1; D = tuple(D); oldP = {(P[a], P[b]) for a, b in MV[P]}
        for p in G[P]:
            reps = repairs(p, i, j); nrep[len(reps)] += 1
            if any(not bad(q, MV[D]) for _, _, q in reps): continue
            kinds = []
            for s, st, q in reps:
                b = bad(q, MV[D]); k = tuple(sorted({"old" if (D[a], D[c]) in oldP and a not in (i, j) and c not in (i, j) else "new" for a, c in b}))
                kinds.append(k)
            cls[tuple(sorted(set(kinds)))] += 1
            if shown < 3:
                shown += 1; print("P", P, "move", (P[i], P[j]), "p", [r for r, c in p], "repairs:", [(s, st, [r for r, c in q], [(D[a], D[c]) for a, c in bad(q, MV[D])]) for s, st, q in reps])
print(f"n={n}: failing (move, p): {sum(cls.values())}; violated-move kinds per repair: {dict(cls)}; repairs per good p: {dict(nrep)}")
