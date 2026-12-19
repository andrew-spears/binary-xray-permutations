import sys
from p3 import solver, check
from marked import tau, words, scores
from band import band
for n in range(4, int(sys.argv[1]) + 1):
    st = {}; ex = []
    for w in words(n):
        if max(w) > 2 or min(w) < -2: continue
        r = None
        for L in range(0, 6):
            r = solver(w, L)
            if r: break
        if not r: st["nosplit"] = st.get("nosplit", 0) + 1; continue
        B = tuple(sorted(s[0] - 1 for s in r if s[0] <= n))
        key = ("band" if band(scores(w), B) else "noband", tau(scores(w), B))
        st[key] = st.get(key, 0) + 1
        if key[1] == 0 and len(ex) < 3: ex.append((w, [p + 1 for p in B]))
    print("n", n, st, ex, flush=True)
