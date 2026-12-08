"""Local lemma data.  For each X state (k0, k1) (dead.py) where the canonical move fails (T = P(<= k1) skipped by a -2),
the least chain length L with a move to X or END, and the letters around.  python3 stuck.py filter [words file]"""
import sys, collections
from gcat import CAT
from sub import F, words
import dead
name = sys.argv[1]
W = words() if len(sys.argv) < 3 else [tuple(map(int, l.split())) for l in open(sys.argv[2]) if l.strip()]
st = collections.Counter(); ex = collections.defaultdict(list)
for e in W:
    for Lmax in range(4):
        pass
    As = [{L: [g for g in CAT[L] if F[name](L, g)] for L in CAT if L <= m} for m in range(4)]
    mv = []
    for A in As:
        dead.analyse(e, A); mv.append(dead.moves_of[e])
    for s in dead.xstates(e):
        if "END" in mv[0](*s) or mv[0](*s): continue
        L = next((m for m in range(4) if mv[m](*s)), None)
        st[L] += 1
        k0, k1 = s; P = sum(x for x in e[:k1] if x > 0)
        ctx = " ".join(map(str, e[k0:k1 - 1])) + " [" + str(e[k1 - 1]) + "] " + " ".join(map(str, e[k1:]))
        if len(ex[L]) < 8: ex[L].append(f"T={P}  {ctx}")
print(name, "stuck X states by least chain length:", dict(st))
for L in sorted(ex, key=str):
    print("L =", L); [print("   ", x) for x in ex[L]]
