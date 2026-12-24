"""Sparse loop reduction, zero-based sums. Run from the repository root."""
from collections import Counter, defaultdict
from itertools import accumulate
from pathlib import Path
import sys

from lift import solve, targets

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agents.lift.construct import orient


def check(t, cells, rows, cols):
    assert list(map(sum, cells)) == list(t)
    assert sorted(r for r, _ in cells) == sorted(rows)
    assert sorted(c for _, c in cells) == sorted(cols)


def partial(t, extend):
    """Lower to a square, then restore the individual labels by shifted paths."""
    n = len(t)
    d = list(t)
    marks = []
    while sum(d) > n*(n-1):
        slack = list(accumulate((s-2*i for i, s in enumerate(d)), initial=0))
        assert min(slack) == 0
        j = max(i for i, s in enumerate(slack) if not s)
        marks.append(j)
        d[j] -= 1
    axis = frozenset(range(n))
    edges = list(solve(axis, axis, tuple(d)))
    check(d, edges, axis, axis)
    if extend:
        edges.append((n, n))
        d.append(2*n)
        marks.append(n)
        t += (2*n+1,)
        n += 1
    for j in reversed(marks):
        while True:
            row = {r: i for i, (r, c) in enumerate(edges)}
            r, c = edges[j]
            v = c+1
            while v in row and row[v] != j:
                i = row[v]
                a, b = edges[i]
                edges[i] = (b+1, a-1)
                v = b+1
            if v not in row:
                edges[j] = (r, c+1)
                break
            edges[j] = (c+1, r-1)
            edges = [(y, x) for x, y in edges]
        d[j] += 1
        adj = defaultdict(list)
        for i, (x, y) in enumerate(edges):
            adj[x].append(i)
            adj[y].append(i)
        for x in sorted(adj, key=lambda v: len(adj[v])):
            while adj[x]:
                i = adj[x].pop()
                y = sum(edges[i])-x
                adj[y].remove(i)
                edges[i] = x, y
                x = y
        assert list(map(sum, edges)) == d
        assert all(min(a) >= 0 and len(set(a)) == n for a in zip(*edges))
    assert tuple(d) == t
    return edges


def pad(high, h, L, K, M):
    assert len(high) == 2*K and sum(high) == K*(2*L-K-1)+h
    a, b = L-K, L-K+2
    for x in a, b:
        high.remove(x)
        high.remove(x)
    edges = [(0, a), (0, b), (a, b)]
    even, odd = ([x for x in high if x % 2 == b] for b in range(2))
    low = set()
    used = set()
    for group in odd, even:
        a = len(group)//2
        assert len(group) == 2*a and a >= 2
        for x, y in zip(group[:a], group[a:]):
            assert x != y
            u = next(i for i in range(L-1-M-10*K+1-x%2, L-1-M, 2)
                     if i not in low and x+i not in used and y+i not in used)
            low.add(u)
            edges.extend([(u, x), (u, y)])
            used.update([u+x, u+y])
    edges.extend((i, i) for i in range(1, L-K) if i not in low)
    assert len(edges) == L
    return sorted(edges, key=sum)


def embed(t, h):
    m = len(t)
    rev = partial(tuple(2*m-1-s for s in reversed(t)), h % 2)
    if h % 2:
        m, h, t = m+1, h+1, (0,) + tuple(s+2 for s in t)
    K = h+8
    M = 40*K*K
    L = 4*M+1
    H = L-1+h
    n = L+m
    tail = [(n-1-r, n-1-c) for r, c in reversed(rev)]
    spare = Counter({i: 2 for i in range(n)})
    spare.subtract(x for e in tail for x in e)
    assert min(spare.values()) >= 0
    high = [x for x in spare.elements() if x >= L-K]
    edges = pad(high, h, L, K, M) + tail
    sums = list(map(sum, edges))
    assert sums == sorted(set(sums))
    assert sums[L:] == [2*L-1+s for s in t]
    cells = orient(edges)
    check(sums, cells, range(n), range(n))
    assert cells[sums.index(H)] == (H//2, H//2)
    p = dict(cells)
    assert {p[0], p[p[0]]} == {L-K, L-K+2} and p[p[p[0]]] == 0
    assert all(p[i] == i for i in range(1, L-1-M-10*K))
    sums.remove(H)
    base = [2*i+1+(i >= H) for i in range(n-1)]
    slack = list(accumulate(x-y for x, y in zip(sums, base)))
    assert min(slack) == slack[-1] == slack[L-2] == 0


def extract(t, h, p):
    """Independent small pinned examples, including the forced split."""
    m = len(t)
    n = len(p)
    L = n-m
    H = L-1+h
    sums = sorted(i+j for i, j in enumerate(p))
    assert sorted(p) == list(range(n)) and p[H//2]*2 == H
    assert len(set(sums)) == n and sums[L:] == [2*L-1+s for s in t]
    sums.remove(H)
    axis = frozenset(range(n))
    edges = list(solve(axis-{0}, axis-{H}, tuple(sums)))
    check(sums+[H], edges+[(0, H)], axis, axis)
    out = [(x-L, y-L+1) for x, y in edges[L-1:]]
    check(t, out, range(m), set(range(m+1))-{h})


if __name__ == '__main__':
    for m in range(2, 8):
        count = 0
        for h in range(1, m):
            for t in targets([2*i+(i >= h) for i in range(m)]):
                embed(t, h)
                count += 1
        print(m, count)
    extract((1, 3, 4), 1, (1, 4, 2, 0, 6, 3, 5))
    extract((1, 2, 4), 2, (1, 5, 2, 0, 3, 4))
