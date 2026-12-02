"""Reachable sets ∅·x for a few explicit words x (letters given as args, comma-separated words).
Usage: python3 pyr.py "3 2 1" "1 1 1 1 1 1" ..."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'notation'))
W = sys.argv[1:]; sys.argv = sys.argv[:1] + ['1']
from dimfrac import step, name
for w in W:
    T = {((), ())}
    for e in map(int, w.split()):
        T = set().union(*(step(u, e) for u in T))
    print(f"[{w}] |∅·x|={len(T)}:", ' , '.join(sorted(name(u) for u in T)))
