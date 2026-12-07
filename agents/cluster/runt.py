"""Trace of a least-pins split (runm.py): per pin (k_j, steps of pair j, beta_{2j-1}, beta_{2j}, pending pins after pair j).
Least number of pins of a width-W pinned split in which a pending pin may stay pending for at most L consecutive pairs (L = 1 is iso / cob.py).
python3 runm.py file  (one word per line): least pins for L = 0, 1, 2, 3 and the number of hills"""
import sys, functools, random, collections, time
INF = (10 ** 9, ())
def solver(e, L, W=1):
    n = len(e)
    def beta_pair(s, k0, k1, k2):
        base = 0 if s == 1 else k0 - (s - 1)
        A = [e[k - 1] for k in range(k0 + 1, k1)]; B = [e[k - 1] for k in range(k1 + 1, k2)]
        return (base + sum(1 for x in A if x <= 0) + sum(1 for x in B if x < -1),
                base + sum(1 for x in A if x <= 1) + sum(1 for x in B if x < 0))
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
    @functools.lru_cache(maxsize=None)
    def go(s, k0, k1, a, P, R, C, run):
        P2 = tuple(sorted(P + (e[k1 - 1] + 2 * k1,))); best = INF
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
                    nr = run + 1 if p else 0
                    if nr > L: continue
                    if k2 == n + 1:
                        if not p: best = min(best, (s, ((k1, t, b1, b2, p),)))
                    else:
                        g = go(s + 1, k1, k2, aa, p, r, c, nr)
                        if g[0] < INF[0]: best = min(best, (g[0], ((k1, t, b1, b2, p),) + g[1]))
        return best
    def ok():
        b = min([go(1, 0, k1, 0, (), (), (), 0) for k1 in range(1, n + 1) if k1 == 1 or all(x >= 0 for x in e[:k1 - 1])] or [INF])
        return None if b == INF else b[1]
    return ok
def misses(e, ks):
    n = len(e); out = []
    for t in range(len(ks)):
        kn = ks[t + 1] if t + 1 < len(ks) else n + 1
        out.append(sum(x for x in e[:ks[t]] if x > 0) + sum(x for x in e[:kn - 1] if x < 0))
    return out
if __name__ == "__main__":
    L = int(sys.argv[2])
    for l in open(sys.argv[1]):
        if not l.strip() or not l.split()[0].lstrip("-").isdigit(): continue
        e = tuple(map(int, l.split())); g = solver(e, L)()
        if g is None: print("none", l.strip()); continue
        ks = [x[0] for x in g]
        print(" ".join(f"{x:2d}" for x in e)); print("   pins", ks, "steps", " ".join(x[1] for x in g), "beta", [x[2:4] for x in g],
              "pending", [x[4] for x in g], "E", misses(e, ks), flush=True)
