"""End-to-end replay of the one-level descent through blocks (see REPORT.md)."""
import random, sys
from collections import Counter
from itertools import accumulate, count
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "surplus"))
from replay import check, margins, near, orbit, slack, trap  # noqa: E402


def key(g):
    return tuple(sorted((tuple(sorted(e)) for e in g), key=sum))


def arcs(g):
    out = {}
    for i, (a, b) in enumerate(g):
        out.setdefault(a, []).append((b+1, i))
        if a != b:
            out.setdefault(b, []).append((a+1, i))
    return out


def trail(g, s, t, cap=2000):
    """Arc list (tail, head, edge) from s to t with no edge reused.

    None if none was found within cap search nodes."""
    out, left = arcs(g), [cap]

    def go(v, used):
        if v == t:
            return ()
        left[0] -= 1
        if left[0] < 0:
            return None
        for w, i in out.get(v, ()):
            if i not in used:
                r = go(w, used | {i})
                if r is not None:
                    return ((v, w, i),)+r
        return None
    return go(s, frozenset())


def flip(g, tr):
    h = list(g)
    assert len({i for _, _, i in tr}) == len(tr)
    for v, w, i in tr:
        assert sorted((v, w-1)) == sorted(h[i])
        h[i] = tuple(sorted((v-1, w)))
        assert all(abs(p-q) <= 1 for p, q in zip(sorted(g[i]), h[i]))
    return tuple(h)


def closed(g, rng):
    """One random closed trail, flipped; degrees are unchanged."""
    out, v, walk, used = arcs(g), rng.randrange(len(g)), [], set()
    while v not in [a for a, _, _ in walk]:
        c = [(w, i) for w, i in out.get(v, ()) if i not in used]
        if not c:
            return None
        w, i = rng.choice(c)
        used.add(i)
        walk.append((v, w, i))
        v = w
    return flip(g, walk[[a for a, _, _ in walk].index(v):])


def kinds(g, x, y):
    m, t = len(g)-1, tuple(map(sum, g))
    ks = [k+1 for k, h in enumerate(slack(t, x, y)[:-1]) if h == 0]
    return (0, x) in g, (y, m-1) in g, ks


def descend(g, x, y, rng, limit=20000):
    """Reach (x-1,y+1), touching only edges inside blocks until the last step."""
    m = len(g)-1
    low, high, ks = kinds(g, x, y)
    assert 1 <= x < y <= m-2 and (low or high or ks)
    if ks:
        k = ks[0]
        assert x+2 <= k <= y
        lo, hi = g[:k], g[k:]
        assert max(map(max, lo)) == k-1 == min(map(min, hi))
        for n in count():
            for j in (k, k-1):     # x => j below the cut, j => y+1 above it
                p, q = trail(lo, x, j), trail(hi, j, y+1)
                if p and q:
                    return flip(lo, p)+flip(hi, q), n
            assert n < limit
            lo, hi = closed(lo, rng) or lo, closed(hi, rng) or hi
    if high and not low:
        r = key((m-1-a, m-1-b) for a, b in g)
        w, n = descend(r, m-1-y, m-1-x, rng, limit)
        return key((m-1-a, m-1-b) for a, b in w), n
    assert g[0] == (0, x)
    rest = g[1:]
    for n in count():
        p = trail(rest, 1, y+1)
        if p:                      # x -> 1 along the anchor, then 1 => y+1
            return flip(((0, x),)+rest, ((x, 1, 0),)+tuple((a, b, i+1) for a, b, i in p)), n
        assert n < limit
        rest = closed(rest, rng) or rest


def states(m, x, y):
    left = Counter([*range(m)]*2+[x, y])

    def go(a, lo, g, seen):
        while a < m and not left[a]:
            a, lo = a+1, 0
        if a == m:
            yield key(g)
            return
        left[a] -= 1
        for b in range(max(a, lo, x-a), min(m-1, m-1+y-a)+1):
            if left[b] and a+b not in seen:
                left[b] -= 1
                yield from go(a, b+1, g+[(a, b)], seen | {a+b})
                left[b] += 1
        left[a] += 1
    yield from go(0, 0, [], frozenset())


def sample(m, x, y, rng):
    """Random guarded state at (x,y), with {0,x} forced, or None."""
    v = [*range(m)]*2+[x, y]
    v.remove(0), v.remove(x)
    rng.shuffle(v)
    g = [tuple(sorted(v[i:i+2])) for i in range(0, len(v), 2)]
    bad = lambda t: 0 if x < t <= m-1+y else 5
    c = Counter(map(sum, g))
    for _ in range(60000):
        if all(n == 0 or (n == 1 and not bad(t)) for t, n in c.items()):
            return key([(0, x)]+g)
        i, j = rng.sample(range(m), 2)
        p, q = g[i], g[j][::rng.choice((1, -1))]
        old, new = [p, q], [(p[0], q[1]), (q[0], p[1])]
        ts = {sum(e) for e in old+new}
        f = lambda: sum(c[t]*(c[t]-1)+c[t]*bad(t) for t in ts)
        a = f()
        c.subtract(map(sum, old)), c.update(map(sum, new))
        if f() <= a or rng.random() < .005:
            g[i], g[j] = (tuple(sorted(e)) for e in new)
        else:
            c.subtract(map(sum, new)), c.update(map(sum, old))
    return None


def reach(g, s):
    out, seen, q = arcs(g), {s}, [s]
    for v in q:
        for w, _ in out.get(v, ()):
            if w not in seen:
                seen.add(w)
                q.append(w)
    return sorted(seen)


def examples(rng):
    trap()
    start = key(((0, 3), (0, 8), (1, 9), (1, 11), (2, 3), (2, 12), (3, 4), (4, 12),
                 (5, 6), (5, 13), (6, 7), (7, 13), (8, 9), (9, 10), (10, 11)))
    w, n = descend(start, 3, 9, rng)
    check(tuple(map(sum, start)), 2, 10, w)
    print("start (3,9) -> (2,10) after", n, "closed trails:", w)
    jump = next(near(start, -1, 13))
    print("start -> (-1,13): ", " ".join(f"{a}->{b}" for a, b in zip(start, jump)))
    other = key(((0, 8), (0, 10), (1, 2), (1, 4), (2, 5), (2, 12), (3, 6), (3, 13),
                 (4, 7), (5, 13), (6, 7), (8, 9), (9, 10), (10, 11), (11, 12)))
    assert orbit(other, 2) == {2: 6}
    comp = [other]
    for g in comp:
        comp += [z for z in map(key, near(g, 2, 10)) if z not in comp]
    assert len(comp) == 6
    for g in comp:
        assert kinds(g, 2, 10) == (False, False, []) and not trail(g, 2, 11)
        print("trapped: at 0", [e for e in g if 0 in e], "at 13", [e for e in g if 13 in e],
              "walks from 2 reach", reach(g, 2))


def main():
    rng = random.Random(1)
    examples(rng)
    for m in range(5, 10):
        n = worst = 0
        for x in range(1, m-2):
            for y in range(x+1, m-1):
                for g in states(m, x, y):
                    low, high, ks = kinds(g, x, y)
                    if low or high or ks:
                        w, r = descend(g, x, y, rng)
                        check(tuple(map(sum, g)), x-1, y+1, key(w))
                        n, worst = n+1, max(worst, r)
        print(f"m={m}: all {n} qualifying starts with 1<=x, y<=m-2 descend; most closed trails {worst}", flush=True)
    done = moved = split = 0
    while done < 150:
        m = rng.randrange(15, 31)
        x = rng.randrange(1, m//2)
        y = rng.randrange(m-5, m-1)
        g = sample(m, x, y, rng)
        if g is None:
            continue
        w, r = descend(g, x, y, rng)
        check(tuple(map(sum, g)), x-1, y+1, key(w))
        done, moved, split = done+1, moved+(r > 0), split+bool(kinds(g, x, y)[2])
    print(f"random m=15..30: {done} anchored starts descend; {moved} needed a closed trail; {split} also split")
    # Split starts: glue two random blocks at a cut.  A block is an anchored start minus its anchor.
    done = moved = 0
    while done < 150:
        parts = []
        for _ in range(2):
            n = rng.randrange(4, 22)
            y1 = rng.randrange(n//2, n-1)
            s = sample(n+1, rng.randrange(1, y1+1), y1+1, rng)
            parts.append((n, y1, s and [(a-1, b-1) for a, b in s[1:]]))
        (n1, y1, a), (n2, y2, b) = parts
        if not a or not b:
            continue
        k, m = n1+1, n1+1+n2
        g = key([(k-2-p, k-2-q) for p, q in a]+[(p+k, q+k) for p, q in b])
        x, y, t = k-2-y1, y2+k, tuple(map(sum, g))
        if len(set(t)) <= m or t[0] < x or t[-1] > m-1+y or slack(t, x, y)[k-1]:
            continue
        w, r = descend(g, x, y, rng)
        check(t, x-1, y+1, key(w))
        done, moved = done+1, moved+(r > 0)
    print(f"random m=9..43: {done} split starts descend; {moved} needed a closed trail")


if __name__ == "__main__":
    assert __debug__
    main()
