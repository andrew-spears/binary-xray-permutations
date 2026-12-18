"""Biased random valid [-2,2] words (many hills, many +-2), searching for chain length L >= 3.
python3 bias.py n samples seed"""
import sys, random, collections, time
from cob import solver as cob
from run import least
n, K, sd = map(int, sys.argv[1:4]); rng = random.Random(sd)
W = {2: 3, 1: 2, 0: 2, -1: 2, -2: 3}
def sample():
    w = []; s = 0; last = 2
    while len(w) < n:
        o = [x for x in range(max(-2, last - 1), 3) if s + x > 0]
        x = rng.choices(o, [W[y] for y in o])[0]; w.append(x); s += x; last = x
    while s > 0:                                   # drain: fall to -2 then -2s, last letter fixes total
        x = max(-2, last - 1, -s)
        if x >= 0: x = max(last - 1, -s) if last - 1 < 0 else -1
        x = max(x, -s, last - 1); w.append(x); s += x; last = x
        if len(w) > 3 * n: return None
    return tuple(w) if s == 0 and all(w[i + 1] >= w[i] - 1 for i in range(len(w) - 1)) else None
st = collections.Counter(); t0 = time.time()
for _ in range(K):
    e = sample()
    if e is None: st["bad"] += 1; continue
    if cob(e)(): st["L<=1"] += 1; continue
    L = least(e); st[L] += 1
    if L is None or L >= 3: print(L, " ".join(map(str, e)), flush=True)
print(f"n~{n}: {K} samples, {dict(st)}, {time.time() - t0:.0f}s")
