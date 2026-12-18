"""Zero family 2 1 0 -1 0^z 2 1 0 -1 -2 0 1 0 -1 -2: least L (width 1, then width 2) with the first pin forced to k1.  python3 forced.py"""
from runf import solver
for z in range(4, 11):
    e = (2, 1, 0, -1) + (0,) * z + (2, 1, 0, -1, -2, 0, 1, 0, -1, -2)
    row = []
    for k1 in (1, 2, 3, 4):
        L = next((L for L in range(9) if solver(e, L, 1, k1)()), None)
        L2 = next((L for L in range(9) if solver(e, L, 2, k1)()), None) if L is None else L
        row.append(f"k1={k1}: L={L} (W2: {L2})")
    print(z, len(e), " | ".join(row), flush=True)
