# random valid [-2,2] words with no tight cut, exactly H hills; test least |B| <= hills
import random, sys, itertools, time
from hardtest import least
from hillrule import hillstarts
def rand_word(n, rng):
    while True:
        w = []; s = 0; ok = True
        for k in range(n):
            lo = -2 if k == 0 else max(w[-1] - 1, -2)
            choices = [e for e in range(lo, 3) if s + e > 0 or (k == n - 1 and s + e == 0)]
            if k == 0: choices = [e for e in choices if e > 0]
            if not choices: ok = False; break
            e = rng.choice(choices); w.append(e); s += e
        if ok and s == 0: return tuple(w)
if __name__ == "__main__":
    rng = random.Random(int(sys.argv[3])); n = int(sys.argv[1]); H = int(sys.argv[2]); cnt = int(sys.argv[4])
    st = {}; done = 0
    while done < cnt:
        w = rand_word(n, rng)
        if len(hillstarts(w)) != H: continue
        b, B = least(w, H); done += 1
        st[b] = st.get(b, 0) + 1
        if b is None: print("FAIL", w, flush=True)
    print("n", n, "hills", H, "least|B| hist (None = more than hills):", st, flush=True)
