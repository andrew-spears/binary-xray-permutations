"""Theorem (two hills, letters in [-2,2]): explicit construction and brute-force check.
For a valid word without a tight cut made of two unimodal blocks, take k1 < f1 with P(<=k1) in {N1, N1 + 1} and k2 >= l2 with
negative mass of l2..k2-1 equal to P(<=k1) - N1 (0 or 1); pin stone k_j on (beta_{2j-1} + j, beta_{2j} + j) where
beta_v = #{k not in S : e_k + 2 #(S before k) < v}.  The rest is a chain (Lemma R'), so the number of completions is odd.
Checks: the construction always applies, the cells have the right sums, and (for n <= NB) the completion count is odd.
python3 thm2.py N [NB]"""
import sys, itertools, collections
from pin import words
from hills import blocks
N = int(sys.argv[1]); NB = int(sys.argv[2]) if len(sys.argv) > 2 else 9
def construct(e):
    n = len(e); b1, b2 = blocks(e)
    f1 = next(k for k in b1 if e[k] < 0); N1 = -sum(e[k] for k in b1 if e[k] < 0); l2 = max(k for k in b2 if e[k] > 0)
    P = lambda k: sum(x for x in e[:k + 1] if x > 0)
    k1 = next(k for k in range(f1) if P(k) in (N1, N1 + 1)); b = P(k1) - N1
    k2 = next(k for k in range(l2, n) if -sum(x for x in e[l2:k] if x < 0) == b)
    S = (k1, k2); U = []; a = 0
    for k in range(n):
        if k in S: a += 1
        else: U.append(e[k] + 2 * a)
    assert min(U) >= 0 and max(U) <= 4
    beta = [sum(1 for u in U if u < v) for v in range(1, 5)]
    cells = [(beta[0] + 1, beta[1] + 1), (beta[2] + 2, beta[3] + 2)]
    for (r, c), k in zip(cells, S): assert r + c == e[k] + 2 * (k + 1), (e, S, cells)
    return S, cells
st = collections.Counter()
for e in words(N, True):
    if len(blocks(e)) != 2: continue
    S, cells = construct(e); st["words"] += 1
    if N <= NB:
        n = len(e); R = {c[0] for c in cells}; C = {c[1] for c in cells}
        rows = [x for x in range(1, n + 1) if x not in R]; cols = [x for x in range(1, n + 1) if x not in C]
        need = sorted(e[k] + 2 * (k + 1) for k in range(n) if k not in S)
        cnt = sum(1 for p in itertools.permutations(cols) if sorted(r + c for r, c in zip(rows, p)) == need)
        st["odd"] += cnt % 2
print(f"n={N}: two-block words {st['words']}, construction applied to all" + (f", odd completion counts {st['odd']}" if N <= NB else ""))
