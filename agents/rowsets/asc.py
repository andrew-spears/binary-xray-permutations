"""Local ascent for Claim 3 (B): for a move pair (x, y) of D and a solution with v = r_x + r_y < max, is there a loop reflection
(Claim 1 (a), any line r + c = s, one closed loop) giving a solution with value in {v + 1, v + 2}?  Also: any increase at all.
python3 asc.py n"""
import sys, itertools, collections
n = int(sys.argv[1]); sols = collections.defaultdict(list)
for p in itertools.permutations(range(1, n + 1)):
    D = tuple(sorted(p[r] - (r + 1) for r in range(n)))
    if len(set(D)) == n: sols[D].append(p)
def loops(p):
    """yield permutations obtained by reflecting one closed loop of psi_s"""
    col = {r + 1: p[r] for r in range(n)}; rowof = {c: r for r, c in col.items()}
    for s in range(2, 2 * n + 1):
        psi = {r: rowof[s - r] for r in range(1, n + 1) if 1 <= s - r <= n}
        seen = set()
        for r0 in psi:
            if r0 in seen: continue
            cyc = [r0]; r = psi[r0]
            while r in psi and r != r0: cyc.append(r); r = psi[r]
            if r != r0:
                seen.update(cyc); continue
            seen.update(cyc)
            new = dict(col)
            for r in cyc:
                c = col[r]; new.pop(r)
            for r in cyc:
                c = col[r]; new[s - c] = s - r
            if len(new) == n and sorted(new.values()) == list(range(1, n + 1)):
                q = tuple(new[r] for r in range(1, n + 1))
                if q != p: yield q
tot = bad1 = bad2 = 0; ex = None
for D, S in sols.items():
    Ds = set(D); rows = {p: {p[r] - (r + 1): r + 1 for r in range(n)} for p in S}
    nb = {p: set(loops(p)) for p in S}
    for x, y in itertools.combinations(D, 2):
        if x + 1 in Ds or y - 1 in Ds or y - x < 3 or not all(z in Ds for z in range(x + 2, y - 1)): continue
        val = {p: rows[p][x] + rows[p][y] for p in S}; M = max(val.values())
        for p in S:
            if val[p] == M: continue
            tot += 1; up = [val[q] - val[p] for q in nb[p] if val[q] > val[p]]
            if not up: bad1 += 1; ex = ex or (D, x, y, p, val[p], M)
            if not any(u <= 2 for u in up): bad2 += 1
print(f"n={n}: non-max (move pair, solution) {tot}; no loop increase {bad1}; no increase by 1 or 2 {bad2}; first no-increase {ex}")
