"""Does I_1(s) only see G after the flat start?  Every beginning x = f t, f = longest prefix with letters <= 1,
t empty or starting with a letter >= 2.  J(s) = intersection over x of Gf · t, Gf = G(σf) if f ends in 0, G-(σf) if
f ends in 1 ({∅} if f is empty).  Since ∅·f ⊇ Gf, J(s) ⊆ I_1(s).  Also J_hill: only t = (letters >= 2)(letters <= 1).
Usage: python3 flatcut.py s dump22.txt"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
for d in ('universal', 'damage', 'fat'): sys.path.insert(0, os.path.join(H, '..', d))
s = int(sys.argv[1]); f = sys.argv[2]
import oh
oh.setup(s + 2)
from oh import G, Gm, step, nm
sys.argv = sys.argv[:1] + [f]
from ustates import I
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
EX = None; J = None; JH = None; JK = {}; bad = 0; memo = {}
def reach(F, key, t):
    k = (key, t)
    if k not in memo:
        memo[k] = F if not t else step(reach(F, key, t[:-1]), t[-1])
    return memo[k]
for w in words:
    i = 0
    while i < len(w) and w[i] <= 1: i += 1
    fw, t = w[:i], w[i:]
    sf = sum(fw)
    if not fw: F = frozenset({((), ())}); key = 'e'
    else: F = G(sf); key = sf
    T = reach(F, key, t)
    E = reach(frozenset({((), ())}), 'x', w)
    if not T <= E: bad += 1
    EX = E if EX is None else EX & E; J = T if J is None else J & T
    h = sum(1 for a, b in zip((0,) + t, t) if b >= 2 and a <= 1)
    for k in range(1, 6):
        if h <= k: JK[k] = T if k not in JK else JK[k] & T
    j = 0
    while j < len(t) and t[j] >= 2: j += 1
    if all(e <= 1 for e in t[j:]): JH = T if JH is None else JH & T
print(f"s={s}: {len(words)} words, Gf·t not inside ∅·x: {bad}; |I1| {len(EX)} (dump {len(I[(1, s)])}), |J| {len(J)}, |J_hill| {len(JH)}")
print("hills <= k: |J_k| =", {k: len(v) for k, v in JK.items()})
print("I1 - J:", ' '.join(sorted(nm(u) for u in EX - J))[:500])
print("J_hill - I1:", ' '.join(sorted(nm(u) for u in JH - EX))[:500])
