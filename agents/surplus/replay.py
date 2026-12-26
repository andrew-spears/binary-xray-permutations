"""Guarded surplus induction and the radius-one components."""

import sys
from collections import Counter
from functools import lru_cache
from itertools import accumulate


def margins(m, x, y):
    return sorted([*range(m), x]), sorted([*range(m), y])


def slack(t, x, y):
    a, b = margins(len(t)-1, x, y)
    return list(accumulate(s-r-c for s, r, c in zip(t, a, b)))


def orient(g, x, y):
    # First walk goes x to y, then all remaining walks close.
    assert x < y
    out = [None]*len(g)
    for start in [x]+[a for a, b in g]:
        v = start
        for _ in range(len(g)+1):
            i = next((i for i, e in enumerate(g) if not out[i] and v in e), None)
            if i is None:
                break
            w = sum(g[i])-v
            out[i] = (v, w)
            v = w
    return tuple(out)


def check(t, x, y, g):
    m = len(t)-1
    assert tuple(map(sum, g)) == t
    a, b = margins(m, x, y)
    assert tuple(map(sorted, zip(*orient(g, x, y)))) == (a, b)
    if x == -1 and y == m:
        p = [(r+1, c) for r, c in orient(g, x, y)]
        assert tuple(map(sorted, zip(*p))) == (b, b)
        assert tuple(map(sum, p)) == tuple(s+1 for s in t)
    return g


def near(g, x, y, radius=1):
    a, b = margins(len(g)-1, x, y)
    left = Counter(a+b)
    out = []

    def step():
        if len(out) == len(g):
            yield tuple(out)
            return
        u, v = g[len(out)]
        for d in range(-radius, min(radius, (v-u)//2)+1):
            r, c = u+d, v-d
            if not left[r] or left[c] <= (r == c):
                continue
            left[r] -= 1
            left[c] -= 1
            out.append((r, c))
            yield from step()
            out.pop()
            left[r] += 1
            left[c] += 1

    yield from step()


def shift(g, d):
    return tuple((r+d, c+d) for r, c in g)


def flip(g, m):
    return tuple((m-1-c, m-1-r) for r, c in reversed(g))


@lru_cache(maxsize=50000)
def solve(t, x, y):
    m = len(t)-1
    h = slack(t, x, y)
    assert -1 <= x < y <= m and t[0] >= x and t[-1] <= m-1+y
    assert min(h) == h[-1] == 0
    if m == 1:
        g = next(near(tuple((s//2, s-s//2) for s in t), x, y, 2))
    elif t[0] == x:
        u = tuple(s-2 for s in t[1:])
        g = (tuple(sorted((0, x))),)+shift(solve(u, -1, y-1), 1)
    elif t[-1] == m-1+y:
        u = tuple(2*m-2-s for s in reversed(t))
        g = flip(solve(u, m-1-y, m-1-x), m)
    elif 0 in h[:-1]:
        k = h.index(0)+1
        u = tuple(s-2*k for s in t[k:])
        g = solve(t[:k], x, k-1)+shift(solve(u, -1, y-k), k)
    else:
        w = solve(t, x+1, y-1)
        g = next(near(w, x, y), None)
        if g is None:
            assert 0 <= x and y < m
            g = next(near(w, x, y, 2))
    return check(t, x, y, g)


def targets(m, x, y):
    a, b = margins(m, x, y)
    bounds = list(accumulate(u+v for u, v in zip(a, b)))

    def gen(t, total, lo):
        k = len(t)
        if k == m+1:
            assert total == bounds[-1]
            yield t
            return
        r = m+1-k
        hi = min(m+y-r, (bounds[-1]-total-r*(r-1)//2)//r)
        for s in range(max(lo, bounds[k]-total), hi+1):
            yield from gen(t+(s,), total+s, s+1)

    return gen((), 0, x)


def trap():
    start = tuple(sorted(((0, 3), (0, 8), (1, 9), (1, 11), (2, 3),
                          (2, 12), (3, 4), (4, 12), (5, 6), (5, 13),
                          (6, 7), (7, 13), (8, 9), (9, 10), (10, 11)), key=sum))
    t = tuple(map(sum, start))
    assert all(a < b for a, b in zip(t, t[1:]))
    assert t[0] == 3 and t[-1] == 21
    for x in range(-1, 4):
        h = slack(t, x, 12-x)
        assert min(h[:-1]) > 0 == h[-1]
    small = shift(start[1:], -1)
    u = tuple(s-2 for s in t[1:])
    assert min(slack(u, -1, 8)) == 0 and u[0] >= -1 and u[-1] <= 20
    check(u, -1, 8, small)
    assert orbit(start, 3) == {-1: 4, 2: 1, 3: 3}
    check(t, -1, 13, next(near(start, -1, 13)))
    w = next(near(start, 2, 10))
    escape(t, w)

    other = tuple(sorted(((0, 8), (0, 10), (1, 2), (1, 4), (2, 5),
                          (2, 12), (3, 6), (3, 13), (4, 7), (5, 13),
                          (6, 7), (8, 9), (9, 10), (10, 11), (11, 12)), key=sum))
    assert orbit(other, 2) == {2: 6}
    escape(tuple(map(sum, other)), other)
    print("both traps, radius-two escapes, ordinary permutations checked")


def orbit(start, x):
    t = tuple(map(sum, start))
    assert all(a < b for a, b in zip(t, t[1:]))
    hi = min(5, t[0], 25-t[-1])
    assert x == hi
    q = [(x, start)]
    for i, g in q:
        check(t, i, 12-i, g)
        for j in range(-1, hi+1):
            for w in near(g, j, 12-j):
                if (j, w) not in q:
                    q.append((j, w))
    return dict(Counter(i for i, g in q))


def escape(t, w):
    z = next(near(w, 1, 11, 2))
    for i in (1, 0, -1):
        if i < 1:
            z = next(near(z, i, 12-i))
        check(t, i, 12-i, z)


def descend(g, x, y):
    q = [g]
    for w in q:
        if next(near(w, x-1, y+1), None) or next(near(w, -1, x+y+1), None):
            return True
        for z in near(w, x, y):
            if z not in q:
                q.append(z)
    return False


def classify():
    counts = Counter()
    trapped = set()
    for line in sys.stdin:
        m, x, y, *ends = map(int, line.split())
        g = tuple(sorted((tuple(sorted(e)) for e in zip(ends[::2], ends[1::2])), key=sum))
        t = tuple(map(sum, g))
        assert len(t) == m+1 == len(set(t)) and x <= t[0] and t[-1] <= m-1+y
        check(t, x, y, g)
        counts[m] += 1
        if not descend(g, x, y):
            assert (m, x, y) == (14, 2, 10)
            assert min(slack(t, x, y)[:-1]) > 0
            assert (0, x) not in g and (y, m-1) not in g
            trapped.add(g)
    assert dict(counts) == {11: 3, 12: 5, 13: 34, 14: 212}
    assert len(trapped) == 6
    assert len({tuple(map(sum, w)) for w in trapped}) == 1
    assert orbit(next(iter(trapped)), 2) == {2: 6}
    assert all(v in trapped for w in trapped for v in near(w, 2, 10))
    print("six trapped, none anchored or split")


if __name__ == "__main__":
    assert __debug__
    trap()
    if sys.argv[1:] == ["classify"]:
        classify()
        sys.exit()
    for m in range(1, 10):
        count = 0
        for x in range(-1, m):
            for y in range(x+1, m+1):
                for t in targets(m, x, y):
                    solve(t, x, y)
                    count += 1
        print(m, count, flush=True)
