"""Exhaustive generalized Landau test, normalized by translation and transpose."""
from functools import cache
from itertools import accumulate, combinations_with_replacement, product


def targets(base, i=0, lo=0, slack=0):
    n = len(base)-i
    if n == 1:
        if base[i]-slack >= lo:
            yield (base[i]-slack,)
        return
    hi = (sum(base[i:])-slack-n*(n-1)//2)//n
    for x in range(max(lo, base[i]-slack), hi+1):
        for tail in targets(base, i+1, x+1, slack+x-base[i]):
            yield (x,) + tail


def erase(a, x):
    i = a.index(x)
    return a[:i] + a[i+1:]


@cache
def solve(a, b, t):
    if not t:
        return ()
    for x in set(a):
        y = t[0]-x
        if y in b:
            tail = solve(erase(a, x), erase(b, y), t[1:])
            if tail is not None:
                return ((x, y),) + tail


def margins(n):
    return [tuple(accumulate(s, initial=0)) for s in product(range(2), repeat=n-1)]


if __name__ == "__main__":
    for n in range(2, 11):
        count = 0
        for a, b in combinations_with_replacement(margins(n), 2):
            if a[-1]+b[-1] < n-1:
                continue
            for t in targets(tuple(map(sum, zip(a, b)))):
                count += 1
                cells = solve(a, b, t)
                assert cells is not None, (a, b, t)
                assert tuple(map(sum, cells)) == t
                assert tuple(sorted(x for x, y in cells)) == a
                assert tuple(sorted(y for x, y in cells)) == b
            if solve.cache_info().currsize > 300000:
                solve.cache_clear()
        print(n, count, flush=True)
