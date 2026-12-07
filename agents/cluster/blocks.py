"""Words built from the hills of the 12 hard length-16 words, with k middle hills: least chain length L.
python3 blocks.py kmax"""
import sys, itertools, collections
from cob import solver as cob
from run import least
def hills(e):
    out = [[e[0]]]
    for a, b in zip(e, e[1:]):
        if b > 0 and a < 0: out.append([])
        out[-1].append(b)
    return [tuple(h) for h in out]
H = [h for h in (hills(tuple(map(int, l.split()))) for l in open("hard16.txt") if l.strip() and l.split()[0].lstrip("-").isdigit()) if len(h) >= 3]
F = sorted({h[0] for h in H}); M = sorted({x for h in H for x in h[1:-1]}); Z = sorted({h[-1] for h in H})
def valid(e):
    s = 0
    for i, x in enumerate(e):
        s += x
        if i < len(e) - 1 and s <= 0: return False
    return s == 0 and all(e[i + 1] >= e[i] - 1 for i in range(len(e) - 1))
print("first", F, "\nmiddle", M, "\nlast", Z)
for k in range(1, int(sys.argv[1]) + 1):
    st = collections.Counter(); ex = {}
    for f in F:
        for ms in itertools.product(M, repeat=k):
            for z in Z:
                e = f + sum(ms, ()) + z
                if not valid(e): st["invalid"] += 1; continue
                L = 1 if cob(e)() else least(e); st[L] += 1; ex.setdefault(L, e)
    print(f"k={k}: {dict(st)}", {L: " ".join(map(str, e)) for L, e in ex.items()}, flush=True)
