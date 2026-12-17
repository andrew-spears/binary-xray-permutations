"""Counterexample to blindly continuing the two-unit proof. All coordinates zero-based."""
from construct import first, second, solve, orient, transpose, switch


def labels(p):
    return tuple(sorted(r+c for r,c in enumerate(p)))


def cycles(p, k=0):
    todo = set(range(len(p)))
    while todo:
        r = min(todo)
        path = []
        while r in todo:
            todo.remove(r)
            path.append(r)
            r = p[r]+k
        if r in path:
            yield path[path.index(r):]


def flips(p, k=0):
    for path in cycles(p, k):
        if len(path) <= 2:
            continue
        q = list(p)
        for r in path:
            q[p[r]+k] = r-k
        yield tuple(q)


def extremes(p):
    s = [r+c for r,c in enumerate(p)]
    return s.index(min(s)), s.index(max(s))


def good(p):
    a,b = extremes(p)
    r = a
    while True:
        r = p[r]
        if r == b: return 'cycle'
        if r == a: break
    r = p[a]+1
    while r not in (len(p), a, b):
        r = p[r]+1
    if r == b: return 'path'


def orbit(p):
    stack = [p]
    seen = {p}
    while stack:
        q = stack.pop()
        for k in range(1-len(q), len(q)):
            for t in flips(q, k):
                if t not in seen:
                    stack.append(t)
                    seen.add(t)
    return seen


def perm(edges):
    return tuple(c for r, c in sorted(orient(edges)))


if __name__ == "__main__":
    word = (3, 2, 1, 0, -1, 1, 0, 1, 1, 0, -1, -2, -2, -3)
    target = tuple(2*i+d for i, d in enumerate(word))
    right = solve(word[1:-1] + (word[-1]+3,))
    outputs = set()
    for b in (right, transpose(right)):
        e = first([(0, 0)], b)
        for lo in (e[0], e[0][::-1]):
            outputs.add(perm(second([lo] + e[1:])))
    p = (5, 1, 2, 3, 13, 6, 9, 0, 4, 10, 8, 11, 12, 7)
    assert outputs == {p}
    assert labels(p) == (target[0]-1,) + target[1:-1] + (target[-1]+1,)
    trapped = orbit(p)
    assert len(trapped) == 2 and not any(map(good, trapped))
    print("Trapped after two units:", sorted(trapped))

    alt = (3, 1, 2, 6, 9, 0, 4, 10, 8, 11, 5, 7, 12)
    assert alt in flips(tuple(c for r, c in sorted(right)), -1)
    q = perm(second(first([(0, 0)], sorted(enumerate(alt), key=sum))))
    assert labels(q) == labels(p) and good(q) == 'path'
    x, y = extremes(q)
    mid, t = switch([(r, c) for r, c in enumerate(q) if r not in (x, y)], q[x]+1)
    assert t == y
    witness = perm([(x, q[x]+1)] + mid + [(y-1, q[y])])
    assert labels(witness) == target
    print("Switch in child instead:", q, "->", witness)
