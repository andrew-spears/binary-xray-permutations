# own implementation from the prose; own checker on raw edges
import sys
sys.setrecursionlimit(5000)
def row(n,t,o):           # trail of P(n) on labels o+1..o+n: list of (label, from, to), from o+t+1 to o+n+1-t
    if n<=0 or 2*t==n: return []
    if 2*t>n: return [(l,b,a) for l,a,b in reversed(row(n,n-t,o))]
    c=(n+1)//2
    return row(c-1,t,o)+[(o+c,o+c-t,o+c+t+1)]+row(n-c,t,o+c)
def flip(g,tr,s,e):
    used=set();v=s;new=dict(g)
    for l,a,b in tr:
        assert l not in used and a==v,(l,a,v); used.add(l)
        x,y=g[l]; assert (a==x and b==y+1) or (a==y and b==x+1)
        new[l]=tuple(sorted((a-1,b))); assert sum(new[l])==2*l; v=b
    assert v==e; return new
for r in [*range(3, 130), 251, 400]:
    g={v:(v,v) for v in range(2*r)}
    for j in range(r+1):
        g=flip(g,[(0,-j,j+1)]+row(2*r-2,j,0)+[(2*r-1,2*r-1-j,2*r+j)],-j,2*r+j)
    flip(g,[(0,-r-1,r+2)]+row(r-1,2,r-1)+[(r-1,2*r-3,2),(1,2,1)],-r-1,1)
print('ok')
