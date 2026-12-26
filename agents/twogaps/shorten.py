"""Replay the dense shortening lemma, including blocks away from the end."""
from functools import lru_cache
from itertools import accumulate
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'absorb'))
from replay import check, flip, smaller, spread, targets


def reductions(t):
    n = len(t)
    h = list(accumulate((x-2*i for i, x in enumerate(t)), initial=0))
    cuts = [0]+[i for i in range(1, n) if t[i]-t[i-1] > 2]+[n]
    for l, u in zip(cuts, cuts[1:]):
        m = u-l
        for shift, pivot in ((2, m-1), (1, n-1)):
            if not t[l] <= pivot <= t[u-1]:
                continue
            if any(h[i] < shift*i for i in cuts if i <= l):
                continue
            if any(h[i] < (2-shift)*(n-i) for i in cuts if i >= u):
                continue
            k = m-1
            d = sum(t[l:u])-pivot-k
            a, b = divmod(d-k*(k-1)//2, k) if k else (0, 0)
            block = tuple(a+i+(i >= k-b) for i in range(k))
            small = tuple(x-shift for x in t[:l])+block+tuple(x-shift for x in t[u:])
            yield shift, l, u, small


def lift(t, step, g):
    shift, l, u, small = step
    check(g, small)
    out = [(x+1, y+shift-1) for x, y in g]
    rows = [0]+sorted(x for x, _ in out[l:u-1])
    cols = sorted([0 if shift == 2 else len(t)-1]+[y for _, y in out[l:u-1]])
    block = sorted(zip(rows, reversed(cols)), key=sum)
    a = out[:l]+block+out[u-1:]
    assert min(accumulate(sum(x)-y for x, y in zip(block, t[l:u]))) == 0
    return check(spread(a, list(range(l, u)), t[l:u]), t)


def gaps(t):
    return sum(y-x > 2 for x, y in zip(t, t[1:]))


@lru_cache(maxsize=50000)
def solve(t):
    n = len(t)
    assert gaps(t) <= 2 and all(x < y for x, y in zip(t, t[1:]))
    assert sum(t) == n*(n-1) and min(accumulate(x-2*i for i, x in enumerate(t))) == 0
    if n == 1:
        return check([(0, 0)], t)
    for turn in (False, True):
        w = tuple(2*n-2-x for x in reversed(t)) if turn else t
        for step in reductions(w):
            shift, l, u, small = step
            if shift == 2 and l:
                continue
            assert gaps(small) <= gaps(t)
            g = lift(w, step, solve(small))
            return check(flip(g, n) if turn else g, t)
    raise AssertionError(t)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("assertions required")
    trap = (1, 4, 5, 6, 7, 11, 12, 13, 14, 17)
    assert trap == tuple(18-x for x in reversed(trap)) and not list(reductions(trap))
    check(smaller(trap), trap)
    for n in range(2, 13):
        counts = [0]*3
        for t in targets(n):
            for step in reductions(t):
                shift, l, u, small = step
                lift(t, step, smaller(small))
                counts[0 if shift == 1 else 1+bool(l)] += 1
        print(n, 'opposite / same prefix / same interior', *counts, flush=True)
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    for n in range(1, limit+1):
        counts = [0]*3
        for t in targets(n):
            k = gaps(t)
            if k <= 2:
                check(solve(t), t)
                counts[k] += 1
        print(n, 'recursive by gaps', *counts, flush=True)
