"""For words of width 1: pins, step letters, pending pins after each pair, and the cobweb miss E_t = P(<= k_t) - N(< k_{t+1})."""
import sys
from dp import solver
def miss(e, ks):
    n = len(e); out = []
    for t in range(len(ks)):
        kt = ks[t]; kn = ks[t + 1] if t + 1 < len(ks) else n + 1
        P = sum(x for x in e[:kt] if x > 0); N = -sum(x for x in e[:kn - 1] if x < 0); out.append(P - N)
    return out
for line in open(sys.argv[1]):
    if not line.startswith("  width"): continue
    e = tuple(map(int, line.split()[2:])); f, _ = solver(e); g = f(1)
    ks = [x[0] for x in g]
    print(" ".join(f"{x:2d}" for x in e))
    print("   pins", ks, "steps", "".join(x[1] for x in g), "pending", [x[4] for x in g], "miss", miss(e, ks))
