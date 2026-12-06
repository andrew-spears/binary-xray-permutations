"""Staircase-type words: exact ∅·x against Theorem D (agents/damage/landau_lib.py viol) applied to the whole word.
Tries both conventions for the second diagram.  Usage: python3 thmd.py "4 3 2 1" ..."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'damage'))
from landau_lib import viol
from direct import reach, show
from land import parts
def conj(l): return tuple(sum(1 for x in l if x > j) for j in range(l[0])) if l else ()
for w in sys.argv[1:]:
    w = list(map(int, w.split())); s = sum(w); S = reach(w)
    n = len(w); allst = {(l, m) for t in range(s + 1) for l in parts(t, n) if len(l) <= n for m in parts(s - t, n) if len(m) <= n}   # Theorem D forces the n x n box (checked: reached-not-allowed = 0)
    for name, f in (('mu', lambda u: u),):
        V = {u for u in allst if not viol(f(u), w)}
        print(w, name, f"reached {len(S)}, D-allowed {len(V)}, reached-not-allowed {len(S - V)}, allowed-not-reached {len(V - S)}:",
              ' '.join(sorted(show(a) + '|' + show(c) for a, c in V - S))[:300])
