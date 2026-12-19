"""Two zero runs: 2 1 0 -1 0^z 2 1 0 -1 -2 0^z 1 0 -1 -2.  Least chain length L of run.py (width 1).  python3 zz.py zmax"""
import sys
from run import least
for z in range(0, int(sys.argv[1]) + 1):
    e = (2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2) + (0,) * z + (1, 0, -1, -2)
    print(z, len(e), least(e, 12), flush=True)
