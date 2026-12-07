"""Two-block words (letters in [-2,2], no tight cut) not covered by Theorem 0' (no letter >= 2 before a letter <= -2) or
Theorem H (middle = first letter >= 2 .. last letter <= -2 is one pyramid a b, a in {0,1,2}*, b in {0,-1,-2}*).  python3 newcov.py N"""
import sys
from pin import words
from hills import blocks
N = int(sys.argv[1]); tot = new = 0; ex = []
for e in words(N, True):
    if len(blocks(e)) != 2: continue
    tot += 1
    i = next((j for j, x in enumerate(e) if x >= 2), None); j = max((j for j, x in enumerate(e) if x <= -2), default=None)
    if i is None or j is None or i > j: continue
    m = e[i:j + 1]; t = next((q for q, x in enumerate(m) if x < 0), len(m))
    if all(0 <= x <= 2 for x in m[:t]) and all(-2 <= x <= 0 for x in m[t:]): continue
    new += 1
    if len(ex) < 3: ex.append(e)
print(f"n={N}: two-block words {tot}; not covered by Theorem 0' or H: {new}; e.g. {ex}")
