"""Check the ordered excess theorem, using the same substitution verifier."""
from verify import ZERO, placements, rules, verify


def tail(w):
    return max(sum(w[i:]) - 2*(len(w)-i) for i in range(len(w)+1))


def peak(w):
    return max(tail(w[:j]) for j in range(len(w)+1))


def cover(table):
    todo = [(3,), (4,)]
    used = set()
    for w in todo:
        # Complete the forced descent from 4 before the first -3.
        if peak(w + ((3,) if w[-1] == 4 else ())) > 4:
            continue
        if sum(w) <= 2:
            # A shortest counterexample has no such proper cut.
            if not sum(w):
                lines = frozenset(range(len(w)))
                assert (lines, lines) + ZERO[2:] in placements(w)
            continue
        if w in table:
            v = table[w]
            assert peak(v) <= 4 and tail(v) <= tail(w)
            used.add(w)
            last = v[-1]-2
        else:
            assert min(w) > -3 and len(w) <= 10, w
            last = 4
        if min(w) <= -3:
            assert last <= -3
        todo.extend(w + (x,) for x in range(w[-1]-1, last+1))
    assert used == set(table)
    print('nodes', len(todo), 'rules', len(table))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    table = rules('excess.txt')
    cover(table)
    counts = [verify(w, table[w]) for w in sorted(table, key=sum)]
    a, b, c = zip(*counts)
    print('roots', sum(a), 'switches', sum(b), 'max depth', max(c))
