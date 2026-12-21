"""Check the regular graph on all small partial placements, by cell ID."""
from collections import Counter
from itertools import combinations_with_replacement, product


def margins(cells):
    return tuple(frozenset(e[i] for e in cells) for i in (0, 1))


def profile(cells):
    return tuple(sorted(x for e in cells for x in e))


def placements(sums):
    for rows in product(*(range(t+1) for t in sums)):
        if len(set(rows)) < len(rows):
            continue
        cols = tuple(t-r for t, r in zip(sums, rows))
        if len(set(cols)) == len(rows):
            yield tuple(zip(rows, cols))


def moves(cells):
    rows, cols = margins(cells)
    nxt = {r: i for i, (r, c) in enumerate(cells)}
    for start in rows:
        for hole in range(start+max(cols)+1):
            if hole in cols:
                continue
            shift = start-hole
            v = start
            out = list(cells)
            while v in nxt:
                i = nxt[v]
                r, c = cells[i]
                out[i] = c+shift, r-shift
                v = c+shift
            if v >= 0:
                yield shift, start, v, tuple(out)


def check(sums):
    m = len(sums)
    slack = sum(sums)-m*(m-1)
    graph = {}
    for cells in placements(sums):
        rows, cols = margins(cells)
        moveset = list(moves(cells))
        assert len(moveset) == slack
        assert len({margins(out) for _, _, _, out in moveset}) == slack
        for d, a, b, out in moveset:
            assert min(profile(out)) >= 0 and tuple(map(sum, out)) == sums
            assert margins(out) == ((rows-{a}) | {b}, (cols-{b-d}) | {a-d})
            assert (profile(out) == profile(cells)) == (d == 0)
        graph[cells] = set(moveset)
    for cells, edges in graph.items():
        for d, a, b, out in edges:
            assert (d, b, a, cells) in graph[out]

    remaining = set(graph)
    while remaining:
        todo = [remaining.pop()]
        for cells in todo:
            for _, _, _, out in graph[cells]:
                if out in remaining:
                    remaining.remove(out)
                    todo.append(out)
        ordered = Counter(map(margins, todo))
        assert len(ordered) >= slack+1
        assert (slack+1)*max(ordered.values()) <= len(todo)
        p = max(len(r-c) for r, c in ordered)
        assert len(set(map(profile, todo))) >= slack//2+1
        for cells in todo:
            r, c = margins(cells)
            if len(r-c) != p:
                continue
            buckets = Counter(profile(out) for d, a, b, out in graph[cells] if d)
            assert sum(buckets.values()) == slack-p
            assert all(v <= 2 for v in buckets.values())
            singles = 0
            for d, a, b, out in graph[cells]:
                if (d > 0 and {a, a-d} <= r-c) or (d < 0 and {b-d, b} <= c-r):
                    assert buckets[profile(out)] == 1
                    singles += 1
            assert singles == p*(p-1)
            assert 2*len(buckets) >= slack-p+p*(p-1)
    return len(graph)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    for m in range(1, 6):
        print(m, sum(check(t) for t in combinations_with_replacement(range(8), m)))
