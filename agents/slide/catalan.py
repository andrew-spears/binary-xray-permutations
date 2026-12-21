"""Enumerate lists, not placements. Check both counting bijections."""
from itertools import accumulate, combinations_with_replacement
from math import comb

from lift import targets


def excess(w):
    return tuple(accumulate((x-i for i, x in enumerate(w)), initial=0))


def sides(m, s):
    for h in range(1, m+1):
        base = [2*i+(i >= h) for i in range(m)]
        base[-1] += s
        for t in targets(base):
            w = tuple(x-i for i, x in enumerate(t))
            e = excess(w)
            if all(e[i] >= i-h+s for i in range(h, m+1)):
                assert e[m] == m-h+s
                yield h, w


def last_min(e):
    return max(i for i, v in enumerate(e) if v == min(e))


def split(w):
    e = excess(w)
    p = last_min(e)
    q = last_min(tuple(v-i for i, v in enumerate(e)))
    assert p <= q
    return (w[:p]+tuple(x-(q-p)-1 for x in w[q:]),
            tuple(x-p for x in w[p:q]))


def join(u, mid):
    p = last_min(excess(u))
    return (u[:p]+tuple(x+p for x in mid)
            +tuple(x+len(mid)+1 for x in u[p:]))


def raise_slack(m, s, h, w):
    if h < m:
        return h+1, w
    a = max(i for i, v in enumerate(excess(w)) if v < s)
    return a+1, w[:a]+tuple(x+1 for x in w[a:])


def scores(n):
    for w in combinations_with_replacement(range(n), n):
        e = excess(w)
        if e[-1] == min(e) == 0:
            yield w


def check(m, families):
    one = {w for h, w in sides(m, 1)}
    assert len(one) == comb(2*m, m)//(m+1)
    families.append(one)
    pairs = set()
    for w in combinations_with_replacement(range(1, m+1), m):
        u, v = split(w)
        assert join(u, v) == w
        pairs.add((u, v))
    assert pairs == {(u, v) for r in range(m+1) for v in families[m-r]
                     for u in combinations_with_replacement(range(1, r), r)}
    current = {(m+1-excess(w)[-1], w) for w in one}
    counts = [len(one)]
    for s in range(1, 8):
        image = {raise_slack(m, s, *p) for p in current}
        assert len(image) == len(current)
        current = set(sides(m, s+1))
        assert image <= current
        missing = current-image
        assert missing == {(h, w) for h, w in current if h > 1
                           and excess(w)[h-1] < s and w[h-2] == w[h-1]}
        if s < 4:
            assert not missing
        if s == 4:
            extra = {(2, (3, 3)+tuple(x+3 for x in u))
                     for u in scores(m-2)} if m >= 2 else set()
            assert missing == extra
        counts.append(len(current))
    assert {w for h, w in sides(m, 1) if h == m} == {
        (u[0]+1,)+u[1:] for u in scores(m) if m == 1 or u[0] < u[1]}
    print(m, *counts)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    families = [{()}]
    for m in range(1, 11):
        check(m, families)
