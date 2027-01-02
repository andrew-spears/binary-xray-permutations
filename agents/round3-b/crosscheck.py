"""Second implementation (HiGHS, straight from the definitions, no partition windows):
maximum inner/outer fractional length = formula (1); then the linkage LP with the two length equations.
usage: crosscheck.py m_all m_max samples"""
import random,sys
import numpy as np
from scipy.optimize import linprog
from prices_lib import fibres
from exact import bound,level,counts
def single(T,m,c):
    var=[(k,a) for k,t in enumerate(T) for a in range(max(0,t-m+1),t//2+1)];A=np.zeros((len(T)+m,len(var)))
    for j,(k,a) in enumerate(var):
        A[k,j]=1;A[len(T)+a,j]+=1;A[len(T)+T[k]-a,j]+=1
    r=linprog([2*a-T[k] for k,a in var],A_eq=A,b_eq=[1]*len(T)+[c.get(v,0) for v in range(m)],method='highs')
    assert r.status==0;return -r.fun
def link(T,m,ci,co,LI,LO):
    n=len(T);var=[(k,a,c) for k,t in enumerate(T) for a in range(max(0,t-m+1),t//2+1) for c in range(max(0,t-m+1,a-1),min(t//2,a+1)+1)]
    A=np.zeros((n+2*m+2,len(var)))
    for j,(k,a,c) in enumerate(var):
        t=T[k];A[k,j]=1;A[-2,j]=t-2*a;A[-1,j]=t-2*c
        for o,e in ((n,a),(n,t-a),(n+m,c),(n+m,t-c)):A[o+e,j]+=1
    b=[1]*n+[ci.get(v,0) for v in range(m)]+[co.get(v,0) for v in range(m)]+[LI,LO]
    return linprog(np.zeros(len(var)),A_eq=A,b_eq=b,method='highs').status==0
if __name__=='__main__':
    rng=random.Random(3);m_all,m_max,ns=map(int,sys.argv[1:4])
    for m in range(5,m_max+1):
        n=0;L=[(x,y) for x in range(1,m-1) for y in range(x+1,min(m-1,m-x))]
        for x,y in L:
            for T in fibres(m,x,y):
                if m>m_all:
                    if n>=ns or rng.random()>.01:continue
                a,b=level(m,x,y),level(m,x-1,y+1);LI,LO=bound(T,a),bound(T,b)
                assert abs(single(T,m,counts(a))-LI)<1e-6 and abs(single(T,m,counts(b))-LO)<1e-6
                assert link(T,m,counts(a),counts(b),LI,LO),(m,x,y,T);n+=1
        print(f'm={m}: {n} fibres, maxima agree and linkage LP feasible',flush=True)
