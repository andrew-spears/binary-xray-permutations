"""Soundness of the generalised sigma form: for every valid no-tight-cut word with letters in [-2,2] of length N and every S,
if S satisfies the form (gen.py) then ext.crit(w, S) contains RR.  Also counts how many RR S are of the form.  python3 sound.py N"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../oddsplit"))
from ext import crit
N = int(sys.argv[1])
def form(e, S):
    n = len(e); ks = [-1] + list(S) + [n]; m = len(S)
    sig = [sum(e[:k + 1]) for k in range(n)]
    gap = lambda j: e[ks[j] + 1:ks[j + 1]]
    if any(x < 0 for x in gap(0)) or any(x > 0 for x in gap(m)): return None
    prev = 0; used = 0
    for j in range(1, m + 1):
        A = gap(j); r = sig[ks[j]] + sum(x for x in A if x < 0)
        if r == 0: prev = 0; continue
        if prev or j == m: return None
        d = A.count(0) + gap(j - 1).count(2) + (gap(j + 1).count(-2))
        if r != d: return None
        prev = 1; used += 1
    return used
tot = sw = bad = rr = rrform = 0
def rec(w, s):
    global tot, sw, bad, rr, rrform
    if len(w) == N:
        if s == 0 and any(w) and all(sum(w[:i]) > 0 for i in range(1, N)):
            for M in range(1, (1 << N) - 1):
                S = [k for k in range(N) if M >> k & 1]; f = form(w, S); c = "RR" in crit(w, M)
                if c: rr += 1
                if f is not None:
                    tot += 1; sw += f > 0
                    if c: rrform += 1
                    else:
                        bad += 1
                        if bad <= 5: print("form but not RR:", w, [k + 1 for k in S])
        return
    for e in range(max((w[-1] - 1) if w else 0, -2, -s), 3):
        if s + e - 2 * (N - len(w) - 1) > 0: continue
        rec(w + (e,), s + e)
rec((), 0)
print(f"n={N}: (word,S) of the form {tot} (with a swap {sw}); not RR {bad}; RR splits total {rr}, of the form {rrform}")
