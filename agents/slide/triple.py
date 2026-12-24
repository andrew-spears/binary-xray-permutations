"""Four complementary hooks at a guarded minimum of three."""
from collections import Counter
from itertools import accumulate

from double import check, orient
from lift import solve, targets


def heights(t, h):
    return list(accumulate((s-2*i-(i >= h) for i, s in enumerate(t)), initial=0))


def cases(m, h, lo):
    base = [2*i+(i >= h) for i in range(m)]
    base[-1] += 3
    for t in targets(base, lo=lo):
        if min(heights(t, h)[h:]) == 3:
            yield t


def verify(t, h, j, cells):
    m = len(t)
    expected = Counter(range(m)) + Counter(range(m+1))
    expected.update([m+j])
    expected.subtract([h, m+j-3])
    assert Counter(v for edge in cells for v in edge) == expected
    assert tuple(map(sum, cells)) == t
    return cells


def margins(m, h, j):
    a = frozenset(range(m)) | {m+j}
    b = frozenset(range(m+1))
    if h == m:
        a, b = b, a
    return a-{h}, b-{m+j-3}


def prefix(t, x, j):
    k = len(t)
    if k < 10:
        out = check(*margins(k, x, j), t)
    elif j <= 1:
        board = set(range(k+j+1))
        out = check(board-{x}, board-{k+j-3}, t+(2*k+1,)*j, True)
        if j:
            assert sorted(out[-1]) == [k, k+1]
            out = out[:-1]
    else:
        i = k-1 if t[-1] != k+j+x else k-2
        z = t[i]-k-j
        board = set(range(k+3-j))
        out = check(board-{x}, board-{z}, t[:i]+t[i+1:]+(2*k-1,)*(3-j), True)
        if j == 2:
            assert sorted(out[-1]) == [k-1, k]
            out = out[:-1]
        out = out[:i]+((k+j, z),)+out[i:]
    return verify(t, x, j, out)


def reverse(cells, v, d):
    out = list(cells)
    nxt = {r: i for i, (r, c) in enumerate(out)}
    while v in nxt:
        i = nxt[v]
        r, c = out[i]
        v = c+d
        out[i] = v, r-d
    return v, tuple(out)


def suffix(t, h):
    m = len(t)
    board = set(range(m+1))
    if m <= 4:
        for j in range(4):
            a, b = margins(m, h, j)
            if len(a) == len(b) == m:
                out = solve(a, b, t)
                if out is not None:
                    return j, verify(t, h, j, out)
        raise AssertionError((t, h))
    if h >= 3 and heights(t, h)[h-1] >= 2:
        cells = check(board-{m}, board-{h-3}, t)
        v, out = reverse(cells, h, 3)
        j = v-m
    elif h >= 2 and heights(t, h)[h-1] == 1:
        a = h-1
        first = check(range(a), set(range(a+1))-{a-1}, t[:a])
        if h >= m-2:
            j, small = suffix((1,)+tuple(s-2*(a-1) for s in t[a:]), 2)
            assert sorted(small[0]) == [0, 1]
            out = first+tuple((r+a-1, c+a-1) for r, c in small[1:])
        else:
            low = set(range(m-a+1))
            cells = check(low-{m-2-a}, low-{1}, tuple(s-2*a for s in t[a:]), True)
            v, tail = reverse(tuple((r+a, c+a) for r, c in cells), a, 1)
            assert v in (m-2, m+1)
            j = int(v == m+1)
            out = first+tail
    else:
        assert h in (1, 2)
        cells = check(board-{m-2}, board-{h-1}, t, h == 2)
        v, out = reverse(cells, h, 1)
        assert v in (m-2, m+1)
        j = int(v == m+1)
    assert j in range(4)
    return j, verify(t, h, j, out)


def sides():
    for m in range(1, 14):
        p = q = 0
        for h in range(1, m+1):
            for t in cases(m, h, 1):
                suffix(t, h)
                q += 1
                if m >= 5 and t[0] > h:
                    for j in range(4):
                        prefix(t, h, j)
                    p += 1
            solve.cache_clear()
        print("sides", m, p, q)


def replay(n):
    counts = Counter()
    for x in range(1, n-2):
        for y in range(x+1, n-1):
            base = [2*i+(i >= x)+(i >= y) for i in range(n-1)]
            for t in targets(base, lo=x+1):
                ht = list(accumulate((s-b for s, b in zip(t, base)), initial=0))
                if min(ht[x:y+1]) != 3:
                    continue
                for k in range(max(5, x), y+1):
                    if ht[k] != 3:
                        continue
                    j, tail = suffix(tuple(2*n-2-s for s in reversed(t[k:])), n-1-y)
                    edges = prefix(t[:k], x, 3-j)
                    edges += tuple((n-1-r, n-1-c) for r, c in reversed(tail))
                    assert tuple(map(sum, orient(edges, n, x, y))) == t
                    counts[3-j] += 1
            solve.cache_clear()
    print("boards", n, sorted(counts.items()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    sides()
    for n in range(7, 14):
        replay(n)
