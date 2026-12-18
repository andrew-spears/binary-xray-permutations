"""Degree-only zero bridge. Coordinates are relative to the first zero."""
from collections import Counter
from itertools import product


def slack(state):
    holes, extras = state
    return sum(extras) - sum(holes)


def compress(state):
    holes, extras = map(list, state)
    edges = []
    while len(holes) > 1:
        t = len(edges)
        count = extras.count(t)
        if not count:
            edges.append((t, t))
            continue
        for _ in range(count):
            extras.remove(t)
        # Reserve the smallest hole (one copy) whenever possible.
        x = next(x for x in sorted(holes, reverse=True) if extras.count(2*t-x) < 2)
        holes.remove(x)
        extras.append(2*t-x)
        if count == 1:
            holes.append(t)
        edges.append((x, 2*t-x))
        assert min(holes) < 0
    assert holes[0] < 0 and extras[0] == holes[0] + slack(state) >= len(edges)
    return edges, holes[0]


def bridge(left, right, n):
    """Return one unordered edge per zero; right coordinates look back."""
    j = slack(left)
    assert j == slack(right) and j > 0
    l, a = compress(left)
    r, z = compress(right)
    b = n-1-z
    edges = l + [(i, i) for i in range(len(l), n-len(r))]
    edges += [(n-1-u, n-1-v) for u, v in reversed(r)]

    # Rectangle corners a, a+j, b-j, b. Only the two outside
    # squares need checking against the already assigned centers.
    def square(start, side):
        t = start + side
        assert len(l) <= t < n-len(r) and edges[t] == (t, t)
        edges[t] = (start, start + 2*side)

    w = b-a-j
    if w < j:
        raise ValueError("outside the guaranteed range")
    square(a, j)
    a += j
    w -= j
    if w:
        s = min(j, w)
        square(b-2*s, s)
        j, w = s, max(j, w)-s
    while w:
        s = min(j, w)
        square(a, s)
        a += s
        j, w = s, max(j, w)-s
    return edges


def check(left, right, n):
    edges = bridge(left, right, n)
    assert [u+v for u, v in edges] == list(range(0, 2*n, 2))
    actual = Counter(x for edge in edges for x in edge)
    required = Counter({i: 2 for i in range(n)})
    for (holes, extras), f in ((left, lambda i: i), (right, lambda i: n-1-i)):
        required.update(map(f, holes))
        required.subtract(map(f, extras))
    assert actual == required


def parts(s, low=1, prev=0):
    if not s:
        yield ()
    for h in range(low, s+1):
        for tail in parts(s-h, h + (prev == h), h):
            yield (h,) + tail


def states(j):
    for s in range(1, j+1):
        for holes in parts(s):
            for nonzero in parts(j-s):
                zeros = len(holes)-len(nonzero)
                if 0 <= zeros <= 2:
                    yield tuple(-x for x in holes), (0,)*zeros + nonzero


if __name__ == '__main__':
    total = 0
    for j in range(1, 13):
        samples = list(states(j))
        for x, y in product(samples, repeat=2):
            check(x, y, 3*j-1)
        total += len(samples)**2
        print(j, len(samples))
    print("All pairs:", total)
    for j in range(1, 41):
        hooks = [((-x,), (j-x,)) for x in range(1, j+1)]
        for x, y in product(hooks, repeat=2):
            for n in (2*j, 2*j+1, 4*j):
                check(x, y, n)
    print("Hook pairs passed")
