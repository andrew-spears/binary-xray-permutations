# For two-hill words, f(a,b)=tau({S1[a],S2[b]}). Search subsets T of the box with sum_T f = 1 for every word of that box shape.
import itertools, collections, pickle, sys
from marked import tau, words, scores
from hillrule import hillstarts
from summit2 import summit_sets
data = collections.defaultdict(list)
for n in range(8, int(sys.argv[1]) + 1):
    for w in words(n):
        if max(w) > 2 or min(w) < -2 or len(hillstarts(w)) != 2: continue
        S = summit_sets(w); t = scores(w)
        m = 0
        for i, (a, b) in enumerate(itertools.product(*S)):
            if tau(t, (a, b)): m |= 1 << i
        data[(len(S[0]), len(S[1]))].append((w, m))
pickle.dump(dict(data), open(f"linfun{sys.argv[1]}.pkl", "wb"))
for shape, L in sorted(data.items()):
    N = shape[0] * shape[1]
    if N > 16: print(shape, len(L), "skip"); continue
    ok = [T for T in range(1, 1 << N) if all(bin(T & m).count("1") % 2 for _, m in L)]
    def show(T): return [(i // shape[1], i % shape[1]) for i in range(N) if T >> i & 1]
    print(shape, len(L), "words;", len(ok), "functionals;", [show(T) for T in sorted(ok, key=lambda T: bin(T).count("1"))[:4]])
