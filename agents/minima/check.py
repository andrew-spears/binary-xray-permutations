"""Cross-check switch clauses on real transfers and test arbitrary sum pairs."""
from itertools import product
from pathlib import Path
import sys

from cuts import (B, BASE, EMPTY, Theory, flip, shift, states,
                  step, switches, walk)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "basket"))
import machine


def canonical():
    def encode(state):
        return tuple(sum(1 << (i-1) for i in machine.realize(p, B)) for p in state)

    count = 0
    for s in range(13):
        diagrams = {(a, b) for i in range(s+1) for a in machine.partitions(i)
                    for b in machine.partitions(s-i)}
        assert set(map(encode, diagrams)) == set(states(s))
        for p in diagrams:
            for e in range(-s, 13-s):
                expected = machine.step(p, e, k=B)
                assert set(map(encode, expected)) == set(step(encode(p), e))
                count += 1
    print("Reference transitions checked:", count, flush=True)


def direct():
    count = 0
    for length in range(5):
        for word in product(range(-2, 3), repeat=length):
            h = sum(word)
            if not 0 <= h <= 3:
                continue
            live = {(p, q) for s in range(4) for p in states(s)
                    for q in walk([p], word)}
            for p, q in live:
                assert flip(p) in walk([flip(q)], [-e for e in reversed(word)])
                assert (p[::-1], q[::-1]) in live
                for k in range(5):
                    choices = list(switches(p, q, k))
                    assert not choices or any(
                        all(r not in START or (r, t) in live for r, t in choice)
                        for choice in choices)
            count += 1
    print("Real relations checked:", count, flush=True)


START = {p for s in range(4) for p in states(s)}


def blind_spot():
    # A charge-balanced square diagram of size 36 on one line, empty on the other.
    p = (shift(BASE, -6) | (63 << B), BASE)
    r = put(p, -6, 7)
    q = put(r, -3, 3)
    assert r in step(p, 1) and q in step(r, 0)
    for endpoint in (p, flip(q)):
        for t in (endpoint, endpoint[::-1]):
            for k in range(5):
                assert k + (t[0] & ~shift(t[1], k)).bit_count() >= 5
                assert not list(switches(EMPTY, t, k))
    print("Four-path cutoff misses the abstract height-37 model", flush=True)


def put(p, i, j):
    return (p[0] | (1 << (B+i))) >> 1, (p[1] | (1 << (B+j))) >> 1


def pairs():
    t = Theory()
    # No unknown left word: only the identity relation is live.
    yes, no = t.new(), t.new()
    t.solver.add_clause([yes])
    t.solver.add_clause([-no])
    a = {(p, q): yes if p == q else no for p in START for q in START}
    for h in range(1, 10):
        b = t.relation(h)
        for i in range(1, (h+1)//2+1):
            j = h+2-i
            result = t.escape(a, b, 0, (i, j-2))
            print(i, j, result, flush=True)
            assert result == ('XXXX' if i <= 4 and j-i <= 3 else '....')
    t.solver.delete()


if __name__ == '__main__':
    canonical()
    direct()
    blind_spot()
    pairs()
