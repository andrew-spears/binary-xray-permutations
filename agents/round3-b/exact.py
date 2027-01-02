"""Exact rational linked optima (Fractions; a float LP only proposes the support).
1. strict m=17 example of agents/prices section 3.   2. its local pieces with every seam bit equal to 1/2,
which glue for every k.   3. assembled k=1..3 checked from the definitions."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
H=Q(1,2)
def counts(slots):
    c={}
    for v in slots:c[v]=c.get(v,0)+1
    return c
def bound(T,slots):
    s=sorted(slots);P=[0]
    for a in s:P.append(P[-1]+a)
    U=[0]
    for t in T:U.append(U[-1]+t)
    n=len(T);assert U[n]==P[2*n] and all(U[j]>=P[2*j] for j in range(n+1))
    w=[0]
    for j in range(1,n+1):w.append(max(w[i]+P[i+j]-U[i] for i in range(j)))
    return U[n]-2*w[n]
def linked(T,inner,outer,LI,LO):
    """exact distribution on linked cell pairs: margins inner/outer (dicts), expected lengths LI/LO"""
    V=sorted(set(inner)|set(outer));var=[]
    cells=lambda t,m:[a for a in range(V[0],t//2+1) if m.get(a,0)>0 and m.get(t-a,0)>0]
    for k,t in enumerate(T):
        for a in cells(t,inner):
            for c in cells(t,outer):
                if abs(a-c)<=1:var.append((k,a,c))
    n=len(T);ix={v:i for i,v in enumerate(V)};R=n+2*len(V)+2
    def col(k,a,c):
        t=T[k];d={k:1}
        for r,w in ((n+ix[a],1),(n+ix[t-a],1),(n+len(V)+ix[c],1),(n+len(V)+ix[t-c],1),(R-2,t-2*a),(R-1,t-2*c)):
            d[r]=d.get(r,0)+w
        return d
    rhs=[Q(1)]*n+[Q(inner.get(v,0)) for v in V]+[Q(outer.get(v,0)) for v in V]+[Q(LI),Q(LO)]
    A=np.zeros((R,len(var)))
    for j,v in enumerate(var):
        for r,w in col(*v).items():A[r,j]=w
    res=linprog(np.zeros(len(var)),A_eq=A,b_eq=[float(q) for q in rhs],method='highs-ds')
    assert res.status==0,'LP proposes infeasible'
    S=[j for j in range(len(var)) if res.x[j]>1e-9]
    M=[[Q(0)]*(len(S)+1) for _ in range(R)]
    for c,j in enumerate(S):
        for r,w in col(*var[j]).items():M[r][c]=Q(w)
    for r in range(R):M[r][-1]=rhs[r]
    row=0;piv=[]
    for c in range(len(S)):
        p=next((r for r in range(row,R) if M[r][c]!=0),None)
        if p is None:continue
        M[row],M[p]=M[p],M[row];q=M[row][c];M[row]=[e/q for e in M[row]]
        for r in range(R):
            if r!=row and M[r][c]!=0:
                f=M[r][c];M[r]=[e-f*g for e,g in zip(M[r],M[row])]
        piv.append(c);row+=1
    x=[Q(0)]*len(S)
    for r,c in enumerate(piv):x[c]=M[r][-1]
    sol=[(*var[j],x[c]) for c,j in enumerate(S) if x[c]]
    check(T,inner,outer,LI,LO,sol);return sol
def check(T,inner,outer,LI,LO,sol):
    p=[Q(0)]*len(T);I={};O={};li=lo=Q(0)
    for k,a,c,q in sol:
        t=T[k];assert q>0 and abs(a-c)<=1 and 2*a<=t and 2*c<=t;p[k]+=q
        for D,e in ((I,a),(I,t-a),(O,c),(O,t-c)):D[e]=D.get(e,0)+q
        li+=q*(t-2*a);lo+=q*(t-2*c)
    clean=lambda d:{k:Q(v) for k,v in d.items() if v}
    assert all(q==1 for q in p) and clean(I)==clean(inner) and clean(O)==clean(outer) and li==LI and lo==LO
def level(m,x,y):return [v for v in range(m)]*2+[x,y]
def full(m,x,y,T):
    a,b=level(m,x,y),level(m,x-1,y+1);LI,LO=bound(T,a),bound(T,b)
    s=linked(T,counts(a),counts(b),LI,LO);return LI,LO,s
CAP=(1,2,3,4);PIECE=(2,3,6,8,9,12,13,15,16,19,20,22,25,26)
if __name__=='__main__':
    T=(1,2,4,6,7,9,12,13,14,18,19,20,23,25,26,28,30,31)
    LI,LO,s=full(17,1,15,T);print('strict m=17: exact linked optimum',LI,LO,'denominators',sorted({q.denominator for *_,q in s}))
    ci=counts([0,0,1,1,1,2,2,3]);co={0:Q(3),1:Q(2),2:Q(3,2),3:Q(1),4:Q(1,2)}
    s=linked(CAP,ci,co,6,8);print('cap, seam 1/2: 6 -> 8',[(CAP[k],a,c,str(q)) for k,a,c,q in s])
    L=14;pi=counts([0]+list(range(1,L))*2+[L])
    po={v:Q(2) for v in range(1,L)};po.update({-1:H,0:Q(1),1:Q(3,2),L-1:Q(3,2),L:Q(1),L+1:H})
    s=linked(PIECE,pi,po,38,48);print('piece, both seams 1/2: 38 -> 48, support',len(s))
    for k in range(1,4):
        m=7+14*k;T=CAP+tuple(s+6+28*j for j in range(k) for s in PIECE)+tuple(2*m-2-s for s in reversed(CAP))
        LI,LO,s=full(m,1,m-2,T);assert (LI,LO)==(12+38*k,16+48*k);print('assembled k=%d m=%d: exact'%(k,m),LI,LO)
