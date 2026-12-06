"""Landau envelope of the cut intersection I_l(s).  Theorem D (agents/damage/landau_lib.py) says u ∉ ∅·x when
  sum of the k letters before the last t letters of x  >  k t + sum_{i<=k} (λ_{p+i} + μ_{q+i})   for some p + q = t.
Taking the max over all beginnings x (legal, first letter >= 0, prefix slacks in [0, B], slack s, last letter l):
  M(t, k) = max window sum;   Env_l(s) = {u : M(t, k) <= k t + sum_{i<=k}(λ_{p+i} + μ_{q+i}) for all p + q = t, k}.
Env_l(s) ⊇ I_l(s) is a theorem (Theorem D).  Compare with the exact I_l(s) from a cutpos DUMP.
Usage: python3 env.py dumpB.txt B [smax]"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'fat'))
f, B = sys.argv[1], int(sys.argv[2]); SM = int(sys.argv[3]) if len(sys.argv) > 3 else B
sys.argv = sys.argv[:1] + [f]
from ustates import I, U, show
NEG = -10 ** 9
def nxt(S, e):                       # legal next letters after last letter e (None = start) at slack S
    lo = 0 if e is None else e - 1
    for a in range(max(lo, -S), B - S + 1): yield a
R0 = {(0, None)}; st = [(0, None)]
while st:
    S, e = st.pop()
    for a in nxt(S, e):
        v = (S + a, a)
        if v not in R0: R0.add(v); st.append(v)
def tails(s, l, T):                  # Tail[t] = states with a t-letter legal path to (s, l)
    out = [{(s, l)}]
    for t in range(T):
        out.append({(S, e) for (S, e) in R0 for a in nxt(S, e) if (S + a, a) in out[-1]})
    return out
def env_M(s, l, T, K):
    tl = tails(s, l, T); M = {}
    V = {v: 0 for v in R0}           # window of length 0 may start anywhere reachable
    for k in range(1, K + 1):
        W = {}
        for (S, e), val in V.items():
            for a in nxt(S, e):
                v = (S + a, a)
                if W.get(v, NEG) < val + a: W[v] = val + a
        V = W
        for t in range(T + 1):
            m = max((val for v, val in V.items() if v in tl[t]), default=None)
            if m is not None: M[(t, k)] = m
    return M
def allowed(u, M):
    lam, mu = u
    for (t, k), m in M.items():
        for p in range(t + 1):
            q = t - p
            cap = sum((lam[p + i] if p + i < len(lam) else 0) + (mu[q + i] if q + i < len(mu) else 0) for i in range(k))
            if m > k * t + cap: return False
    return True
def parts(n, m):
    if n == 0: yield (); return
    for a in range(min(n, m), 0, -1):
        for p in parts(n - a, a): yield (a,) + p
for s in range(1, SM + 1):
    for l in (1, 0):
        if (l, s) not in I: continue
        T = K = s + 2
        M = env_M(s, l, T, K)
        allst = [(a, b) for t in range(s + 1) for a in parts(t, s) for b in parts(s - t, s)]
        E = {u for u in allst if allowed(u, M)}; X = I[(l, s)]
        print(f"s={s} l={l}: |I|={len(X)} |Env|={len(E)} I⊆Env:{X <= E} Env-I={len(E - X)}",
              (' '.join(sorted(show(a) + '|' + show(b) for a, b in E - X)) if len(E - X) <= 12 else ''), flush=True)
