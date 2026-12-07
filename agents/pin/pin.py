"""Pinned stones + one chain (Theorem M of ../oddsplit/REPORT3.md with singleton parts and one chain).
Word e (valid), S = set of stones pinned to cells; the other stones must form a chain (Lemma R'): with U = sorted
{e_k + 2 #(S before k) : k not in S}, rows R^c = {i + lam_i}, columns C^c = {i + gam_i}, lam, gam nondecreasing, lam + gam = U.
The pinned stones need a bijection R -> C with r + c = d_k = e_k + 2k.  Then the number of completions is odd, so e is solvable.
python3 pin.py N [l22|all] [M]   (least |S| for valid words without a tight cut; l22 = letters in [-2,2])"""
import sys, itertools, collections
def pinned_ok(e, S):
    n = len(e); m = len(S); Ss = set(S)
    U = []; a = 0
    for k in range(n):
        if k in Ss: a += 1
        else: U.append(e[k] + 2 * a)
    U.sort()
    if U and (U[0] < 0 or U[-1] > 2 * m): return None
    d = [e[k] + 2 * (k + 1) for k in S]
    for R in itertools.combinations(range(1, n + 1), m):
        Rs = set(R); rc = [r for r in range(1, n + 1) if r not in Rs]
        lam = [rc[i] - (i + 1) for i in range(n - m)]; gam = [U[i] - lam[i] for i in range(n - m)]
        if any(g < 0 or g > m for g in gam) or any(gam[i] > gam[i + 1] for i in range(n - m - 1)): continue
        cc = [i + 1 + gam[i] for i in range(n - m)]; C = [c for c in range(1, n + 1) if c not in set(cc)]
        if len(C) != m: continue
        for pc in itertools.permutations(C):
            if all(R[t] + pc[t] == dd for t, dd in zip(range(m), sorted(d))) or \
               sorted(R[t] + pc[t] for t in range(m)) == sorted(d):
                cells = None
                # assign pinned stones (distinct sums) to the cells with their sum
                bys = {R[t] + pc[t]: (R[t], pc[t]) for t in range(m)}
                if len(bys) == m: return [bys[e[k] + 2 * (k + 1)] for k in S]
    return None
def least(e, M):
    n = len(e)
    for m in range(1, M + 1):
        for S in itertools.combinations(range(n), m):
            r = pinned_ok(e, S)
            if r: return m, [k + 1 for k in S], r
    return None
def words(N, l22):
    out = []
    def rec(w, s):
        if len(w) == N:
            if s == 0 and any(w) and all(sum(w[:i]) > 0 for i in range(1, N)): out.append(w)
            return
        lo = max((w[-1] - 1) if w else 0, -s)
        hi = 2 if l22 else N
        for e in range(max(lo, -2) if l22 else lo, hi + 1):
            L = N - len(w) - 1
            if s + e - (2 if l22 else 1) * 0 > L * (L + 1) // 2 + L * max(0, e) + 2 * N: continue
            rec(w + (e,), s + e)
    rec((), 0); return out
if __name__ == "__main__":
    N = int(sys.argv[1]); l22 = (sys.argv[2] if len(sys.argv) > 2 else "l22") == "l22"; M = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    st = collections.Counter(); first = {}
    for e in words(N, l22):
        r = least(e, M); k = r[0] if r else None; st[k] += 1
        if k not in first: first[k] = (e, r)
    print(f"n={N} ({'letters in [-2,2]' if l22 else 'all letters'}): least |S| {dict(st)}")
    for k in sorted(first, key=lambda x: (x is None, x)): print("  ", k, first[k])
