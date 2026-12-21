"""Integer tilts, rectangle witnesses and the one-repeat gap reduction."""
from functools import cache
from itertools import accumulate, combinations, product
from math import comb

from replay import lift, lower, square, upper, verify


def valid(t, h):
    k = len(t)
    return lower(t) and all(sum(t[-i:]) <= i*(2*k+h-i-1)
                            for i in range(1, k+1))


def blocks(t, h):
    e = list(accumulate((s-2*i for i, s in enumerate(t)), initial=0))
    a = 0
    for d in range(h+1):
        b = min(range(len(e)), key=lambda j: (e[j]-d*j, -j))
        assert b >= a
        local = tuple(x-2*a-max(0, d-1) for x in t[a:b])
        assert valid(local, int(d > 0))
        if d:
            assert all(sum(local[:i]) > i*(i-1) for i in range(1, b-a+1))
        yield local
        a = b
    assert a == len(t)


@cache
def core(t, extra):
    n = len(t)
    rows = frozenset(range(n))
    hole = n*n-sum(t)
    cols = frozenset(range(n+extra))
    if extra:
        assert 0 <= hole <= n
        cols -= {hole}
    out = square(t, rows, cols)
    assert out is not None
    return out


def rectangle(parts, axes):
    r = c = 0
    cells = []
    for d, t in enumerate(parts):
        extra = int(d > 0)
        row = d > 0 and axes[d-1]
        for i, j in core(t, extra):
            if row:
                i, j = j, i
            cells.append((r+i, c+j))
        r += len(t)+row
        c += len(t)+extra-row
    assert all(0 <= x < r and 0 <= y < c for x, y in cells)
    assert len({x for x, y in cells}) == len({y for x, y in cells}) == len(cells)
    return cells


def count(k, h):
    return sum(valid(t, h) for t in combinations(range(2*k+h-1), k))


def check_counts():
    for k in range(9):
        totals = []
        for h in range(5):
            n = 0
            for t in combinations(range(2*k+h-1), k):
                if not valid(t, h):
                    continue
                parts = list(blocks(t, h))
                for axes in product((0, 1), repeat=h):
                    cells = rectangle(parts, axes)
                    assert tuple(map(sum, cells)) == t
                n += 1
            if h:
                assert n == sum(comb(2*i, i)//(i+1)*count(k-i, h-1)
                                for i in range(k+1))
            totals.append(n)
        print(k, totals)


def one_repeat(parts):
    n = sum(map(len, parts))+1
    t = tuple(s+sum(map(len, parts[:i]))*2+i
              for i, part in enumerate(parts) for s in part)
    full = t+(n*(n-1)-sum(t),)
    assert lower(sorted(full)) and len(set(full)) >= n-1
    rows = frozenset(range(n))
    cells = square(full, rows, rows)
    assert cells is not None and verify(full, cells) == 0
    return cells[:-1]


def gaps(t):
    m = len(t)
    k = max(i for i in range(m+1) if upper(t[:i], m))
    p = m-k
    parts = list(blocks(t[:k], 2*p))
    cells = list(core(parts[0], 0))
    offset = len(cells)
    for i in range(p):
        pair = parts[2*i+1:2*i+3]
        local = one_repeat(pair)
        cells.extend((x+offset, y+offset) for x, y in local)
        offset += len(local)+1
    assert offset == m and tuple(map(sum, cells)) == t[:k]
    free = [sorted(set(range(m))-{edge[a] for edge in cells}) for a in (0, 1)]
    assert not p or free[0][-1]+free[1][-1] < t[k]
    cells.extend(zip(*free))
    start = tuple(map(sum, cells))
    assert verify(start, cells) == 0
    for i in range(k, m):
        cells = lift(cells, i, t[i]-start[i])
        assert verify(t[:i+1]+start[i+1:], cells) == i+1-k


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    check_counts()
    for m in range(1, 9):
        for t in combinations(range(2*m+3), m):
            if lower(t):
                gaps(t)
        print("gaps", m)
        square.cache_clear()
