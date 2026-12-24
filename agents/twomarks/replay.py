"""All labelled partial permutations; count via direct completion, not the bijections."""
from collections import Counter
from itertools import permutations, product


def moves(g, n):
    for d in (-1, 0, 1):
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
