"""Anchored ordinary-family starts, local price certificate and five-label escape."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "surplus"))
from replay import margins, near, slack


def check(t, x, y, edges):
    m = len(t)-1
    assert tuple(map(sum, edges)) == t
    adj = [[] for _ in range(m+2)]
    for i, (a, b) in enumerate(edges):
        assert -1 <= a <= b <= m
        adj[a+1].append(i)
        adj[b+1].append(i)
    cells = [None]*len(edges)
    for v in [x, *range(-1, m+1)]:
        while adj[v+1]:
            i = adj[v+1].pop()
            if cells[i] is None:
                cells[i] = v, t[i]-v
                v = t[i]-v
    rows, cols = zip(*cells)
    assert (sorted(rows), sorted(cols)) == margins(m, x, y)
    if x == -1 and y == m:
        assert sorted(r+1 for r in rows) == sorted(cols) == list(range(m+1))
        assert tuple(a+1+b for a, b in cells) == tuple(s+1 for s in t)


def wall(r):
    assert r >= 3 and r % 2
    k, D = 4*r+4, 100*r
    A = [i*D for i in range(k+1)]
    A[2] = D+8*r+2
    B = A[k]
    N, x, y = B+r, 4*r, B-3*r
    R = [4*r+1, D+2*r+1] + [i*D+40*r+2*i+1 for i in range(2, k-1)] + [B-4*r-1]
    z = D+4*r+1
    assert x+y == N and R[-1]+N+1 == B+y
    assert all(A[i]+2*r < R[i] < A[i+1]-2*r for i in range(k))
    g = [(0, x), (y, B)]
    shifts = [1, 3] + [s for s in range(2*r+2) if s not in (1, 3)]
    shifts += list(range(2*r+4, k))
    layers = [0] + list(range(-r, 0)) + list(range(1, r+1))
    for h, d in enumerate(layers):
        for s in shifts[2*h:2*h+2]:
            for i in range(k):
                j = (i+s) % k
                if d <= 0 and j == 0 and not (d == 0 and s == 1):
                    j = k
                if d > 0 and j == 1:
                    j = k
                g.append(tuple(sorted((R[i]-d, A[j]+d))))
    C = 3*D+6*r+1
    for v in range(r+1, 3*r+1):
        g.extend(((v, v+C), (v, v+2*C), (v+C, v+2*C)))
    used = {v for e in g[2:] for v in e}
    g.extend((v, v) for v in range(N+1) if v not in used)
    g.sort(key=sum)
    t = tuple(map(sum, g))
    assert len(t) == N+2 == len(set(t)) and t[0] == x and t[-1] <= N+y
    assert min(slack(t, x, y)) == 0
    check(t, x, y, g)
    check(tuple(s-2 for s in t[1:]), -1, y-1, tuple((a-1, b-1) for a, b in g[1:]))

    price = [0]*(N+2)
    for a, b in zip(A, R):
        for i in range(a+1, b+1):
            price[i] = 1
    for i in range(B+1, N+2):
        price[i] = 1
    for i in range(1, N+2):
        price[i] += price[i-1]

    def cost(a, b):
        return price[max(0, a)] + price[b]

    for a, b in g:
        for d in range(max(-r-1, -1-a, b-N-1), min(r+1, (b-a)//2)+1):
            assert cost(a+d, b-d) >= cost(a, b)
    for h in range(1, x+2):
        assert cost(x-h, y+h) < cost(x, y)

    changes = {(0, x): (-1, R[0]), (y, B): (R[-1], N+1),
               (R[0], D): (0, z), (A[2], R[-1]): (z, B),
               (z, z): (D, A[2])}
    assert changes.keys() <= set(g)
    out = [changes.get(e, e) for e in g]
    assert max(abs(a-c) for (a, b), (c, d) in zip(g, out)) == 4*r+1
    check(t, -1, N+1, out)
    print("price and jump", r, len(t))
    return g, x, y, B


def small():
    g = ((0, 1), (1, 2), (0, 4), (2, 3), (1, 6), (4, 4), (3, 6), (5, 5))
    t = tuple(map(sum, g))
    check(t, 1, 4, g)
    assert max(slack(t, 1, 4)) == 3
    assert not list(near(g, 0, 5))
    w = next(near(g, 0, 5, 2))
    check(t, 0, 5, w)
    check(t, -1, 6, next(near(w, -1, 6)))


if __name__ == "__main__":
    small()
    for r in range(3, 16, 2):
        wall(r)
