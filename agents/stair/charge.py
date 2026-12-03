"""Staircase k..1: 2-core charges (a, b) of λ, μ for reached vs missing in-box states.  Usage: python3 charge.py k"""
import sys, os, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l1sets'))
from l1 import c0
from direct import reach, show
from miss import parts
k = int(sys.argv[1]); w = list(range(k, 0, -1)); s = sum(w); S = reach(w)
box = {(l, m) for t in range(s + 1) for l in parts(t, k) if len(l) <= k for m in parts(s - t, k) if len(m) <= k}
cnt = collections.Counter()
for u in box: cnt[(c0(u[0]), c0(u[1]), u in S)] += 1
for key in sorted({(a, b) for a, b, _ in cnt}): print(key, 'reached', cnt[key + (True,)], 'missing', cnt[key + (False,)])
