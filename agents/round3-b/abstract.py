"""Why PROOF.md cannot be finished with integrality and the cut inequalities alone.
Free arcs of labels 4,5,7,8 in blocks [0,3),[3,6) (from m=7, T=1 2 4 5 7 8 10 11).  The integral outflows
z=(0,0,1,0,0,-1) and z'=z+e_1-e_4 both come from nested choices, but no linked mixture has outflows (z,z').
Exact check by a dual vector (integers), found by LP and verified by enumeration."""
from itertools import product
labs=[[(0,3)],[(1,3),(0,4)],[(2,4),(1,5)],[(2,5)]]
z=(0,0,1,0,0,-1);z2=(0,1,1,0,-1,-1)
def out(c):
    o=[0]*6
    for ar,k in zip(labs,c):
        for i,j in ar[:k]:o[i]+=1;o[j]-=1
    return tuple(o)
C=list(product(range(2),range(3),range(3),range(2)))
print('nested choices for z :',[c for c in C if out(c)==z]);print("nested choices for z':",[c for c in C if out(c)==z2])
def best(ar,a,b):
    f=[0];g=[0]
    for i,j in ar:f.append(f[-1]+a[i]-a[j]);g.append(g[-1]+b[i]-b[j])
    return max(f[k]+g[h] for k in range(len(f)) for h in range(len(f)) if abs(k-h)<=1)
def J(a,b):return sum(best(ar,a,b) for ar in labs)-sum(p*q for p,q in zip(a,z))-sum(p*q for p,q in zip(b,z2))
found=next(((a,b) for R in (1,2) for a in product(range(R+1),repeat=6) for b in product(range(R+1),repeat=6) if J(a,b)<0),None)
print('dual vector (alpha, beta):',found,'J =',J(*found))
assert J(*found)<0
