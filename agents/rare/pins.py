"""Two pins, zero-based. Check the criterion independently against core counts."""
from collections import Counter
from functools import cache
from itertools import accumulate


def words(n):
    """Unsplit words for n >= 3. The last r letters drop at most one per step."""
    def rec(w, s):
        r = n - len(w)
        if not r:
            if s == 0:
                yield w
            return
        lo = w[-1] - 1 if w else 1
        for e in range(max(lo, (r > 1) - s), (r-1)//2 + 1):
            if s + r*e > r*(r-1)//2:
                break
            yield from rec(w + (e,), s + e)
    yield from rec((), 0)


def options(w):
    start = max((i for i, e in enumerate(w) if e > 2), default=0)
    stop = next(i for i, e in enumerate(w) if e < 0)
    x = 0
    for i, e in enumerate(w[:stop]):
        if i >= start and e > 0:
            yield i, x + e
        x += min(2, e)


def choose(w):
    if max(map(abs, w)) > 4:
        return
    left = list(options(w))
    right = list(options(tuple(-x for x in w[::-1])))
    if not left or not right:
        return
    mass = sum(max(0, x) for x in w)
    if left[0][1] + right[0][1] > mass+2 or left[-1][1] + right[-1][1] < mass:
        return
    for k in (1, 0, 2):
        for i, x in left:
            for t, y in right:
                if x + y == mass + k:
                    return i, len(w)-1-t, k
    raise AssertionError(w)


def holes(w, pins):
    i, j, k = pins
    assert i < j
    free = [e + 2*(i < t) + 2*(j < t)
            for t, e in enumerate(w) if t not in (i, j)]
    assert all(0 <= u <= 4 for u in free)
    a, b, c, d = [sum(u < v for u in free) for v in range(1, 5)]
    assert a+b+k == 2*i+w[i] and c+d+2-k == 2*j+w[j]
    return (a, b+1), (c, d+1)


def check_core(w, pins):
    i, j, _ = pins
    n = len(w)
    L, H = holes(w, pins)
    sums = [2*t+e for t, e in enumerate(w) if t not in (i, j)]
    rows = set(range(n)) - set(L)
    cols = set(range(n)) - set(H)
    assert len(rows) == len(cols) == n-2
    profile = [r+c-2*t for t, (r, c) in enumerate(zip(sorted(rows), sorted(cols)))]
    assert profile == sorted(x-2*t for t, x in enumerate(sums))

    @cache
    def count(t, rows, cols):
        if t == len(sums):
            return 1
        return sum(count(t+1, rows-{r}, cols-{sums[t]-r})
                   for r in rows if sums[t]-r in cols)

    if n <= 10:
        assert count(0, frozenset(rows), frozenset(cols)) % 2 == 1


def hills(w):
    signs = [x for x in w if x]
    return 1 + sum(x < 0 < y for x, y in zip(signs, signs[1:]))


if __name__ == "__main__":
    for n in range(3, 16):
        stats = Counter()
        for w in words(n):
            stats["all"] += 1
            p = choose(w)
            if p:
                check_core(w, p)
                stats[p[2]] += 1
            if min(list(accumulate(w))[:-1]) >= 3:
                stats["min3"] += 1
                stats["covered_min3"] += int(p is not None)
            if hills(w) <= 2 and max(map(abs, w)) <= 2:
                assert p and p[2] == 1, w
            if (w[0] == 3 and w[-1] == -3 and max(map(abs, w[1:-1])) <= 2
                    and hills(w) <= 2 and min(list(accumulate(w))[:-1]) >= 2):
                assert p, w
                if min(list(accumulate(w))[:-1]) >= 3:
                    assert p[2] == 1, w
                stats["ends"] += 1
        print(n, dict(stats), flush=True)
