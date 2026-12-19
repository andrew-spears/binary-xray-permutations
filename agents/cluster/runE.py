"""(runE.py: run.py with the chain-length limit replaced by offsets measured from the current pair's sigma-form cell (b1 + s, b2 + s):
|pending d - (b1 + b2 + 2s)| <= D, |row - (b1 + s)| <= D, |column - (b2 + s)| <= D.)  Width-1 pinned splits where a pending pin may stay pending for at most L consecutive pairs (L = 1 is iso / cob.py).
Least such L ('chain length').  python3 run.py hard   |   python3 run.py n samples seed"""
import sys, functools, random, collections, time
def solver(e, L, W=1, D=10**9):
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
                    if any(abs(x - b1 - b2 - 2 * s) > D for x in p) or any(abs(x - b1 - s) > D for x in r) or any(abs(x - b2 - s) > D for x in c): continue
                    nr = run + 1 if p else 0
                    if nr > L: continue
                    if k2 == n + 1:
                        if not p: return True
                    elif go(s + 1, k1, k2, aa, p, r, c, nr): return True
        return False
    def ok():
        for k1 in range(1, n + 1):
            if k1 > 1 and e[k1 - 2] < 0: break
            if go(1, 0, k1, 0, (), (), (), 0): return True
        return False
    return ok
def least(e, Lmax=12):
    return next((L for L in range(Lmax + 1) if solver(e, L)()), None)
if __name__ == "__main__":
    if sys.argv[1] == "hard":
        for l in open("hard16.txt"):
            if l.strip(): e = tuple(map(int, l.split())); print(least(e), " ".join(map(str, e)))
    else:
        from gen import sampler; from cob import solver as cob
        n, K, sd = map(int, sys.argv[1:4]); sample = sampler(n, random.Random(sd))[0]
        st = collections.Counter(); t0 = time.time()
        for _ in range(K):
            e = sample()
            if cob(e)(): st["L<=1"] += 1; continue
            L = least(e); st[L] += 1; print(L, " ".join(map(str, e)), flush=True)
        print(f"n={n}: {K} samples, {dict(st)}, {time.time() - t0:.0f}s")
