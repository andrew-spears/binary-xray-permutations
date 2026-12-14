"""Letters in [-2,2]: the I-split balance form (REPORT2 Prop. 1) collapses to segments.  S = k_1 < ... < k_m cuts the word into
A_0 k_1 A_1 ... k_m A_m; need A_0 >= 0, A_m <= 0 (window) and e_{k_j} + P(A_{j-1}) = N(A_j) (P = sum of positive letters, N = sum of
|negative letters|).  Checks by DP that such S exists for every valid word with letters in [-2,2] (no tight cut), and that
each found S passes ext.crit (RR).   python3 bal.py N"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../oddsplit"))
from ext import crit
N = int(sys.argv[1])
def find(e):
    n = len(e)
    # state: (position of last cut k, target t = N needed in current segment) ; search segments
    from functools import lru_cache
    @lru_cache(None)
    def go(k, t):          # cut at k (stone k in S); segment starts at k+1, needs N = t, returns list of later cuts or None
        Nn = 0; P = 0
        for j in range(k + 1, n + 1):
            if j == n:                           # last segment: must have no positive letters and N = t
                return () if Nn == t and P == 0 else None
            if Nn == t:                          # may cut at j
                r = go(j, e[j] + P)
                if r is not None: return (j,) + r
            if e[j] < 0: Nn -= e[j]
            else: P += e[j]
            if Nn > t: return None
        return None
    for k in range(n):
        if any(x < 0 for x in e[:k]): break
        r = go(k, e[k] + sum(x for x in e[:k] if x > 0))
        if r is not None: return (k,) + r
    return None
bad = 0; tot = 0; notrr = 0
def rec(w, s):
    global bad, tot, notrr
    if len(w) == N:
        if s == 0 and any(w) and all(sum(w[:i]) > 0 for i in range(1, N)):
            tot += 1; S = find(w)
            if S is None:
                bad += 1
                if bad <= 5: print("none:", w)
            elif not crit(w, sum(1 << k for k in S)):
                notrr += 1
                if notrr <= 5: print("not RR:", w, S)
        return
    for e in range(max((w[-1] - 1) if w else 0, -2, -s), 3):
        if s + e - 2 * (N - len(w) - 1) > 0: continue
        rec(w + (e,), s + e)
rec((), 0)
print(f"n={N}: {tot} words (letters in [-2,2], no tight cut); no segment split: {bad}; segment split not RR: {notrr}")
