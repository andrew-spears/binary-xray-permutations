# Odd-size point set P, |L| = (|P|-1)/2 distinct positive differences. Free point f.
# Generalised density: for every K, top-K of L <= sum(top K of P) - sum(bottom K of P).
# Question: does density (+ parity for some f) imply a pairing of P \ {f} with differences L for some f?
import itertools, sys, random
from functools import lru_cache
def pair_exists(P, L):
    P = tuple(sorted(P)); L = tuple(sorted(L))
    @lru_cache(None)
    def go(P, L):
        if not P: return True
        a = P[0]
        for i, l in enumerate(L):
            if i and L[i-1] == l: continue
            if a + l in P:
                Q = tuple(p for p in P if p != a and p != a + l)
                if go(Q, L[:i] + L[i+1:]): return True
        return False
    return go(P, L)
def density(P, L):
    P = sorted(P); Ls = sorted(L, reverse=True)
    return all(sum(Ls[:K]) <= sum(P[-K:]) - sum(P[:K]) for K in range(1, len(Ls) + 1))
def free_ok(P, L):
    return [f for f in P if pair_exists([p for p in P if p != f], L)]
if __name__ == "__main__":
    N, size, trials, seed = map(int, sys.argv[1:5]); rng = random.Random(seed)
    m = (size - 1) // 2; bad = 0; tot = 0; ex = []
    for _ in range(trials):
        P = sorted(rng.sample(range(1, N + 1), size)); L = sorted(rng.sample(range(1, P[-1] - P[0] + 1), m))
        if not density(P, L): continue
        tot += 1
        if not free_ok(P, L):
            bad += 1
            if len(ex) < 6: ex.append((P, L))
    print("density holds", tot, "no pairing", bad); [print(" ", e) for e in ex]
