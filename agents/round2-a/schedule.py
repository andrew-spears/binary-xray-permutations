"""Explicit inside schedule, for every r >= 3 (see REPORT.md), and its replay.

    python3 agents/round2-a/schedule.py            # all r = 3..201, then 301, 501
    python3 agents/round2-a/schedule.py --show 3   # print every stage for one r
    python3 agents/round2-a/schedule.py --wall     # put it into the seven wall instances

The generator returns only site sequences with label names.  The checker knows
nothing about the recursion: it holds the 2r edges and tests the rules as stated.
"""

import os
import sys


def row(n, t, shift=0):
    """T_n(t), 0 <= t <= n: list of (label, from, to), from t+1 to n+1-t, + shift."""
    assert 0 <= t <= n
    if 2*t == n:
        return []
    if 2*t > n:                                   # undo row n-t
        return [(v, y, x) for v, x, y in reversed(row(n, n-t, shift))]
    c = (n+1)//2
    return (row(c-1, t, shift)
            + [(shift+c, shift+c-t, shift+c+t+1)]
            + row(n-c, t, shift+c))


def stage(r, j):
    """Trail from -j to 2r+j, for 0 <= j <= r."""
    return [(0, -j, j+1)] + row(2*r-2, j) + [(2*r-1, 2*r-1-j, 2*r+j)]


def last(r):
    """Trail from -r-1 to 1 after stages 0..r."""
    return [(0, -r-1, r+2)] + row(r-1, 2, r-1) + [(r-1, 2*r-3, 2), (1, 2, 1)]


def half_difference(r, v, t):
    """Closed form for d_v after t stages (0 <= t <= r+1)."""
    if v in (0, 2*r-1):
        return t
    a, g = 0, 2*r-1                               # v lies strictly in (a, a+g)
    while True:
        t = min(t, g-t)
        h = g//2
        if v == a+h:
            return t
        if v < a+h:
            g = h
        else:
            a, g = a+h, g-h


# ---------------------------------------------------------------- checker

def check_trail(edges, trail, start, end):
    at, used = start, set()
    for v, x, y in trail:
        assert v not in used, "label used twice"
        used.add(v)
        assert x == at, "trail is broken"
        a, b = edges[v]
        assert (x == a and y == b+1) or (x == b and y == a+1), "no such arc"
        at = y
    assert trail and at == end, "wrong end"


def flip(edges, trail):
    for v, x, y in trail:
        edges[v] = tuple(sorted((x-1, y)))


def replay(r, show=False):
    edges = [(v, v) for v in range(2*r)]
    for j in range(r+1):
        tr = stage(r, j)
        check_trail(edges, tr, -j, 2*r+j)
        flip(edges, tr)
        for v, (a, b) in enumerate(edges):
            assert a+b == 2*v and b-a == 2*half_difference(r, v, j+1)
        if show:
            print("stage", j, " ".join("%d -[%d]->" % (x, v) for v, x, y in tr), 2*r+j)
            print("   edges now", " ".join("{%d,%d}" % e for e in edges),
                  "  d =", *[(b-a)//2 for a, b in edges])
    tr = last(r)
    check_trail(edges, tr, -r-1, 1)
    if show:
        print("last   ", " ".join("%d -[%d]->" % (x, v) for v, x, y in tr), 1)


def wall_test():
    """Replace the depth-first inside trails of twosides/escape.py by this schedule."""
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, "..", "twosides"))
    import escape
    for r in range(3, 16, 2):
        calls = []

        def inside(g, ids, v, stop):
            j = len(calls)
            calls.append(j)
            base = g[ids[0]][0]+g[ids[0]][1]      # = 2y, label 0 is the loop at y
            assert base % 2 == 0
            y = base//2
            tr = stage(r, j) if j <= r else last(r)
            assert (v, stop) == (y+tr[0][1], y+tr[-1][2])
            return [(ids[w], y+a, y+b) for w, a, b in tr]

        escape.inside = inside
        escape.descend(r)
        assert len(calls) == r+2


if __name__ == "__main__":
    if sys.argv[1:2] == ["--show"]:
        replay(int(sys.argv[2]), True)
    elif sys.argv[1:] == ["--wall"]:
        wall_test()
    else:
        for r in list(range(3, 202))+[301, 501]:
            replay(r)
        print("all stages and the last trail check for r = 3..201 (odd and even), 301, 501")
