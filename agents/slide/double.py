"""Slack-two interfaces for the guarded slide induction."""
from collections import Counter
from itertools import accumulate

from lift import solve, targets


def check(rows, cols, sums, guarded=False):
    rows, cols = frozenset(rows), frozenset(cols)
    assert len(rows) == len(cols) == len(sums)
    assert all(a < b for a, b in zip(sums, sums[1:]))
    heights = list(accumulate(t-r-c for t, r, c in zip(sums, sorted(rows), sorted(cols))))
    assert min(heights) == heights[-1] == 0
    if guarded:
        full = set(range(len(sums)+1))
        x, = full-rows
        y, = full-cols
        assert x != y and min(x, y) < sums[0]
    cells = solve(rows, cols, sums)
    assert cells is not None
    assert sorted(r for r, c in cells) == sorted(rows)
    assert sorted(c for r, c in cells) == sorted(cols)
    assert tuple(r+c for r, c in cells) == sums
    return cells


def margins(k, x, mode):
    low = set(range(k))
    if mode == -1:
        return (low | {k})-{x}, (low | {k})-{k-2}
    if mode == 0:
        return (low | {k, k+1})-{x, k}, (low | {k})-{k-1}
    assert mode == 1
    return (low-{x}) | {k+2}, low


def prefix(x, sums, mode):
    k = len(sums)
    rows, cols = margins(k, x, mode)
    if mode == 0:
        full = set(range(k+2))
        cells = check(full-{x}, full-{k-1}, sums+(2*k+1,), True)
        assert sorted(cells[-1]) == [k, k+1]
        cells = cells[:-1]
    elif k < 6:
        cells = check(rows, cols, sums)
    elif mode == -1:
        cells = check(rows, cols, sums, True)
    else:
        j = k-1 if sums[-1] != k+2+x else k-2
        z = sums[j]-k-2
        cells = check(rows-{k+2}, cols-{z}, sums[:j]+sums[j+1:], True)
        cells = cells[:j]+((k+2, z),)+cells[j:]
    assert Counter(v for e in cells for v in e) == Counter(rows)+Counter(cols)
    assert tuple(map(sum, cells)) == sums
    return cells


def suffix(h, sums):
    m = len(sums)
    if m == 1:
        assert h == 1 and sums == (2,)
        return 0, ((0, 2),)
    if h == 1:
        shift = 1
        rows, cols = set(range(m+1))-{m-1}, set(range(1, m+1))
    else:
        shift = 2
        rows, cols = set(range(m)), set(range(m+1))-{h-2}
    cells = list(check(rows, cols, sums))
    nxt = {r: i for i, (r, c) in enumerate(cells)}
    v = h
    while v in nxt:
        i = nxt[v]
        r, c = cells[i]
        v = c+shift
        cells[i] = v, r-shift
    assert m <= v <= m+2 if h >= 2 else v in (m-1, m+1)
    assert tuple(map(sum, cells)) == sums
    mode = m+1-v if h >= 2 else (m+1-v)//2
    return mode, tuple(cells)


def orient(cells, n, x, y):
    incident = [set() for _ in range(n)]
    for i, edge in enumerate(cells):
        for v in edge:
            assert 0 <= v < n
            incident[v].add(i)
    out = [None]*len(cells)
    for u in [y, *range(n)]:
        while incident[u]:
            i = incident[u].pop()
            v = sum(cells[i])-u
            incident[v].discard(i)
            out[i] = u, v
            u = v
    assert sorted(r for r, c in out) == sorted(set(range(n))-{x})
    assert sorted(c for r, c in out) == sorted(set(range(n))-{y})
    return out


def small():
    for k in range(3, 6):
        for x in range(1, k):
            base = [2*i+(i >= x) for i in range(k)]
            for t in targets(base[:-1]+[base[-1]+2], lo=x+1):
                if min(accumulate(s-b for s, b in zip(t, base))) >= 2:
                    for mode in (-1, 1):
                        prefix(x, t, mode)


def replay(n):
    counts = Counter()
    for x in range(1, n-2):
        for y in range(x+1, n-1):
            base = [2*i+(i >= x)+(i >= y) for i in range(n-1)]
            for t in targets(base, lo=x+1):
                heights = list(accumulate((s-b for s, b in zip(t, base)), initial=0))
                if min(heights[x:y+1]) != 2:
                    continue
                for k in range(max(x, 3), y+1):
                    if heights[k] != 2:
                        continue
                    choices = {p: prefix(x, t[:k], p) for p in (-1, 0, 1)}
                    mode, tail = suffix(n-1-y, tuple(2*n-2-s for s in reversed(t[k:])))
                    edges = choices[mode]+tuple((n-1-r, n-1-c) for r, c in reversed(tail))
                    assert tuple(map(sum, orient(edges, n, x, y))) == t
                    counts[mode] += 1
            solve.cache_clear()
    return counts


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    small()
    for n in range(5, 14):
        print(n, sorted(replay(n).items()))
