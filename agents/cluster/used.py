"""Chains actually used: for each test word (sub.py) find a split from a given sub-catalogue and record the chains in it
(as E vectors of single counts).  Greedy: prefer chains already used.  python3 used.py filter"""
import sys, functools, collections
from gcat import CAT
from sub import F, words, cum
def solve(e, A, pref):
    n = len(e); d = [x + 2 * (k + 1) for k, x in enumerate(e)]
    def beta_pair(s, k0, k1, k2):
        base = 0 if s == 1 else k0 - (s - 1)
        a = [e[k - 1] for k in range(k0 + 1, k1)]; b = [e[k - 1] for k in range(k1 + 1, k2)]
        return (base + sum(1 for x in a if x <= 0) + sum(1 for x in b if x < -1), base + sum(1 for x in a if x <= 1) + sum(1 for x in b if x < 0))
    def closes(blk):
        B = [v for b in blk for v in b[:2]]; eps = tuple(b[2] for b in blk); hits = []
        for g in A.get(len(blk) - 1, ()):
            if tuple(sum(c * B[i] for i, c in f[0]) + f[1] for f in g) == eps: hits.append(g)
        hits.sort(key=lambda g: -pref[g]); return hits
    @functools.lru_cache(maxsize=None)
    def go(s, k0, k1, blk):
        for k2 in range(k1 + 1, n + 2):
            if k2 == n + 1 and any(x > 0 for x in e[k1:]): continue
            b1, b2 = beta_pair(s, k0, k1, k2); blk2 = blk + ((b1, b2, d[k1 - 1] - b1 - b2 - 2 * s),)
            h = closes(blk2)
            if h:
                if k2 == n + 1: return (h[0],)
                r = go(s + 1, k1, k2, ())
                if r is not None: return (h[0],) + r
            if len(blk2) < 4 and k2 <= n:
                r = go(s + 1, k1, k2, blk2)
                if r is not None: return r
        return None
    for k1 in range(1, n + 1):
        if all(x >= 0 for x in e[:k1 - 1]):
            r = go(1, 0, k1, ())
            if r is not None: return r
    return None
if __name__ == "__main__":
    name = sys.argv[1]; A = {L: [g for g in CAT[L] if F[name](L, g)] for L in CAT}
    pref = collections.Counter(); W = words(); fails = 0
    for e in W:
        r = solve(e, A, pref)
        if r is None: fails += 1; continue
        for g in r:
            if len(g) > 1: pref[g] += 1
    def show(g):
        return " | ".join((" ".join(f"{'+' if v > 0 else '-'}B{k}" for k, v in sorted(a.items())) + f" {c:+d}") for a, c in cum(g))
    print(f"{name}: {len(W)} words, {fails} failures, {len(pref)} chains used")
    for g, c in pref.most_common(): print(f"  {c:4d}  L={len(g) - 1}  eps: " + " | ".join(f"{dict(f[0])} {f[1]:+d}" for f in g) + "   E: " + show(g))
