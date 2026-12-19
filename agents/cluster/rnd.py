"""Uniform random valid words with letters in [-2,2] and no tight cut; least width of a pinned split.
python3 rnd.py n samples seed"""
import sys, random, functools, collections, time
from dp import solver
n = int(sys.argv[1]); K = int(sys.argv[2]); random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
@functools.lru_cache(maxsize=None)
def cnt(i, s, last):
    # number of completions of positions i..n-1 given slack s after i letters (s > 0 if 0 < i < n), last letter
    if i == n: return 1 if s == 0 else 0
    tot = 0
    for x in range(max(-2, last - 1 if i else -2), 3):
        t = s + x
        if i + 1 < n and t <= 0: continue
        if i + 1 == n and t != 0: continue
        if t > 2 * (n - i - 1): continue
        tot += cnt(i + 1, t, x)
    return tot
def sample():
    w = []; s = 0; last = 0
    for i in range(n):
        opts = []
        for x in range(max(-2, last - 1 if i else -2), 3):
            t = s + x
            if (i + 1 < n and t <= 0) or (i + 1 == n and t != 0) or t > 2 * (n - i - 1): continue
            opts.append((x, cnt(i + 1, t, x)))
        r = random.randrange(sum(c for _, c in opts))
        for x, c in opts:
            if r < c: break
            r -= c
        w.append(x); s += x; last = x
    return tuple(w)
def hills(e):
    return 1 + sum(1 for i in range(1, len(e)) if e[i] > 0 and any(y < 0 for y in e[:i]) and e[i - 1] < 0) if any(e) else 0
st = collections.Counter(); t0 = time.time(); worst = None
for _ in range(K):
    e = sample(); f, _ = solver(e); w = next((W for W in range(6) if f(W)), None); st[w] += 1
    if w is None or (worst is None or w > worst[0]): worst = (w if w is not None else 99, e)
print(f"n={n}: {K} samples (of {cnt(0, 0, 0)} words), least width {dict(st)}, {time.time() - t0:.0f}s; worst {worst}")
