# own LP for fractional optimal linkage, straight from the definitions; maxima from separate LPs, not from the formula
import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np, random, time, sys
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def margins(m,x,y):
    d=[2]*m;d[x]+=1;d[y]+=1;return d
def solve(m,T,rows_in,rows_out,LI=None,LO=None,mode='link'):
    var=[];
    for k,t in enumerate(T):
        cells=[a for a in range(max(0,t-m+1),t//2+1)]
        if mode=='one': var+=[(k,a,None) for a in cells]
        else: var+=[(k,a,c) for a in cells for c in (a-1,a,a+1) if c in cells]
    R=[];C=[];V=[];n=len(T)
    for j,(k,a,c) in enumerate(var):
        t=T[k];ent=[(k,1),(n+a,1),(n+t-a,1)]
        if c is not None: ent+=[(n+m+c,1),(n+m+t-c,1),(n+2*m,t-2*a),(n+2*m+1,t-2*c)]
        for r,v in ent:R.append(r);C.append(j);V.append(v)
    size=n+m if mode=='one' else n+2*m+2
    A=coo_matrix((V,(R,C)),shape=(size,len(var))).tocsr()
    if mode=='one':
        return linprog([-(T[k]-2*a) for k,a,_ in var],A_eq=A,b_eq=[1]*n+rows_in,bounds=(0,None),method='highs')
    return linprog(np.zeros(len(var)),A_eq=A,b_eq=[1]*n+rows_in+rows_out+[LI,LO],bounds=(0,None),method='highs')
def test(m,x,y,T):
    i,o=margins(m,x,y),margins(m,x-1,y+1)
    a=solve(m,T,i,None,mode='one');b=solve(m,T,o,None,mode='one')
    if a.status!=0 or b.status!=0:return None
    LI,LO=round(-a.fun,6),round(-b.fun,6)
    assert abs(LI-round(LI))<1e-5 and abs(LO-round(LO))<1e-5
    return solve(m,T,i,o,round(LI),round(LO)).status
def valid(m,x,y,T):
    s=sorted([*range(m)]*2+[x,y]);p=0
    for k in range(m+1):
        p+=T[k]-s[2*k]-s[2*k+1]
        if p<0:return False
    return p==0 and T[0]>=x and T[-1]<=m-1+y
def every(m,x,y):
    n=m+1;tot=m*(m-1)+x+y;cap=m-1+y;out=[]
    s=sorted([*range(m)]*2+[x,y]);P=[0]
    for k in range(n):P.append(P[-1]+s[2*k]+s[2*k+1])
    def rec(T,su):
        k=len(T)
        if su<P[k]:return
        if k==n:
            if su==tot:out.append(tuple(T))
            return
        r=n-k
        for t in range(T[-1]+1 if T else x,cap-r+2):
            if su+r*t+r*(r-1)//2>tot:break
            T.append(t);rec(T,su+t);T.pop()
    rec([],0);return out
cnt=bad=0
for m in range(4,11):
    for x in range(1,m-2):
        for y in range(x+1,m-1):
            if x+y<=m-1:
                for T in every(m,x,y):
                    r=test(m,x,y,T);cnt+=1
                    if r!=0:bad+=1;print('BAD',m,x,y,T,r)
    print('m<=',m,'fibres',cnt,'bad',bad,flush=True)
rng=random.Random(5);t0=time.time();N=B=0
while time.time()-t0<float(sys.argv[1]):
    m=rng.randint(14,45);x=rng.randint(1,m-4);y=rng.randint(x+1,m-2)
    s=sorted([*range(m)]*2+[x,y]);T=[s[2*k]+s[2*k+1] for k in range(m+1)]
    # random spreading: lower one sum, raise a later one is a spread (slack falls) -> start from wide-slack list and push inwards
    lo=x;hi=m-1+y
    # make distinct list with right total by random walk over valid distinct lists
    base=sorted(rng.sample(range(lo,hi+1),m+1)) if hi-lo+1>=m+1 else None
    if base is None:continue
    need=m*(m-1)+x+y
    for _ in range(20000):
        d=need-sum(base)
        if d==0:break
        i=rng.randrange(m+1);v=base[i]+(1 if d>0 else -1)
        if lo<=v<=hi and v not in base:base[i]=v
    T=sorted(base)
    if sum(T)!=need or not valid(m,x,y,T):continue
    # drive slack down a bit: random spreads keeping valid
    for _ in range(rng.choice([0,50,400])):
        i,j=sorted(rng.sample(range(m+1),2));U=T[:];U[i]-=1;U[j]+=1
        if len(set(U))==m+1 and U==sorted(U) and valid(m,x,y,U):T=U
    r=test(m,x,y,T);N+=1
    if r!=0:B+=1;print('BAD',m,x,y,T,r)
print('random',N,'bad',B)
