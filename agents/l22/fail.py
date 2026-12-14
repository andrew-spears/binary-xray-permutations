"""For words where the segment split fails, list RR-splits (|S| <= 4) with the pairing used and, per stone, slack sigma(k_j) vs N(A_j).
python3 fail.py w1 ; w2 ; ...   (words as space-separated letters, separated by ';')"""
import sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../oddsplit"))
from ext import parts, shape, conj
def pairings(N, u):
    m = len(u); out = []
    for mask in itertools.combinations(range(2 * m), m):
        lam = [N[i] for i in mask]; gam = [N[i] for i in range(2 * m) if i not in mask]
        if sorted((a + b for a, b in zip(lam, gam)), reverse=True) == sorted(u, reverse=True) and 0 in mask:
            out.append("".join("L" if i in mask else "G" for i in range(2 * m)))
    return out
for ws in " ".join(sys.argv[1:]).split(";"):
    w = tuple(map(int, ws.split())); n = len(w); print("word", *w)
    for m in range(1, 5):
        hits = []
        for S in itertools.combinations(range(n), m):
            u, v = parts(w, sum(1 << k for k in S))
            if min(u) < 0 or min(v) < 0 or max(v) > 2 * m: continue
            N = [sum(1 for x in v if x >= i) for i in range(1, 2 * m + 1)]
            p = pairings(N, u)
            if p:
                cuts = list(S) + [n]; sig = [sum(w[:k + 1]) for k in S]
                NA = [-sum(x for x in w[cuts[j] + 1:cuts[j + 1]] if x < 0) for j in range(m)]
                hits.append(([k + 1 for k in S], p, sig, NA))
        if hits:
            for h in hits[:6]: print("  S", h[0], "pairing", h[1], "sigma", h[2], "N(A)", h[3])
            break
