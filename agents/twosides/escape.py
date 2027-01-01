"""Shortest unit descents on seven wall instances, not an all-size proof."""

from wall import wall, check


def outside(g, start, stop, skip):
    adj = [[] for _ in range(len(g))]
    for i, (a, b) in enumerate(g):
        if i not in skip:
            adj[a].append((b+1, i))
            if a != b:
                adj[b].append((a+1, i))
    queue = [start]
    prev = {start: None}
    for v in queue:
        if v == stop:
            path = []
            seen = set()
            while v != start:
                u, i = prev[v]
                if i in seen:
                    return outside(g, start, stop, skip | {i})
                seen.add(i)
                path.append((i, u, v))
                v = u
            return path[::-1]
        for w, i in adj[v]:
            if w not in prev:
                prev[w] = v, i
                queue.append(w)
    raise AssertionError("outside path not found")


def inside(g, ids, v, stop):
    if v == stop:
        return []
    for i in ids:
        if v in g[i]:
            w = sum(g[i])-v+1
            rest = inside(g, [j for j in ids if j != i], w, stop)
            if rest is not None:
                return [(i, v, w)] + rest


def descend(r):
    g, x, y, B = wall(r)
    t = tuple(map(sum, g))
    run = [i for i, (a, b) in enumerate(g) if y <= a == b < B-r]
    assert len(run) == 2*r and g[0] == (0, x)
    skip = {0, *run}
    for j in range(r+2):
        if j <= r:
            a, b = B-r+j, y-j
            path = outside(g, a, b, skip) + inside(g, run, b, a)
            start = end = a
        else:
            start, end = x, y+1
            p = y-r-1
            path = [(0, x, 1)] + outside(g, 1, p, skip) + inside(g, run, p, end)
        assert path[-1][2] == end
        old = g[:]
        used = set()
        for i, u, v in path:
            assert i not in used and start == u
            assert g[i] == tuple(sorted((u, v-1)))
            g[i] = tuple(sorted((u-1, v)))
            start = v
            used.add(i)
        assert max(abs(a-c) for (a, b), (c, d) in zip(old, g)) <= 1
        h = int(j > r)
        check(t, x-h, y+h, g)
    print("first descent", len(g), r+2, flush=True)


if __name__ == "__main__":
    for r in range(3, 16, 2):
        descend(r)
