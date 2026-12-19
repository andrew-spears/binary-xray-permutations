# Problem 3: extract a width-1 pinned split of least chain length for z_z and check it independently.
import sys, functools, itertools
sys.setrecursionlimit(10000)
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
                    nr = run + 1 if p else 0
                    if nr > L: continue
                    step = (k1, t, tuple(x for x in R2 if x not in R), tuple(x for x in C2 if x not in C), p)
                    if k2 == n + 1:
                        if not p: return (step,)
                    else:
                        sub = go(s + 1, k1, k2, aa, p, r, c, nr)
                        if sub: return (step,) + sub
        return None
    for k1 in range(1, n + 1):
        if k1 > 1 and e[k1 - 2] < 0: break
        r = go(1, 0, k1, 0, (), (), (), 0)
        if r: return r
    return None
def check(e, pins, rows, cols):
    """Independent check: pins get a perfect matching to pinned rows x cols with r+c = target; free stones form a chain (Lemma 9.2)."""
    n = len(e); b = [e[k] + 2 * (k + 1) for k in range(n)]
    tg = [b[k - 1] for k in pins]
    match = None
    for perm in itertools.permutations(range(len(pins))):
        # pin i gets row rows[i] (sorted) and column cols[perm[i]]? try all row/col bijections
        pass
    for pr in itertools.permutations(rows):
        for pc in itertools.permutations(cols):
            if all(r + c == t for r, c, t in zip(pr, pc, tg)): match = list(zip(pins, pr, pc)); break
        if match: break
    free = [k for k in range(1, n + 1) if k not in pins]
    FR = [r for r in range(1, n + 1) if r not in rows]; FC = [c for c in range(1, n + 1) if c not in cols]
    stair = sorted(FR[i] + FC[i] - 2 * (i + 1) for i in range(len(free)))
    own = sorted(b[k - 1] - 2 * (i + 1) for i, k in enumerate(free))
    return match, stair == own
if __name__ == "__main__":
    for z in range(0, int(sys.argv[1]) + 1):
        e = (2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (1, 0, -1, -2)
        for L in range(0, 10):
            r = solver(e, L)
            if r: break
        pins = [s[0] for s in r]; R = sorted(x for s in r for x in s[2]); C = sorted(x for s in r for x in s[3])
        match, chain = check(e, pins, R, C) if len(pins) <= 7 else (None, None)
        print(f"z={z} n={len(e)} L={L} pins={pins} shuffle={''.join(s[1] for s in r)} rows={R} cols={C} new_lines_per_pair={[(s[1],s[2],s[3]) for s in r]} pending_targets={[s[4] for s in r]} match={match} chain_ok={chain}")
