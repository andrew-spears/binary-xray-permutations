"""Generate and replay endpoint swaps. Edge IDs are preserved even for ties."""
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lift"))
from construct import orient


def component(edges, start):
    arcs = orient(edges)
    nxt = {r: i for i, (r, c) in enumerate(arcs)}
    seen = set()
    while start not in seen:
        seen.add(start)
        start = nxt[arcs[start][1]]
    return seen


def swap(edges, i, j, x, step):
    assert i != j and x in edges[i] and x+step in edges[j]
    edges[i] = (sum(edges[i])-x, x+step)
    edges[j] = (sum(edges[j])-x-step, x)


def along(arcs, start):
    """Follow shifted arcs until we run out; only used from path sources."""
    nxt = {r: i for i, (r, c) in arcs.items()}
    while start in nxt:
        i = nxt[start]
        yield i
        start = arcs[i][1]+1


def same_cycle(edges, i, j):
    if i == j:
        return
    arcs = dict(enumerate(orient(edges)))
    r, c = arcs.pop(i)
    _, v = arcs.pop(j)
    # After cutting i and j, reverse the path from v to r.
    nxt = {a: k for k, (a, b) in arcs.items()}
    while v != r:
        k = nxt[v]
        arcs[k] = (arcs[k][1], v)
        v = arcs[k][0]
    for x in (r, c):
        route = list(along(arcs, x+1))
        t = arcs[route[-1]][1]+1 if route else x+1
        if t in edges[j]:
            for k in route:
                yield k, x
                x = arcs[k][1]
            yield j, x
            return
    raise AssertionError("both paths ended off board")


def to_top(edges, i):
    """A solo chase, giving (next ID, lower endpoint) at each swap."""
    arcs = dict(enumerate(orient(edges)))
    while True:
        r, x = arcs.pop(i)
        singleton = r == x+1
        for k in along(arcs, x+1):
            yield k, x
            x = arcs[k][1]
        if x+1 == len(edges):
            return
        assert x+1 == r
        # Close the shifted cycle. A one-arc cycle just swaps orientation.
        if not singleton:
            yield i, x
        arcs = dict(enumerate(orient(edges)))
        if arcs[i][0] != r-1:
            arcs = {k: (b, a) for k, (a, b) in arcs.items()}
        assert arcs[i][0] == r-1


def solo(original, i):
    edges = list(original)
    moves = [(i, None)]
    for k, x in to_top(edges, i):
        swap(edges, i, k, x, 1)
        i = k
        moves.append((k, x))
    assert len(edges)-1 in edges[i]
    return moves


def trace(edges, low, high):
    n = len(edges)
    up = solo(edges, low)
    mirror = [(n-1-a, n-1-b) for a, b in edges]
    down = solo(mirror, high)
    labels = {}
    for i in range(n):
        if i not in labels:
            labels.update(dict.fromkeys(component(edges, i), i))
    seen = {labels[k] for k, x in up}
    b = next((b for b, (k, x) in enumerate(down) if labels[k] in seen), None)
    if b is None:
        return None
    a = next(a for a, (k, x) in enumerate(up) if labels[k] == labels[down[b][0]])
    work = list(edges)
    moves = []
    for k, x in up[1:a+1]:
        swap(work, low, k, x, 1)
        low = k
        moves.append((1, k, x))
    if a and low == high:
        return moves
    for k, x in down[1:b+1]:
        # The first merge may have changed the intended incidence.
        if n-2-x not in work[k]:
            k = next(t for t in component(work, low) if n-2-x in work[t])
        swap(work, high, k, n-1-x, -1)
        high = k
        moves.append((-1, k, n-1-x))
    assert high in component(work, low)
    return moves + [(1, k, x) for k, x in same_cycle(work, low, high)]


def transfer(edges, low, high):
    out = list(edges)
    target = list(map(sum, edges))
    target[low] += 1
    target[high] -= 1
    marks = {1: low, -1: high}
    moves = trace(edges, low, high)
    assert moves is not None
    for step, k, x in moves:
        assert marks[1] != marks[-1]
        swap(out, marks[step], k, x, step)
        marks[step] = k
    assert marks[1] == marks[-1]
    result = orient(out)
    assert list(map(sum, result)) == target
    assert all(sorted(axis) == list(range(len(edges))) for axis in zip(*result))
    return result


def barriers(p):
    edges = list(enumerate(p))
    for k in range(1, len(p)):
        crossed = [i for i in range(k) if p[i] >= k]
        if not crossed:
            yield k
        elif len(crossed) == 1 and component(edges, crossed[0]) & {k-1, k}:
            yield k


if __name__ == "__main__":
    for n in range(2, 8):
        total = extra = 0
        for p in permutations(range(n)):
            edges = list(enumerate(p))
            common = n-1 in component(edges, 0)
            cuts = list(barriers(p))
            for i, j in permutations(range(n), 2):
                if not common and not any(i < k <= j for k in cuts):
                    continue
                transfer(edges, i, j)
                total += common
                extra += not common
        print(n, total, extra, flush=True)
    p = (5, 1, 2, 3, 13, 6, 9, 0, 4, 10, 8, 11, 12, 7)
    edges = list(enumerate(p))
    print(trace(edges, 1, 12))
    print(transfer(edges, 1, 12))
