# Rule test: one marked stone per hill, at the hill's summit (last positive letter, or first negative letter, of the hill).
import sys, itertools
from marked import tau, words, scores
from hillrule import hillstarts
def summits(w, kind):
    H = list(hillstarts(w)) + [len(w)]; B = []
    for a, b in zip(H, H[1:]):
        seg = range(a, b)
        lp = max(k for k in seg if w[k] > 0); fn = next(k for k in seg if w[k] < 0)
        B.append({"lastpos": lp, "fneg": fn, "lastpos+1": lp + 1}[kind])
    return tuple(B)
def test(W, label):
    st = {}
    for w in W:
        for kind in ("lastpos", "lastpos+1", "fneg"):
            B = summits(w, kind); st[kind] = st.get(kind, 0) + tau(scores(w), B)
        st["words"] = st.get("words", 0) + 1
    print(label, st, flush=True)
if __name__ == "__main__":
    if sys.argv[1] == "all":
        for n in range(4, int(sys.argv[2]) + 1):
            W = [w for w in words(n) if max(w) <= 2 and min(w) >= -2]
            for h in (1, 2, 3):
                test([w for w in W if len(hillstarts(w)) == h], f"n {n} hills {h}")
    else:
        W = [tuple(int(x) for x in l.split()) for l in open(sys.argv[1]) if l.strip()]
        W += [(2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (1, 0, -1, -2) for z in range(0, 9)]
        test(W, "hard16 + z_z")
