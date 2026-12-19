"""Finite proof for wrapping 3 and -3. No size parameter, solver or bit cutoff."""
from functools import cache
from itertools import permutations


# Each frozenset gives the exceptions to {v < 0}, not the set itself.
Z = frozenset()
PAIRS = ((2, 3), (2, 4), (2, 5), (3, 4), (3, 5))


@cache
def move(a, k):
    return frozenset(x+k for x in a) ^ frozenset(range(min(0, k), max(0, k)))


def holes(floor, sums):
    """Take one row and column per sum out of the interval [floor, infinity)."""
    if not sums:
        yield move(Z, floor), move(Z, floor)
        return
    for a, b in holes(floor, sums[1:]):
        for x in range(floor, sums[0]-floor+1):
            y = sums[0]-x
            if (x in a) == (x < 0) and (y in b) == (y < 0):
                yield a ^ {x}, b ^ {y}


def top(d):
    # High end coordinates relative to m. Add m, and reserve
    # (m-r,m-s) for the final sum 2m-d.
    return {(move(Z, 1) ^ {-r}, move(Z, 1) ^ {r-d}) for r in range(d+1)}


def ports(state, k):
    a, b, c, d = state
    b, d = move(b, k), move(d, k)
    sources, sinks = [], []
    for boundary, (r, s) in enumerate(((a, b), (c, d))):
        for v in r ^ s:
            in_row = (v < 0) != (v in r)
            target = sources if in_row == bool(boundary) else sinks
            target.append((boundary, v))
    assert len(sources) == len(sinks)
    return sources, sinks


def turn(state, k, src, dst):
    a, b, c, d = state
    u, v = [frozenset(x for end, x in (src, dst) if end == i) for i in (0, 1)]
    j = dst[0] - src[0]
    return (move(a ^ u, -j), move(move(b, k) ^ u, j-k),
            move(c ^ v, -j), move(move(d, k) ^ v, j-k))


@cache
def choices(state, k, limit):
    sources, sinks = ports(state, k)
    if not 2 <= len(sources) <= limit:
        return ()
    return tuple(tuple(turn(state, k, x, y) for x, y in zip(sources, order))
                 for order in permutations(sinks))


@cache
def strategy(i, j, d=3, limit=3):
    goal = set(holes(-1, (d-2, i, j)))
    high = top(d)

    @cache
    def action(state, steps):
        a, b, c, e = state
        if (a, b) in goal and (c, e) in high:
            return 'fill'
        if not steps or sum(map(abs, c)) + sum(map(abs, e)) > d:
            return None
        for k in range(-limit, limit+1):
            rows = choices(state, k, limit)
            if rows and all(any(action(t, steps-1) is not None for t in row) for row in rows):
                return k
        return None

    return action


def proof(i, j, d=3, depth=4, limit=3):
    starts = set(holes(0, (i, j)))
    action = strategy(i, j, d, limit)
    return [sum(action((a, b, Z, Z), s) is None for a, b in starts)
            for s in range(depth+1)]


if __name__ == "__main__":
    for i, j in PAIRS:
        result = proof(i, j)
        print(i, j, result)
        assert result[-1] == 0
