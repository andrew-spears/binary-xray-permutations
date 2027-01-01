"""Exhaust local pieces; assemble and check labelled global witnesses."""

import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'surplus'))
from replay import check, flip, margins, shift, slack


CAP = (1, 2, 3, 4)
PIECE = (2, 3, 6, 8, 9, 12, 13, 15, 16, 19, 20, 22, 25, 26)


def solutions(t, pool):
    if not t:
        assert not pool
        yield ()
        return
    for a in sorted(set(pool)):
        b = t[0] - a
        rest = pool.copy()
        rest.remove(a)
        if b >= a and b in rest:
            rest.remove(b)
            for tail in solutions(t[1:], rest):
                yield ((a, b),) + tail


def length(g):
    return sum(b-a for a, b in g)


def radius(g, h):
    assert tuple(map(sum, g)) == tuple(map(sum, h))
    return max(abs(a-c) for (a, b), (c, d) in zip(g, h))


def table(t, pool, variants, start, finish, linked):
    inner = list(solutions(t, pool))
    assert max(map(length, inner)) == start
    best = [g for g in inner if length(g) == start]
    rows = []
    for p, score in zip(variants, linked, strict=True):
        outer = list(solutions(t, p))
        assert max(map(length, outer)) == finish
        close = [(g, h) for g in best for h in outer if radius(g, h) <= 1]
        assert max(length(h) for g, h in close) == score
        jump = next((g, h) for g in best for h in outer
                    if length(h) == finish and radius(g, h) <= 2)
        rows.append((next((g, h) for g, h in close if length(h) == score), jump))
    return rows


def trail(g, h, x, y):
    arcs = {}
    for i, ((a, b), (c, d)) in enumerate(zip(g, h, strict=True)):
        if a != c:
            u, v = (a, b) if a > c else (b, a)
            assert sorted((u-1, v+1)) == [c, d]
            arcs.setdefault(u, []).append((v+1, i))
    parent = {x: None}
    queue = [x]
    for u in queue:
        for v, i in arcs.get(u, []):
            if v not in parent:
                parent[v] = u, i
                queue.append(v)
    v = y+1
    ids = set()
    while v != x:
        v, i = parent[v]
        assert i not in ids
        ids.add(i)
    return tuple(h[i] if i in ids else e for i, e in enumerate(g))


def bound(t, x, y):
    slots = sorted(sum(margins(len(t)-1, x, y), []))
    w = [0]
    for j in range(1, len(t)+1):
        w.append(max(w[i]+sum(slots[:i+j])-sum(t[:i]) for i in range(j)))
    return sum(t)-2*w[-1]


def strict_example():
    t = (1, 2, 4, 6, 7, 9, 12, 13, 14, 18, 19, 20, 23, 25, 26, 28, 30, 31)
    assert min(slack(t, 1, 15)[:-1]) > 0
    pools = [sum(margins(17, x, 16-x), []) for x in (1, 0)]
    best = []
    for x, p, top in zip((1, 0), pools, (52, 60)):
        assert bound(t, x, 16-x) == top
        best.append([check(t, x, 16-x, g) for g in solutions(t, p) if length(g) == top])
    assert list(map(len, best)) == [4, 9]
    for g in best[0]:
        assert all(radius(g, h) > 1 for h in best[1])
        h = next(h for h in solutions(t, pools[1]) if radius(g, h) == 1)
        check(t, 0, 16, trail(g, h, 1, 15))
    table(t, pools[0], pools[1:], 52, 60, [58])
    print('strict: 52 -> 58 (maximum 60)')


def family():
    caps = table(CAP, [0, 0, 1, 1, 1, 2, 2, 3],
                 [[0, 0, 0, 1, 1, 2, 3, 3], [0, 0, 0, 1, 1, 2, 2, 4]], 6, 8, [8, 8])
    pool = [0] + list(range(1, 14))*2 + [14]
    variants = []
    for e, f in product(range(2), repeat=2):
        p = sorted(pool)
        p[e] -= 1
        p[-2+f] += 1
        variants.append(p)
    pieces = table(PIECE, pool, variants, 38, 48, [46, 46, 48, 46])
    for k in range(1, 13):
        m = 7+14*k
        t = (CAP + tuple(s+6+28*j for j in range(k) for s in PIECE)
             + tuple(2*m-2-s for s in reversed(CAP)))
        assert len(set(t)) == m+1 and t == tuple(sorted(t))
        assert t[0] == 1 and t[-1] == 2*m-3
        assert min(slack(t, 1, m-2)) == 0 and max(slack(t, 1, m-2)) == 4
        assert bound(t, 1, m-2) == 12+38*k and bound(t, 0, m-1) == 16+48*k
        for jump in (0, 1):
            ports = [(1-j) % 2 for j in range(k+1)]
            g, h = caps[ports[0]][jump]
            for j, (e, f) in enumerate(zip(ports, ports[1:])):
                a, b = pieces[2*e+f][jump]
                g += shift(a, 3+14*j)
                h += shift(b, 3+14*j)
            a, b = caps[1-ports[-1]][jump]
            g += flip(a, m)
            h += flip(b, m)
            check(t, 1, m-2, g)
            check(t, 0, m-1, h)
            assert length(g) == 12+38*k and radius(g, h) <= 1+jump
            assert length(h) == 16+48*k-(0 if jump else 2*(k//2))
            if not jump:
                r = check(t, 0, m-1, trail(g, h, 1, m-2))
                assert length(r) == length(h)
    print('caps and piece verified; assembled k=1..12')


if __name__ == '__main__':
    assert __debug__
    strict_example()
    family()
