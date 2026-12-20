"""Check the single-carry construction on labelled witnesses."""
from collections import defaultdict
from functools import cache
from itertools import permutations, product


@cache
def block(g, final):
    n = len(g)
    r = g.count(1)
    rows = range(n) if final else [i for i in range(n+1) if i != r]
    cols = tuple(range(1, n)) + (sum(g) if final else n,)
    targets = tuple(2*i+a for i, a in enumerate(g))

    def search(j, avail, ids):
        if not ids:
            return ()
        for i in ids:
            c = targets[i] - rows[j]
            if c in avail:
                tail = search(j+1, avail-{c}, ids-{i})
                if tail is not None:
                    return ((i, c),) + tail

    out = search(0, set(cols), set(range(n)))
    assert out is not None
    return out


def schedule(f, g):
    assert sum(f) == sum(g) and set(g) <= {1, 2}
    p = x = j = 0
    for i, a in enumerate(f):
        assert 0 <= p <= a
        while p < a:
            h = p+1
            if not x:
                yield 'push', h, None
                x = h
            else:
                n = b = 0
                while n < x and b < h-1:
                    b += g[j+n] == 2
                    n += 1
                r = n-b
                cells = block(g[j:j+n], False) if n else ()
                for k, (idx, c) in enumerate(cells[:r]):
                    yield 'right', c-k, j+idx
                yield 'push', h, None
                for k, (idx, c) in enumerate(cells[r:], r):
                    yield 'right', c-k+1, j+idx
                x += h-n-b
                assert x > 0
                j += n
            p = h
        yield 'left', a, i
        p = max(0, p-1)
    assert not p and x == sum(g[j:])
    if x:
        for k, (idx, c) in enumerate(block(g[j:], True)):
            yield 'right', c-k, j+idx


def release(cells, h):
    n = len(cells)
    incoming = defaultdict(list)
    for i, (a, b) in cells.items():
        incoming[b+h+1].append(i)
    v = n
    path = set()
    while v != h:
        i = incoming[v][0]
        assert i not in path
        path.add(i)
        v = cells[i][0]
    return {i: (b+h, a-h) if i in path else (a-1, b+1)
            for i, (a, b) in cells.items()}


def check(f, g, core, plan=schedule):
    mid = tuple(c-i for i, c in enumerate(core))
    e = f + mid + tuple(-a for a in reversed(g))
    n = len(e)
    a = b = tuple(range(n))
    log = []
    for op, y, idx in plan(f, g):
        log.append((op, y, idx, a, b))
        if op == 'push':
            assert a[-1] == n-1 and n-1 in b
            assert set(range(y, n)) <= set(b)
            a = tuple(sorted((y,) + tuple(v+1 for v in a[:-1])))
            b = list(b)
            b.remove(n-1)
            b = tuple(sorted((y,) + tuple(v+1 for v in b)))
        elif op == 'left':
            assert a[0] == y
            a = tuple(v-1 for v in a[1:])
            b = list(b)
            b.remove(n-1)
            b = tuple(b)
            n -= 1
        else:
            assert a[-1] == n-1
            a = a[:-1]
            b = list(b)
            b.remove(y)
            b = tuple(v-1 for v in b)
            n -= 1
    assert n == len(core) and a == b == tuple(range(n))
    cells = {len(f)+i: (i, c) for i, c in enumerate(core)}
    for op, y, idx, a, b in reversed(log):
        if op == 'push':
            cells = release(cells, y)
        elif op == 'left':
            cells = {i: (r+1, c+1) for i, (r, c) in cells.items()}
            cells[idx] = (y, 0)
        else:
            cells[len(e)-1-idx] = (n, n-y)
        n = len(cells)
        assert tuple(sorted(r for r, c in cells.values())) == a
        assert tuple(sorted(n-1-c for r, c in cells.values())) == b
    assert set(cells) == set(range(len(e)))
    assert all(sum(cells[i]) == 2*i+v for i, v in enumerate(e))
    perm = dict(cells.values())
    assert sorted(perm) == sorted(perm.values()) == list(range(n))
    if f[0]:
        v = perm[0]
        while v and v != n-1:
            v = perm[v]
        assert v == n-1


def frames(n, prev=0):
    if not n:
        yield ()
        return
    for a in range(prev+2):
        for f in frames(n-1, a):
            yield f + (a,)


if __name__ == '__main__':
    for n in range(2, 11):
        count = 0
        for k in range(1, n):
            for f in frames(k):
                for l in range((sum(f)+1)//2, min(n-k, sum(f))+1):
                    if not l:
                        continue
                    for g in product((1, 2), repeat=l):
                        if sum(g) != sum(f):
                            continue
                        for core in permutations(range(n-k-l)):
                            check(f, g, core)
                            count += 1
        print(n, count, flush=True)
    for p in range(1, 7):
        f = tuple(range(p, 0, -1))
        for l in range((sum(f)+1)//2, sum(f)+1):
            for g in product((1, 2), repeat=l):
                if sum(g) == sum(f):
                    check(f, g, ())
