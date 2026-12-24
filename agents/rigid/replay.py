"""All optimal unordered edge sets via adjacent slot pools."""
from collections import Counter
from itertools import permutations

L = (3, 4, 5, 7, 8, 9)
M = (0, 2, 4, 6, 8)
A = (-1, 1, 2, 5)
B = (0, 1, 2, 4)
Z = (-1,)


def moves(left, sums, following):
    r = len(sums)
    pool = Counter(i // 2 for i in range(r, 2*r + following))
    for u in sorted(set(permutations(left))):
        v = tuple(t-x for x, t in zip(u, sums))
        if Counter(v) <= pool and all(x <= y for x, y in zip(u, v)):
            yield tuple(sorted(y-r for y in (pool-Counter(v)).elements())), tuple(zip(u, v))


def shift(edges, b):
    return tuple((x+b, y+b) for x, y in edges)


def finish(left, sums):
    if left[-1] == 2:
        for tail, e in moves(left[:-1], sums, 1):
            for _, f in moves(tail, Z, 0):
                yield e + shift(f, 4)


def diff(e, f):
    return sum(a != b for a, b in zip(e, f))


def orient(edges, targets, distance):
    n = len(edges)
    incident = [[] for _ in edges]
    for i, (x, y) in enumerate(edges):
        assert 0 <= x <= y < n
        incident[x].append(i)
        incident[y].append(i)
    assert all(len(a) == 2 for a in incident)
    cells = [None]*n
    for x in range(n):
        while True:
            i = next((j for j in incident[x] if cells[j] is None), None)
            if i is None:
                break
            y = sum(edges[i])-x
            cells[i] = (x, y)
            x = y
    assert sorted(x for x, y in cells) == sorted(y for x, y in cells) == list(range(n))
    assert [x+y for x, y in cells] == targets
    assert sum(abs(x-y) for x, y in cells) == distance


start = list(moves((0, 0, 1, 1, 2, 2), L, 5))
states = {a for a, _ in start}
while True:
    steps = [(a, b, e) for a in states for b, e in moves(a, M, 5)]
    new = {b for _, b, _ in steps} - states
    if not new:
        break
    states.update(new)

ends = {t: [(a, e) for a in states for e in finish(a, t)] for t in (A, B)}
live = {a for t in ends for a, _ in ends[t]}
assert len(live) == 5 and len(ends[A]) == 1 and len(ends[B]) == 4
assert all(a in live for a, b, _ in steps if b in live)
starts = [(a, e) for a, e in start if a in live]
loops = {a: e for a, b, e in steps if a == b and a in live}
assert loops.keys() == live
assert sum(a == b and a in live for a, b, _ in steps) == len(live)
p, last = ends[A][0]
first, = [e for a, e in starts if a == p]
other = [(a, b, e) for a, b, e in steps if a != b and b in live]
counts = Counter(a for a, _ in starts)
assert sorted(counts.values()) == [1, 1, 1, 1, 2]
assert len(other) == 2 and len({a for a, _, _ in other}) == 2
assert all(p not in (a, b) and counts[b] == 2 for a, b, _ in other)
assert min(diff(first, e) for a, e in starts if a != p) >= 2
assert min(diff(loops[p], e) for a, b, e in steps if b in live and a != p) >= 2
assert min(diff(last, e) for _, e in ends[B]) >= 2
assert any(diff(first, e) == diff(loops[p], loops[a]) == diff(last, f) == 2
           for a, e in starts for b, f in ends[B] if a == b)
repair = ((-1, 1), (-3, 4), (-1, 3), (2, 2), (3, 4))
assert sorted(sum(repair, ())) == sorted(sum(last, ()))
assert last == ((-3, 2), (-1, 2), (-1, 3), (1, 4), (3, 4))
paths = starts
for k in range(11):
    origin = 6+5*k
    opt = 40+24*k
    for t in (A, B):
        targets = list(L) + list(range(12, 2*origin, 2)) + [2*origin+x for x in t+(7,)]
        witnesses = [e+shift(f, origin) for a, e in paths for b, f in ends[t] if a == b]
        assert len(set(witnesses)) == len(witnesses) == (1 if t == A else 5+2*k)
        for w in witnesses:
            orient(w, targets, opt)
        if t == A:
            prefix = witnesses[0][:-5]
        else:
            orient(prefix+shift(repair, origin), targets, opt-2)
    paths = [(b, e+shift(f, origin)) for a, e in paths for c, b, f in steps
             if c == a and b in live]
print(len(states), "reachable states;", len(live), "live; labelled replay k=0..10 OK")
