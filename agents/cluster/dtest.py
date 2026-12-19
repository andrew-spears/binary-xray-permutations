"""Least offset bound D (runE.py: width 1, no chain-length limit, offsets from the sigma-form cell <= D).
python3 dtest.py file [file ..]   |   python3 dtest.py rnd n samples seed   |   python3 dtest.py fam kmax   |   python3 dtest.py zz|zz3|zzu zmax"""
import sys, random, collections
from runE import solver
def leastD(e):
    return next((D for D in range(8) if solver(e, 99, 1, D)()), None)
a = sys.argv[1:]
if a[0] == "rnd":
    from gen import sampler
    n, K, sd = map(int, a[1:4]); smp = sampler(n, random.Random(sd))[0]; W = [smp() for _ in range(K)]
elif a[0] == "fam":
    W = [(2, 1, 0, -1) + (2, 2, 1, 0, -1, -2, -2) * k + (1, 0, -1, -2) for k in range(1, int(a[1]) + 1)]
elif a[0] == "zz":
    W = [(2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (1, 0, -1, -2) for z in range(int(a[1]) + 1)]
elif a[0] == "zz3":
    W = [(2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (1, 0, -1, -2) for z in range(int(a[1]) + 1)]
elif a[0] == "zzu":
    W = [(2, 1, 0, -1) + (0,) * x + (2, 1, 0, -1, -2) + (0,) * y + (1, 0, -1, -2) for x in range(int(a[1]) + 1) for y in range(int(a[1]) + 1)]
elif a[0] == "test":
    from sub import words
    W = words()
else:
    W = [tuple(map(int, l.split())) for f in a for l in open(f) if l.strip()]
h = collections.Counter(); worst = []
for e in W:
    D = leastD(e); h[D] += 1
    if a[0] in ("fam", "zz", "zz3") or D is None or D >= 3: print(D, len(e), " ".join(map(str, e)), flush=True)
print(a, "least D:", dict(sorted(h.items(), key=str)), flush=True)
