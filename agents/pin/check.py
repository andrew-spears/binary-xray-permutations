"""Brute-force check of pin.py: for every word (length N), the pinned cells found give an ODD number of completions.
python3 check.py N [l22|all]"""
import sys, itertools
from pin import words, least
N = int(sys.argv[1]); l22 = (sys.argv[2] if len(sys.argv) > 2 else "l22") == "l22"
bad = tot = 0
for e in words(N, l22):
    r = least(e, 3)
    if not r: continue
    m, S, cells = r; n = len(e); S0 = [k - 1 for k in S]
    R = {c[0] for c in cells}; C = {c[1] for c in cells}
    rows = [x for x in range(1, n + 1) if x not in R]; cols = [x for x in range(1, n + 1) if x not in C]
    need = sorted(e[k] + 2 * (k + 1) for k in range(n) if k not in S0)
    cnt = sum(1 for p in itertools.permutations(cols) if sorted(r_ + c_ for r_, c_ in zip(rows, p)) == need)
    tot += 1
    if cnt % 2 == 0: bad += 1; print("EVEN:", e, r, cnt)
print(f"n={N}: checked {tot}; even counts {bad}")
