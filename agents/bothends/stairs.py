"""Check the pairing conjecture in STAIRS.md, without a bound on the suffix."""
from collections import Counter
from functools import lru_cache
import sys


def multisets(total, count, low, high):
    """Nondecreasing, multiplicities at most two."""
    if not count:
        if total == 0:
            yield ()
        return
    for x in range(max(low, total-high*(count-1)), min(high, total//count)+1):
        for k in range(1, min(2, count)+1):
            for rest in multisets(total-k*x, count-k, x+1, high):
                yield (x,)*k + rest


def margins(p):
    m = 2*p-1
    base = Counter({i: 2 for i in range(m)})
    for h in range(1, m+1):
        for lost in range(h, m+1):
            gains = list(multisets(m-lost, h, 0, p-1))
            if not gains:
                continue
            for holes in multisets(lost, h, 1, m):
                left = base - Counter(m-x for x in holes)
                for extras in gains:
                    yield tuple(sorted(left.elements())) + tuple(m+x for x in extras)


@lru_cache(maxsize=100000)
def pair(lines, sums):
    if not sums:
        return ()
    # Pair the largest site first; prefer a sum near the upper end.
    preferred = sums[-1] - len(sums)//5
    for i in sorted(range(len(lines)-1), key=lambda j: abs(lines[j]+lines[-1]-preferred)):
        x = lines[i]
        s = x + lines[-1]
        if s in sums and (not i or x != lines[i-1]):
            j = sums.index(s)
            result = pair(lines[:i]+lines[i+1:-1], sums[:j]+sums[j+1:])
            if result is not None:
                return ((x, lines[-1]),) + result
    return None


def test(p):
    n = 0
    target = tuple(range(p, 3*p-1))
    for lines in margins(p):
        pairs = pair(lines, target)
        assert pairs is not None, (p, lines)
        assert tuple(sorted(map(sum, pairs))) == target
        assert tuple(sorted(x for edge in pairs for x in edge)) == lines
        n += 1
    assert n == count(p)
    print(p, n, flush=True)
    pair.cache_clear()


def count(p):
    """Independent coefficient count, choosing 0, 1 or 2 copies of each site."""
    m = 2*p-1

    @lru_cache(None)
    def ways(end, size, total):
        if not size:
            return int(total == 0)
        least = (size-1)**2 // 4
        if size > 2*end or total < least or total > size*(end-1)-least:
            return 0
        return sum(ways(end-1, size-k, total-k*(end-1)) for k in range(min(size, 2)+1))

    return ways(m+p, 2*m, m*m)


if __name__ == '__main__':
    if not __debug__:
        sys.exit("Assertions must be on")
    for p in range(1, int(sys.argv[1])+1):
        test(p)
