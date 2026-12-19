"""Walk on degrees and pairings of unfinished path endpoints."""
from collections import deque
from functools import cache


EMPTY = (), ()


@cache
def step(st, e):
    defects, pairs = st
    delta = dict(defects)
    low = min(0, min(delta, default=0))

    def degree(v):
        return 2*(v < 0) + delta.get(v, 0)

    out = set()
    for a in range(low, e//2+1):
        b = e-a
        if degree(a) + (a == b) >= 2 or degree(b) >= 2:
            continue
        paths = list(pairs)
        if a != b:
            if (a, b) in paths:
                paths.remove((a, b))
                if paths:
                    continue
            else:
                ends = {a, b}
                for p in pairs:
                    if a in p or b in p:
                        paths.remove(p)
                        ends.symmetric_difference_update(p)
                paths.append(tuple(sorted(ends)))
        d = delta.copy()
        for x, k in ((a, 1), (b, 1), (0, -2)):
            d[x] = d.get(x, 0) + k
        row = tuple(sorted((x-1, k) for x, k in d.items() if k))
        if not paths and row:
            continue
        out.add((row, tuple(sorted((x-1, y-1) for x, y in paths))))
    return out


def test(bound, width=None):
    q = deque([(0, 0, frozenset([EMPTY]), ())])
    seen = set()
    while q:
        s, prev, states, word = q.popleft()
        key = s, prev, states
        if key in seen:
            continue
        seen.add(key)
        for e in range(max(-s, prev-1), bound-s+1):
            nexts = frozenset(t for p in states for t in step(p, e)
                              if width is None or len(t[1]) <= width)
            if s+e == 0:
                if EMPTY not in nexts:
                    return word+(e,)
            else:
                q.append((s+e, e, nexts, word+(e,)))
    return len(seen)


if __name__ == "__main__":
    assert test(4, 1) == (2, 1, 1, 0, 0, -1, -1, -2)
    total = test(12)
    assert total == 26992, total
    print("states at bound 12:", total)
