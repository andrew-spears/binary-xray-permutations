# Random replay of jones.py on long words with letters in [-2, 2] and no tight cut.
import random, sys
from jones import realize, labels
sys.setrecursionlimit(100000)
def rand_word(n, rng):
    while True:
        w = []; s = 0; ok = True
        for k in range(n):
            lo = 1 if k == 0 else max(w[-1] - 1, -2)
            ch = [e for e in range(lo, 3) if s + e > 0 or (k == n - 1 and s + e == 0)]
            if not ch: ok = False; break
            e = rng.choice(ch); w.append(e); s += e
        if ok and s == 0: return w
rng = random.Random(int(sys.argv[3]))
for n in map(int, sys.argv[1].split(",")):
    for _ in range(int(sys.argv[2])):
        w = rand_word(n, rng); L = tuple(2 * i + 1 + e for i, e in enumerate(w))
        p = realize(L); assert sorted(p) == list(range(1, n + 1)) and tuple(labels(p)) == L
    print("n", n, sys.argv[2], "random words realized", flush=True)
