"""How much of U(s) is explained by trivial necessary conditions?  B(s) = states (λ|μ) of slack s with
both diagrams inside an (a+1)x(a+1) box (a+1 = fewest letters of a beginning at slack s ending in 1),
2-core charges in {-1,0,1} with sum = s mod 2, λ != μ.   Prints |U|, |B|, |U - B|, and the 2-row/col shape stats.
Usage: python3 box.py dumpB.txt"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'l1sets'))
f = sys.argv[1]; sys.argv = sys.argv[:1] + [f]
from ustates import U, I, conj, show
from l1 import c0
def parts(n, m=None):
    m = n if m is None else m
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for p in parts(n - k, k): yield (k,) + p
def nmin(s):            # fewest letters of a legal word with slack s ending in 1, letters >= 1
    n = 1
    while n * (n + 1) // 2 < s: n += 1      # j, n-1, ..., 1 with j >= n-1 ... crude: staircase n..1 has T_n
    return n
for s in sorted(U):
    a1 = nmin(s) + 1
    B = set()
    for k in range(s + 1):
        for l in parts(k):
            if l and (l[0] > a1 or len(l) > a1): continue
            for m in parts(s - k):
                if m and (m[0] > a1 or len(m) > a1): continue
                ca, cb = c0(l), c0(m)
                if abs(ca) <= 1 and abs(cb) <= 1 and (ca + cb - s) % 2 == 0 and l != m: B.add((l, m))
    u = U[s]
    print(f"s={s} box {a1}: |U|={len(u)} |B|={len(B)} U-B={len(u - B)} share={len(u & B)/max(1,len(B)):.3f}  I1/B={len(I[(1,s)] & B)/max(1,len(B)):.3f}")
