"""Variant of dp.py: least number of pins among pinned splits of width <= W; iso=True also forbids two consecutive pairs
ending with a pending pin (crossings isolated: a pin left pending is placed at the next pair and nothing else is left).
python3 dpm.py "word" W iso"""
import sys, functools
from dp import solver as _s
def solver(e, W=1, iso=False):
    n = len(e)
    def beta_pair(s, k0, k1, k2):
        base = 0 if s == 1 else k0 - (s - 1)
        A = [e[k - 1] for k in range(k0 + 1, k1)]; B = [e[k - 1] for k in range(k1 + 1, k2)]
        b1 = base + sum(1 for x in A if x <= 0) + sum(1 for x in B if x < -1)
        b2 = base + sum(1 for x in A if x <= 1) + sum(1 for x in B if x < 0)
        return b1, b2
    def resolve(P, R, C):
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
    INF = 10 ** 9
    @functools.lru_cache(maxsize=None)
    def go(s, k0, k1, a, P, R, C):
        best = INF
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
                    if len(p) > W or (iso and P and p): continue
                    if k2 == n + 1:
                        if not p: best = min(best, s)
                    else: best = min(best, go(s + 1, k1, k2, aa, p, r, c))
        return best
    def least():
        b = INF
        for k1 in range(1, n + 1):
            if k1 > 1 and e[k1 - 2] < 0: break
            b = min(b, go(1, 0, k1, 0, (), (), ()))
        return None if b == INF else b
    return least
if __name__ == "__main__":
    e = tuple(map(int, sys.argv[1].split())); print(solver(e, int(sys.argv[2]), sys.argv[3] == "1")())
