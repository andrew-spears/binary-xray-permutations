"""The 12 words of length 16 where the swap form fails: least |S| of an RR-split (ext.crit).  python3 least16.py"""
import sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../oddsplit"))
from ext import crit
W = """2 1 0 -1 0 0 2 1 0 -1 -2 0 1 0 -1 -2
2 1 0 -1 0 2 1 0 -1 -2 0 0 1 0 -1 -2
2 1 0 -1 0 2 1 0 -1 -2 0 1 0 0 -1 -2
2 1 0 -1 0 2 1 0 -1 -2 2 1 0 -1 -2 -2
2 1 0 -1 0 2 1 0 0 -1 -2 0 1 0 -1 -2
2 1 0 -1 0 2 2 1 0 -1 -2 -2 1 0 -1 -2
2 1 0 -1 2 2 1 0 -1 -2 -2 0 1 0 -1 -2
2 1 0 -1 2 2 1 0 -1 -2 -2 1 0 0 -1 -2
2 1 0 -1 2 2 1 0 0 -1 -2 -2 1 0 -1 -2
2 1 0 0 -1 0 2 1 0 -1 -2 0 1 0 -1 -2
2 1 0 0 -1 2 2 1 0 -1 -2 -2 1 0 -1 -2
2 2 1 0 -1 -2 2 1 0 -1 -2 0 1 0 -1 -2"""
for line in W.splitlines():
    w = tuple(map(int, line.split())); n = len(w); r = None
    for m in range(1, 8):
        for S in itertools.combinations(range(n), m):
            if "RR" in crit(w, sum(1 << k for k in S)): r = (m, [k + 1 for k in S]); break
        if r: break
    print(line, "| least RR", r, flush=True)
