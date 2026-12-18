"""Necessary path conditions for the two pieces of a middle word."""
from functools import cache
from itertools import combinations, permutations, product

from pysat.solvers import Solver


B = 24
BASE = (1 << B) - 1
EMPTY = BASE, BASE


def shift(mask, k):
    return ~(~mask << k) if k >= 0 else mask >> -k


def flip(state):
    assert all(0 <= x < 1 << (2*B) for x in state)
    return tuple(int(f'{x:0{2*B}b}'[::-1], 2) ^ ((1 << (2*B))-1) for x in state)


def diagrams(n, depth=0, limit=B):
    if not n:
        yield BASE
    for i in range(1, min(limit, n)+1):
        for mask in diagrams(n-i, depth+1, i):
            yield mask ^ (1 << (B-1-depth)) ^ (1 << (B-1-depth+i))


@cache
def states(s):
    return [(a, b) for i in range(s+1)
            for a in diagrams(i) for b in diagrams(s-i)]


@cache
def step(p, d):
    a, b = p
    out = []
    for i in range(2*B+d+1):
        j = 2*B+d-i
        if not a >> i & 1 and not b >> j & 1:
            out.append(((a | (1 << i)) >> 1, (b | (1 << j)) >> 1))
    return out


def walk(start, word):
    for e in word:
        start = {q for p in start for q in step(p, e)}
    return start


AD = walk({EMPTY}, (3,))
CE = walk(AD, (1, -1))


def bits(x):
    while x:
        yield x & -x
        x &= x-1


@cache
def flips(n):
    rows = []
    for perm in permutations(range(n)):
        row = []
        for m in range(1, n//2+1):
            for sub in combinations(range(n), m):
                row.append((sub, tuple(perm[i] for i in sub)))
        rows.append(row)
    return rows


def switches(p, q, k):
    """Yield one set of required transitions per possible path pairing."""
    a, b = p
    c, d = q
    b, d = shift(b, k), shift(d, k)
    # Sinks and sources, each tagged by the boundary it belongs to.
    left = [(x, 0) for x in bits(a & ~b)] + [(0, x) for x in bits(d & ~c)]
    n = len(left)
    if not 2 <= n <= 4:
        return
    right = [(x, 0) for x in bits(b & ~a)] + [(0, x) for x in bits(c & ~d)]
    assert len(right) == n
    changed = {}
    for row in flips(n):
        required = set()
        for src, dst in row:
            x = sum(left[i][0] for i in src)
            y = sum(right[i][0] for i in dst)
            u = x | y
            v = sum(left[i][1] for i in src) | sum(right[i][1] for i in dst)
            if (u, v) not in changed:
                # Undo the change of row charge by translating rows and
                # columns in opposite directions at BOTH boundaries.
                j = y.bit_count() - x.bit_count()
                r = shift(a ^ u, -j), shift(b ^ u, j-k)
                t = shift(c ^ v, -j), shift(d ^ v, j-k)
                changed[u, v] = r, t
            required.add(changed[u, v])
        yield required


class Theory:
    def __init__(self):
        self.last = 0
        self.solver = Solver(name="g4")

    def new(self):
        self.last += 1
        return self.last

    def require_one(self, alternatives, guard):
        clause = [-guard]
        for terms in alternatives:
            if not terms or terms == {guard}:
                return
            if len(terms) == 1:
                clause.extend(terms)
            else:
                label = self.new()
                clause.append(label)
                for t in terms:
                    self.solver.add_clause([-label, t])
        self.solver.add_clause(clause)

    def relation(self, h):
        ids = {}
        for s in range(4):
            for p, q in product(states(s), states(s+h)):
                if (p, q) not in ids:
                    ids[p, q] = ids[p[::-1], q[::-1]] = self.new()
        for (p, q), var in ids.items():
            for k in range(5):
                choices = [set(ids[t] for t in row if t in ids)
                           for row in switches(p, q, k)]
                if choices:
                    self.require_one(choices, var)
        return ids

    def escape(self, a, b, h, middle):
        # Left and mirrored right relations of height h and h+sum(middle).
        root = self.new()
        self.require_one(({a[EMPTY, p], b[EMPTY, flip(q)]}
                          for p in states(h) for q in walk({p}, middle)), root)
        result = ''
        for x, y in product((AD, CE), repeat=2):
            case = self.new()
            for p in states(h+3):
                for q in walk({p}, middle):
                    for i, j in product(x, y):
                        self.solver.add_clause([-case, -a[i, p], -b[j, flip(q)]])
            result += '.' if self.solver.solve(assumptions=[root, case]) else 'X'
        return result


def screen():
    t = Theory()
    a, b = {}, {}
    excluded = ({0}, {1}, {1}, {1, 2, 3}, {2, 4}, {3}, set(), set())
    for h in range(8):
        a[h], b[h] = t.relation(h), t.relation(h)
        for k in range(h+1):
            result = t.escape(a[k], b[h], k, (h-k,))
            print(k, h, result, flush=True)
            assert result == ('XXXX' if k in excluded[h] else '....')
        if h:
            result = t.escape(a[h-1], b[h], h-1, (1, 0))
            print('peak', h, result, flush=True)
            assert result == 'XXXX'
    t.solver.delete()


if __name__ == '__main__':
    screen()
