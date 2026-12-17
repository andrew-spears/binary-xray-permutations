"""Independent path search for the cases passed on by search.cpp."""
from collections import Counter, deque
from itertools import accumulate, permutations
import sys


def margins(m):
    base = set(range(m))
    one = base - {m-1} | {m}
    return {
        'A': (base - {m-1} | {m+2}, base),
        'B': (base - {m-2} | {m+1}, base),
        'C': (base - {m-3} | {m}, base),
        'D': (base - {m-1} | {m+1}, one),
        'E': (base - {m-2} | {m}, one),
    }


def shape(p):
    a, b = map(set, zip(*p))
    for name, (r, c) in margins(len(p)).items():
        if (a, b) in ((r, c), (c, r)):
            return name
    raise ValueError(p)


def moves(p, radius=2):
    yield tuple(sorted((c, r) for r, c in p))
    for k in range(-radius, radius+1):
        nxt = {r: c+k for r, c in p}
        for start in nxt.keys() - set(nxt.values()):
            t = start
            path = set()
            while t in nxt:
                path.add(t)
                t = nxt[t]
            if min(start-k, t) >= 0:
                yield tuple(sorted((c+k, r-k) if r in path else (r, c)
                                   for r, c in p))


def escape(p, pair):
    seen = {p}
    todo = deque([p])
    while todo:
        for q in moves(todo.popleft()):
            if q not in seen:
                if shape(q) not in pair:
                    return q
                seen.add(q)
                todo.append(q)
    raise AssertionError(('trapped', pair, p))


def named(m, kind, columns):
    rows, cols = margins(m)[kind]
    assert sorted(columns) == sorted(cols)
    p = tuple(zip(sorted(rows), columns))
    sums = sorted(map(sum, p))
    assert len(set(sums)) == m and 3 <= sums[0] and sums[-1] <= 2*m-2
    return p


def example():
    a = named(11, 'A', [8, 5, 3, 1, 10, 2, 6, 4, 9, 7, 0])
    p = a
    seen = set()
    while p not in seen:
        seen.add(p)
        for k, start, target in [(1, 13, 11), (2, 12, 13)]:
            nxt = {r: c+k for r, c in p}
            path = set()
            t = start
            while t in nxt:
                path.add(t)
                t = nxt[t]
            assert t == target
            p = tuple(sorted((c+k, r-k) if r in path else (r, c) for r, c in p))
            if k == 1:
                p = tuple(sorted((c, r) for r, c in p))
                assert shape(p) == 'D'
        assert shape(p) == 'A'
    assert p == a and len(seen) == 6
    q = escape(a, 'AD')
    assert sorted(map(sum, a)) == sorted(map(sum, q))
    print('Six rounds return to A. With extra moves:', shape(q), q)
    assert not any(sorted(r+c for r, c in enumerate(y)) == [3]*3 + [7]*3
                   for y in permutations(range(6)))


def trap():
    child = [1, 5, 13, 9, 3, 12, 2, 7, 8, 4, 11, 0, 10, 14, 6]
    assert sorted(child) == list(range(15))
    p = named(15, 'C', [11, 5, 13, 9, 0, 3, 1, 7, 8, 4, 12, 10, 14, 6, 2])
    path = set()
    t = child[0] + 3
    while t < 15:
        path.add(t)
        t = child[t] + 3
    assert t == 15
    lifted = [(0, 4)] + [(c+3, r-3) if r in path else (r, c)
                         for r, c in enumerate(child) if r]
    assert sorted(map(sorted, lifted)) == sorted(map(sorted, p))
    sums = sorted(map(sum, p))
    target = sums + [58-x for x in reversed(sums)]
    heights = list(accumulate(x-2*i for i, x in enumerate(target)))
    assert len(set(target)) == 30 and heights[-1] == 0
    assert min(heights[:-1]) == heights[14] == 3

    queue, seen = [p], {p}
    for a in queue:
        for b in moves(a, 18):
            if b not in seen:
                assert sorted(map(sum, b)) == sums
                seen.add(b)
                queue.append(b)
    counts = Counter(map(shape, seen))
    assert counts == {'C': 24, 'E': 24}
    print('Path orbit:', counts)
    a = tuple(zip([*range(14), 15], [11, 5, 6, 9, 0, 15, 1, 7, 8, 4, 12, 10, 3, 14, 2]))
    assert a in seen
    cycle = {0, 3, 4, 9, 10, 11, 12}
    assert {c for r, c in a if r in cycle} == cycle
    b = tuple(sorted((c, r) if r in cycle else (r, c) for r, c in a))
    repaired = escape(b, 'CE')
    assert sorted(map(sum, repaired)) == sums
    print('One ordinary cycle then paths:', shape(repaired), repaired)


if __name__ == '__main__':
    example()
    trap()
    if '--pipe' in sys.argv:
        totals = Counter()
        for line in sys.stdin:
            if line.strip() == 'end':
                break
            m, kind, *cols = line.split()
            p = named(int(m), kind, list(map(int, cols)))
            q = escape(p, {'A': 'AD', 'C': 'CE'}[kind])
            assert sorted(map(sum, p)) == sorted(map(sum, q))
            totals[int(m), kind] += 1
        else:
            raise RuntimeError('incomplete enumeration')
        print('Escaped:', sorted(totals.items()))
