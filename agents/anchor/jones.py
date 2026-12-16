# Independent replay of the four-case induction of JD-Jones-ASES/x-ray-lean (PROOF.md §4, Theorem A):
# every admissible profile with letters d_i = l_i - (2i-1) in [-2, 2] is realized constructively.
# Labels: cell (r, c), 1-based, has label r + c - 1. A realization is a tuple p, p[r-1] = column of row r.
import sys
from anchor import profiles
from closure import cycles_orient, promote, compress, transpose
def labels(p): return sorted(r + c for r, c in enumerate(p))  # r 0-based: r+1+c-1
def letters(L): return [l - (2 * i + 1) for i, l in enumerate(L)]
def slacks(L):
    s, out = 0, []
    for k, l in enumerate(L, 1): s += l; out.append(s - k * k)
    return out
def orient(E, n): p = cycles_orient(E, n)[0]; return tuple(p[r] for r in range(1, n + 1))
def reflect_p(p):
    n = len(p); q = [0] * n
    for r, c in enumerate(p, 1): q[n - r] = n + 1 - c
    return tuple(q)
def extension(p):
    # PROOF.md §3: from p realizing L at order n build a realization of {3, 2n+1} + (L+2) at order n+2.
    n = len(p); nxt = {r: p[r - 1] - 3 for r in range(1, n + 1)}
    for s in (n - 2, n - 1):
        path = [s]
        while path[-1] in nxt: path.append(nxt[path[-1]])
        t = path[-1]
        if t in (-1, 0): break
    I = set(path[:-1]); cells = []
    for r in range(1, n + 1):
        c = p[r - 1]
        cells.append((c - 1, r + 3) if r in I else (r + 2, c))
    cells += [(1 - t, t + 3), (s + 2, 2 * n - s)]
    q = [0] * (n + 2)
    for r, c in cells: q[r - 1] = c
    return tuple(q)
def realize(L):
    n = len(L)
    if n == 1: return (1,)
    sl = slacks(L)
    for k in range(1, n):
        if sl[k - 1] == 0:  # zero cut: diagonal blocks
            A = realize(L[:k]); B = realize(tuple(l - 2 * k for l in L[k:]))
            return A + tuple(c + k for c in B)
    d = letters(L)
    if d[-1] == -1:  # Case 1: promotion
        K = (L[0] - 1,) + L[1:-1]; q = realize(K)
        if q[0] != K[0]: q = transpose(q)
        assert q[0] == K[0]
        return orient(promote(q, n - 1), n)
    if d[0] == 1:  # Case 2: reflect
        R = tuple(sorted(2 * n - l for l in L))
        return reflect_p(realize(R))
    assert d[0] == 2 and d[-1] == -2
    if min(sl[:-1]) >= 2:  # Case 3: extension
        K = tuple(l - 2 for l in L[1:-1]); return extension(realize(K))
    S = (2,) + L[1:-1] + (2 * n - 2,)  # Case 4: compression after a zero cut
    q = realize(S)
    # orient first block to contain (1,2) and last block to contain (n-1,n)
    sl2 = slacks(S); cuts = [k for k in range(1, n) if sl2[k - 1] == 0]
    k1, k2 = cuts[0], cuts[-1]
    q = list(q)
    def tblock(lo, hi):
        sub = [q[r] - lo for r in range(lo, hi)]; t = transpose(tuple(sub))
        for i, r in enumerate(range(lo, hi)): q[r] = t[i] + lo
    if q[0] != 2: tblock(0, k1)
    if q[n - 2] != n: tblock(k2, n)
    q = tuple(q); assert q[0] == 2 and q[n - 2] == n
    return orient(compress(q, n, 2, n - 1), n)
if __name__ == "__main__":
    for n in range(1, int(sys.argv[1]) + 1):
        cnt = 0
        for L in profiles(n):
            if all(-2 <= x <= 2 for x in letters(L)):
                p = realize(L); assert sorted(p) == list(range(1, n + 1)) and tuple(labels(p)) == L, (L, p); cnt += 1
        print("n", n, "profiles with letters in [-2,2]:", cnt, "all realized", flush=True)
