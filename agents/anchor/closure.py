# Does the anchor property propagate through Jones' constructions?
# I2(p): min-label cell (1, l_1) and max-label cell (l_n-n+1, n) both present, or both transposed.
# For each primitive L (n <= N), pick the case:
#   z = 1 (last letter -1): promotion from K = (l_1-1, l_2..l_{n-1}), input needs min cell in row 1;
#   a = 1, z >= 2: reflect;   a, z >= 2: compression from S = (l_1-1, l_2..l_{n-1}, l_n+1), input needs I2.
# For every input realization satisfying its hypothesis, build the output graph and ask whether some
# orientation of its cycles has I2. Report per-L: all inputs good / some / none.
import sys
from anchor import profiles, primitive, realizations
def letters(L): return tuple(l - (2 * i + 1) for i, l in enumerate(L))
def cycles_orient(edges, n):
    # edges: list of (u,v) undirected on [1..n], 2-regular. Return list of all permutations (dict r->c).
    adj = {v: [] for v in range(1, n + 1)}
    for i, (u, v) in enumerate(edges):
        adj[u].append((i, v)); adj[v].append((i, u))
    seen = set(); cyc = []
    for i0 in range(len(edges)):
        if i0 in seen: continue
        u, v = edges[i0]; arcs = [(u, v)]; seen.add(i0); cur = v
        while cur != u:
            nxt = [(j, w) for j, w in adj[cur] if j not in seen][0]
            seen.add(nxt[0]); arcs.append((cur, nxt[1])); cur = nxt[1]
        cyc.append(arcs)
    outs = []
    for mask in range(1 << len(cyc)):
        p = {}
        for k, arcs in enumerate(cyc):
            for (x, y) in arcs:
                if mask >> k & 1: p[y] = x
                else: p[x] = y
        outs.append(p)
    return outs
def I2p(p, L, n):
    lo, hi = L[0], L[-1]; c = hi - n + 1
    return (p.get(1) == lo and p.get(c) == n) or (p.get(lo) == 1 and p.get(n) == c)
def promote(q, m):
    # q: tuple, q[r-1] = col of row r, with q[0] = b. Output edges on [m+1].
    b = q[0]
    E = [(r - 1, q[r - 1] + 1) for r in range(2, m + 1)] + [(1, b + 1), (m, m + 1)]
    return E
def compress(q, n, b, c):
    # q realizes S on [n] with cells (1,b) and (c,n). Output edges on [n].
    E = [(r - 1, q[r - 1] + 1) for r in range(1, n + 1) if r not in (1, c)] + [(1, b + 1), (c - 1, n)]
    return E
def transpose(q):
    t = [0] * len(q)
    for r, c in enumerate(q, 1): t[c - 1] = r
    return tuple(t)
def run(N):
    for n in range(3, N + 1):
        st = {}; bad = []
        for L in profiles(n):
            if not primitive(L): continue
            d = letters(L); a, z = d[0], -d[-1]
            Lr = L
            refl = False
            if z >= 2 and a == 1:
                Lr = tuple(sorted(2 * n - l for l in L)); refl = True
                d = letters(Lr); a, z = d[0], -d[-1]
            if z == 1:
                K = (Lr[0] - 1,) + Lr[1:-1]; m = n - 1
                ins = []
                for q in realizations(K, m):
                    if q[0] == K[0]: ins.append(q)
                    else:
                        t = transpose(q)
                        if t[0] == K[0]: ins.append(t)
                kind = "promote"; build = lambda q: promote(q, m)
            else:
                S = (Lr[0] - 1,) + Lr[1:-1] + (Lr[-1] + 1,)
                b, c = S[0], S[-1] - n + 1
                ins = []
                for q in realizations(S, n):
                    for t in (q, transpose(q)):
                        if t[0] == b and t[c - 1] == n: ins.append(t); break
                kind = "compress"; build = lambda q: compress(q, n, b, c)
            if not ins:
                res = "noinput"
            else:
                good = 0
                for q in ins:
                    E = build(q)
                    if any(I2p(p, Lr, n) for p in cycles_orient(E, n)): good += 1
                res = "all" if good == len(ins) else ("some" if good else "none")
            key = (kind, res); st[key] = st.get(key, 0) + 1
            if res != "all": bad.append((letters(L), kind, res))
        print("n", n, st, flush=True)
        for x in bad[:6]: print("   ", x)
if __name__ == "__main__": run(int(sys.argv[1]))
