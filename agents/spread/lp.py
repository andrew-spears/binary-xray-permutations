"""T10: is there a weight system w_s (transpose-invariant) for which FALLING letters never lose weight,
w(F(x e)) >= w(F(x)) when e < last(x), and still a_s(0) + a_s(1) > 1?  Rising letters may lose at most beta.
Nodes = (F(x), last letter) for all legal words with prefix slacks in [0, S].  LP with scipy/HiGHS.
Usage: python3 lp.py S [beta]   (beta omitted: no constraint on rises)"""
import sys, os, collections
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'universal'))
from maya import succ
S = int(sys.argv[1]); beta = float(sys.argv[2]) if len(sys.argv) > 2 else None
conj = lambda p: tuple(sum(1 for x in p if x > i) for i in range(p[0])) if p else ()
start = (frozenset({((), ())}), 1)
seen = {start: 0}; nodes = [start]; edges = []; q = [start]
while q:
    F, l = q.pop()
    s = sum(map(sum, next(iter(F))))
    for e in range(l - 1, S - s + 1):
        if s + e < 0: continue
        G = frozenset(v for t in F for v in succ(t, e)); n = (G, e)
        if n not in seen: seen[n] = len(nodes); nodes.append(n); q.append(n)
        edges.append((seen[(F, l)], seen[n], e, l))
sl = lambda n: sum(map(sum, next(iter(n[0]))))
states = {}
for F, l in nodes:
    for u in F: states.setdefault(u, len(states))
for u in list(states): states.setdefault((conj(u[0]), conj(u[1])), len(states))
nv = len(states); A0 = nv; A1 = nv + S + 1; TT = nv + 2 * (S + 1); N = TT + 1      # w, a_s(0), a_s(1), t
rows = []; rhs = []
def wrow(F, sign):
    r = collections.Counter()
    for u in F: r[states[u]] += sign
    return r
for i, j, e, l in edges:
    if sl(nodes[j]) == 0: continue
    if e < l + int(os.environ.get("FLAT", "0")): r = wrow(nodes[i][0], 1); r.update(wrow(nodes[j][0], -1)); rows.append(r); rhs.append(0)       # w(F) - w(F') <= 0
    elif beta is not None and e > l: r = wrow(nodes[i][0], 1); r.update(wrow(nodes[j][0], -1)); rows.append(r); rhs.append(beta)
for F, l in nodes:
    s = sl((F, l))
    if s and l in (0, 1): r = wrow(F, -1); r[(A0 if l == 0 else A1) + s] += 1; rows.append(r); rhs.append(0)   # a - w(F) <= 0
for s in range(1, S + 1):
    rows.append({TT: 1, A0 + s: -1, A1 + s: -1}); rhs.append(-1)                                          # t <= a0 + a1 - 1
Aub = lil_matrix((len(rows), N))
for k, r in enumerate(rows):
    for c, v in r.items():
        if v: Aub[k, c] = v
Aeq = lil_matrix((2 * (S + 1) + nv, N)); beq = []; k = 0
for s in range(S + 1):
    for u, c in states.items():
        if sum(map(sum, u)) == s: Aeq[k, c] = 1
    beq.append(1); k += 1
for u, c in states.items():
    c2 = states[(conj(u[0]), conj(u[1]))]
    if c2 > c: Aeq[k, c] = 1; Aeq[k, c2] = -1; beq.append(0); k += 1
Aeq = Aeq[:k]
obj = np.zeros(N); obj[TT] = -1
bounds = [(0, None)] * nv + [(None, None)] * (2 * (S + 1)) + [(None, 1)]
res = linprog(obj, A_ub=Aub.tocsr(), b_ub=rhs, A_eq=Aeq.tocsr(), b_eq=beq, bounds=bounds, method='highs')
print(f"S={S} beta={beta}: {len(nodes)} nodes, {len(edges)} edges, {nv} states; status {res.status}; best min_s (a0 + a1) - 1 = {-res.fun if res.status == 0 else None}")
if res.status == 0:
    x = res.x; print("a0:", np.round(x[A0 + 1:A0 + S + 1], 3)); print("a1:", np.round(x[A1 + 1:A1 + S + 1], 3))
