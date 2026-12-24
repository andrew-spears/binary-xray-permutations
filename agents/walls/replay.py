"""Check the price certificate and the explicit labelled escape."""
from collections import Counter


def check(g, t):
    assert Counter(x for e in g for x in e) == {x: 2 for x in range(len(g))}
    adj = [[] for _ in g]
    for i, (x, y) in enumerate(g):
        adj[x].append(i)
        adj[y].append(i)
    cells = [None]*len(g)
    for x in range(len(g)):
        while (i := next((j for j in adj[x] if cells[j] is None), None)) is not None:
            y = sum(g[i])-x
            cells[i] = x, y
            x = y
    assert sorted(x for x, y in cells) == sorted(y for x, y in cells) == list(range(len(g)))
    assert [x+y for x, y in cells] == t
    assert len(set(t)) == len(t)
    slack = 0
    for i, s in enumerate(sorted(t)):
        slack += s-2*i
        assert slack > 0 if i+1 < len(g) else slack == 0


def replay(r):
    k, D = 4*r+2, 12*r+10
    A = [r+i*D for i in range(k+1)]
    R = [A[i]+2*r+1+2*i for i in range(k)]
    N = A[k]
    g = []
    layers = [-r, 1, 0] + [d for d in range(1-r, r+1) if d not in (0, 1)]
    pairs = [(1, 2), (k-2, k-1), (0, 3)] + [(s, s+1) for s in range(4, k-2, 2)]
    assert len(layers) == len(pairs)
    for d, shifts in zip(layers, pairs):
        for s in shifts:
            for i in range(k):
                j = (i+s) % k
                if j == d == 0:
                    j = k
                g.append([R[i]-d, A[j]+d])
    used = {x for e in g for x in e}
    g.extend([x, x] for x in range(N+1) if x not in used)
    assert len(g) == N+1
    t = list(map(sum, g))
    check(g, t)
    plus, minus = t.index(min(t)), t.index(max(t))
    assert g[plus] == [r, r] and g[minus] == [N-1, N-1]
    t[plus] += 1
    t[minus] -= 1

    f = [0]*(N+1)
    for a, b in zip(A, R):
        for x in range(a, b):
            f[x+1] = 1
    for x in range(N):
        f[x+1] += f[x]
    for i, (x, y) in enumerate(g):
        costs = []
        for u in range(max(0, x-r), min(N, x+r)+1):
            v = t[i]-u
            if 0 <= v <= N and abs(y-v) <= r:
                costs.append(f[u]+f[v]-f[x]-f[y])
        assert min(costs) == int(i == plus)

    h = [e[:] for e in g]
    loops = {x: i for i, (x, y) in enumerate(g) if x == y}
    p = g.index([R[1]-1, r+1])
    q = g.index([R[-1]+r, A[1]-r])
    z = (sum(g[p])-1)//2
    h[plus][0], h[p][1] = r+1, r
    path = ([loops[x] for x in range(N-1, R[-1]+r, -1)] + [q]
            + [loops[x] for x in range(A[1]-r-1, z-1, -1)])
    for i, j in zip(path, path[1:]):
        assert h[i][1] == h[j][0]+1
        h[i][1] -= 1
        h[j][0] += 1
    h[p], h[loops[z]] = h[loops[z]], h[p]
    check(h, t)
    radius = max(abs(a-b) for e, w in zip(g, h) for a, b in zip(sorted(e), sorted(w)))
    assert radius == z-r
    print(r, len(g), radius)


for r in (1, 2, 3, 4, 5, 10, 20, 40):
    replay(r)
