# independent: build the r-wall from the report text, LP-test radius q repairs
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
from itertools import accumulate
def build(r):
    k=4*r+2;D=12*r+10;A=[r+j*D for j in range(k+1)];N=A[k];R=[A[i]+2*r+1+2*i for i in range(k)]
    sh={-r:(1,2),1:(k-2,k-1),0:(0,3)};rest=[d for d in range(-r,r+1) if d not in sh]; q=list(range(4,k-2))
    for i,d in enumerate(rest): sh[d]=(q[2*i],q[2*i+1])
    E=[]
    for i in range(k):
        for d,ss in sh.items():
            for s in ss:
                j=(i+s)%k
                if j==0 and d==0:j=k
                E.append(tuple(sorted((R[i]-d,A[j]+d))))
    deg=[0]*(N+1)
    for a,b in E:deg[a]+=1;deg[b]+=1
    assert set(deg)<={0,2}; E+=[(v,v) for v in range(N+1) if deg[v]==0]
    E.sort(key=sum);s=[a+b for a,b in E];n=N+1
    assert len(E)==n and len(set(s))==n
    t=s[:];t[0]+=1;t[-1]-=1;assert len(set(t))==n and t==sorted(t)
    H=[x-i*(i+1) for i,x in enumerate(accumulate(t))];assert min(H[:-1])>0==H[-1]
    return n,E,t
def feas(n,E,t,q):
    col=[]
    for i,(a,b) in enumerate(E):
        for x in range(max(0,a-q),min(n-1,a+q)+1):
            y=t[i]-x
            if x<=y<n and abs(y-b)<=q: col.append((i,x,y))
    M=lil_matrix((2*n,len(col)))
    for c,(i,x,y) in enumerate(col): M[i,c]+=1;M[n+x,c]+=1;M[n+y,c]+=1
    r=linprog(np.zeros(len(col)),A_eq=M.tocsr(),b_eq=[1]*n+[2]*n,bounds=(0,1),method='highs');return r.status
for r in (1,2):
    n,E,t=build(r);print('r',r,'n',n,[(q,{0:'fractional ok',2:'IMPOSSIBLE'}.get(feas(n,E,t,q))) for q in range(1,r+2)],flush=True)
