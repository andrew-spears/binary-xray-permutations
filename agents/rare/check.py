"""Independent comparisons for the permutation enumeration (see fibres.cpp)."""
import sys
from itertools import accumulate, combinations, groupby
from math import comb

from pins import words


def valid(n):
    # Include tight cuts; do not use the deviation-word pruning.
    for sums in combinations(range(2*n-1), n):
        if sum(sums) != n*(n-1):
            continue
        w = tuple(d-2*i for i, d in enumerate(sums))
        if min(accumulate(w)) >= 0:
            yield sum(1 << d for d in sums), w


def mod4(w):
    u = list(w)
    while u and not u[0]:
        u.pop(0)
    while u and not u[-1]:
        u.pop()
    if not u:
        return 1
    a = u.count(2)
    b = len(u) - 2*a - 2
    return 2 if b >= 1 and u == [2]*a + [1] + [0]*b + [-1] + [-2]*a else 0


def band(sums):
    # Greedily take the earliest feasible next unpinned sum.
    for k in range(len(sums)+1):
        i = 0
        for s in sums:
            if 2*i <= s <= 2*i+2*k:
                i += 1
        if i >= len(sums)-k:
            return k


def check(n, data):
    seen = {mask: (count, marked, span, ends) for _, mask, count, marked, span, ends in data}
    unsplit = set()
    two = failures = nonspanning = 0
    for mask, w in valid(n):
        count, marked, span, ends = seen.pop(mask)
        assert count % 4 == mod4(w)
        two += count == 2
        sums = [2*i+e for i, e in enumerate(w)]
        k = band(sums)
        assert count >= 1 << k
        assert count % (1 << min(k, 1+(k+1)//2)) == 0
        if 0 in list(accumulate(w))[:-1]:
            continue
        assert (count == 2) == (w == (1,) + (0,)*(n-2) + (-1,))
        unsplit.add(w)
        assert marked and ends, w
        failures += marked != mask
        nonspanning += not span
    assert not seen and unsplit == set(words(n)) and two == comb(n-1, 2)
    print(n, len(unsplit), nonspanning, failures, flush=True)


sizes = []
for n, group in groupby((tuple(map(int, row.split())) for row in sys.stdin), key=lambda a: a[0]):
    check(n, group)
    sizes.append(n)
assert sizes == list(range(3, 14))
