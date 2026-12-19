"""Construct witnesses (zero-based, edges listed in stone order)."""
from functools import lru_cache
from itertools import accumulate, permutations
from pathlib import Path
import sys

from reverse import Z, ports, strategy, turn

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lift"))
from construct import first, orient, second, words


def switch(core, state, k, steps, action):
    m = len(core)+2
    sources, sinks = ports(state, k)
    nxt = {r: c+k for r, c in core}
    for src in sources:
        x = src[0]*m + src[1]
        path = set()
        while x in nxt:
            assert x not in path
            path.add(x)
            x = nxt[x]
        dst, = [t for t in sinks if t[0]*m+t[1] == x]
        out = turn(state, k, src, dst)
        if action(out, steps-1) is not None:
            j = dst[0]-src[0]
            return [(c+k-j, r-k+j) if r in path else (r-j, c+j)
                    for r, c in core], out
    raise AssertionError("uncovered pairing")


def wrap(edges):
    """Pass the two selected cells first, followed by the rest in any order."""
    m = len(edges)
    i, j = map(sum, edges[:2])
    action = strategy(i, j)
    core = list(edges[2:])
    state = tuple(map(frozenset, zip(*edges[:2]))) + (Z, Z)
    for steps in range(4, -1, -1):
        k = action(state, steps)
        if k == 'fill':
            break
        assert k is not None
        core, state = switch(core, state, k, steps, action)
    board = set(range(-1, m+1))
    rows = board - {r for r, c in core}
    cols = board - {c for r, c in core}
    for order in permutations(cols):
        extra = dict(zip(rows, order))
        if sorted(r+c for r, c in extra.items()) == sorted((1, i, j, 2*m-3)):
            return tuple(sorted(((r+1, c+1) for r, c in core+list(extra.items())), key=sum))
    raise AssertionError("cannot fill")


@lru_cache(maxsize=8192)
def solve(w):
    if len(w) == 1:
        assert w == (0,)
        return ((0, 0),)
    h = list(accumulate(w))
    j = min(h[:-1])
    assert h[-1] == 0 and j >= 0
    if j == 3:
        assert w[0] == -w[-1] == 3
        return wrap(solve(w[1:-1]))
    assert j < 3
    t = h.index(j)+1
    u = (w[0]-j,) + w[1:-1] + (w[-1]+j,)
    left, right = solve(u[:t]), solve(u[t:])
    if not j:
        return left + tuple((x+t, y+t) for x, y in right)
    edges = first(list(left), list(right))
    return tuple(orient(edges if j == 1 else second(edges)))


def verify(w, edges):
    for axis in zip(*edges):
        assert sorted(axis) == list(range(len(w)))
    assert tuple(x+y-2*i for i, (x, y) in enumerate(edges)) == w


if __name__ == "__main__":
    for n in range(1, 16):
        total = wrapped = 0
        for word in words(n):
            if max(map(abs, word)) <= 3:
                verify(word, solve(word))
                total += 1
                wrapped += min(accumulate(word[:-1]), default=0) == 3
        print(n, total, wrapped, flush=True)
