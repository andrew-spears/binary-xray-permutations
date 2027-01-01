"""Check existence of a rank-certified maximum with a unit outward edit."""

from collections import defaultdict
from functools import lru_cache


def insert(u, x):
    return tuple(sorted(u + (x,)))


def verify(cap):
    high = cap + 2
    ordinary = tuple(j // 2 for j in range(2*high + 2))
    end = (-1, -1) + ordinary
    entries = []

    @lru_cache(None)
    def intern(u, v, top, low, used):
        entries.append((u, v, top, low, used))
        return len(entries) - 1

    @lru_cache(None)
    def choices(u, t):
        out = []
        for i, a in enumerate(u):
            b = t - a
            if b < a:
                break
            if i and a == u[i-1]:
                continue
            if b in u[i+1:]:
                w = list(u)
                w.remove(a)
                w.remove(b)
                out.append((a, tuple(j-1 for j in w) + (high, high)))
        return out

    @lru_cache(None)
    def step(index, t):
        u, v, top, low, used = entries[index]
        out = []
        for a, w in choices(u, t):
            b = t - a
            upper = max(top, a) - 1
            lower = min(low, b) - 1
            if upper > lower:
                continue
            past = max(used - 1, b - 1, w[0])
            for c, z in choices(v, t):
                if abs(c-a) > 1:
                    continue
                out.append(intern(w, z, upper, lower, past))
                if upper <= w[0]:
                    out.append(intern(w, z, past, high, past))
        return out

    @lru_cache(None)
    def introduce(index):
        u, v, a, b, c = entries[index]
        return intern(insert(u, cap), insert(v, cap+1), a, b, c)

    pending = []
    seen = defaultdict(list)

    def add(h, x, y, lower, options):
        key = h, x, y
        records = seen[key]
        if any(t <= lower and s <= options for t, s in records):
            return
        records = [(t, s) for t, s in records if not (lower <= t and options <= s)]
        records.append((lower, options))
        seen[key] = records
        pending.append((key, lower, options))

    for x in range(1, cap+1):
        u, v = insert(ordinary, x), insert(ordinary, x-1)
        for y in range(x+1, cap+1):
            start = intern(insert(u, y), insert(v, y+1), 0, high, 0)
            add(0, x, y, x, frozenset([start]))
        add(0, x, None, x, frozenset([intern(u, v, 0, high, 0)]))

    for key, lower, options in pending:
        if (lower, options) not in seen[key]:
            continue
        h, x, y = key
        if h == 0 and y == -3 and lower <= -4:
            assert any(entries[i][:2] == (end, end) and entries[i][2] <= -1
                       for i in options)
        base = -int(x < 0) - int(y is not None and y < 0)
        nx = max(x-1, -1)
        ny = None if y is None else max(y-1, -3)
        for t in range(max(lower, base-h), cap+base-h+1):
            gain = t - base
            g = h + gain
            if g + max(0, gain-1)*gain//2 > cap:
                continue
            nxt = frozenset(e for i in options for e in step(i, t))
            if y is None:
                add(g, nx, cap, t-1, frozenset(map(introduce, nxt)))
            add(g, nx, ny, t-1, nxt)
    print(cap, len(pending), sum(map(len, seen.values())))


if __name__ == '__main__':
    assert __debug__
    verify(6)
