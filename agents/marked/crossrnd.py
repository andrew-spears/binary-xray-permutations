# F2-rank of the hill-1 x hill-2 block tau({p,q}) for random two-hill [-2,2] words of length n.
import random, sys
from marked import tau, scores
from hillrule import hillstarts
from rank import rank2
from rnd3 import rand_word
n, cnt, seed = map(int, sys.argv[1:4]); rng = random.Random(seed); st = {}; done = 0
if cnt > 0 and n < 8:
    sys.exit("Two hills without a tight cut require length at least 8")
while done < cnt:
    w = rand_word(n, rng); H = hillstarts(w)
    if len(H) != 2: continue
    t = scores(w); h2 = H[1]
    M = [[tau(t, (p, q)) for q in range(h2, n)] for p in range(h2)]
    r = rank2(M); st[r] = st.get(r, 0) + 1; done += 1
    if r >= 4: print("rank", r, " ".join(map(str, w)), flush=True)
print("n", n, "rank hist", st, flush=True)
