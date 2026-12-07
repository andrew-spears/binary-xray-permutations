"""Left-to-right transfer for general pinned splits (letters in [-2,2]).
Pins k_1 < ... < k_m (1-based), gaps G_t = stones strictly between k_t and k_{t+1} (k_0 = 0, k_{m+1} = n+1), free letter in G_t has
U = e + 2t.  beta_{2s-1}, beta_{2s} depend only on G_{s-1}, G_s (U of G_t lies in [2t-2, 2t+2]).  Steps v = 2s-1, 2s are processed
when k_{s+1} is chosen; each step is R or C (row r = beta_v + #R so far, column likewise); a pin is placed once one pending R value
r and one pending C value c with r + c = d_k exist.  width = number of pins still unplaced after a step pair.
Width 0 is the sigma form (PR 28/30).  ok(e, W) decides whether a pinned split of width <= W exists."""
import sys, functools
sys.setrecursionlimit(10000)
def solver(e):
    n = len(e)
    def beta_pair(s, k0, k1, k2):
        # beta_{2s-1}, beta_{2s}: full gaps t <= s-2 contribute k0 - (s-1) stones... (free stones before k0 = k0 - (s-1))
        base = k0 - (s - 1) if s >= 1 else 0
        if s == 1: base = 0
        A = [e[k - 1] for k in range(k0 + 1, k1)]; B = [e[k - 1] for k in range(k1 + 1, k2)]
        # gap s-1 letters U = x + 2(s-1); gap s letters U = x + 2s
        b1 = base + sum(1 for x in A if x + 2 * (s - 1) < 2 * s - 1) + sum(1 for x in B if x + 2 * s < 2 * s - 1)
        b2 = base + sum(1 for x in A if x + 2 * (s - 1) < 2 * s) + sum(1 for x in B if x + 2 * s < 2 * s)
        return b1, b2
    def resolve(P, R, C):
        # all ways to place pins: returns set of (P, R, C) after any sequence of placements
        out = {(P, R, C)}; stack = [(P, R, C)]
        while stack:
            p, r, c = stack.pop()
            for i, d in enumerate(p):
                for x, rv in enumerate(r):
                    for y, cv in enumerate(c):
                        if rv + cv == d:
                            st = (p[:i] + p[i + 1:], r[:x] + r[x + 1:], c[:y] + c[y + 1:])
                            if st not in out: out.add(st); stack.append(st)
        return out
    @functools.lru_cache(maxsize=None)
    def go(s, k0, k1, a, P, R, C, W):
        # before step pair s; pins 1..s-1 known (k0 = k_{s-1}), k1 = k_s chosen; pin s not yet added; a = #R so far
        P2 = tuple(sorted(P + (e[k1 - 1] + 2 * k1,)))
        for k2 in range(k1 + 1, n + 2):
            if k2 == n + 1 and any(x > 0 for x in e[k1:]): continue
            b1, b2 = beta_pair(s, k0, k1, k2)
            for t in ("RR", "RC", "CR", "CC"):
                aa = a; cc = 2 * (s - 1) - a; R2 = list(R); C2 = list(C)
                for x, b in zip(t, (b1, b2)):
                    if x == "R": aa += 1; R2.append(b + aa)
                    else: cc += 1; C2.append(b + cc)
                if aa > s + W or cc > s + W: continue
                for p, r, c in resolve(P2, tuple(sorted(R2)), tuple(sorted(C2))):
                    if len(p) > W: continue
                    if k2 == n + 1:
                        if not p: return ((k1, t, b1, b2, p),)
                    else:
                        g = go(s + 1, k1, k2, aa, p, r, c, W)
                        if g: return ((k1, t, b1, b2, p),) + g
        return None
    def ok(W):
        for k1 in range(1, n + 1):
            if k1 > 1 and e[k1 - 2] < 0: break
            g = go(1, 0, k1, 0, (), (), (), W)
            if g: return g
        return None
    return ok, go
def ok(e, W): return solver(e)[0](W)
def width(e, Wmax=6):
    f, go = solver(e)
    for W in range(Wmax + 1):
        if f(W): return W
    return None
if __name__ == "__main__":
    e = tuple(map(int, sys.argv[1].split())); print(width(e))
