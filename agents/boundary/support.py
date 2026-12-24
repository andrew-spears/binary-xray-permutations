"""Tiny exact token graphs. Indices are permanent label IDs."""
from collections import deque
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lift'))
from construct import orient


def edge(x, y):
    return (x, y) if x <= y else (y, x)


def verify(g, t):
    p = orient(g)
    for side in (0, 1):
        assert sorted(e[side] for e in p) == list(range(len(g)))
    assert tuple(map(sum, p)) == tuple(t)


def steps(g, i, d):
    for x in set(g[i]):
        y = x+d
        for j, e in enumerate(g):
            if i != j and y in e:
                a = list(g)
                a[i] = edge(y, sum(g[i])-x)
                a[j] = edge(x, sum(e)-y)
                yield tuple(a), j


def change(g, up=None, down=None):
    return tuple(sum(e)+(i == up)-(i == down) for i, e in enumerate(g))


def solo(g, i, d):
    target = change(g, i if d == 1 else None, i if d == -1 else None)
    queue = deque([(g, i)])
    seen = set(queue)
    hits = {}
    while queue:
        a, j = queue.popleft()
        hits.setdefault(j, a)
        assert all(sum(e)+d*(k == j) == target[k] for k, e in enumerate(a))
        for state in steps(a, j, d):
            if state not in seen:
                seen.add(state)
                queue.append(state)
    vertices = {v for k in hits for v in g[k]}
    assert len(vertices) == len(hits)
    assert (len(g)-1 if d == 1 else 0) in vertices
    assert not any(vertices.intersection(e) for k, e in enumerate(g) if k not in hits)
    for a, j in seen:
        assert all(x+d in vertices or not 0 <= x+d < len(g) for x in a[j])
    return hits


def meet(g, up, down):
    queue = deque([(g, up, down)])
    seen = set(queue)
    while queue:
        a, i, j = queue.popleft()
        if i == j:
            verify(a, change(g, up, down))
            return True
        for k, d in ((i, 1), (j, -1)):
            for b, h in steps(a, k, d):
                state = (b, h, j) if d == 1 else (b, i, h)
                if state not in seen:
                    seen.add(state)
                    queue.append(state)
    return False


def rectangle(g, up, down):
    t = change(g, up, down)
    a, b = solo(g, up, 1), solo(g, down, -1)
    assert not a.keys() & b.keys() and not meet(g, up, down)
    for i in a:
        for j in b:
            h = [a[i][k] if k in a else b[j][k] for k in range(len(g))]
            verify(h, [v-(k == i)+(k == j) for k, v in enumerate(t)])
            if t[i] == t[j]+1:
                h[i], h[j] = h[j], h[i]
                verify(h, t)
                return True
    return False


def examples():
    g = ((1, 1), (2, 3), (3, 4), (2, 10), (4, 10),
         (0, 6), (0, 8), (6, 7), (7, 8), (9, 9), (5, 5))
    assert rectangle(g, 0, 9)
    low = ((0, 6), (0, 14), (6, 7), (7, 14), (15, 15))
    high = tuple(edge(16-x, 16-y) for x, y in low)
    rest = tuple(zip((3, 4, 5, 8, 11, 12, 13), (5, 8, 4, 12, 13, 11, 3)))
    g = low + high + rest
    t = change(g, 9, 4)
    assert len(set(t)) == len(set(map(sum, g))) == len(g)
    assert not rectangle(g, 9, 4)
    cols = (5, 1, 9, 7, 14, 15, 12, 10, 8, 3, 6, 2, 4, 13, 16, 11, 0)
    verify([(v-c, c) for v, c in zip(t, cols)], t)
    # The last edge is the dummy closing the 1-to-7 path.
    g = ((0, 2), (0, 4), (2, 3), (3, 4), (1, 7), (5, 5), (6, 6), (1, 7))
    assert set(solo(g, 6, -1)) == {0, 1, 2, 3, 5, 6}
    verify([(1, 1), (0, 4), (5, 0), (4, 3), (2, 6), (3, 7), (6, 5), (2, 7)],
           change(g, 7, 6))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    examples()
    for n in range(2, 7):
        count = 0
        graphs = {tuple(sorted(edge(i, c) for i, c in enumerate(p)))
                  for p in permutations(range(n))}
        for g in graphs:
            hits = {(i, d): solo(g, i, d) for i in range(n) for d in (-1, 1)}
            for i, j in permutations(range(n), 2):
                overlap = hits[i, 1].keys() & hits[j, -1].keys()
                assert bool(overlap) == meet(g, i, j)
                count += 1
        print(n, len(graphs), count, flush=True)
