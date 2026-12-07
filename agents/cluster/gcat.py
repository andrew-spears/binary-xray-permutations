"""Pinned splits as a chain of catalogue gadgets (gadgets.py): pins k_1 < .. < k_m (G_0 no negative letter, G_m no positive
letter), eps_s = d_{k_s} - beta_{2s-1} - beta_{2s} - 2s, and the eps sequence cut into blocks of length 1..4, each equal to a
catalogue vector evaluated at the block's betas.  With the full catalogue this is the same as run.py with L = 3.
python3 gcat.py check n   (compare with run.py on all words of length n)"""
import sys, functools
from run import solver as rsolver
def catalogue(Lmax=3):
    src = open(__file__.replace("gcat.py", "gadgets.py")).read().split("for g in sorted(res)")[0]
    cat = {0: [((((), 0)),)]}
    cat[0] = [(((), 0),)]
    for L in range(1, Lmax + 1):
        g = {"__name__": "x", "print": lambda *a, **k: None}; exec(src.replace("L = int(sys.argv[1])", f"L = {L}"), g); cat[L] = sorted(g["res"])
    return cat
CAT = catalogue()
_IX = {}
def index(A):
    """Group chains by their linear parts; the constants of one group form a set."""
    key = id(A)
    if key not in _IX:
        out = {}
        for L, gs in A.items():
            grp = {}
            for g in gs: grp.setdefault(tuple(f[0] for f in g), set()).add(tuple(f[1] for f in g))
            out[L] = list(grp.items())
        _IX[key] = (A, out)
    return _IX[key][1]
def ev(f, B): return sum(c * B[i] for i, c in f[0]) + f[1]
def solver(e, allowed=None):
    """allowed: dict L -> list of catalogue vectors (default: all)."""
    A = allowed or CAT; n = len(e); d = [x + 2 * (k + 1) for k, x in enumerate(e)]
    G = index(A)
    def beta_pair(s, k0, k1, k2):
        base = 0 if s == 1 else k0 - (s - 1)
        a = [e[k - 1] for k in range(k0 + 1, k1)]; b = [e[k - 1] for k in range(k1 + 1, k2)]
        return (base + sum(1 for x in a if x <= 0) + sum(1 for x in b if x < -1), base + sum(1 for x in a if x <= 1) + sum(1 for x in b if x < 0))
    def closes(blk):
        B = [v for b in blk for v in b[:2]]; eps = tuple(b[2] for b in blk)
        for lin, cs in G.get(len(blk) - 1, ()):
            if tuple(x - sum(c * B[i] for i, c in l) for x, l in zip(eps, lin)) in cs: return True
        return False
    @functools.lru_cache(maxsize=None)
    def go(s, k0, k1, blk):
        for k2 in range(k1 + 1, n + 2):
            if k2 == n + 1 and any(x > 0 for x in e[k1:]): continue
            b1, b2 = beta_pair(s, k0, k1, k2); blk2 = blk + ((b1, b2, d[k1 - 1] - b1 - b2 - 2 * s),)
            if closes(blk2):
                if k2 == n + 1 or go(s + 1, k1, k2, ()): return True
            if len(blk2) < 4 and k2 <= n and go(s + 1, k1, k2, blk2): return True
        return False
    return lambda: any(go(1, 0, k1, ()) for k1 in range(1, n + 1) if all(x >= 0 for x in e[:k1 - 1]))
if __name__ == "__main__" and sys.argv[1] == "check":
    sys.path.insert(0, "../pin"); from pin import words
    n = int(sys.argv[2]); bad = 0; cnt = 0
    for e in words(n, True):
        cnt += 1; a = solver(e)(); b = rsolver(e, 3)()
        if a != b: bad += 1; print("mismatch", e, a, b)
    print(n, cnt, "mismatches", bad)
