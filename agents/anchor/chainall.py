# For primitive L with min internal slack j >= 2: of the I2-realizations of N = L_j (zero-cut profile),
# how many survive the whole compression chain (keeping I2 after each of the first j-1 compressions,
# with free cycle orientations)? Prints counts of L by (all / some / none) and the worst ratios.
import sys
from anchor import profiles, primitive, realizations
from closure import letters
from chain import i2set, step
def survives(q, S, n, j):
    R = {q}
    for i in range(j - 1):
        S, R = step(R, S, n); R = i2set(R, S, n)
        if not R: return False
    return True
for n in range(4, int(sys.argv[1]) + 1):
    st = {}; worst = []
    for L in profiles(n):
        if not primitive(L): continue
        s = 0; dl = []
        for k, l in enumerate(L[:-1], 1):
            s += l; dl.append(s - k * k)
        j = min(dl)
        if j < 2: continue
        S = (L[0] - j,) + L[1:-1] + (L[-1] + j,)
        R = i2set(realizations(S, n), S, n)
        g = sum(survives(q, S, n, j) for q in R)
        key = "all" if g == len(R) else ("some" if g else "none")
        st[key] = st.get(key, 0) + 1
        if key != "all": worst.append((round(g / len(R), 2), g, len(R), letters(L)))
    worst.sort()
    print("n", n, st, flush=True)
    for w in worst[:6]: print("   ", w)
