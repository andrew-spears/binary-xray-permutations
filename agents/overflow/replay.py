"""Minimize the number of incidences outside the square; keep cell IDs."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations


def lower(t):
    return all(sum(t[:i]) >= i*(i-1) for i in range(1, len(t)+1))


def upper(t, m):
    return all(sum(t[-i:]) <= i*(2*m-i-1) for i in range(1, len(t)+1))


def pad(t, m):
    p = m-len(t)
    if not p:
        return ()
    b, r = divmod(m*(m-1)-sum(t)-p*(p-1)//2, p)
    return tuple(b+i+(i >= p-r) for i in range(p))


@cache
def square(t, rows, cols):
    if not t:
        return ()
    for x in rows:
        y = t[0]-x
        if y in cols:
            tail = square(t[1:], rows-{x}, cols-{y})
            if tail is not None:
                return ((x, y),)+tail


def solve(t):
    order = sorted(range(len(t)), key=t.__getitem__)
    a = frozenset(range(len(t)))
    cells = square(tuple(t[i] for i in order), a, a)
    assert cells is not None
    return [edge for _, edge in sorted(zip(order, cells))]


def verify(t, cells):
    assert tuple(map(sum, cells)) == t
    for axis in zip(*cells):
        assert len(set(axis)) == len(t) and min(axis) >= 0
    return sum(v >= len(t) for edge in cells for v in edge)


def orient(cells):
    adj = defaultdict(list)
    for i, (u, v) in enumerate(cells):
        adj[u].append(i)
        adj[v].append(i)
    assert all(len(edges) <= 2 for edges in adj.values())
    out = [None]*len(cells)
    for u in sorted(adj, key=lambda v: len(adj[v])):
        while adj[u]:
            i = adj[u].pop()
            v = sum(cells[i])-u
            adj[v].remove(i)
            out[i] = u, v
            u = v
    return out


def lift(cells, mark, d):
    assert d > 0
    while True:
        nxt = {r: i for i, (r, c) in enumerate(cells)}
        v = cells[mark][1]+d
        tail = []
        while v in nxt and nxt[v] != mark:
            i = nxt[v]
            tail.append(i)
            v = cells[i][1]+d
        for i in tail:
            r, c = cells[i]
            cells[i] = c+d, r-d
        r, c = cells[mark]
        if v not in nxt:
            cells[mark] = r, c+d
            return orient(cells)
        cells[mark] = c+d, r-d
        cells = [(y, x) for x, y in cells]


def run(t):
    m = len(t)
    k = max(i for i in range(m+1) if upper(t[:i], m))
    p = m-k
    s = sum(t)-m*(m-1)
    assert 2*s >= p*(3*p-1)
    fill = pad(t[:k], m)
    if p:
        assert fill[-1] < t[k]
    start = t[:k]+fill
    assert lower(sorted(start)) and sum(start) == m*(m-1)
    assert max(Counter(start).values()) <= 2
    cells = solve(start)
    assert verify(start, cells) == 0
    for i in range(k, m):
        cells = lift(cells, i, t[i]-start[i])
        assert verify(t[:i+1]+start[i+1:], cells) == i+1-k
    return p


def transport(m):
    a = m-3
    t = (1,)+tuple(2*i for i in range(1, a))+(2*m-3, 2*m-2, 2*m-1)
    cells = [(0, 1)]+[(i-1, i+1) for i in range(1, a)]
    cells += [(m-1, m-2), (m-2, m), (m+2, m-3)]
    cells = orient(cells)
    assert verify(t, cells) == 2
    degrees = Counter(v for e in cells for v in e)
    expected = Counter(range(m))+Counter(range(m+1))
    expected.subtract([m-1, m-4])
    expected.update([m+2])
    assert degrees == expected
    assert not upper(t[:-1], m)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    for m in range(4, 101):
        transport(m)
    for m in range(1, 9):
        counts = Counter(run(t) for t in combinations(range(2*m+3), m) if lower(t))
        print(m, sorted(counts.items()))
        square.cache_clear()
