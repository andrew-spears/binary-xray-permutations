# For words with letters in [-2,2]: is least |B| <= number of hills?  Also for all words: least |B| vs hills.
import itertools, sys
from marked import tau, words, scores
from band import band
from hillrule import hillstarts
def least(t, n, cap):
    for b in range(1, cap + 1):
        for B in itertools.combinations(range(n), b):
            if band(t, B) and tau(t, B): return b
    return None
for n in range(4, int(sys.argv[1]) + 1):
    st = {}; ex = []
    for w in words(n):
        if max(w) > 2 or min(w) < -2: continue
        h = len(hillstarts(w)); t = scores(w); b = least(t, n, h)
        st[(h, b)] = st.get((h, b), 0) + 1
        if b is None and len(ex) < 5: ex.append(w)
    print("n", n, "(hills, least|B| or None if > hills):", dict(sorted(st.items(), key=str)), "fail:", ex, flush=True)
