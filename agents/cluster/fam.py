"""Family w_k = 2 1 0 -1 (2 2 1 0 -1 -2 -2)^k 1 0 -1 -2: least width (dp.py), least chain length L at width 1 and 2.
python3 fam.py kmax"""
import sys, time
from dp import width
from run import solver
for k in range(int(sys.argv[2]) if len(sys.argv) > 2 else 1, int(sys.argv[1]) + 1):
    e = (2, 1, 0, -1) + (2, 2, 1, 0, -1, -2, -2) * k + (1, 0, -1, -2); t = time.time()
    L1 = next((L for L in range(12) if solver(e, L, 1)()), None)
    L2 = next((L for L in range(12) if solver(e, L, 2)()), None)
    print(f"k={k} n={len(e)} width={width(e)} L(W=1)={L1} L(W=2)={L2} {time.time() - t:.0f}s", flush=True)
