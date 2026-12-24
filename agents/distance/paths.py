"""Check monotone path mixtures; only use the LP to propose coefficients."""
from fractions import Fraction
from functools import cache
from itertools import accumulate, combinations, combinations_with_replacement, product

import numpy as np
from scipy.optimize import linprog


def targets(base, strict, i=0, prev=-1, slack=0):
    k = len(base) - i
    if not k:
        if not slack:
            yield ()
        return
    high = (sum(base[i:]) - slack - k*(k-1)//2)//k
    low = max(prev+1, base[i]-slack+(strict and k > 1))
    for d in range(low, high+1):
        for rest in targets(base, strict, i+1, d, slack+d-base[i]):
            yield (d,) + rest


@cache
def paths(p, q, triangular):
    for_first = []
    for steps in combinations(range(p+q), p):
        a = tuple(accumulate((int(i in steps) for i in range(p+q)), initial=0))
        if not triangular or all(2*x <= i for i, x in enumerate(a)):
            for_first.append(a)
    return for_first


def distance(t):
    m = len(t)-1
    cost = [0]
    for r in range(1, m+1):
        cost.append(min(
            cost[l] + l*(l+1) - sum(max(0, 2*l-d) for d in t)
            + sum(i+j+1 in t for i,j in combinations(range(l,r), 2))
            for l in range(r)))
    return 2*cost[m] + sum(d % 2 for d in t)


def check(a, b, t, triangular):
    def counts(x, y):
        if triangular:
            return tuple(x.count(i)+y.count(i) for i in range(len(t))) + (
                sum(j-i for i,j in zip(x,y)),)
        return (tuple(x.count(i) for i in range(a[-1]+1))
                + tuple(y.count(j) for j in range(b[-1]+1)))

    goal = ((2,)*len(t)+(distance(t),) if triangular else counts(a,b)) + (1,)
    vectors = set()
    for path in paths(a[-1], b[-1], triangular):
        x = tuple(path[d] for d in t)
        y = tuple(d-i for d,i in zip(t,x))
        vectors.add(counts(x,y)+(1,))
    vectors = sorted(vectors)
    result = linprog(np.zeros(len(vectors)), A_eq=np.transpose(vectors), b_eq=goal)
    assert result.success, (a,b,t)
    terms = [(Fraction(float(w)).limit_denominator(10**6), v)
             for w,v in zip(result.x,vectors) if w]
    assert all(w >= 0 for w,_ in terms)
    assert all(sum(w*v[i] for w,v in terms) == value for i,value in enumerate(goal))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("assertions required")
    for n in range(1, 9):
        ordinary = tuple(range(n))
        tests = 0
        for t in targets(tuple(2*i for i in ordinary), True):
            check(ordinary, ordinary, t, True)
            tests += 1
        print("distance", n, tests)
        if n > 6:
            continue
        margins = [tuple(accumulate(s, initial=0)) for s in product(range(2), repeat=n-1)]
        tests = 0
        for a,b in combinations_with_replacement(margins, 2):
            for t in targets(tuple(map(sum, zip(a,b))), False):
                check(a,b,t,False)
                tests += 1
        print("margins", n, tests)
