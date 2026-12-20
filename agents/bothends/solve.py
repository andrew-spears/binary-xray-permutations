"""Run the verified hints on actual boards; edges stay in increasing sum order."""
from functools import cache, lru_cache
from itertools import accumulate
from pathlib import Path
import sys

from check import placements, ports, select, turn, verify

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lift'))
from construct import first, orient, second, words


def reverse_path(core, state, k, depth, wins, last):
    sources, sinks = ports(state, k)
    arcs = {x: y+k for x, y in core}

    def site(tag, x):
        return last-x if tag else x

    for src in sources:
        path = set()
        x = site(*src)
        while x in arcs:
            assert x not in path
            path.add(x)
            x = arcs[x]
        dst, = [p for p in sinks if site(*p) == x]
        target = turn(state, k, src, dst)
        if target in wins and wins[target][1] < depth:
            z = dst[0]-src[0]
            return [(c+k-z, r-k+z) if r in path else (r-z, c+z)
                    for r, c in core], target
    raise AssertionError("no winning path")


@cache
def fills(sums):
    return placements(sums)


def transfer(edges, a, b, tables):
    last = len(edges)-1

    def reflect(cells):
        return [(last-x, last-y) for x, y in cells]

    if a < b:
        return reflect(transfer(reflect(edges[::-1]), b, a, tables)[::-1])

    by_sum = {sum(e): e for e in edges}
    assert len(by_sum) == len(edges)
    lo = [by_sum.pop(s) for s in (a[0]-3,) + a[1:]]
    hi = reflect([by_sum.pop(2*last-s) for s in (b[0]-3,) + b[1:]])
    state = tuple(map(frozenset, zip(*lo))) + tuple(map(frozenset, zip(*hi)))
    core = list(by_sum.values())
    wins = tables[a, b]
    while True:
        for axis in (0, 1):
            values = {e[axis] for e in core}
            assert len(values) == len(core)
            low, high = state[axis], state[axis+2]
            for x in values | set(range(last+1)) | low | {last-i for i in high}:
                bottom = (x < 0) != (x in low)
                top = (x > last) != (last-x in high)
                assert bottom + top + (x in values) == 1
        k, depth = wins[state]
        if k is None:
            break
        core, state = reverse_path(core, state, k, depth, wins, last)
    core.extend(fills(a)[state[:2]])
    core.extend(reflect(fills(b)[state[2:]]))
    return sorted(core, key=sum)


def solver(tables):
    @lru_cache(maxsize=8192)
    def solve(w):
        if len(w) == 1:
            assert w == (0,)
            return [(0, 0)]
        h = list(accumulate(w))
        j = min(3, min(h[:-1]))
        assert j >= 0 and h[-1] == 0
        u = (w[0]-j,) + w[1:-1] + (w[-1]+j,)
        if j == 3:
            p = tuple(2*i+w[i] for i in range(4))
            q = tuple(2*i-w[-1-i] for i in range(4))
            a, b = select(p, q)
            return transfer(solve(u), a, b, tables)
        t = h.index(j)+1
        left, right = solve(u[:t]), solve(u[t:])
        if j == 0:
            return left + [(x+t, y+t) for x, y in right]
        edges = first(left, right)
        return orient(edges if j == 1 else second(edges))

    return solve


def test(w, solve):
    e = solve(w)
    assert tuple(x+y-2*i for i, (x, y) in enumerate(e)) == w
    for axis in zip(*e):
        assert sorted(axis) == list(range(len(w)))


if __name__ == '__main__':
    if not __debug__:
        sys.exit("Assertions must be on")
    solve = solver({(a, b): wins for a, b, wins in verify(sys.stdin)})
    print('size bounded min3 min4')
    for n in range(1, 16):
        total = three = four = 0
        for w in words(n):
            if max(map(abs, w)) > 4:
                continue
            test(w, solve)
            total += 1
            m = min(accumulate(w[:-1]), default=0)
            three += m == 3
            four += m == 4
        print(n, total, three, four, flush=True)
