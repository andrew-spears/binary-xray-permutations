"""Exploration for the open step: for random integer prices that are NOT monotone on blocks (after the fold at y), is there a
J-nonincreasing direction made of pooling moves at in-block non-increases and the two Y-moves?  Floating-point LP.
usage: descent_probe.py m0 m1"""
import random,sys
import numpy as np
from scipy.optimize import linprog
from prices_lib import *
def probe(I,bl,a,b):
    wI,wO,labs=I;N=len(a);th=[p-q for p,q in zip(a,b)];Y=[i for i in range(N) if th[i]==max(th)];G=[];pr=[]
    for s,u in ((0,a),(1,b)):
        for l,r in bl:
            for i in range(l,r-1):
                if u[i]>=u[i+1]:
                    d=np.zeros(2*N);d[s*N+i]=-1;d[s*N+i+1]=1;G.append(d);pr.append(int(u[i]>u[i+1]))
    if len(Y)<N:
        for s,e in ((0,-1),(1,1)):
            d=np.zeros(2*N);d[[s*N+i for i in Y]]=e;G.append(d);pr.append(1)
    if not any(pr):return None
    k=len(G);L=len(labs);w=np.array(wI+wO,float);A=[]
    for t,ar in enumerate(labs):
        for K,H in optima(ar,a,b)[1]:
            z=np.zeros(2*N)
            for s,q in ((0,K),(1,H)):
                for i,j in ar[:q]:z[s*N+i]+=1;z[s*N+j]-=1
            row=np.zeros(k+L);row[:k]=[z@d for d in G];row[k+t]=-1;A.append(row)
    r=linprog(np.array([-(w@d) for d in G]+[1.]*L),A_ub=np.array(A),b_ub=np.zeros(len(A)),A_eq=[pr+[0]*L],b_eq=[1],bounds=[(0,None)]*k+[(None,None)]*L,method='highs')
    return r.status==3 or (r.status==0 and r.fun<=1e-7)
rng=random.Random(2)
for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
    n=bad=0
    for x in range(1,m-1):
        for y in range(x+1,min(m-1,m-x)):
            for T in fibres(m,x,y):
                if rng.random()*max(1,n/3000)>1:continue
                bl=rng.choice(partitions(m,x,y,T));I=inst(m,x,y,T,bl)
                for _ in range(5):
                    R=rng.choice([1,2,4]);a=[rng.randint(0,R) for _ in range(m-1)];b=[rng.randint(0,R) for _ in range(m-1)]
                    v=probe(I,bl,*fold(a,b,a[y]-b[y]))
                    if v is not None:n+=1;bad+=not v
    print(f'm={m}: {n} price pairs, {bad} without a descent direction',flush=True)
