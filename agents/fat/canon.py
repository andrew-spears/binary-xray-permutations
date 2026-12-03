"""Where universal states sit in the dimension order.  dim(λ|μ) = C(s,|λ|) f^λ f^μ (agents/notation/dimfrac.py).
For each s: the best rank (by dim, among all patterns of slack s) of a state of U(s), and the top U states.
Usage: python3 canon.py dumpB.txt"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'notation'))
f = sys.argv[1]; sys.argv = sys.argv[:1] + [f]
from ustates import U, I, show
sys.argv = sys.argv[:1] + ['1']
from dimfrac import dim, patterns
for s in sorted(U):
    if s > 20: break
    P = sorted(patterns(s), key=lambda u: -dim(u)); rank = {u: i for i, u in enumerate(P)}
    us = sorted(U[s], key=lambda u: rank[u]); i1 = sorted(I[(1, s)], key=lambda u: rank[u])
    print(f"s={s}: {len(P)} patterns; best U rank {rank[us[0]]}, best I1 rank {rank[i1[0]]}; top overall {show(P[0][0])}|{show(P[0][1])}; top U:",
          ' '.join(f"{show(a)}|{show(b)}" for a, b in us[:4]))
