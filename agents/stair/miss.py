"""States of slack T_k with both diagrams in the k x k box that the staircase k ... 1 does NOT reach.
Usage: python3 miss.py k [prefix letters]   (word = prefix + k k-1 ... 1 is NOT used; word = given letters if any)"""
import sys
from direct import reach, show
def parts(n, m):
    if n == 0: yield (); return
    for a in range(min(n, m), 0, -1):
        for p in parts(n - a, a): yield (a,) + p
k = int(sys.argv[1]); w = list(map(int, sys.argv[2].split())) if len(sys.argv) > 2 else list(range(k, 0, -1))
s = sum(w); n = len(w); S = reach(w)
box = {(l, m) for t in range(s + 1) for l in parts(t, n) if len(l) <= n for m in parts(s - t, n) if len(m) <= n}
print(f"word {w}: slack {s}, reached {len(S)}, in box {len(box)}, outside box reached {len(S - box)}")
print("missing:", ' , '.join(sorted(show(a) + '|' + show(b) for a, b in box - S)))
