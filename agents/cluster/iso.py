"""For words listed in a file: least pins at width 0 / width 1 isolated / width 1, and the number of hills."""
import sys
from dpm import solver
def hills(e):
    h = 1; neg = False
    for x in e:
        if x < 0: neg = True
        elif x > 0 and neg: h += 1; neg = False
    return h
if __name__ == "__main__":
    import collections
    st = collections.Counter()
    for line in open(sys.argv[1]):
        if not line.startswith("  width"): continue
        e = tuple(map(int, line.split()[2:]))
        r = (solver(e, 0)(), solver(e, 1, True)(), solver(e, 1)(), hills(e)); st[r] += 1
        if len(sys.argv) > 2: print(" ".join(map(str, e)), r)
    print("(w0 pins, w1-isolated pins, w1 pins, hills):", dict(st))
