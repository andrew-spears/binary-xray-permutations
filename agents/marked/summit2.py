# Does some B with one stone in each hill's summit interval [last positive, first negative] work?
import sys, itertools
from marked import tau, words, scores
from hillrule import hillstarts
def summit_sets(w):
    H = list(hillstarts(w)) + [len(w)]; S = []
    for a, b in zip(H, H[1:]):
        seg = range(a, b); lp = max(k for k in seg if w[k] > 0); fn = next(k for k in seg if w[k] < 0)
        S.append(list(range(lp, fn + 1)))
    return S
def run(W, label):
    st = {}; ex = []
    for w in W:
        S = summit_sets(w); t = scores(w)
        good = [B for B in itertools.product(*S) if tau(t, B)]
        k = "some" if good else "none"; st[k] = st.get(k, 0) + 1
        if not good and len(ex) < 4: ex.append(w)
    print(label, st, "none-examples:", ex, flush=True)
if __name__ == "__main__":
    if sys.argv[1] == "all":
        for n in range(8, int(sys.argv[2]) + 1):
            W = [w for w in words(n) if max(w) <= 2 and min(w) >= -2 and len(hillstarts(w)) >= 2]
            run(W, f"n {n}")
    else:
        W = [tuple(int(x) for x in l.split()) for l in open(sys.argv[1]) if l.strip()]
        W += [(2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (1, 0, -1, -2) for z in range(0, 7)]
        run(W, "hard16 + z_z")
