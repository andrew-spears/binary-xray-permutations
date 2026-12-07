"""Local search for words with chain length L >= 3 (run.py).  Score 0 if isolated crossings suffice, else least L.
python3 climbL.py n iters seed"""
import sys, random
def valid(e):
    if any(abs(x) > 2 for x in e) or any(e[i + 1] < e[i] - 1 for i in range(len(e) - 1)): return False
    s = 0
    for i, x in enumerate(e):
        s += x
        if i < len(e) - 1 and s <= 0: return False
    return s == 0
from cob import solver as cob
from run import least
from gen import sampler
n = int(sys.argv[1]); IT = int(sys.argv[2]); random.seed(int(sys.argv[3]))
score = lambda e: 1 if cob(e)() else least(e)
smp = sampler(n, random)[0]
if len(sys.argv) > 4: e = tuple(map(int, sys.argv[4].split())); best = score(e)
else:
  while True:
    e = smp(); best = score(e)
    if best >= 2: break
print("start", best, " ".join(map(str, e)), flush=True)
for it in range(IT):
    w = list(e); L = len(w); op = random.randrange(3)
    if op == 0: i = random.randrange(L); w[i] += random.choice((-1, 1))
    elif op == 1: i, j = random.sample(range(L), 2); w[i] += 1; w[j] -= 1
    else: i = random.randrange(L); x = w.pop(i); w.insert(random.randrange(L), x)
    w = tuple(w)
    if not valid(w): continue
    s = score(w)
    if s >= best:
        if s > best: print(it, "L", s, " ".join(map(str, w)), flush=True)
        e, best = w, s
print("end", best, " ".join(map(str, e)))
