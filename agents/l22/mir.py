"""Words where the sparse sigma form (gen.py) fails: try it on the half-turn e' = -reverse(e) (= sparse S^c, dense S).
python3 mir.py N"""
import sys, os
sys.argv = [sys.argv[0], sys.argv[1]]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../oddsplit"))
from ext import crit
import importlib.util
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen.py")).read().split("bad = []")[0]
g = {"__file__": __file__}; exec(src, g); find = g["find"]
N = int(sys.argv[1]); fails = []; both = 0
def rec(w, s):
    global both
    if len(w) == N:
        if s == 0 and any(w) and all(sum(w[:i]) > 0 for i in range(1, N)) and find(w) is None:
            wm = tuple(-x for x in reversed(w)); Sm = find(wm)
            if Sm is None: both += 1; print("both fail:", *w)
            else:
                S = [k for k in range(N) if (N - 1 - k) not in Sm]
                print("mirror ok:", *w, "S", [k + 1 for k in S], crit(w, sum(1 << k for k in S)))
        return
    for e in range(max((w[-1] - 1) if w else 0, -2, -s), 3):
        if s + e - 2 * (N - len(w) - 1) > 0: continue
        rec(w + (e,), s + e)
rec((), 0); print("both fail:", both)
