# Two-hill words: rank over F2 of the block tau({p,q}), p in hill 1, q in hill 2.
import itertools, sys
from marked import tau, words, scores
from hillrule import hillstarts
from rank import rank2
for n in range(6, int(sys.argv[1]) + 1):
    st = {}; ex = []
    for w in words(n):
        lim = int(sys.argv[2])
        if max(w) > lim or min(w) < -lim: continue
        H = hillstarts(w)
        if len(H) != 2: continue
        t = scores(w); h2 = H[1]
        M = [[tau(t, (p, q)) for q in range(h2, n)] for p in range(h2)]
        r = rank2(M); st[r] = st.get(r, 0) + 1
        if len(ex) < 3 and r == 1:
            ex.append((w, [p + 1 for p in range(h2) if any(M[p])], [q + 1 + h2 for q in range(n - h2) if any(M[p][q] for p in range(h2))]))
    print("n", n, "rank hist", st, "rank-1 examples (word, rows used, cols used):", ex, flush=True)
