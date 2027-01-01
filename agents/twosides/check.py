"""Finite inclusion checks for all lengths. Run with assertions enabled."""

from collections import defaultdict
from functools import lru_cache


def insert(u, x):
    return tuple(sorted(u + (x,)))


def verify(block):
    cap = 5 if block else 7
    high = cap + 2
    ordinary = tuple(i // 2 for i in range(2 * high + 2))
    tight = (-1,) + ordinary
    end = (-1,) + tight
    shapes = {0: {tight: (0, 1)},
              1: {(-1, -1, 0) + ordinary[2:]: (0, 3),
                  (-2,) + ordinary: (0, 1)}}

    def covers(h, u, options):
        assert u in shapes[h]
        for w, ports in shapes[h].items():
            if all((w, w[:i] + (w[i]-1,) + w[i+1:]) in options for i in ports):
                return True
        return False

    @lru_cache(None)
    def take(u, a, b):
        if a not in u or b not in u or (a == b and u.count(a) < 2):
            return None
        rest = list(u)
        rest.remove(a)
        rest.remove(b)
        return tuple(x-1 for x in rest) + (high, high)

    @lru_cache(None)
    def edits(option, a, b):
        if not option:
            return ((),)
        radius = 1 if block else 2
        out = []
        for d in range(-radius, min(radius, (b-a)//2)+1):
            p, q = a+d, b-d
            w = take(option[0], p, q)
            if w:
                out.extend((w,) + e for e in edits(option[1:], p, q))
        return tuple(out)

    pending = []
    seen = defaultdict(list)

    def add(u, h, x, y, lower, options):
        key = u, h, x, y
        records = seen[key]
        if any(t <= lower and s <= options for t, s in records):
            return
        records = [(t, s) for t, s in records if not (lower <= t and options <= s)]
        records.append((lower, options))
        seen[key] = records
        pending.append((key, lower, options))

    for x in range(1, cap+1):
        u, v = insert(ordinary, x), insert(ordinary, x-1)
        if block:
            add(u, 0, x, None, x, frozenset([(u, v)]))
        else:
            for y in range(x+1, cap+1):
                add(insert(u, y), 0, x, y, x, frozenset([(insert(v, y+1),)]))
            add(u, 0, x, None, x, frozenset([(v,)]))

    for key, lower, options in pending:
        if (lower, options) not in seen[key]:
            continue
        u, h, x, y = key
        if block and x == -2 and h <= 1:
            assert covers(h, u, options)
        if not block and y == -2 and u == end and lower <= -4:
            assert (end,) in options

        baseline = -int(x < 0) - int(y is not None and y < 0)
        nx = max(-2 if block else -1, x-1)
        ny = None if y is None else max(-2, y-1)
        values = set(u)
        for a in values:
            if 2*a > cap-h+baseline:
                continue
            for b in values:
                if b < a or not lower <= a+b <= cap-h+baseline:
                    continue
                v = take(u, a, b)
                if v is None:
                    continue
                gain = a+b-baseline
                g = h+gain
                assert g >= 0
                if g + max(0, gain-1)*gain//2 > cap:
                    continue
                nxt = frozenset(w for z in options for w in edits(z, a, b))
                if not block and y is None:
                    delayed = frozenset((insert(w, cap+1),) for w, in nxt)
                    add(insert(v, cap), g, nx, cap, a+b-1, delayed)
                add(v, g, nx, ny, a+b-1, nxt)

    print("block" if block else "outward", cap, len(pending),
          sum(map(len, seen.values())), flush=True)


if __name__ == "__main__":
    assert __debug__
    verify(True)
    verify(False)
