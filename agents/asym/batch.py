"""Batch the releases. Input and output cells are labelled by list position."""
from itertools import permutations, product
from math import factorial, prod
from collections import Counter


def actions(f):
    p = 0
    for a in reversed(f):
        assert 0 <= a <= p+1
        while p > max(a-1, 0):
            yield "release", p
            p -= 1
        yield "prepend", a
        p = a
    while p:
        yield "release", p
        p -= 1


def batches(heights):
    if not heights:
        yield ()
        return
    for k in range(1, min(heights[0], len(heights))+1):
        x = tuple(h+j for j, h in enumerate(heights[:k]))
        for rest in batches(heights[k:]):
            yield (x,) + rest


def columns(x, r):
    assert r >= len(x) and min(x) >= len(x)
    return tuple(sorted(tuple(range(len(x), r)) + x))


def check(cells, p, pending):
    n = len(cells)
    assert sorted(a for a, b in cells) == [p]*p + list(range(p, n))
    assert sorted(n-1-b for a, b in cells) == sorted(
        tuple(range(len(pending), n)) + pending)


def release(cells, p):
    n = len(cells)
    incoming = {}
    for i, (a, b) in enumerate(cells):
        incoming.setdefault(b+p+1, []).append(i)
    for last in incoming[n]:
        route = {last}
        v = cells[last][0]
        while v != p:
            i = incoming[v][0]
            assert i not in route
            route.add(i)
            v = cells[i][0]
        out = tuple((b+p, a-p) if i in route else (a-1, b+1)
                    for i, (a, b) in enumerate(cells))
        # Recover the input and choice using just the output and p.
        recovered = [(a+1, b-1) for a, b in out]
        nxt = {a: i for i, (a, b) in enumerate(recovered) if a != p}
        v = n
        while v != p:
            i = nxt.pop(v)
            a, b = recovered[i]
            v = b+p+1
            recovered[i] = v, a-p-1
        assert tuple(recovered) == cells
        yield out


def wrap(f, core, plan):
    """plan: (x, reflected columns in reflected row order) per batch."""
    steps = tuple(actions(f))

    def go(i, cells, p, pending, rest):
        check(cells, p, pending)
        if i == len(steps):
            assert p == 0 and not pending and not rest
            yield cells
            return
        op, h = steps[i]
        if op == "prepend":
            out = ((h, 0),) + tuple((a+1, b+1) for a, b in cells)
            yield from go(i+1, out, h, pending, rest)
            return
        if not pending:
            (pending, v), *rest = rest
            assert tuple(sorted(v)) == columns(pending, len(v))
            top = len(cells)+len(v)-1
            cells += tuple((top-j, top-v[j]) for j in reversed(range(len(v))))
            check(cells, p, pending)
        assert p == h == pending[0]
        tail = tuple(z-1 for z in pending[1:])
        for out in release(cells, p):
            yield from go(i+1, out, p-1, tail, rest)

    yield from go(0, core, 0, (), plan)


def verify(f, core, plan):
    word = list(f) + [b-a for a, b in core]
    expected = 1
    for x, v in plan:
        word.extend(j-v[j] for j in reversed(range(len(v))))
        expected *= prod(factorial(c+1) for c in Counter(x).values())
    sums = tuple(2*i+a for i, a in enumerate(word))
    seen = set()
    for cells in wrap(f, core, plan):
        assert cells not in seen
        seen.add(cells)
        assert tuple(map(sum, cells)) == sums
        assert all(sorted(axis) == list(range(len(word))) for axis in zip(*cells))
        if f[0]:
            nxt = dict(cells)
            v = nxt[0]
            while v and v != len(word)-1:
                v = nxt[v]
            assert v == len(word)-1
    assert len(seen) == expected
    return expected


def frames(k, after=0):
    if not k:
        yield ()
        return
    for a in range(after+2):
        for pre in frames(k-1, a):
            yield pre + (a,)


def replay(n):
    count = outputs = 0
    for size in range(1, n+1):
        for f in frames(size):
            heights = tuple(h for op, h in actions(f) if op == "release")
            if size+len(heights) > n:
                continue
            for groups in batches(heights):
                m = n-size-sum(max(x) for x in groups)
                if m < 0:
                    continue
                options = [set(permutations(columns(x, max(x)))) for x in groups]
                for vs in product(*options):
                    plan = tuple(zip(groups, vs))
                    for perm in permutations(range(m)):
                        count += 1
                        outputs += verify(f, tuple(enumerate(perm)), plan)
    return count, outputs


def stairs(p):
    f = tuple(range(p, 0, -1))
    seen = set()
    for groups in batches(f):
        plan = tuple((x, columns(x, x[0])) for x in groups)
        arm = tuple(j-v[j] for _, v in plan for j in reversed(range(len(v))))
        assert arm not in seen and sum(arm) == -sum(f)
        seen.add(arm)
        assert all(b >= a-1 for a, b in zip((0,)+arm, arm))
        assert verify(f, ((0, 0),), plan) == prod(factorial(len(x)+1) for x in groups)
    assert len(seen) == 2**(p-1)


if __name__ == "__main__":
    for n in range(2, 10):
        print(n, *replay(n), flush=True)
    # The first batch starts at size 2, with a temporary column 3-7.
    verify((6, 5, 4, 3, 2, 2, 1), (),
           (((2, 7), (2, 7)),) + tuple(((h,), (h,)) for h in range(5, 0, -1)))
    # Sizes smaller and larger than max(x).
    for p in range(1, 8):
        stairs(p)
        f = tuple(range(p, 0, -1))
        for k in range(1, p+1):
            groups = ((p,)*k,) + tuple((h,) for h in range(p-k, 0, -1))
            for r in range(k, p+3):
                plan = tuple((x, columns(x, r if i == 0 else 1))
                             for i, x in enumerate(groups))
                verify(f, (), plan)
