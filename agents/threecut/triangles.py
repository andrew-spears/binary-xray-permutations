"""Check the symbolic triangle table and slack-three support calculation."""
from collections import defaultdict
from itertools import combinations


def parts(n, bound=4):
    if not n:
        yield ''
    for i in range(1, min(n, bound)+1):
        for tail in parts(n-i, i):
            yield str(i) + tail


def states(s):
    for i in range(s+1):
        for a in parts(i):
            for b in parts(s-i):
                yield a, b


def lines(p, m=6):
    return {m-1-i+int(x) for i, x in enumerate(p.ljust(m, '0'))}


def name(a, b):
    return '|'.join(sorted((a, b), reverse=True))


def add(p):
    for i in range(len(p)+1):
        a = list(map(int, p+'0'))
        a[i] += 1
        if i == 0 or a[i] <= a[i-1]:
            yield ''.join(str(x) for x in a if x)


def check(s):
    triangles = set()
    for shift in (0, 1):
        groups = defaultdict(set)
        for a, b in states(s):
            r, c = lines(a), {x+shift for x in lines(b)}
            if len(r-c) == 2:
                groups[tuple(sorted([*r, *c]))].add(name(a, b))
        for group in groups.values():
            assert len(group) == 3
            triangles.add(frozenset(group))
    print(s, sorted(sorted(t) for t in triangles))
    for a, b in states(s-1):
        terms = [name(x, b) for x in add(a)] + [name(a, y) for y in add(b)]
        if all(terms.count(z) >= 2 for z in terms):
            continue
        assert len(set(terms)) == len(terms)
        assert set(terms) in triangles or any(
            t ^ u == set(terms) and len(t & u) == 1 for t, u in combinations(triangles, 2))


def supports():
    mirror = str.maketrans('ABCDE', 'CBAED')
    sets = [''.join(x) for n in range(1, 6) for x in combinations('ABCDE', n)
            if all(len(set(x) & set(tri)) != 1 for tri in ('ABD', 'BCE'))]
    bad = [(x, y) for x in sets for y in sets if not set(x) & set(y.translate(mirror))]
    assert bad == [('AD', 'AD'), ('CE', 'CE')]
    print('Disjoint after mirroring:', bad)


if __name__ == '__main__':
    for slack in range(1, 5):
        check(slack)
    supports()
