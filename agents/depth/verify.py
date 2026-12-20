"""Verify the substitutions, their coverage of the tree, and replay every root."""
from collections import Counter
from itertools import accumulate, permutations
import sys

from pack import HERE, hints

sys.path.insert(0, str(HERE.parent / 'bothends'))
from check import ports, turn
from solve import reverse_path
from compare import canonical
from cuts import switches

ZERO = (frozenset(),)*4


def placements(w):
    """Absolute coordinates, no mask bounds. Keep one witness per pair of margins."""
    live = {ZERO: []}
    for i, e in enumerate(w):
        out = {}
        for (a, b, _, _), prefix in live.items():
            for x in range(2*i+e+1):
                y = 2*i+e-x
                if x not in a and y not in b:
                    state = (a | {x}, b | {y}) + ZERO[2:]
                    out[state] = prefix + [(x, y)]
        live = out
    return live


def valid(w):
    return min(accumulate(w)) >= 0 and all(b >= a-1 for a, b in zip(w, w[1:]))


def rules(filename='rules.txt'):
    table = {}
    for line in (HERE / filename).read_text().splitlines():
        w, v = (tuple(map(int, part.split())) for part in line.split(':'))
        assert valid(w) and valid(v) and v[0] <= 2 and w not in table
        assert len(w) == len(v) and sum(w) == sum(v)
        table[w] = v
    return table


def cover(table):
    todo = [(3,), (4,)]
    used, terminal = set(), set()
    for w in todo:
        s = sum(w)
        if s <= 2:
            if s == 0:
                m = frozenset(range(len(w)))
                assert (m, m) + ZERO[2:] in placements(w)
                terminal.add(w)
            continue
        if w in table:
            used.add(w)
            # All larger next letters accept the replacement.
            last = table[w][-1]-2
            if len(w) == 5:
                assert last <= 4
        else:
            assert len(w) < 6, w
            if len(w) == 5:
                assert w == (4, 3, 2, 4, 4)
            last = 4
        todo.extend(w + (e,) for e in range(w[-1]-1, last+1))
    assert used == set(table)
    print('nodes', len(todo), 'rules', len(used), 'terminal', sorted(terminal))


def verify(w, v):
    roots, fills = placements(v), placements(w)
    wins = {p: (None, 0) for p in fills}
    suggestions = dict(hints(w))

    def prove(p):
        if p in wins:
            return
        k, d = suggestions[p]
        assert 0 < d and abs(k) <= 3
        src, dst = ports(p, k)
        assert 2 <= len(src) == len(dst) <= 4
        src.sort(key=lambda t: (t[0], -t[1] if t[0] else t[1]))
        dst.sort(key=lambda t: (t[0], -t[1] if t[0] else t[1]))
        moves = {(a, b): turn(p, k, a, b) for a in src for b in dst}
        old = switches(*canonical(p, len(w), 0), k)
        for order, row in zip(permutations(src), old, strict=True):
            choices = [moves[a, b] for a, b in zip(order, dst)]
            assert {canonical(q, len(w), 0) for q in choices} <= row
            for q in choices:
                if q in wins and wins[q][1] < d:
                    break
                if q in suggestions and suggestions[q][1] < d:
                    prove(q)
                    break
            else:
                raise AssertionError((p, k, order, dst))
        wins[p] = k, d

    assert roots and fills
    for p in roots:
        prove(p)
    for i, (p, precursor) in enumerate(roots.items()):
        n = max(p[0] | p[1])+1
        lines = set(range(n))
        core = list(zip(sorted(lines-p[0]), sorted(lines-p[1], reverse=bool(i % 2))))
        assert sorted(map(sum, precursor)) == [2*j+x for j, x in enumerate(v)]
        saved = list(map(sum, core))
        while p not in fills:
            k, d = wins[p]
            core, p = reverse_path(core, p, k, d, wins, n-1)
        assert list(map(sum, core)) == saved
        assert list(map(sum, fills[p])) == [2*j+x for j, x in enumerate(w)]
        for axis in zip(*(core + fills[p])):
            assert sorted(axis) == list(range(n))
    return len(roots), len(wins)-len(fills), max(wins[p][1] for p in roots)


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Assertions must be enabled')
    table = rules()
    cover(table)
    print('by length', sorted(Counter(map(len, table)).items()))
    counts = [verify(w, table[w]) for w in sorted(table, key=sum)]
    a, b, c = zip(*counts)
    print('roots', sum(a), 'switches', sum(b), 'max depth', max(c))
