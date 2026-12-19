"""Local search for words needing width >= 2: mutate valid [-2,2] words (no tight cut), score = (least width, #width-0 failures...).
python3 climb.py n iters seed"""
import sys, random
from dp import solver
n = int(sys.argv[1]); IT = int(sys.argv[2]); random.seed(int(sys.argv[3]))
def valid(e):
    if any(abs(x) > 2 for x in e): return False
    if any(e[i + 1] < e[i] - 1 for i in range(len(e) - 1)): return False
    s = 0
    for i, x in enumerate(e):
        s += x
        if (i < len(e) - 1 and s <= 0): return False
    return s == 0
def width(e):
    f, _ = solver(e)
    return next((W for W in range(4) if f(W)), 9)
from gen import sampler
e = sampler(n, random)[0]()
best = width(e); print("start", best, e)
for it in range(IT):
    w = list(e); L = len(w)
    op = random.randrange(3)
    if op == 0: i = random.randrange(L); w[i] += random.choice((-1, 1))
    elif op == 1: i, j = random.sample(range(L), 2); w[i] += 1; w[j] -= 1
    else:
        i = random.randrange(L); x = w.pop(i); w.insert(random.randrange(L), x)
    w = tuple(w)
    if not valid(w) or len(w) > n: continue
    s = width(w)
    if s >= best:
        if s > best: print(it, "width", s, " ".join(map(str, w)), flush=True)
        e, best = w, s
print("end", best, " ".join(map(str, e)))
