import pickle, collections, itertools
from hillrule import hillstarts
from summit2 import summit_sets
data = pickle.load(open("linfun11.pkl", "rb"))
def feats(w, level):
    S = summit_sets(w); H = list(hillstarts(w))
    sig = list(itertools.accumulate(w))
    s1 = tuple(w[k] for k in S[0]); s2 = tuple(w[k] for k in S[1])
    v = min(sig[S[0][-1]:S[1][0]])
    base = (s1, s2)
    if level >= 1: base += (v,)
    if level >= 2: base += (sig[S[0][0]], sig[S[1][0]])
    if level >= 3: base += (tuple(w[S[0][-1]:S[1][0]+1]),)
    if level >= 4: base += (tuple(w[:S[0][0]]), tuple(w[S[1][-1]:]))
    return base
for level in range(5):
    tab = collections.defaultdict(set)
    for shape, L in data.items():
        for w, m in L: tab[feats(w, level)].add(m)
    bad = sum(1 for v in tab.values() if len(v) > 1)
    print("level", level, "keys", len(tab), "inconsistent", bad)
