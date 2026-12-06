"""Is Theorem D + the parity count close to exact for every beginning, and does their intersection give I_1(s)?
All nonnegative legal words x ending in 1 with slack s (enough for I_1 by the intersection form of NONNEG, s <= 26).
Words have at most s + 2 letters (zeros can repeat).  Usage: python3 dpar.py s dumpB.txt"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', 'damage')); sys.path.insert(0, os.path.join(H, '..', 'notation'))
s = int(sys.argv[1]); f = sys.argv[2]
from landau_lib import viol
from par import parity_ok
from land import parts
sys.argv = sys.argv[:1] + [f]; sys.path.insert(0, os.path.join(H, '..', 'fat'))
from ustates import I, show
sys.argv = sys.argv[:1] + ['1']
from dimfrac import step
allst = [(a, b) for t in range(s + 1) for a in parts(t, s) for b in parts(s - t, s)]
words = []
def gen(w, S):
    if S == s:
        if w and w[-1] == 1: words.append(tuple(w))
        return
    if len(w) >= s + 2: return
    for a in range(max(0, w[-1] - 1) if w else 0, s - S + 1):
        if a == 0 and S == 0: continue
        gen(w + [a], S + a)
gen([], 0)
sets = []; EX = set(allst); DP = set(allst); FL = set(allst); worst = []
for w in words:
    T = {((), ())}
    for e in w: T = set().union(*(step(u, e) for u in T))
    b = [2 * (i + 1) + e for i, e in enumerate(w)]
    A = {u for u in allst if not viol(u, list(w)) and parity_ok(u, b)}
    assert T <= A, (w, sorted(T - A)[:3])
    sets.append((w, T)); EX &= T; DP &= A
    if max(w) <= 1: FL &= T
    worst.append((len(A - T), len(T), w))
worst.sort(reverse=True)
print(f"s={s}: {len(words)} words; |I1| exact {len(EX)} (dump {len(I[(1, s)])}); ∩ (D+parity) = {len(DP)}; extra {len(DP - EX)}")
C = FL & DP
print(f"flat exact ∩ (D+parity over all words) = {len(C)}, extra {len(C - EX)}; flat alone {len(FL)}:", " ".join(sorted(show(a) + "|" + show(c) for a, c in C - EX))[:600])
print("largest D+parity excess per word:", worst[:6])
print("extra:", ' '.join(sorted(show(a) + '|' + show(c) for a, c in DP - EX))[:800])
Xr = C - EX; cov = []
while Xr:
    w, T = max(sets, key=lambda p: len(Xr - p[1])); cov.append((w, len(Xr - T))); Xr &= T
print("greedy: words that remove those extra states:", cov)
