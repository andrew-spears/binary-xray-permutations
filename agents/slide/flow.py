"""Labelled path bijection. For all cells, index in the list is the label."""
from collections import Counter
from itertools import permutations


def path(cells, start, shift=0, omit=None):
    row = {r: i for i, (r, c) in enumerate(cells) if i != omit}
    indices = []
    x = start
    while x in row:
        i = row.pop(x)
        indices.append(i)
        x = cells[i][1]-shift
    return indices, x


def reverse(cells, indices, shift):
    for i in indices:
        r, c = cells[i]
        cells[i] = c-shift, r+shift


def verify(cells, m, h, t):
    assert sorted(r for r, c in cells) == list(range(m))
    assert sorted(c for r, c in cells) == sorted(set(range(m+1))-{h})
    assert list(map(sum, cells)) == t


def move(cells, h, mark, k):
    # k=0 advances the hole, k=1 takes the inverse.
    m = len(cells)
    t = list(map(sum, cells))
    out = list(cells)
    route, end = path(out, h-k, k)
    assert end == (-1 if k else m)
    reverse(out, route[:route.index(mark)], k)
    a, b = cells[mark]
    holes = {a+k, b}
    assert set(range(m))-{out[i][0] for i in range(m) if i != mark} == {h-k}
    assert set(range(m+1))-{out[i][1] for i in range(m) if i != mark} == holes
    j = 1-k
    for x, y in ((a+k, b), (b, a+k)):
        route, end = path(out, x-j, j, mark)
        if end == h-k:
            reverse(out, route, j)
            out[mark] = (x-j, y)
            t[mark] += k-j
            verify(out, m, h+j-k, t)
            return out
    raise AssertionError


def replay(m):
    transitions = 0
    for h in range(m+1):
        weight = Counter()
        counts = Counter()
        for p in permutations(set(range(m+1))-{h}):
            cells = list(enumerate(p))
            t = list(map(sum, cells))
            counts[tuple(sorted(t))] += 1
            for k in (0, 1):
                route, end = path(cells, h-k, k)
                assert end == (-1 if k else m)
                for mark in route:
                    out = move(cells, h, mark, k)
                    assert move(out, h+1-2*k, mark, 1-k) == cells
                    transitions += 1
                    r, c = cells[mark]
                    weight[tuple(sorted(t)), t[mark]] += r+1-c if k else c-r
        # Aggregate labels with identical target values on both sides.
        for t, v in counts.items():
            for s, mult in Counter(t).items():
                assert weight[t, s] == mult*v
    print(m, transitions)


def trap():
    exposed = {}
    for p in permutations([0, 2, 3, 4, 5]):
        cells = list(enumerate(p))
        t = list(map(sum, cells))
        if sorted(t) == [2, 3, 5, 6, 8]:
            exposed[''.join(map(str, p))] = tuple(
                k for k in (0, 1) if t.index(8) in path(cells, 1-k, k)[0])
    assert exposed == {'25304': (1,), '34052': (0,), '35024': (), '52034': (1,)}


if __name__ == '__main__':
    trap()
    for m in range(1, 8):
        replay(m)
