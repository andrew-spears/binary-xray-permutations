"""All labelled partial permutations; count via direct completion, not the bijections."""
from collections import Counter
from itertools import permutations, product


def moves(g, n, shifts=(-1, 0, 1)):
    for d in shifts:
        arcs = {x: y+d for x, y in g}
        seen = set()
        for x in [*(arcs.keys()-set(arcs.values())), *arcs]:
            if x in seen:
                continue
            path = set()
            while x in arcs and x not in path:
                path.add(x)
                x = arcs[x]
            seen.update(path)
            h = tuple((y+d, u-d) if u in path else (u, y) for u, y in g)
            if all(0 <= v < n for e in h for v in e):
                yield h


def component(g, n):
    q, seen = [g], {g}
    for a in q:
        for b in moves(a, n):
            if b not in seen:
                seen.add(b)
                q.append(b)
    return seen


def linked(g, d):
    arcs = {r: c+d for r, c in g}
    i, j = (r for r, _ in g[-2:])
    for v, w in [(i, j), (j, i)]:
        x = arcs[v]
        while x != v and x in arcs:
            if x == w:
                return True
            x = arcs[x]
    return False


def check(group, n):
    t = tuple(map(sum, next(iter(group))))
    k = n*(n-1)-sum(t)
    board = set(range(n))
    rows, full, ordinary, shifted, weight = (Counter() for _ in range(5))
    for g in group:
        r = board-{x for x, y in g}
        c = board-{y for x, y in g}
        rows[sum(r)] += 1
        for (a, b), (u, v) in product(permutations(r), permutations(c)):
            h = g+((a, u), (b, v))
            x = a+u
            assert len(h) == n and {x for x, _ in h} == board
            assert {y for _, y in h} == board
            assert tuple(map(sum, h)) == t+(x, k-x)
            full[x] += 1
            if linked(h, 0):
                ordinary[x] += 1
                weight[x] -= (u-a)*(v-b)
            if linked(h, 1):
                shifted[x] += 1
                weight[x] += (u+1-a)*(v+1-b)
    for x in range(2*n-1):
        assert ordinary[x] == 2*rows[x]
        assert shifted[x] == rows[x-1]+rows[x+1]
        assert full[x] == weight[x]
        assert bool(full[x]) == bool(ordinary[x]+shifted[x])
    return rows, full


for n in range(2, 7):
    lines = list(permutations(range(n), n-2))
    remaining = {tuple(zip(r, c)) for r, c in product(lines, repeat=2)}
    print(n, len(remaining), flush=True)
    while remaining:
        group = component(next(iter(remaining)), n)
        assert group <= remaining
        remaining -= group
        check(group, n)

g = tuple(enumerate([4, 0, 1, 8, 3, 5, 6, 2], start=2))
group = component(g, 10)
rows, full = check(group, 10)
assert len(group) == 10 and set(rows) == {1, 8, 9, 16}
assert full[1] and full[2]


def stretch(g, i, length):
    j = 9-i
    old = tuple((x + length*(x >= i), y + length*(y >= j)) for x, y in g)
    return old + tuple((i+t, j+t) for t in range(length))


seed = tuple(zip((1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12),
                 (4, 3, 9, 7, 5, 1, 8, 10, 0, 6, 2)))
base = component(seed, 13)
expanded = component(stretch(seed, 4, 12), 25)
offset = {a: i for a in base for i in range(3, 7) if stretch(a, i, 12) in expanded}
assert len(base) == len(expanded) == len(offset) == 10
assert {stretch(a, i, 12) for a, i in offset.items()} == expanded
for length in (0, 12, 24, 120):
    n = 13+length
    start = stretch(seed, 4, length)
    group = component(start, n)
    assert group == {stretch(a, i, length) for a, i in offset.items()}
    rows, full = check(group, n)
    assert set(rows) == {2, n-1, n, 2*n-3}
    assert full[1] and full[3] and not full[4]
    after = next(a for a in moves(start, n, (-2,))
                 if len(set(a)-set(start)) == length+5)
    target = after + ((0, 4), (n-4, n-1))
    assert all(sorted(axis) == list(range(n)) for axis in zip(*target))
    sums = tuple(map(sum, target))
    assert sums == tuple(map(sum, start)) + (4, 2*n-5)
    assert len(set(sums)) == n and min(sums) == 4 and max(sums) == 2*n-5
    print(n, len(group), sorted(rows))
