"""Wrap any permutation by descending stairs of length 2b on both sides."""
from itertools import permutations

from solve import orient, solve


def pairs(b, x):
    band, t = divmod(x, b)
    a = min(t, b-1-t)
    p = list(range(b))
    p[a:b-a] = [b-1-a] + list(range(a, b-1-a))
    if a != t:
        p = [b-1-i for i in p[::-1]]
    other = next(i for i in (0, 1) if i not in (band, 3-band))
    q = solve((1,)*a + (0,)*(b-2*a) + (-1,)*a)
    return [(band*b+i+b*(i == t), (3-band)*b+p[i]) for i in range(b)] + [
        (other*b+i, (3-other)*b+j) for i, j in q]


def wrap(p, b):
    m = len(p)
    for u in range(b, 5*b):
        path = set()
        w = u
        while w < m:
            path.add(w)
            w = p[w]+5*b
        v = w-m
        if v < 4*b:
            break
    else:
        raise AssertionError
    low = sorted(pairs(b, u-b), key=sum)
    core = [(c+5*b, r-b) if r in path else (r, c+4*b) for r, c in enumerate(p)]
    n = m+4*b
    high = sorted([(n-1-i, n-1-j) for i, j in pairs(b, 4*b-1-v)], key=sum)
    return orient(low+core+high)


if __name__ == "__main__":
    for b in range(1, 51):
        for x in range(4*b):
            edges = pairs(b, x)
            assert sorted(map(sum, edges)) == list(range(3*b, 5*b))
            assert sorted(v for e in edges for v in e) == sorted(
                (v if v != x else v+b) for v in range(4*b))
    print("Local pairings through b=50 passed")
    for b in range(1, 6):
        for m in range(9):
            for p in permutations(range(m)):
                n = m+4*b
                low = list(range(3*b, 5*b))
                expected = low + [i+p[i]+4*b for i in range(m)] + [
                    2*n-2-x for x in reversed(low)]
                edges = wrap(p, b)
                assert list(map(sum, edges)) == expected
                for axis in zip(*edges):
                    assert sorted(axis) == list(range(n))
        print("All permutations through m=8 passed for b =", b)
