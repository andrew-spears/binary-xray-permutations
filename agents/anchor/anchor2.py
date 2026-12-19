# Fast check of I1 / I2 on primitive admissible profiles via backtracking with prescribed cells.
import sys
from anchor import profiles, primitive
def exists(L, n, fixed):
    # fixed: dict row->col
    want = set(L); col = [0] * (n + 2); used = set()
    for r, c in fixed.items():
        l = r + c - 1
        if c < 1 or c > n or col[c] or l in used or l not in want: return False
        col[c] = 1; used.add(l)
    rows = [r for r in range(1, n + 1) if r not in fixed]
    def rec(i):
        if i == len(rows): return True
        r = rows[i]
        for c in range(1, n + 1):
            if col[c]: continue
            l = r + c - 1
            if l in want and l not in used:
                col[c] = 1; used.add(l)
                if rec(i + 1): return True
                used.discard(l); col[c] = 0
        return False
    return rec(0)
def I1(L, n):
    return exists(L, n, {1: L[0]})          # transpose covers column 1
def I2(L, n):
    lo, hi = L[0], L[-1]; c = hi - n + 1
    if c == 1:  # same row as min: min cell (1,lo) and max cell (1,n) impossible unless equal
        return False
    return exists(L, n, {1: lo, c: n})
if __name__ == "__main__":
    for n in range(2, int(sys.argv[1]) + 1):
        f1 = []; f2 = []; prim = 0
        for L in profiles(n):
            if not primitive(L): continue
            prim += 1
            if not I1(L, n): f1.append(L)
            if not I2(L, n): f2.append(L)
        d = lambda L: tuple(l - (2 * i + 1) for i, l in enumerate(L))
        print("n", n, "primitive", prim, "I1 fail", len(f1), [d(L) for L in f1[:5]], "I2 fail", len(f2), [d(L) for L in f2[:8]], flush=True)
