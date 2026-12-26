"""Replay agent A's checks.

python3 replay.py         definitions-only checks, blocks to size 12, anchored starts to m=14
python3 replay.py full    also blocks of size 13 and anchored m=15 (about 25 min in all)
"""
import subprocess, sys, tempfile, time
from collections import Counter
from itertools import accumulate
from pathlib import Path

here = Path(__file__).resolve().parent
tmp = Path(tempfile.mkdtemp())


def steps(g, want):
    """Every simultaneous radius-one change of sorted edges with these degrees."""
    # Decide the edges touching the lowest unfinished vertex first.
    order = sorted(range(len(g)), key=lambda i: min(g[i]))
    left, out = Counter(want), [None]*len(g)

    def go(k):
        if k == len(g):
            yield tuple(out)
            return
        i = order[k]
        a, b = g[i]
        floor = a-1
        if any(c and v < floor for v, c in left.items()):
            return
        for u, v in {tuple(sorted((a+d, b-d))) for d in (-1, 0, 1)}:
            if abs(u-a) > 1 or abs(v-b) > 1:
                continue
            left[u] -= 1
            left[v] -= 1
            if left[u] >= 0 and left[v] >= 0:
                out[i] = (u, v)
                yield from go(k+1)
            left[u] += 1
            left[v] += 1
    return go(0)


def degrees(m, x, y):
    return Counter([*range(m)]*2+[x, y])


def component(m, x, y, g):
    g = tuple(sorted((tuple(sorted(e)) for e in g), key=sum))
    t = [a+b for a, b in g]
    s = x+y
    assert len(g) == m+1 == len(set(t)) and Counter(v for e in g for v in e) == degrees(m, x, y)
    assert t[0] >= x and t[-1] <= m-1+y
    pairs = [j for j in range(max(-1, s-m), (s+1)//2) if j < s-j and t[0] >= j and t[-1] <= m-1+s-j]
    seen, queue = {(x, g)}, [(x, g)]
    for i, h in queue:
        for j in pairs:
            for w in steps(h, degrees(m, j, s-j)):
                if (j, w) not in seen:
                    seen.add((j, w))
                    queue.append((j, w))
    return seen


def qualifies(m, x, y, g):
    t = sorted(map(sum, g))
    a, b = sorted([*range(m), x]), sorted([*range(m), y])
    slack = list(accumulate(s-u-v for s, u, v in zip(t, a, b)))
    assert min(slack) >= 0 == slack[-1]
    e = {tuple(sorted(e)) for e in g}
    return (0, x) in e or (y, m-1) in e or 0 in slack[:-1]


OTHER = ((0, 8), (0, 10), (1, 2), (1, 4), (2, 5), (2, 12), (3, 6), (3, 13), (4, 7),
         (5, 13), (6, 7), (8, 9), (9, 10), (10, 11), (11, 12))


def known_trap():
    c = component(14, 2, 10, OTHER)
    assert Counter(j for j, g in c) == {2: 6} and not any(qualifies(14, 2, 10, g) for j, g in c)
    # 13 times the price of -1,0,...,14: every edge in every state is locally cheapest,
    # and every other pair is strictly cheaper than (2,10).
    F = dict(zip(range(-1, 15), (15, 0, 11, 9, 20, 18, 29, 27, 38, 36, 21, 19, 4, 2, 0, 11)))
    for j, g in c:
        for a, b in g:
            for d in (-1, 1):
                if -1 <= a+d <= 14 and -1 <= b-d <= 14:
                    assert F[a+d]+F[b-d] >= F[a]+F[b]
    assert all(F[j]+F[12-j] < F[2]+F[10] for j in (-1, 0, 1))
    print("known trap: six states, price certificate, no state qualifies")


def small_blocks():
    """Definitions-only version of blocks.cpp, sizes up to 7."""
    for M in range(3, 8):
        n = 0
        for x in range(1, (M-1)//2+1):
            need = Counter([*range(M)]*2+[x, M])
            blocks = []

            def fill(edges, sums):
                v = min((v for v in need if need[v]), default=None)
                if v is None:
                    blocks.append(tuple(sorted(edges)))
                    return
                need[v] -= 1
                for w in range(v, M+1):
                    if need[w] and v+w >= x and v+w not in sums:
                        need[w] -= 1
                        fill(edges+[(v, w)], sums | {v+w})
                        need[w] += 1
                need[v] += 1
            fill([], frozenset())
            same = Counter([*range(M)]*2+[x, M])
            low = Counter(same); low.update({x: -1, x-1: 1, M-1: -1, M: 1})
            top = Counter(same); top.update({x: -1, x-1: 1, M: -1, M+1: 1})
            for g in set(blocks):
                n += 1
                seen, queue, exits = {g}, [g], set()
                for h in queue:
                    for name, want in (("low", low), ("top", top)):
                        if name not in exits and next(steps(h, want), None):
                            exits.add(name)
                    if len(exits) == 2:
                        break
                    for w in steps(h, same):
                        if w not in seen:
                            seen.add(w)
                            queue.append(w)
                assert len(exits) == 2, g
        print(f"blocks size {M}: {n}, all have both exits", flush=True)


def build(name, *flags):
    exe = tmp/(name+"".join(flags))
    subprocess.run(["g++", "-O3", "-march=native", "-std=c++20", *flags, here/f"{name}.cpp", "-o", exe], check=True)
    return exe


def run(*args, text=None):
    return subprocess.run(list(map(str, args)), input=text, capture_output=True, text=True, check=True)


if __name__ == "__main__":
    full = sys.argv[1:] == ["full"]
    start = time.time()
    known_trap()
    small_blocks()
    exe = build("blocks")
    for M in range(3, 14 if full else 13):
        r = run(exe, M, 100000)
        assert r.stdout == "", r.stdout
        print(f"blocks size {M}: {sum(int(l.split()[5]) for l in r.stderr.splitlines())}, all have both exits "
              f"({time.time()-start:.0f}s)", flush=True)
    comp = build("component")
    line = " ".join(map(str, [14, 2, 10]+[v for e in OTHER for v in e]))
    assert run(comp, 1000, text=line+"\n").stdout.startswith("CLOSED 6 2:6")
    for m in range(6, 16 if full else 15):
        r = run(build("anchored", f"-DMM={m}"), 1, m-3)
        out = run(comp, 1000000, text=r.stdout).stdout.splitlines()
        assert len(out) == len(r.stdout.splitlines()) and all(l.startswith("escape") for l in out)
        print(f"anchored m={m}: every start drops a level or reaches terminal; "
              f"{len(out)} needed the full search ({time.time()-start:.0f}s)", flush=True)
