"""Three-edge trade obstruction and radius-two repair."""
from collections import Counter
from itertools import combinations, product


def check(g, targets):
    n = len(g)
    cells = [None]*n
    adj = [[] for _ in g]
    for i, (x, y) in enumerate(g):
        assert 0 <= x <= y < n
        adj[x].append(i)
        adj[y].append(i)
    assert all(len(v) == 2 for v in adj)
    for x in range(n):
        while True:
            i = next((j for j in adj[x] if cells[j] is None), None)
            if i is None:
                break
            y = sum(g[i])-x
            cells[i] = x, y
            x = y
    assert sorted(x for x, y in cells) == sorted(y for x, y in cells) == list(range(n))
    assert [x+y for x, y in cells] == targets
    assert len(set(targets)) == n
    s = 0
    for i, t in enumerate(sorted(targets)):
        s += t-2*i
        assert s > 0 if i < n-1 else s == 0


def no_trade(options):
    owners = {e: i for i, opts in enumerate(options) for e in opts}
    assert len(owners) == sum(map(len, options))
    for a, b in combinations(owners, 2):
        if owners[a] == owners[b]:
            continue
        for (x, u), (y, v) in product((a, a[::-1]), (b, b[::-1])):
            z, w = y+v-u, x+u-y
            c = tuple(sorted((z, w)))
            if c not in owners or owners[c] in (owners[a], owners[b]):
                continue
            new = [tuple(sorted(e)) for e in ((y, w), (z, u), (x, v))]
            assert any(p == q for p, q in zip(new, (a, b, c)))


def replay(m):
    h, n = 3*m, 6*m

    def mirror(g):
        return [(n-y, n-x) for x, y in g]

    def center(g):
        return [(h+x, h+y) for x, y in g]

    long = [(2, n), (5, n)]
    left = [(1, 1), (2, 4), (4, 5), (3, 7), (3, 12), (6, 7), (6, 8),
            (8, 11), (10, 11), (10, 12), (9, 9)]
    middle = center([(-7, -4), (-7, -2), (-6, -2), (-6, -1), (-4, 1),
                     (-1, 4), (1, 6), (2, 6), (2, 7), (4, 7),
                     (-5, -5), (-3, -3), (0, 0), (3, 3), (5, 5)])
    flat = [(i, i) for i in range(13, h-7)]
    head = left[:3]+long
    tail = left[3:]+flat
    g = head+mirror(head)+tail+mirror(tail)+middle
    t = list(map(sum, g))
    check(g, t)
    t[0] += 1
    t[5] -= 1
    assert len(set(t+[x-1 for x in t[:5]]+[x+1 for x in t[5:10]])) == len(g)+10

    options = [[(1, 1), (1, 2)], [(1, 4), (2, 4), (1, 5)],
               [(4, 4), (4, 5)], [(1, n), (2, n)], [(4, n), (5, n)]]
    no_trade(options+[mirror(p) for p in options]+[[p] for p in g[10:]])

    new_left = [(1, 2), (1, 5), (3, 6), (3, 7), (4, 11), (4, 9), (6, 8),
                (7, 12), (10, 11), (9, 13), (8, 10)]
    new_middle = center([(-8, -3), (-7, -2), (-5, -3), (-6, -1), (-5, 2),
                         (-1, 4), (1, 6), (1, 7), (3, 6), (3, 8),
                         (-6, -4), (-4, -2), (0, 0), (2, 4), (5, 5)])
    assert Counter(sum(new_left, ()))+Counter([12]) == Counter(sum(left, ()))+Counter([13])
    new_head = new_left[:3]+long
    new_tail = new_left[3:]+[(i-1, i+1) for i, _ in flat]
    out = new_head+mirror(new_head)+new_tail+mirror(new_tail)+new_middle
    check(out, t)
    motion = [abs(x-y) for e, f in zip(g, out) for x, y in zip(e, f)]
    assert max(motion) == 2
    return sum(motion)-2*n


print("excess over 2N:", [replay(m) for m in (40, 41, 50)])
