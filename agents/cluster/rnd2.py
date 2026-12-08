"""Random words (gen.py) where the sigma form (width 0) fails: does width 1 with isolated crossings suffice; least pins vs hills.
python3 rnd2.py n samples seed"""
import sys, random, collections, time
from gen import sampler
from dpm import solver
from iso import hills
n, K, sd = map(int, sys.argv[1:4]); rng = random.Random(sd); sample = sampler(n, rng)[0]
st = collections.Counter(); t0 = time.time(); bad = []
for _ in range(K):
    e = sample()
    if solver(e, 0)() is not None: st["w0"] += 1; continue
    a = solver(e, 1, True)()
    if a is None:
        b = solver(e, 1)(); st[("iso fails", b is not None)] += 1; bad.append(e)
    else: st[("iso", a - hills(e))] += 1
print(f"n={n}: {K} samples, {dict(st)}, {time.time() - t0:.0f}s")
for e in bad[:5]: print("  iso fails:", " ".join(map(str, e)))
