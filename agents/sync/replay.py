"""Reconstruct actual labelled cells, including the optional solved pieces."""
from collections import defaultdict, deque
from itertools import permutations, product

from clock import schedule


def undo_pay(cells, h):
    n = len(cells)
    adj = defaultdict(list)
    for i, (r, c) in enumerate(cells):
        adj[r].append((i, c+h+1))
    prev = {h: None}
    todo = deque([h])
    while todo:
        v = todo.popleft()
        for i, u in adj[v]:
            if u not in prev:
                prev[u] = (v, i)
                todo.append(u)
    assert n in prev
    path = set()
    v = n
    while v != h:
        v, i = prev[v]
        path.add(i)
    return [(c+h, r-h) if i in path else (r-1, c+1)
            for i, (r, c) in enumerate(cells)]


def word(perm):
    return [c-i for i, c in enumerate(perm)]


def check(f, g, middle, blocks, trace):
    left, right = iter(f), iter(g)
    ops, low, high = [], [], []
    for op in trace:
        if op == 'L':
            x = next(left)
            low.append(x)
        elif op == 'R':
            x = next(right)
            high.append(-x)
        elif op in ('A', 'B'):
            x = blocks[op]
            if op == 'A':
                low.extend(word(x))
            else:
                high.extend(reversed(word(x)))
        else:
            x = op
        ops.append((op, x))
    assert not list(left) and not list(right)
    target = low + word(middle) + high[::-1]
    cells = list(enumerate(middle))
    for op, x in reversed(ops):
        n = len(cells)
        if op == 'L':
            cells = [(x, 0)] + [(r+1, c+1) for r, c in cells]
        elif op == 'R':
            cells.append((n, n-x))
        elif op == 'A':
            cells = list(enumerate(x)) + [(r+len(x), c+len(x)) for r, c in cells]
        elif op == 'B':
            cells.extend((n+r, n+c) for r, c in enumerate(x))
        else:
            cells = undo_pay(cells, x)
    assert len(cells) == len(target)
    assert all(r+c == 2*i+target[i] for i, (r, c) in enumerate(cells))
    assert all(sorted(axis) == list(range(len(cells))) for axis in zip(*cells))
    if trace[0] == 1:
        perm = dict(cells)
        v = perm[0]
        while v and v != len(cells)-1:
            v = perm[v]
        assert v == len(cells)-1


def arms(total, limit=1):
    if not total:
        yield ()
    for a in range(1, min(total, limit, 3)+1):
        for f in arms(total-a, a+1):
            yield f + (a,)


if __name__ == '__main__':
    assert __debug__
    for s in range(1, 11):
        count = 0
        for f, g in product(arms(s), repeat=2):
            trace = schedule(f, g)
            check(f, g, (), {'A': (), 'B': ()}, trace)
            for core in permutations(range(3)):
                check(f, g, core, {'A': (2, 1, 0), 'B': (1, 3, 0, 2)}, trace)
            count += 1
        print(s, count)
