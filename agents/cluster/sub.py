"""Which sub-catalogues of chains (gadgets.py) suffice?  Test set: width-1 words at n = 14, 16 (w14.txt, w16all.txt), the 390
n = 18 words where chains of length 1 fail (ex18.txt: least chain length, then the word), and the L = 3 family for k <= 3.  python3 sub.py filter1 filter2 .."""
import sys, re
from gcat import CAT, solver
def words():
    out = []
    for f in ("w14.txt", "w16all.txt", "ex18.txt"):
        for l in open(f):
            l = re.sub(r"^\s*width\s+\d+\s*", "", l)
            t = l.split()
            if f == "ex18.txt": t = t[1:]
            if t and all(re.fullmatch(r"-?\d", x) for x in t): out.append(tuple(map(int, t)))
    for k in range(1, 4): out.append((2, 1, 0, -1) + (2, 2, 1, 0, -1, -2, -2) * k + (1, 0, -1, -2))
    return out
def cum(g):
    acc = {}; c = 0; out = []
    for f in g[:-1]:
        for k, v in f[0]: acc[k] = acc.get(k, 0) + v
        c += f[1]; out.append(({k: v for k, v in acc.items() if v}, c))
    return out
F = {
    "all": lambda L, g: True,
    "L<=1": lambda L, g: L <= 1,
    "L<=2": lambda L, g: L <= 2,
    "single": lambda L, g: all(len(a) <= 2 for a, c in cum(g)),
    "c<=1": lambda L, g: all(c <= 1 for a, c in cum(g)),
    "c<=2": lambda L, g: all(c <= 2 for a, c in cum(g)),
    "single,c<=1": lambda L, g: all(len(a) <= 2 and c <= 1 for a, c in cum(g)),
    "E>0": lambda L, g: all(a or c for a, c in cum(g)),
}
if __name__ == "__main__":
    W = words(); print(len(W), "test words", flush=True)
    for name in sys.argv[1:]:
        A = {L: [g for g in CAT[L] if F[name](L, g)] for L in CAT}
        bad = [e for e in W if not solver(e, A)()]
        print(f"{name}: sizes {[len(A[L]) for L in A]}, failures {len(bad)}", *[" ".join(map(str, e)) for e in bad[:3]], sep="\n   ", flush=True)
