"""Unit transfers and spreading a labelled block. Run with assertions on."""
from itertools import accumulate, combinations, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lift'))
from construct import orient


def check(g, t):
    assert list(map(sum, g)) == list(t)
    for side in (0, 1):
        assert sorted(e[side] for e in g) == list(range(len(t)))
    return g


def walk(g, start, shift):
    out = {r: k for k, (r, c) in enumerate(g)}
    path = []
    v = start
    while v in out:
        i = out.pop(v)
        path.append(i)
        v = g[i][1] + shift
    return path


def reverse(g, path):
    for k in path:
        x, y = g[k]
        g[k] = y+1, x-1


def common(g, cycle, up, down):
    """Cut one ordinary cycle into two paths, directed from up to down."""
    while cycle[0] != up:
        cycle = cycle[1:] + cycle[:1]
    for k in cycle[cycle.index(down)+1:]:
        g[k] = g[k][::-1]
    for x in g[up]:
        z = x+1
        path = []
        out = {r: k for k, (r, c) in enumerate(g) if k not in (up, down)}
        while z in out:
            k = out.pop(z)
            path.append(k)
            z = g[k][1]+1
        if z < len(g):
            assert z in g[down]
            reverse(g, path)
            g[up] = x+1, sum(g[up])-x
            g[down] = z-1, sum(g[down])-z
            return orient(g)
    raise AssertionError("both paths ended off-board")


def transfer(g, i, j):
    """Prefer i down, j up. Guaranteed if sum(j) - sum(i) in {0,1}."""
    t = list(map(sum, g))
    gap = t[j]-t[i]
    assert i != j
    g = orient(g)
    last = -1
    while True:
        check(g, t)
        spread = sum(abs(g[k][0]-g[k][1]) for k in (i, j))
        assert last < spread <= 2*(len(g)-1)
        last = spread
        cycle = walk(g, g[i][0], 0)
        if j in cycle:
            g = common(g, cycle, j, i)
            break
        for k in (i, j):
            if g[k][0] > g[k][1]:
                for m in walk(g, g[k][0], 0):
                    g[m] = g[m][::-1]
        path = walk(g, 0, 1)
        off = next((k for k in (i, j) if k not in path), None)
        if off is not None:
            reverse(g, walk(g, g[off][0], 1))
            continue
        u, v = sorted((i, j), key=path.index)
        reverse(g, path[path.index(u)+1:path.index(v)])
        g[u] = g[u][0], g[u][1]+1
        g[v] = g[v][0]-1, g[v][1]
        g = orient(g)
        if u == j:
            break
        if gap not in (0, 1):
            i, j = j, i
            break
        g[i], g[j] = g[j], g[i]
        if gap == 0:
            break
    t[i] -= 1
    t[j] += 1
    return check(g, t)


def plan(s, t):
    """Return firings by ID, from sorted s to sorted, dense t."""
    assert len(t) == len(s) and sum(s) == sum(t)
    assert sorted(s) == list(s)
    assert all(0 <= y-x <= 2 for x, y in zip(t, t[1:]))
    a = list(t)
    order = list(range(len(a)))
    undo = []
    while True:
        slack = list(accumulate(x-a[i] for x, i in zip(s, order)))
        assert min(slack, default=0) >= 0
        if not any(slack):
            break
        l = next(i for i, h in enumerate(slack) if h)
        r = slack.index(0, l)
        i, j = order[l], order[r]
        assert a[j] >= a[i]+2
        a[i] += 1
        a[j] -= 1
        middle = {a[k]: k for k in order[l+1:r] if a[i] <= a[k] < a[j]}
        chain = [i, *middle.values(), j]
        undo.extend(reversed(list(zip(chain, chain[1:]))))
        order.sort(key=a.__getitem__)
    rank = {i: k for k, i in enumerate(order)}
    return order, [(rank[i], rank[j]) for i, j in reversed(undo)]


def spread(g, ids, t):
    """Assign sorted t to the given IDs, listed in increasing old-sum order."""
    s = list(map(sum, g))
    order, moves = plan([s[k] for k in ids], t)
    for x, y in moves:
        i, j = ids[x], ids[y]
        assert 0 <= sum(g[j])-sum(g[i]) <= 1
        g = transfer(g, i, j)
    h = list(g)
    for k, i in enumerate(order):
        h[ids[i]] = g[ids[k]]
        s[ids[i]] = t[i]
    return check(h, s)


def exchange(k, m, s):
    """Return gain and loss, from the cut outwards, on the two half-blocks."""
    assert 0 < k and 0 < m and 0 <= 2*s <= k*m
    if k > m:
        return exchange(m, k, s)[::-1]
    d, q = divmod(s, k)
    step = 1 if 2*d == m-1 else 2
    low = [i+2*d+step*(k-i <= 2*q//step) for i in range(k)]
    high = sorted(set(range(k+m))-set(low))
    assert len(high) == m and len(set(low)) == k
    gain = [(x-k)//2-(i-k)//2 for i, x in reversed(list(enumerate(low)))]
    loss = [i//2-(x-k)//2 for i, x in enumerate(high)]
    for v in (gain, loss):
        assert sum(v) == s
        centers = []
        for i in range(0, len(v), 2):
            x, y = v[i], v[min(i+1, len(v)-1)]
            assert 0 <= x-y <= 1
            centers.append(x+y)
        assert centers == sorted(centers, reverse=True)
        assert centers[0]-centers[-1] <= len(v)
    return gain, loss


def many(t):
    """Return a witness or None if the local slack test does not apply."""
    n = len(t)
    cuts = [0] + [i for i in range(1, n) if t[i]-t[i-1] > 2] + [n]
    slots = [i//2 for i in range(2*n)]
    for a, b, c in zip(cuts, cuts[1:], cuts[2:]):
        s = sum(t[:b])-b*(b-1)
        if 2*s > (b-a)*(c-b):
            return None
        gain, loss = exchange(b-a, c-b, s)
        for i, x in enumerate(gain):
            slots[2*b-1-i] += x
        for i, x in enumerate(loss):
            slots[2*b+i] -= x
    edges = []
    for a, b in zip(cuts, cuts[1:]):
        block = [(slots[2*a+i], slots[2*b-1-i]) for i in range(b-a)]
        edges.extend(sorted(block, key=sum))
        v = list(map(sum, edges[a:b]))
        assert sum(v) == sum(t[a:b])
        for p, partial in enumerate(accumulate(v), 1):
            assert 2*(p*sum(v)-len(v)*partial) <= len(v)*p*(len(v)-p)
    g = orient(edges)
    for a, b in zip(cuts, cuts[1:]):
        g = spread(g, range(a, b), t[a:b])
    return check(g, t)


def dense(n, t=(), left=0):
    if len(t) == n:
        if not left:
            yield t
        return
    m = n-len(t)
    for x in range(t[-1] if t else 0, min(left//m, t[-1]+2 if t else left//m)+1):
        if left <= m*(x+m-1):
            yield from dense(n, t+(x,), left-x)


def traps():
    low = [(0, 6), (0, 14), (6, 7), (7, 14), (15, 15)]
    g = low + [(16-y, 16-x) for x, y in low]
    g += list(zip((3, 4, 5, 8, 11, 12, 13), (5, 8, 4, 12, 13, 11, 3)))
    t = list(map(sum, g))
    t[9] += 1
    t[4] -= 1
    for i, j, x in [(9, 8, 1), (8, 7, 9), (7, 10, 2), (10, 0, 5)]:
        if i == 7:
            assert sum(g[7]) == sum(g[6])
            g[7], g[6] = g[6], g[7]
        assert x in g[i] and x+1 in g[j]
        g[i], g[j] = (x+1, sum(g[i])-x), (x, sum(g[j])-x-1)
        check(orient(g), [v-(k == j)+(k == 4) for k, v in enumerate(t)])
    g[4] = 14, 15
    g[1] = 0, 15
    g = check(orient(g), [v-(k == 0)+(k == 1) for k, v in enumerate(t)])
    cycle = walk(g, g[0][0], 0)
    assert 1 in cycle
    check(common(g, cycle, 0, 1), t)

    g = [(1, 1), (2, 4), (4, 5), (2, 18), (5, 18),
         (17, 17), (14, 16), (13, 14), (0, 16), (0, 13),
         (3, 7), (3, 8), (6, 6), (7, 8), (9, 9), (10, 11),
         (10, 15), (11, 15), (12, 12)]
    t = list(map(sum, g))
    check(orient(g), t)
    t[0] += 1
    t[5] -= 1
    assert len(set(t) | {x-1 for x in t[:5]} | {x+1 for x in t[5:10]}) == 29
    g[0], g[3], g[5], g[11], g[16] = (1, 2), (3, 17), (15, 18), (1, 10), (8, 17)
    check(orient(g), t)


def blocks():
    """Spread proper subsets, keeping track of every unchanged ID."""
    for n in range(3, 7):
        for p in permutations(range(n)):
            g = list(enumerate(p))
            ids = sorted(range(n-1), key=lambda k: sum(g[k]))
            s = [sum(g[k]) for k in ids]
            for t in dense(len(ids), (), sum(s)):
                if min(accumulate(x-y for x, y in zip(s, t))) >= 0:
                    spread(g, ids, t)


def binary(n, t=(), h=0, gaps=0):
    k = len(t)
    if k == n:
        if not h and gaps:
            yield t, gaps
        return
    for x in range(max(t[-1]+1 if k else 0, 2*k-h), n+k-h//(n-k)):
        gap = k and x > t[-1]+2
        yield from binary(n, t+(x,), h+x-2*k, gaps+gap)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    traps()
    blocks()
    for m in range(1, 31):
        for k in range(1, m+1):
            for s in range(k*m//2+1):
                exchange(k, m, s)
    for n in range(2, 14):
        count = [0]*n
        for t, gaps in binary(n):
            g = many(t)
            if g is not None:
                count[gaps] += 1
            else:
                assert gaps > 1
        print(n, 'by large gap count', count, flush=True)
    for n in range(2, 8):
        count = 0
        for p in permutations(range(n)):
            g = list(enumerate(p))
            for pair in combinations(range(n), 2):
                i, j = sorted(pair, key=lambda k: sum(g[k]))
                h = transfer(g, i, j)
                d = sum(h[j])-sum(g[j])
                assert d == 1 or (d == -1 and sum(g[j])-sum(g[i]) > 1)
                count += 1
        print(n, 'pairs', count, flush=True)
    for n in range(1, 12):
        g = list(enumerate(reversed(range(n))))
        count = 0
        for t in dense(n, (), n*(n-1)):
            spread(g, range(n), t)
            count += 1
        print(n, 'dense', count, flush=True)
