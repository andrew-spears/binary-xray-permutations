"""For RR-splits (ext.crit contains RR) of valid no-tight-cut words with letters in [-2,2], length N, all S:
distribution of (gap length |A_j|, mismatch r_j = sigma(k_j) - N(A_j)) over j = 1..m.   python3 measure.py N"""
import sys, os, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../oddsplit"))
from ext import crit
N = int(sys.argv[1]); D = collections.Counter(); win = collections.Counter()
def rec(w, s):
    if len(w) == N:
        if s == 0 and any(w) and all(sum(w[:i]) > 0 for i in range(1, N)):
            sig = [sum(w[:k + 1]) for k in range(N)]
            for M in range(1, (1 << N) - 1):
                if "RR" not in crit(w, M): continue
                S = [k for k in range(N) if M >> k & 1]; ks = S + [N]
                win[(any(x < 0 for x in w[:S[0]]), any(x > 0 for x in w[S[-1] + 1:]))] += 1
                for j in range(len(S)):
                    A = w[ks[j] + 1:ks[j + 1]]; r = sig[ks[j]] + sum(x for x in A if x < 0)
                    D[(len(A), r)] += 1
        return
    for e in range(max((w[-1] - 1) if w else 0, -2, -s), 3):
        if s + e - 2 * (N - len(w) - 1) > 0: continue
        rec(w + (e,), s + e)
rec((), 0)
print("window violations (A_0 has neg, A_m has pos):", dict(win))
for L in sorted({a for a, _ in D}):
    print("gap", L, {r: c for (a, r), c in sorted(D.items()) if a == L})
