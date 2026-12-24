"""Replay the two separated runs on a one-missing-column board."""
from itertools import accumulate


def witness(b):
    seed = [(0, 6), (2, 5), (1, 7), (5, 4), (8, 2), (11, 0), (9, 3), (12, 1)]
    m, h, t = 16*b, 8*b, (b-1)//2
    low = [(b*r+i, b*c+(i+t) % b) for r, c in seed for i in range(b)]
    low.sort(key=sum)
    cells = low + [(m-1-x, m-y) for x, y in reversed(low)]
    a = (13*b-1)//2
    targets = list(range(a, a+h)) + list(range(2*m-a-h, 2*m-a))
    assert list(map(sum, cells)) == targets
    assert sorted(x for x, y in cells) == list(range(m))
    assert sorted(y for x, y in cells) == sorted(set(range(m+1))-{h})
    heights = list(accumulate(s-2*i-(i >= h) for i, s in enumerate(targets)))
    assert heights[-1] == 0 < min(heights[:-1])
    return targets


def estimates(b, targets):
    m = len(targets)
    distances = sorted(abs(2*s-2*m+1) for s in targets)
    for p in range(1, (m+4)//5):
        assert 5*p < m and 2*p+1 < targets[0]
        j = (m-p)//2
        assert sum(targets[:j]) > j*(j-1)+j*(p+1)
        low = sum(abs(2*x-p+1) for x in range(p))
        high = sum(abs(2*x-p) for x in range(1, p+1))
        assert 2*(low+high) <= 2*p*p+1
        assert 2*sum(distances[:p]) >= 2*p*(3*b+2)+p*(p-2) > 2*p*p+1


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    for b in range(1, 102, 2):
        targets = witness(b)
        if b >= 15:
            estimates(b, targets)
    print("Witnesses and bounds OK")
