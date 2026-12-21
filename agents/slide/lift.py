"""Replay the one-column shortening on every strict instance through m=10."""
from functools import cache
from itertools import accumulate


def targets(base, i=0, lo=1, slack=0):
    n = len(base)-i
    if n == 1:
        if base[i]-slack >= lo:
            yield (base[i]-slack,)
        return
    hi = (sum(base[i:])-slack-n*(n-1)//2)//n
    for t in range(max(lo, base[i]-slack+1), hi+1):
        for tail in targets(base, i+1, t+1, slack+t-base[i]):
            yield (t,) + tail


@cache
def solve(rows, cols, targets):
    if not rows:
        return ()
    for r in rows:
        c = targets[0]-r
        if c in cols:
            rest = solve(rows-{r}, cols-{c}, targets[1:])
            if rest is not None:
                return ((r, c),) + rest


def check(m, h, t):
    s = t[0]
    x, y = min(s, h)-1, max(s, h)
    board = frozenset(range(m))
    a, b = board-{x}, board-{y}
    rest = tuple(z-1 for z in t[1:])
    heights = list(accumulate(z-r-c for z, r, c in zip(rest, sorted(a), sorted(b))))
    assert 0 <= x < y < m and rest[0] > x
    assert min(heights) == heights[-1] == 0
    cells = solve(a, b, rest)
    assert cells is not None
    if s >= h:
        out = [(s, 0)] + [(c, r+1) for r, c in cells]
    else:
        out = [(r+1, c) for r, c in cells]
        nxt = {r: i for i, (r, c) in enumerate(out)}
        v = m
        while v in nxt:
            i = nxt[v]
            r, v = out[i]
            out[i] = v, r
        assert v in (0, s)
        out.insert(0, (s-v, v))
    assert sorted(r for r, c in out) == list(range(m))
    assert sorted(c for r, c in out) == sorted(set(range(m+1))-{h})
    assert tuple(r+c for r, c in out) == t
    return out[0][0] == 0


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    for m in range(2, 11):
        counts = [0, 0]
        for h in range(1, m):
            base = [2*i+(i >= h) for i in range(m)]
            for t in targets(base):
                counts[check(m, h, t)] += 1
            solve.cache_clear()
        print(m, *counts)
