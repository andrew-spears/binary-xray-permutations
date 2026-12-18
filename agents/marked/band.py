# Band (Hall) necessary condition for a marked set B vs the true least |B|.
import itertools, sys
from marked import tau, words, scores
def band(t, B):
    b = len(B); A = [j for j in range(len(t)) if j not in B]
    if not all(t[j] - 2 * b <= 2 * i <= t[j] for i, j in enumerate(A)): return False
    m = len(A)
    # B residuals: t_p - X_p must be a permutation of 0,2,..,2(b-1), X_p in [0, 2m]
    return any(all(0 <= t[p] - 2 * r <= 2 * m for p, r in zip(B, rho)) for rho in itertools.permutations(range(b)))
def main():
    for n in range(3, int(sys.argv[1]) + 1):
        st = {}; ex = []
        for w in words(n):
            t = scores(w)
            bb = next(b for b in range(0, n) if any(band(t, B) for B in itertools.combinations(range(n), b)))
            feas = [B for B in itertools.combinations(range(n), bb) if band(t, B)]
            good = [B for B in feas if tau(t, B)]
            bt = bb if good else None
            if bt is None:
                for b in range(bb + 1, n):
                    if any(tau(t, B) for B in itertools.combinations(range(n), b)): bt = b; break
            key = (bt - bb, "all band-min B work" if len(good) == len(feas) else ("some" if good else "none"))
            st[key] = st.get(key, 0) + 1
            if bt > bb and len(ex) < 4: ex.append((w, bb, bt))
        print("n", n, {str(k): v for k, v in sorted(st.items())}, "examples gap>0:", ex, flush=True)
if __name__ == '__main__': main()
