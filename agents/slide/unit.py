"""Replay both prefix choices and glue to an actual outer suffix."""
from collections import Counter
from itertools import accumulate

from lift import solve, targets


def verify(rows, cols, sums, cells):
    assert sorted(r for r, c in cells) == sorted(rows)
    assert sorted(c for r, c in cells) == sorted(cols)
    assert tuple(r+c for r, c in cells) == sums


def shorter(n, x, y, sums):
    assert 0 <= min(x, y) < max(x, y) < n and sums[0] > min(x, y)
    board = frozenset(range(n))
    rows, cols = board-{x}, board-{y}
    slack = list(accumulate(t-r-c for t, r, c in zip(sums, sorted(rows), sorted(cols))))
    assert min(slack) == slack[-1] == 0
    cells = solve(rows, cols, sums)
    assert cells is not None
    verify(rows, cols, sums, cells)
    return cells


def prefixes(x, sums):
    k = len(sums)
    first = shorter(k+1, x, k-1, sums)
    j = k-1
    if sums[j] == k+1+x:
        j -= 1
        assert sums[j] == k+x
    z = sums[j]-k-1
    core = shorter(k, x, z, sums[:j]+sums[j+1:])
    second = core[:j] + ((k+1, z),) + core[j:]
    verify((set(range(k))-{x}) | {k+1}, range(k), sums, second)
    return {k: first, k+1: second}


def reverse(suffix, y):
    cells = list(suffix)
    previous = {c+1: i for i, (r, c) in enumerate(cells)}
    v = y+1
    while v in previous:
        i = previous[v]
        r, c = cells[i]
        cells[i] = c+1, r-1
        v = r
    return v, tuple(cells)


def replay(n):
    counts = Counter()
    board = frozenset(range(n))
    for x in range(1, n-2):
        for y in range(x+1, n-1):
            base = [2*i+(i >= x)+(i >= y) for i in range(n-1)]
            for t in targets(base, lo=x+1):
                heights = list(accumulate((z-b for z, b in zip(t, base)), initial=0))
                for k in range(x, y+1):
                    if heights[k] != 1:
                        continue
                    options = prefixes(x, t[:k])
                    suffix = solve(frozenset(range(k, n))-{y+1},
                                   frozenset(range(k+1, n)), t[k:])
                    assert suffix is not None
                    v, tail = reverse(suffix, y)
                    verify(board-{x}, board-{y}, t, options[v]+tail)
                    counts[v-k, t[k-1] == k+1+x] += 1
            solve.cache_clear()
    return counts


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    for n in range(4, 14):
        counts = replay(n)
        print(n, sum(counts.values()), sorted(counts.items()))
