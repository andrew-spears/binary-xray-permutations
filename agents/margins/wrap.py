"""Construct labelled witnesses. A cell's list index, not its sum, is its ID."""
from itertools import permutations
from math import prod


def check(cells, p, sums):
    n = len(cells)
    assert 0 <= p < n or p == n == 0
    assert sorted(r for r, c in cells) == [0]*p + list(range(n-p))
    assert sorted(c for r, c in cells) == list(range(p, n)) + [n-1]*p
    assert tuple(map(sum, cells)) == sums


def path(cells, p, i, end):
    nxt = {r: j for j, (r, c) in enumerate(cells)}
    while True:
        yield i
        v = cells[i][1] - p + 1
        if v == end:
            return
        i = nxt[v]


def flip(cells, p, route):
    out = list(cells)
    for i in route:
        r, c = cells[i]
        out[i] = c-p+1, r+p-1
    return tuple(out)


def release(cells, p, protect=False):
    """All p+1 choices T_p -> T_(p-1), or keep both outer cells fixed."""
    n = len(cells)
    for i, (r, c) in enumerate(cells):
        if r:
            continue
        route = tuple(path(cells, p, i, n-p))
        if protect and (0 in route or n-1 in route):
            continue
        out = flip(cells, p, route)
        start, = (j for j, (x, _) in enumerate(out) if x == n-p)
        assert flip(out, p, path(out, p, start, 0)) == cells
        yield out


def wrap(frame, core, level=0, anchored=False):
    """core is an ordinary tuple of cells. Generate lazily, inside out."""
    if not frame:
        assert level == 0
        yield core
        return
    a = frame[0]
    n = 2*len(frame) + len(core)
    assert 0 <= level <= a < n
    for inner in wrap(frame[1:], core, max(0, a-1)):
        shift = int(not a)
        middle = tuple((r+shift, c+2-shift) for r, c in inner)
        cells = ((0, a),) + middle + ((n-1-a, n-1),)
        yield from descend(cells, a, level, anchored)


def descend(cells, p, level, anchored):
    if p == level:
        yield cells
        return
    for out in release(cells, p, anchored and p > 1):
        yield from descend(out, p-1, level, anchored)


def frames(k, after=0):
    if not k:
        yield ()
        return
    for x in range(after+2):
        for pre in frames(k-1, x):
            yield pre + (x,)


def boundary(cells):
    nxt = dict(cells)
    v = nxt[0]
    while v:
        if v == len(cells)-1:
            return True
        v = nxt[v]
    return False


def replay(n):
    total = 0
    for k in range(1, n//2 + 1):
        m = n-2*k
        for perm in permutations(range(m)):
            core = tuple(enumerate(perm))
            for f in frames(k):
                word = f + tuple(c-r for r, c in core) + tuple(-x for x in reversed(f))
                sums = tuple(2*i+x for i, x in enumerate(word))
                seen = set()
                for cells in wrap(f, core):
                    check(cells, 0, sums)
                    assert cells not in seen
                    seen.add(cells)
                    if f[0]:
                        assert boundary(cells)
                assert len(seen) == prod(x+1 for x in f)
                total += len(seen)
                if f[0]:
                    for cells in wrap(f, core, anchored=True):
                        assert cells in seen
                        assert 0 in cells[0] and n-1 in cells[-1]
                        seen.remove(cells)
                    assert len(seen) < prod(x+1 for x in f)
    return total


if __name__ == "__main__":
    for n in range(2, 11):
        print(n, replay(n), flush=True)
