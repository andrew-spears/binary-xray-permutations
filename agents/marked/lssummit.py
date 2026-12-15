# local search for a [-2,2] word with no working summit transversal (minimise the number of working ones)
import random, sys, itertools
from marked import tau, scores
from hillrule import hillstarts
from summit2 import summit_sets
from rnd3 import rand_word
def valid(w):
    if any(abs(e) > 2 for e in w) or w[0] <= 0: return False
    if any(w[k+1] < w[k]-1 for k in range(len(w)-1)): return False
    s = list(itertools.accumulate(w)); return s[-1] == 0 and all(x > 0 for x in s[:-1])
def score(w):
    S = summit_sets(w); t = scores(w)
    return sum(1 for B in itertools.product(*S) if tau(t, B))
n, H, seed, steps = map(int, sys.argv[1:5]); rng = random.Random(seed)
while True:
    w = rand_word(n, rng)
    if len(hillstarts(w)) == H: break
cur = score(w); best = cur; bestw = w
if cur == 0: print("COUNTEREXAMPLE", w, flush=True); sys.exit()
for it in range(steps):
    i, j = rng.sample(range(n), 2); v = list(w); v[i] += 1; v[j] -= 1; v = tuple(v)
    if not valid(v) or len(hillstarts(v)) < H: continue
    c = score(v)
    if c <= cur or rng.random() < 0.05:
        w, cur = v, c
        if c < best: best = c; bestw = w; print(it, best, " ".join(map(str, w)), flush=True)
        if c == 0: print("COUNTEREXAMPLE", w, flush=True); break
print("done best", best, bestw)
