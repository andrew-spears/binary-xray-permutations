"""Two zero runs (zz.py): least chain length at width W.  python3 zzw.py W z1 z2"""
import sys
from run import solver
W, a, b = map(int, sys.argv[1:4])
for z in range(a, b + 1):
    e = (2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (1, 0, -1, -2)
    print("W", W, "z", z, "n", len(e), "L", next((L for L in range(13) if solver(e, L, W)()), None), flush=True)
