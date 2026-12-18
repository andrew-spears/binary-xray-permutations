"""Cobweb with isolated crossings, in mass terms only (no rows/columns).  Pins k_1 < .. < k_m, gaps G_j; G_0 has no negative
letter, G_m no positive letter.  eps_j = e_{k_j} + P(G_{j-1}) - N(G_j) (so sum_{i<=j} eps_i = P(<=k_j) - N(<k_{j+1})).
Each pin is canonical (eps_j = 0) or pins j, j+1 form a crossing: eps_j = D, eps_{j+1} = -D with
D in {b3-b2, b3-b2+1, b4-b2+1, b3-b1+1, b4-b1+1, b4-b1+2}, b1..b4 = beta_{2j-1..2j+2}; b3-b2 = #{U = 2j}, etc.
python3 cob.py N  (compare with dpm.py iso on every word of length N)"""
import sys, functools
def solver(e):
    n = len(e)
    def bp(s, k0, k1, k2):
        base = 0 if s == 1 else k0 - (s - 1)
        A = [e[k - 1] for k in range(k0 + 1, k1)]; B = [e[k - 1] for k in range(k1 + 1, k2)]
        return (base + sum(1 for x in A if x <= 0) + sum(1 for x in B if x < -1),
                base + sum(1 for x in A if x <= 1) + sum(1 for x in B if x < 0))
    P = lambda a, b: sum(x for x in e[a:b] if x > 0)          # stones a+1..b (1-based), i.e. e[a:b]
    N = lambda a, b: -sum(x for x in e[a:b] if x < 0)
    @functools.lru_cache(maxsize=None)
    def go(s, k0, k1, pend):
        for k2 in range(k1 + 1, n + 2):
            last = k2 == n + 1
            if last and any(x > 0 for x in e[k1:]): continue
            b1, b2 = bp(s, k0, k1, k2)
            eps = e[k1 - 1] + P(k0, k1 - 1) - N(k1, k2 - 1)
            if pend is not None:
                x, a1, a2 = pend
                D = {b1 - a2, b1 - a2 + 1, b2 - a2 + 1, b1 - a1 + 1, b2 - a1 + 1, b2 - a1 + 2}
                if x in D and eps == -x:
                    if last: return True
                    if go(s + 1, k1, k2, None): return True
                continue
            if eps == 0:
                if last: return True
                if go(s + 1, k1, k2, None): return True
            if not last and eps > 0 and go(s + 1, k1, k2, (eps, b1, b2)): return True
        return False
    def ok():
        for k1 in range(1, n + 1):
            if k1 > 1 and e[k1 - 2] < 0: break
            if go(1, 0, k1, None): return True
        return False
    return ok
if __name__ == "__main__":
    sys.path.insert(0, "../pin"); from pin import words
    from dpm import solver as dsol
    Nn = int(sys.argv[1]); cnt = fails = 0
    for e in words(Nn, True):
        cnt += 1
        if not solver(e)():
            fails += 1; print("FAIL", e, "dpm iso:", dsol(e, 1, True)(), flush=True)
    print(f"n={Nn}: {cnt} words; cobweb with isolated crossings fails on {fails}")
