"""Replay the k-carry interleaving and the last k cells."""
from functools import partial
from itertools import combinations_with_replacement, permutations
from pathlib import Path
import sys

from wrap import block, check
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'l1sets'))
import l1


def good(u):
    return l1.central(u) and not l1.in_T(u)


def cancel(z):
    left = sorted(v for v in z if v)
    zero = [0]*z.count(0)
    if not left:
        return zero, [], False
    while left[0] < 0:
        if left[0] == -2:
            group = [1, 1, -2]
        elif 1 in left:
            group = [1, -1]
        elif left.count(-1) >= 2:
            group = [2, -1, -1]
        else:
            assert left[1] == 2
            return zero + [2, -1], [1] + left[2:], True
        for a in group:
            left.remove(a)
        zero.extend(group)
        if not left:
            break
    return zero, left, False


def choose(z):
    zero, parts, special = cancel(z)
    for d in [None] + sorted(set(parts)):
        if special and d == 1:
            continue
        a = parts.copy()
        if d is not None:
            a.remove(d)
        u = l1.conj(a[::-1]), (1,)*(d or 0)
        if good(u) or u == ((2, 2), ()):
            return zero + (a[1:] if special else a), u
    raise AssertionError(z)


def finish(k, g, x):
    size = len(g)
    z = tuple(v-size for v in x)
    assert sum(z) == g.count(k+1)
    order, u = choose(z)
    out = {}
    for j, v in enumerate(order, 1):
        row = size-j-v
        assert row not in out
        out[row] = size-j, size+v
    w = tuple(a-k for a in g[:size-len(order)])
    assert set(w) <= {0, 1}
    if not good(u) and w[-1] == 0:
        assert order[-2:] == [2, 2]
        order, u = order[:-1], ((1, 1), (1, 1))
        out = {size-j-v: (size-j, size+v) for j, v in enumerate(order, 1)}
        w += (0,)
    for i in reversed(range(len(w))):
        if not good(u) and not w[i]:
            p, u = next((p, v) for p, v in l1.preds(u, 0) if p == 0)
        else:
            p, u = next((p, v) for p, v in l1.preds(u, w[i]) if good(v))
        row = i+p+1
        assert row not in out
        out[row] = i, 2*i+g[i]-row
    assert u == ((), ())
    assert sorted(out) == sorted(i for i, _ in out.values()) == list(range(size))
    assert sorted(c for _, c in out.values()) == sorted(tuple(range(k, size)) + tuple(x))
    assert all(r+c == 2*i+g[i] for r, (i, c) in out.items())
    return [out[r] for r in range(size)]


def step(k, g, x, h):
    n = b = 0
    while n < x[0]-k+1 and b < h-k:
        b += g[n] == k+1
        n += 1
    y = sorted([v+1-n for v in x] + [h-b])
    assert y[0] == k and y[-1]-y[1] <= max(x[-1]-x[0], h-k)
    return n, n-b, y[1:]


def schedule(k, f, g):
    j = p = 0
    x = [k]*k
    for i, a in enumerate(f):
        while p < a:
            p += 1
            if i == 0 and p <= k:
                yield 'push', p, None
                continue
            assert p >= k
            n, r, x = step(k, g[j:], x, p)
            cells = block(tuple(v-k+1 for v in g[j:j+n]), False) if n else ()
            for q, (idx, c) in enumerate(cells[:r]):
                yield 'right', c+k-1-q, j+idx
            yield 'push', p, None
            for q, (idx, c) in enumerate(cells[r:], r):
                yield 'right', c+k-q, j+idx
            j += n
        assert p == a
        yield 'left', a, i
        p -= 1
    for q, (idx, c) in enumerate(finish(k, g[j:], x)):
        yield 'right', c-q, j+idx


def arms(k, length, width):
    if length == 1:
        yield tuple(range(k, 0, -1))
        return
    for f in arms(k, length-1, width):
        for a in range(k, min(k+width, f[0]+1)+1):
            yield (a,) + f


if __name__ == '__main__':
    assert __debug__
    for k in range(2, 9):
        total = 0
        for i in range(1, 7):
            for f in arms(k, i, 3):
                for j in range(1, 8):
                    for g in arms(k, j, 1):
                        if sum(f) != sum(g):
                            continue
                        for m in range(4):
                            for core in permutations(range(m)):
                                check(f, g, core, partial(schedule, k))
                                total += 1
        print(k, total, flush=True)
    total = 0
    for k in range(2, 8):
        for z in combinations_with_replacement(range(-2, 9), k):
            if sum(z) < 0 or (z[0] < 0 and z[-1]-z[0] > 3):
                continue
            for q in range(3):
                g = (k+1,)*sum(z) + (k,)*q + tuple(range(k, 0, -1))
                finish(k, g, [len(g)+v for v in z])
                total += 1
    print('terminal', total)
    g = (3, 3, 2, 3, 3, 2, 2, 2, 2, 3, 2, 1)
    x = [2, 2]
    for h in range(3, 8):
        n, _, x = step(2, g, x, h)
        g = g[n:]
    assert g == (2, 3, 2, 1) and x == [2, 7]
    assert not any(sorted(i+c for i, c in enumerate(cs)) == [2, 5, 6, 7]
                   for cs in permutations([2, 3]+x))
