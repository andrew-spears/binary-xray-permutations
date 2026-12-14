import itertools, sys, time
from marked import tau, scores
from band import band
for z in range(0, int(sys.argv[1]) + 1):
    w = (2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (1, 0, -1, -2); n = len(w); t = scores(w)
    t0 = time.time(); res = None
    for b in range(1, 5):
        feas = [B for B in itertools.combinations(range(n), b) if band(t, B)]
        if not feas: continue
        good = [B for B in feas if tau(t, B)]
        res = (b, len(feas), len(good), [tuple(p + 1 for p in B) for B in good[:6]])
        print("   b", b, res, flush=True)
        if good: break
    print("z", z, "n", n, "least band b, #feasible, #odd, first odd B:", res, f"{time.time()-t0:.0f}s", flush=True)
