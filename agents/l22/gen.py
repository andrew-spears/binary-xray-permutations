"""Generalised sigma form for letters in [-2,2]: S = k_1 < ... < k_m, gaps A_0..A_m, A_0 >= 0, A_m <= 0, and for each j
  sigma(k_j) - N(A_j) in {0, d_j} if swaps allowed, d_j = #0(A_j) + #2(A_{j-1}) + #(-2)(A_{j+1}), no two consecutive swaps, j < m.
Finds such S for every valid no-tight-cut word with letters in [-2,2] of length N; checks it with ext.crit (RR).
  python3 gen.py N [noswap]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../oddsplit"))
from ext import crit
N = int(sys.argv[1]); SWAP = "noswap" not in sys.argv
def find(e):
    n = len(e); sig = [0] * n; s = 0
    for i, x in enumerate(e): s += x; sig[i] = s
    def gap(a, b): return e[a + 1:b]
    def neg(A): return -sum(x for x in A if x < 0)
    def ok(ks, j, swapped_prev):
        # check equation j given ks[j-1], ks[j], ks[j+1], ks[j+2] (ks padded with -1 at front, n at end)
        A = gap(ks[j], ks[j + 1]); r = sig[ks[j]] - neg(A)
        if r == 0: return 0
        if not SWAP or swapped_prev or j == len(ks) - 2: return None
        Ap = gap(ks[j - 1], ks[j]); An = gap(ks[j + 1], ks[j + 2])
        d = A.count(0) + Ap.count(2) + An.count(-2)
        return 1 if r == d else None
    best = [None]
    def rec(ks, sw):            # ks = [-1, k_1, ..., k_t]; equations for k_1..k_{t-2} already checked; sw = swap flag of eq t-2
        t = len(ks) - 1
        # try closing: k_t is last stone, A_t = rest must be <= 0
        if t >= 1 and all(x <= 0 for x in e[ks[-1] + 1:]):
            kk = ks + [n]; s1 = sw; good = True
            for j in range(max(1, t - 1), t + 1):
                if j == t:
                    r = ok(kk, j, s1)
                else:
                    kk2 = kk + [n] if j + 2 >= len(kk) else kk
                    r = ok(kk2, j, s1)
                if r is None: good = False; break
                s1 = r
            if good: best[0] = ks[1:]; return True
        lo = ks[-1] + 1
        for k in range(lo, n):
            if t == 0 and any(x < 0 for x in e[:k]): break
            if t >= 1:
                A = gap(ks[-1], k)
                if neg(A) > sig[ks[-1]]: break
            nk = ks + [k]; s1 = sw
            if t >= 2:
                r = ok(nk, t - 1, sw)
                if r is None: continue
                s1 = r
            if rec(nk, s1): return True
        return False
    rec([-1], 0)
    return best[0]
bad = []; tot = 0; notrr = 0
def rec(w, s):
    global tot, notrr
    if len(w) == N:
        if s == 0 and any(w) and all(sum(w[:i]) > 0 for i in range(1, N)):
            tot += 1; S = find(w)
            if S is None: bad.append(w)
            elif not crit(w, sum(1 << k for k in S)):
                notrr += 1
                if notrr <= 3: print("not RR:", w, S)
        return
    for e in range(max((w[-1] - 1) if w else 0, -2, -s), 3):
        if s + e - 2 * (N - len(w) - 1) > 0: continue
        rec(w + (e,), s + e)
rec((), 0)
for w in bad[:5]: print("none:", *w)
print(f"n={N} swap={SWAP}: {tot} words; none: {len(bad)}; found but not RR: {notrr}", flush=True)
