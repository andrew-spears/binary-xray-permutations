"""Exploratory checks: anchored ends and the limit of the two-sum extension."""
from itertools import permutations
from pathlib import Path
import sys

from reverse import PAIRS
from solve import wrap

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "rare"))
from pins import words


def anchored(w):
    # Unshifted coordinates. Reserve {0,w[0]} as rows and {N+w[-1],N}
    # as columns and put the interior stones on all remaining lines.
    N = len(w)-1
    d = [2*i+x for i, x in enumerate(w)]

    def fill(l, h, rows, cols):
        if h < l:
            return rows == cols == 0
        if d[l] <= 2*N-d[h]:
            s = d[l]
            l += 1
        else:
            s = d[h]
            h -= 1
        # Bit N-c represents column c.
        choices = rows & (cols >> (N-s) if s <= N else cols << (s-N))
        while choices:
            bit = choices & -choices
            r = bit.bit_length()-1
            if fill(l, h, rows ^ bit, cols ^ (1 << (N-s+r))):
                return True
            choices ^= bit
        return False

    both = (1 << (N+1))-2
    return fill(1, N-1, both ^ (1 << w[0]), both ^ (1 << -w[-1]))


def sums(p):
    return sorted(i+x for i, x in enumerate(p))


if __name__ == "__main__":
    for m in range(1, 9):
        count = 0
        for p in permutations(range(m)):
            edges = list(enumerate(p))
            labels = list(map(sum, edges))
            for i, j in PAIRS:
                if i not in labels or j not in labels:
                    continue
                a, b = labels.index(i), labels.index(j)
                out = wrap([edges[a], edges[b]] + [e for e in edges if e[0] not in (a, b)])
                assert all(sorted(v) == list(range(m+2)) for v in zip(*out))
                assert list(map(sum, out)) == sorted([3, 2*m-1] + [x+2 for x in labels])
                count += 1
        print("extensions", m, count, flush=True)

    middle = sums((3, 2, 1, 6, 0, 5, 4))
    assert middle == [3, 3, 3, 4, 9, 10, 10]
    target = [4] + [x+2 for x in middle] + [12]
    assert not any(sums(p) == target for p in permutations(range(9)))
    print("No witness for", target)
    for n in range(3, 16):
        count = 0
        for word in words(n):
            assert anchored(word), word
            count += 1
        print(n, count, flush=True)
