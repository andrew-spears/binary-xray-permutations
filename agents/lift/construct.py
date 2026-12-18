"""Two-unit gluing. Zero-based vertices. Edge i has sum 2*i + word[i]."""
from itertools import accumulate
import sys


def orient(edges):
    """Orient each component of a 2-regular multigraph cyclically, preserving edge IDs."""
    assert all(0 <= v < len(edges) for edge in edges for v in edge)
    adj = [[] for _ in edges]
    for i, (a, b) in enumerate(edges):
        adj[a].append(i)
        adj[b].append(i)
    assert all(len(pair) == 2 for pair in adj)
    out = [None] * len(edges)
    for start in range(len(edges)):
        v = start
        while True:
            i = next((i for i in adj[v] if out[i] is None), None)
            if i is None:
                assert v == start
                break
            w = sum(edges[i]) - v
            out[i] = (v, w)
            v = w
    return out


def transpose(edges):
    return [(c, r) for r, c in edges]


def expose(edges, low):
    """Put the first (last) edge on the unique +1 path of this block."""
    mark = 0 if low else -1
    while True:
        r, c = edges[mark]
        nxt = {a: b+1 for a, b in edges}
        cycle = {r}
        v = c+1
        while v != r and v < len(edges):
            cycle.add(v)
            v = nxt[v]
        if v != r:
            return edges
        edges = transpose([(b+1, a-1) if a in cycle else (a, b) for a, b in edges])
        assert edges[mark] == (r-1, c+1)


def switch(core, start):
    """Reverse one complete path in r -> c+1. Return None if it ends off-board."""
    nxt = {r: c+1 for r, c in core}
    path = set()
    t = start
    while t in nxt:
        assert t not in path
        path.add(t)
        t = nxt[t]
    if t == len(core)+2:
        return None
    assert start > 0 and t > 0
    return [(c+1, r-1) if r in path else (r, c) for r, c in core], t


def first(left, right):
    edges = expose(left, True) + [(r+len(left), c+len(left))
                                  for r, c in expose(right, False)]
    (x, u), (y, v) = edges[0], edges[-1]
    mid, t = switch(edges[1:-1], u+1)
    assert t == y
    return [(x, u+1)] + mid + [(y-1, v)]


def second(edges):
    """Use the low-to-high orientation supplied by transposing the first core."""
    lo, hi = edges[0], edges[-1]
    mid = transpose(edges[1:-1])
    assert sorted([r for r, c in mid] + list(hi)) == list(range(len(edges)))
    assert sorted([c for r, c in mid] + list(lo)) == list(range(len(edges)))
    for a in lo:
        result = switch(mid, a+1)
        if result:
            core, t = result
            assert t in hi
            return [(sum(lo)-a, a+1)] + core + [(t-1, sum(hi)-t)]
    raise AssertionError("two paths cannot both end off-board")


def solve(word):
    """Return a directed witness, or None at a recursive floor jump > 2."""
    if len(word) == 1:
        assert word[0] == 0
        return [(0, 0)]
    slack = list(accumulate(word))
    j = min(slack[:-1])
    assert j >= 0 and slack[-1] == 0
    if j > 2:
        return None
    k = slack.index(j)+1
    w = list(word)
    w[0] -= j
    w[-1] += j
    left, right = solve(w[:k]), solve(w[k:])
    if left is None or right is None:
        return None
    if j == 0:
        return left + [(r+k, c+k) for r, c in right]
    edges = first(left, right)
    return orient(edges if j == 1 else second(edges))


def words(n):
    def rec(w, s):
        if len(w) == n:
            assert s == 0
            yield w
            return
        m = n-len(w)
        lo = max(-s, w[-1]-1) if w else 0
        hi = (m*(m-1)//2-s)//m
        for d in range(lo, hi+1):
            yield from rec(w+(d,), s+d)
    yield from rec((), 0)


def check(n):
    total = simple = solved = 0
    for w in words(n):
        total += 1
        h = [0] + list(accumulate(w))
        jump = any(min(h[a+1:b]) >= max(h[a], h[b])+3
                   for a in range(n) if w[a] >= 3
                   for b in range(a+2, n+1) if w[b-1] <= -3)
        if not any(d >= 3 and min(w[i:]) <= -3 for i, d in enumerate(w)):
            simple += 1
            assert not jump
        edges = solve(w)
        assert (edges is None) == jump, w
        if edges is not None:
            solved += 1
            for side in zip(*edges):
                assert sorted(side) == list(range(n)), w
            assert [r+c-2*i for i, (r, c) in enumerate(edges)] == list(w), w
    print(n, total, simple, solved, flush=True)


if __name__ == "__main__":
    print("n valid no-cross-3 solved")
    for n in range(1, int(sys.argv[1])+1):
        check(n)
