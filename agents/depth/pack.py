"""Find sufficient switches; verify.py independently checks those actually needed."""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'minima'))
from cuts import B, BASE, EMPTY, bits, shift, states, walk


def canonical(a, b):
    return (a, b) if a >= b else (b, a)


def rectangles(p, k):
    a, b = p
    c = shift(b, k)
    src, dst = list(bits(c & ~a)), list(bits(a & ~c))
    n = len(src)
    if not 2 <= n <= 4:
        return
    assert len(dst) + k == n
    rows = []
    for u in src:
        row = [canonical(a ^ u ^ v, shift(c ^ u ^ v, -k)) for v in dst]
        if k == 1:
            row.append(canonical(shift(a ^ u, -1), c ^ u))
        rows.append(row)
    # More rows + columns than paths guarantees a hit in every pairing.
    m = len(rows[0])
    for h in range(n+1-m, n+1):
        for r in combinations(range(n), h):
            for d in combinations(range(m), n+1-h):
                yield frozenset(rows[i][j] for i in r for j in d)


@lru_cache(maxsize=2)
def options(s):
    assert 0 <= s < B
    out = {}
    for a, b in states(s):
        if a < b:
            continue
        p = a, b
        ops = {}
        for k in range(4):
            for q, sign in ((p, 1), (p[::-1], -1)):
                for op in rectangles(q, k):
                    if p not in op:
                        ops.setdefault(op, k*sign)
        if ops:
            out[p] = ops
    return out


def strategy(w):
    win = {canonical(*p): (None, 0) for p in walk({EMPTY}, w)}
    todo = {p: ops for p, ops in options(sum(w)).items() if p not in win}
    while True:
        count = len(win)
        for p, ops in todo.items():
            for successors, k in ops.items():
                if successors <= win.keys():
                    win[p] = k, 1 + max(win[q][1] for q in successors)
                    break
        if len(win) == count:
            return win
        todo = {p: ops for p, ops in todo.items() if p not in win}


def decode(p, m):
    return tuple(frozenset(x.bit_length()-1-B+m for x in bits(a ^ BASE))
                 ^ frozenset(range(m)) for a in p) + (frozenset(),)*2


def hints(w):
    for p, (k, depth) in strategy(w).items():
        if k is not None:
            yield decode(p, len(w)), (k, depth)
            yield decode(p[::-1], len(w)), (-k, depth)


def candidates(n, s, last):
    """Prefixes of length n and slack s starting at most at 2, ending at most at last."""
    if n == 1:
        if 0 <= s <= min(last, 2):
            yield (s,)
        return
    for e in range((s-n*(n-1)//2+n-1)//n, min(last, s)+1):
        for v in candidates(n-1, s-e, e+1):
            yield v + (e,)


def replacement(w, last):
    win = strategy(w)
    for v in candidates(len(w), sum(w), last):
        if all(canonical(*p) in win for p in walk({EMPTY}, v)):
            return v
