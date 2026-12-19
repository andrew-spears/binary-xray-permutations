# Compression chain: a primitive L equals compress^j(N) with N = (l_1-j, l_2..l_{n-1}, l_n+j), j = min internal slack,
# and N has a zero cut. Compression of S (cells (1,s_1) and (s_n-n+1, n) present = I2) gives a realization of
# (s_1+1, s_2..s_{n-1}, s_n-1). Question: starting from I2-realizations of N, can we keep I2 through j-1
# compressions (choosing cycle orientations freely), so the last compression realizes L?
import sys
from anchor import profiles, primitive, realizations
from closure import cycles_orient, compress, transpose, letters
def i2(q, S, n):
    b, c = S[0], S[-1] - n + 1
    return q[0] == b and q[c - 1] == n
def i2set(R, S, n):
    out = set()
    for q in R:
        for t in (q, transpose(q)):
            if i2(t, S, n): out.add(t)
    return out
def step(R, S, n):
    b, c = S[0], S[-1] - n + 1
    T = (S[0] + 1,) + S[1:-1] + (S[-1] - 1,)
    out = set()
    for q in R:
        for p in cycles_orient(compress(q, n, b, c), n):
            out.add(tuple(p[r] for r in range(1, n + 1)))
    return T, out
def run(N):
    for n in range(3, N + 1):
        st = {}; bad = []
        for L in profiles(n):
            if not primitive(L): continue
            s = 0; dl = []
            for k, l in enumerate(L[:-1], 1):
                s += l; dl.append(s - k * k)
            j = min(dl)
            S = (L[0] - j,) + L[1:-1] + (L[-1] + j,)
            R = i2set(realizations(S, n), S, n)
            first = len(R) > 0
            for i in range(j):
                S, R = step(R, S, n)
                if i < j - 1: R = i2set(R, S, n)
                if not R: break
            assert not R or S == L
            res = "ok" if R else "fail@%d/%d" % (i + 1, j)
            st[res] = st.get(res, 0) + 1
            if not R: bad.append(letters(L))
        print("n", n, st, flush=True)
        for x in bad[:8]: print("   ", x)
if __name__ == "__main__": run(int(sys.argv[1]))
