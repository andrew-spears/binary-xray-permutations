"""Fill the middle directly for every pair of extreme hooks."""
from collections import Counter
from itertools import product
import sys


def fill(word, i, k):
    n = len(word)
    # Hook i adds a used line at i, freeing i-3; reflect hook k.
    free = Counter({v: 2 for v in range(n)})
    free.update([i-3, n+2-k])
    free.subtract([i, n-1-k])
    sums = [2*t+d for t, d in enumerate(word)]

    def visit(t):
        if t == n:
            return []
        for u in sorted(free):
            v = sums[t]-u
            if v < u:
                break
            if free[u] and free[v] > int(u == v):
                free.subtract([u, v])
                tail = visit(t+1)
                if tail is not None:
                    return [(u, v)] + tail
                free.update([u, v])
        return None

    target = free.copy()
    edges = visit(0)
    assert edges is not None
    assert list(map(sum, edges)) == sums
    assert Counter(v for e in edges for v in e) == target


if __name__ == '__main__':
    found = []
    for line in sys.stdin:
        if line.strip() == 'end':
            break
        w = list(map(int, line.split()))
        assert w == [1] + [0]*(len(w)-2) + [-1]
        for i, k in product((0, 2), repeat=2):
            fill(w, i, k)
        found.append(len(w))
    else:
        raise RuntimeError("incomplete screen")
    assert found == [8, 14, 20]
    print("All four extreme-hook pairs connected for lengths", found)
