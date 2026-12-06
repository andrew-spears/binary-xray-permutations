"""Theorem D exceptions for a word x: which of them fail the parity count?  Even sums need (odd, odd) or (even, even)
pairs: E = 2x + k - ro - co must have a solution x with max(0, ro + co - k) <= x <= min(ro, co).
Usage: python3 par.py "5 4 3 2 1" ..."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'damage'))
from landau_lib import viol
from direct import reach, show
from land import parts, rowset
def parity_ok(u, b):
    k = len(b); R = rowset(u[0], k); C = rowset(u[1], k)
    ro = sum(r % 2 for r in R); co = sum(c % 2 for c in C); E = sum(1 for x in b if x % 2 == 0)
    return any(2 * x + k - ro - co == E for x in range(max(0, ro + co - k), min(ro, co) + 1))
if __name__ == '__main__':
  for w in sys.argv[1:]:
    w = list(map(int, w.split())); s = sum(w); n = len(w); b = [2 * (i + 1) + e for i, e in enumerate(w)]; S = reach(w)
    box = {(l, m) for t in range(s + 1) for l in parts(t, n) if len(l) <= n for m in parts(s - t, n) if len(m) <= n}
    A = {u for u in box if not viol(u, w)}; P = {u for u in A if parity_ok(u, b)}
    print(w, f"reached {len(S)}, D {len(A)}, D+parity {len(P)}, parity-fail but reached {len(S - P)}, remaining {len(P - S)}:",
          ' '.join(sorted(show(a) + '|' + show(c) for a, c in P - S))[:400])
