"""Finite induction for two arms of heights 1,2,3. Also returns move traces."""
from collections import deque
from functools import cache
from itertools import product


REG = (0, 1, 2, 3)
CLEAR = (REG, ())
START = (CLEAR, CLEAR, 0)
END = (1, 0)


def choices(clock):
    height, ticks = clock
    if ticks:
        yield height, ticks-1
    else:
        for a in range(max(1, height-1), 4):
            yield a, a-1


def load(side, clock):
    a, queue = side
    h, left = clock
    return a, queue + ((h,) if left == h-1 else ())


def allowed(a, n):
    return (0 <= a[0] and a[-1] == 3 and a[n:] == REG[n:]
            and (not n or a[:n][-1] < n)
            and all(y-x <= 1 for x, y in zip(a, a[1:])))


def pay(a, h):
    return tuple(sorted((h,) + tuple(v+1 for v in a[:3])))


def moves(state, n):
    (a, f), (b, g), d = state
    for side, (x, t) in enumerate(((a, f), (b, g))):
        if t and t[0] in x[:n]:
            y = list(x)
            y.remove(t[0])
            c = tuple(v-1 for v in y) + (3,)
            other = (a, b)[1-side]
            if allowed(c, n-1) and other[n-1:] == REG[n-1:]:
                new = list(state)
                new[side] = c, t[1:]
                yield 'LR'[side], tuple(new)
    if not n or not allowed(a, n-1) or not allowed(b, n-1):
        return
    for h in range(1, min(d, n-1)+1):
        c, e = pay(a, h), pay(b, h)
        if (allowed(c, n) and allowed(e, n)
                and c.count(h)+e.count(h) > h+1):
            yield h, ((c, f), (e, g), d-h)


@cache
def advance(state, p, q):
    a, b, d = state
    root = (load(a, p), load(b, q), d+1)
    seen = {root: ()}
    todo = [root]
    out = {}
    for u in todo:
        x, y, debt = u
        n = len(x[1])+len(y[1])+p[0]+q[0]-2
        if (allowed(x[0], n) and allowed(y[0], n)
                and max(debt, len(x[1]), len(y[1])) <= 2
                and (p != END or x == CLEAR) and (q != END or y == CLEAR)):
            out[u] = seen[u]
        for op, v in moves(u, n):
            if v not in seen:
                seen[v] = seen[u] + (op,)
                todo.append(v)
    return out


def proof():
    root = frozenset([START])
    basis = {(END, END): [root]}
    todo = deque([(END, END, root)])
    edges = 0
    while todo:
        f, g, states = todo.popleft()
        for p, q in product(choices(f), choices(g)):
            edges += 1
            image = frozenset(v for u in states for v in advance(u, p, q))
            assert image and (p != END or q != END or START in image)
            old = basis.setdefault((p, q), [])
            if not any(s <= image for s in old):
                old.append(image)
                todo.append((p, q, image))
    print('basis', sum(map(len, basis.values())), 'edges', edges)


def ticks(arm):
    for a in arm:
        for r in reversed(range(a)):
            yield a, r


def schedule(f, g):
    assert sum(f) == sum(g)
    states = {START: ()}
    for p, q in zip(ticks(f), ticks(g)):
        next_states = {}
        blocks = tuple(op for op, c in zip('AB', (p, q)) if c == END)
        for u, trace in states.items():
            for v, more in advance(u, p, q).items():
                next_states.setdefault(v, trace + more + blocks)
        states = next_states
    return states[START]


if __name__ == '__main__':
    assert __debug__
    proof()
