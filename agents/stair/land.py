"""∅·x depends only on B = {b_i = 2i + e_i} (increasing for legal x).  Test the Landau-type condition
  (L) for every j: (j smallest rows) + (j smallest columns) <= b_1 + ... + b_j, equality at j = k
against the exact set, on all states (any width; L itself forces at most k rows).  Usage: python3 land.py "4 3 2 1" ..."""
import sys
from direct import reach, show
def rowset(l, k): l = list(l) + [0] * (k - len(l)); return sorted(l[i] + k - i for i in range(k))
def L(u, b):
    k = len(b); R = rowset(u[0], k); C = rowset(u[1], k)
    if len(u[0]) > k or len(u[1]) > k: return False
    acc = 0
    for j in range(k):
        acc += R[j] + C[j] - b[j]
        if acc > 0: return False
    return acc == 0
def parts(n, m):
    if n == 0: yield (); return
    for a in range(min(n, m), 0, -1):
        for p in parts(n - a, a): yield (a,) + p
if __name__ == '__main__':
  for w in sys.argv[1:]:
    w = list(map(int, w.split())); k = len(w); s = sum(w); b = [2 * (i + 1) + e for i, e in enumerate(w)]
    S = reach(w)
    allst = {(l, m) for t in range(s + 1) for l in parts(t, s) for m in parts(s - t, s)}
    V = {u for u in allst if L(u, b)}
    print(w, f"reached {len(S)}, (L) {len(V)}, reached but not (L) {len(S - V)}, (L) but not reached {len(V - S)}:",
          ' '.join(sorted(show(a) + '|' + show(c) for a, c in V - S))[:600])
