"""Optional convention check against the older path lemma in minima/cuts.py."""
from functools import cache
from itertools import permutations
from pathlib import Path
import sys

from check import decode, ports, turn

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'minima'))
from cuts import B, BASE, flip, switches


@cache
def encode(a, n):
    # Recenter the occupied set at the cut following n reserved stones.
    return ((BASE ^ sum(1 << (B+i) for i in a)) >> n)


def canonical(state, m, n):
    a, b, c, d = state
    return (encode(a, m), encode(b, m)), flip((encode(c, n), encode(d, n)))


def compare(stream):
    seen = 0
    for line in stream:
        if line.startswith('#'):
            _, low, high = line.split()
            m, n = len(low), len(high)
            continue
        a, b, c, d, k = map(int, line.split())
        state = decode(a, m), decode(b, m), decode(c, n), decode(d, n)
        p, q = canonical(state, m, n)
        src, dst = ports(state, k)
        # cuts.py lists sinks first, low then high, in increasing bit order.
        def order(port):
            tag, x = port
            return tag, -x if tag else x

        src, dst = sorted(src, key=order), sorted(dst, key=order)
        options = {(s, t): canonical(turn(state, k, s, t), m, n)
                   for s in src for t in dst}
        for perm, old in zip(permutations(src), switches(p, q, k), strict=True):
            new = {options[s, t] for s, t in zip(perm, dst)}
            # With four ports switches also allows reversing two paths.
            assert new <= old if len(src) == 4 else new == old
        seen += 1
    print('compared', seen)


if __name__ == '__main__':
    if not __debug__:
        sys.exit("Assertions must be on")
    compare(sys.stdin)
