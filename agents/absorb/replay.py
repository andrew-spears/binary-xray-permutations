"""Replay dense absorption, including the smaller-square reductions."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate, combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'firing'))
from fire import check, orient, reverse, spread, walk


def unused(g, n):
    free = Counter({i: 2 for i in range(n)})
    free.subtract(x for e in g for x in e)
    assert min(free.values(), default=0) >= 0
    return sorted(free.elements())


def direct(g):
    free = unused(g, 1+max((max(e) for e in g), default=-1))
    return orient(g+list(zip(free[::2], free[1::2])))[:len(g)]


def flip(g, n):
    return [(n-1-x, n-1-y) for x, y in reversed(g)]


@lru_cache(None)
def smaller(t):
    """Only the induction calls, not the board being constructed."""
    n = len(t)
    assert sum(t) == n*(n-1) and all(x < y for x, y in zip(t, t[1:]))
    assert min(accumulate(x-2*i for i, x in enumerate(t)), default=0) >= 0

    def search(i, a, b):
        if i == n:
            return []
        for x in a:
            y = t[i]-x
            if y in b:
                tail = search(i+1, a-{x}, b-{y})
                if tail is not None:
                    return [(x, y)]+tail

    return check(search(0, set(range(n)), set(range(n))), t)


def partial(t):
    a = list(t)
    undo = []
    while sum(a) > len(a)*(len(a)-1):
        h = list(accumulate((x-2*i for i, x in enumerate(a)), initial=0))
        j = max(i for i, x in enumerate(h) if x == 0)
        a[j] -= 1
        undo.append(j)
    g = smaller(tuple(a)).copy()
    for j in reversed(undo):
        while True:
            p = walk(g, g[j][0], 1)
            if g[p[-1]][1]+1 != g[j][0]:
                break
            reverse(g, p)
            g = [(y, x) for x, y in g]
        reverse(g, p[1:])
        g[j] = g[j][0], g[j][1]+1
        g = direct(g)
        a[j] += 1
        assert list(map(sum, g)) == a
    assert a == list(t)
    return g


def greedy(g, x):
    used = Counter(y for e in g for y in e)
    for j in range(len(g)+1):
        a = x//2-j
        b = x-a
        assert a >= 0
        if used[a]+(a == b) < 2 and used[b] < 2:
            return g+[(a, b)]
    raise AssertionError("no pair")


def side(t):
    p = max((i+1 for i, x in enumerate(t) if x < 2*i), default=0)
    g = partial(t[:p])
    for x in t[p:]:
        g = greedy(g, x)
    assert all(2*max(e) <= t[-1]+2*len(t)-1 for e in g)
    return g


def outside(t, n):
    k = len(t)
    assert n >= 3*k-1
    for i, x in enumerate(t):
        if 2*k-2 <= x <= 2*n-2*k:
            g = greedy(outside(t[:i]+t[i+1:], n), x)
            g.insert(i, g.pop())
            return g
    j = sum(x < 2*k-2 for x in t)
    return side(t[:j])+flip(side([2*n-2-x for x in reversed(t[j:])]), n)


def shallow(t, n):
    k = len(t)
    r = n-k
    g = partial([2*n-2-x for x in reversed(t)])
    for x in range(k-(r+1)//2):
        if x not in {a for a, b in g}:
            g = [(b, a) for a, b in g]
        if x not in {b for a, b in g}:
            reverse(g, walk(g, x+1, 1))
    assert all(x < n for e in g for x in e)
    assert all(len({e[i] for e in g}) == k for i in (0, 1))
    return flip(g, n)


def seed(free):
    r = len(free)//2
    return sorted(zip(free[:r], reversed(free)), key=sum)


def absorb(t, ids, small_slack):
    n, r = len(t), len(ids)
    rest = [i for i in range(n) if i not in ids]
    u = [t[i] for i in rest]
    g = (shallow if small_slack else outside)(u, n)
    free = unused(g, n)
    assert max(free) < r+(r+1)//2
    block = seed(free)
    assert sum(block[-1])-sum(block[0]) <= (r+1)//2
    h = spread(orient(block+g), range(r), [t[i] for i in ids])
    board = [None]*n
    for i, e in zip(list(ids)+rest, h):
        board[i] = e
    check(board, t)


def targets(n, t=(), s=0):
    k = len(t)
    if k == n:
        if s == 0:
            yield t
        return
    for x in range(max(2*k-s, t[-1]+1 if t else 0), n+k-s//(n-k)):
        yield from targets(n, t+(x,), s+x-2*k)


def examples():
    for n in range(2, 11):
        counts = [0, 0]
        for t in targets(n):
            for r in range(1, n):
                for ids in combinations(range(n), r):
                    if any(t[j]-t[i] > 2 for i, j in zip(ids, ids[1:])):
                        continue
                    if r >= 2*(n-r)-1:
                        absorb(t, ids, False)
                        counts[0] += 1
                    if sum(t[i] for i in ids) <= r*r:
                        absorb(t, ids, True)
                        counts[1] += 1
        print(n, 'large / small slack', *counts, flush=True)


def sharp():
    for q in range(4, 51):
        r = 2*q-2
        n = r+q
        g = [(x, x) for x in range(1, q+1)]
        b = seed(unused(g, n))
        d, h = divmod(sum(map(sum, b))-r*(r-1)//2, r)
        v = [d+i+(i >= r-h) for i in range(r)]
        assert d == 3*q-3 and sum(b[0])+sum(b[1]) < v[0]+v[1]
        t = list(map(sum, g))+v
        assert all(x < y for x, y in zip(t, t[1:]))
        assert min(accumulate(x-2*i for i, x in enumerate(t))) == 0
        check(orient(g+b), list(map(sum, g+b)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    sharp()
    examples()
