"""tau(B) for a marked set B (two colours: B and the rest) via the band determinant over F2[x_1..x_b].
Rows: players j not in B (t_j increasing). Columns: residual scores 0,2,..,2(n-b-1).
Row j to column c needs s = 2c - t_j + 2b in [0, 2b]: B's players take s points... (2b - s points go to j? no:)
j's residual = t_j - sum_p (2 - M_pj) = t_j - 2b + s, s = sum_p M_pj.  Weight = sum over M in {0,1,2}^b with sum s of prod x_p^{M_pj}.
Then tau(B) = sum over permutations rho of {0..b-1} of coefficient of prod x_p^{t_p - 2 rho(p)} (mod 2)."""
import itertools, sys
from functools import lru_cache
def polymul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb)); out[k] = out.get(k, 0) ^ 1
    return {k: 1 for k, v in out.items() if v}
def polyadd(a, b):
    out = dict(a)
    for k in b:
        if k in out: del out[k]
        else: out[k] = 1
    return out
def tau(t, B):
    n = len(t); b = len(B); A = [j for j in range(n) if j not in B]; m = len(A)
    caps = [t[p] for p in B]
    W = {}
    for s in range(0, 2 * b + 1):
        poly = {}
        for M in itertools.product(range(3), repeat=b):
            if sum(M) == s: poly = polyadd(poly, {M: 1})
        W[s] = poly
    # DP over rows of A in order; state = frozenset of used columns
    states = {frozenset(): {(0,) * b: 1}}
    for j in A:
        new = {}
        for used, poly in states.items():
            for c in range(m):
                if c in used: continue
                s = 2 * c - t[j] + 2 * b
                if 0 <= s <= 2 * b:
                    pr = polymul(poly, W[s]); pr = {k: 1 for k in pr if all(x <= cp for x, cp in zip(k, caps))}
                    key = used | {c}; new[key] = polyadd(new.get(key, {}), pr)
        states = {k: v for k, v in new.items() if v}
    final = states.get(frozenset(range(m)), {})
    tot = 0
    for rho in itertools.permutations(range(b)):
        k = tuple(t[p] - 2 * r for p, r in zip(B, rho))
        tot ^= final.get(k, 0)
    return tot
def words(n):
    out = []
    def rec(w, s):
        k = len(w)
        if k == n:
            if s == 0: out.append(tuple(w))
            return
        lo = 0 if k == 0 else max(w[-1] - 1, -s)
        for e in range(lo, n): 
            if k < n - 1 and s + e == 0: continue
            rec(w + [e], s + e)
    rec([], 0); return out
def scores(w): return [e + 2 * k for k, e in enumerate(w)]   # t_k = b_k - 2 = e_k + 2k (k 0-based)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "verify":
        sys.path.insert(0, "."); from p1 import solutions, Fnonzero, targets
        bad = tot = 0
        for n in range(3, int(sys.argv[2]) + 1):
            for w in words(n):
                S = solutions(targets(w)); t = scores(w)
                for b in (1, 2, 3):
                    for B in itertools.combinations(range(n), b):
                        c = [1 if k in B else 0 for k in range(n)]
                        tot += 1; bad += Fnonzero(S, c)[0] != (tau(t, B) == 1)
        print("checked", tot, "mismatch", bad)
    if mode == "least":
        for n in range(3, int(sys.argv[2]) + 1):
            hist = {}; worst = []
            for w in words(n):
                t = scores(w); best = None
                for b in range(1, n):
                    if any(tau(t, B) for B in itertools.combinations(range(n), b)): best = b; break
                hist[best] = hist.get(best, 0) + 1
                if best and best >= 3: worst.append(w)
            print("n", n, "words", sum(hist.values()), "least |B| hist", hist, "needing >=3:", worst[:6], flush=True)
