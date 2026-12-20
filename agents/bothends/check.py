"""Verify the whole finite proof. search.cpp is only a source of hints."""
from functools import cache
from itertools import permutations, product
import sys


def prefixes(p=()):
    if len(p) == 4:
        yield tuple(2*i + e for i, e in enumerate(p))
        return
    for x in range(p[-1]-1 if p else 3, 5):
        yield from prefixes(p + (x,))


def select(p, q):
    """Choose target sums in order from each end; reflect if needed."""
    if p[0] < q[0]:
        a, b = select(q, p)
        return b, a
    if p[0] == 3:
        return (p if p[:3] == (3, 4, 8) else p[:3]), q[:1]
    if q[0] == 3:
        return (p if p[:3] in ((4, 5, 6), (4, 6, 7)) else p[:3]), q[:1]
    special = ((4, 5, 6, 7), (4, 6, 7, 8))
    if p in special:
        if q in special:
            return (p[0], p[1], p[3]), q[:3]
        a, b = select(q, p)
        return b, a
    return (p[:3] if p[:3] == (4, 5, 8) else p), q[:1]


def cases():
    result = set()
    for p, q in product(prefixes(), repeat=2):
        a, b = select(p, q)
        assert a[0] == p[0] and b[0] == q[0]
        assert set(a) <= set(p) and set(b) <= set(q)
        assert len(set(a)) == len(a) and len(set(b)) == len(b)
        result.add(tuple(sorted((a, b), reverse=True)))
    return sorted(result)


def code(sums):
    return ''.join(format(s, 'x') for s in sums)


# A set is stored as its symmetric difference with the negative integers.
@cache
def translate(a, k):
    return frozenset(x+k for x in a) ^ frozenset(range(min(0, k), max(0, k)))


@cache
def decode(mask, n):
    # Undo search.cpp's normalization. High-end sites are still mirrored.
    assert 0 <= mask < 2**64
    return translate(frozenset(i-32 for i in range(64) if mask >> i & 1), n)


def placements(sums):
    out = {}
    for rows in product(*(range(s+1) for s in sums)):
        cols = tuple(s-r for s, r in zip(sums, rows))
        key = frozenset(rows), frozenset(cols)
        if all(len(a) == len(sums) for a in key):
            out[key] = tuple(zip(rows, cols))
    return out


def start(sums):
    return placements((sums[0]-3,) + sums[1:])


def ports(state, k):
    sources, sinks = [], []
    for end, (a, b) in enumerate((state[:2], state[2:])):
        for x in a ^ translate(b, k if not end else -k):
            row_blocked = (x < 0) != (x in a)
            (sinks if row_blocked else sources).append((end, x))
    assert len(sources) == len(sinks)
    return sources, sinks


def turn(state, k, src, dst):
    z = dst[0] - src[0]
    out = []
    for end, (a, b) in enumerate((state[:2], state[2:])):
        sign = 1 if end == 0 else -1
        for tag, x in (src, dst):
            if tag == end:
                a = a ^ {x}
                b = b ^ {x-sign*k}
        out += [translate(a, -sign*z), translate(b, sign*z)]
    return tuple(out)


def check(a, b, lines):
    wins = {x+y: (None, 0) for x in placements(a) for y in placements(b)}
    for line in lines:
        u, v, w, t, k = map(int, line.split())
        state = (decode(u, len(a)), decode(v, len(a)), decode(w, len(b)), decode(t, len(b)))
        assert state not in wins and -3 <= k <= 3
        sources, sinks = ports(state, k)
        n = len(sources)
        assert 2 <= n <= 4
        depth = [[wins.get(turn(state, k, s, e), (None, float('inf')))[1]
                  for e in sinks] for s in sources]
        worst = max(min(row[j] for row, j in zip(depth, perm))
                    for perm in permutations(range(n)))
        assert worst < float('inf')
        wins[state] = (k, worst+1)
    roots = [wins[x+y][1] for x in start(a) for y in start(b)]
    print(code(a), code(b), len(roots), len(lines), max(roots), flush=True)
    return wins


def verify(stream):
    if not __debug__:
        raise RuntimeError("Assertions must be on")
    required = {(code(a), code(b)): (a, b) for a, b in cases()}
    lines = {}
    for line in stream:
        if line.startswith('#'):
            _, x, y = line.split()
            case = required.pop((x, y))
            lines[case] = []
        else:
            lines[case].append(line)
    assert not required
    print("low high starts steps depth")
    for (a, b), hints in lines.items():
        yield a, b, check(a, b, hints)


if __name__ == '__main__':
    if not __debug__:
        sys.exit("Assertions must be on")
    if sys.argv[1:] == ['--cases']:
        for a, b in cases():
            print(code(a), code(b))
    else:
        for _ in verify(sys.stdin):
            pass
