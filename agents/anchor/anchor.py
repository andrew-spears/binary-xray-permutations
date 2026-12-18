# Labels l = r + c - 1 (1-based), admissible binary profiles L (Jones' notation; letters d_i = l_i - (2i-1)).
# I1: some realization has its min-label cell in row 1 or column 1.
# I2: some realization has min cell in row 1 and max cell in column n, or (transposed) min in column 1 and max in row n.
import sys, itertools
def profiles(n):
    def rec(k, prev, s, acc):
        if k == n:
            if s == n * n: yield tuple(acc)
            return
        for l in range(prev + 1, 2 * n):
            if s + l < (k + 1) ** 2: continue
            acc.append(l); yield from rec(k + 1, l, s + l, acc); acc.pop()
    yield from rec(0, 0, 0, [])
def realizations(L, n):
    want = set(L); out = []; col = [0] * (n + 1); used = set()
    def rec(r, p):
        if r > n:
            out.append(tuple(p)); return
        for c in range(1, n + 1):
            if col[c]: continue
            l = r + c - 1
            if l in want and l not in used:
                col[c] = 1; used.add(l); p.append(c); rec(r + 1, p); p.pop(); used.discard(l); col[c] = 0
    rec(1, []); return out
def props(L, n, R):
    lo, hi = L[0], L[-1]
    i1 = i2 = i3 = False
    for p in R:
        cells = {r + p[r - 1] - 1: (r, p[r - 1]) for r in range(1, n + 1)}
        a, b = cells[lo], cells[hi]
        minrow, mincol = a[0] == 1, a[1] == 1
        maxcol, maxrow = b[1] == n, b[0] == n
        i1 |= minrow or mincol
        i3 |= (minrow or mincol) and (maxcol or maxrow)
        i2 |= (minrow and maxcol) or (mincol and maxrow)
    return i1, i2, i3
def primitive(L):
    s = 0
    for k, l in enumerate(L[:-1], 1):
        s += l
        if s == k * k: return False
    return True
if __name__ == "__main__":
    for n in range(2, int(sys.argv[1]) + 1):
        st = {"adm": 0, "prim": 0, "I1": 0, "I2": 0, "I3": 0}; ex = {}
        for L in profiles(n):
            st["adm"] += 1
            if not primitive(L): continue
            st["prim"] += 1
            R = realizations(L, n)
            i1, i2, i3 = props(L, n, R)
            for k, v in (("I1", i1), ("I2", i2), ("I3", i3)):
                if not v:
                    st[k] += 1; ex.setdefault(k, L)
        print("n", n, "admissible", st["adm"], "primitive", st["prim"], "failures:", {k: st[k] for k in ("I1", "I2", "I3")}, "examples", ex, flush=True)
