"""Large random levels: LP bound + SAT, maximizers at (m,x,y), 0<=x<y<=m-1; does a maximizer have a trail x => y+1?
   python3 biglevels.py M0 M1 SECONDS SEED [HOWMANY maximizers per fibre, default 5]"""
import sys, random, time, numpy as np
from collections import Counter
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
import big
def degs(m,x,y): d={v:2 for v in range(m)}; d[x]+=1; d[y]+=1; return d
def slacks(T,m,x,y):
    w=sorted([x,y]+2*list(range(m))); s=0; out=[]
    for j in range(m+1): s+=T[j]-w[2*j]-w[2*j+1]; out.append(s)
    return out
def trail(g,m,x,y): return big.side(g,x,y,m)         # same arcs; ends at y+1, stops at m
def solve(m,x,y,T,many,rng):
    E=[(t-b,b) for t in T for b in range((t+1)//2,min(m-1,t)+1)]; rng.shuffle(E); d=degs(m,x,y); idx={t:i for i,t in enumerate(T)}; r=[];c=[]
    for j,(a,b) in enumerate(E): r+=[a,b,m+idx[a+b]]; c+=[j]*3
    A=coo_matrix((np.ones(len(r)),(r,c)),shape=(2*m+1,len(E))).tocsr()
    res=linprog([a-b for a,b in E],A_eq=A,b_eq=[d[v] for v in range(m)]+[1]*(m+1),bounds=(0,None),method='highs')
    if res.status: return 'no fractional solution',None,[]
    L=round(-res.fun)
    if abs(L+res.fun)>1e-5 or (L-sum(T))%2: return 'LP optimum not admissible',L,[]
    E=[e for e,z in zip(E,res.lower.marginals) if z<1e-7]; var={e:i+1 for i,e in enumerate(E)}; top=len(E); S=Cadical153(); byt={t:[] for t in T}; byv={v:[] for v in range(m)}
    for (a,b),q in var.items():
        byt[a+b].append(q)
        if a!=b: byv[a].append(q); byv[b].append(q)
    for l in byt.values():
        S.add_clause(l)
        for i,p in enumerate(l):
            for q in l[:i]: S.add_clause([-p,-q])
    for v,k in d.items():
        l=byv[v]; q=var.get((v,v))
        if q: top+=1; S.add_clause([-q,top]); S.add_clause([q,-top]); l=l+[q,top]
        if len(l)<k: return 'LP bound not attained',L,[]
        enc=CardEnc.equals(lits=l,bound=k,top_id=top,encoding=EncType.seqcounter); top=max(top,enc.nv)
        for cl in enc.clauses: S.add_clause(cl)
    out=[]
    while len(out)<many and S.solve():
        xs=[q for q in S.get_model()[:len(E)] if q>0]; out.append([E[q-1] for q in xs]); S.add_clause([-q for q in xs])
    return ('ok' if out else 'LP bound not attained'),L,out
def sample(m,rng):
    while True:
        x=rng.randint(0,m-2); y=rng.randint(x+1,m-1)
        if rng.random()<.5: x=rng.randint(1,min(4,m-3)); y=rng.randint(max(x+1,m-6),m-2)
        lo,hi=x,m-1+y
        if hi-lo+1<m+1: continue
        kind=rng.choice(['rand','runs','near'])
        if kind=='rand': T=set(rng.sample(range(lo,hi+1),m+1))
        elif kind=='runs':
            gaps=hi-lo+1-(m+1); R=rng.randint(1,5); cut=sorted(rng.sample(range(1,m+1),R-1)); ln=[b-a for a,b in zip([0]+cut,cut+[m+1])]; g=sorted(rng.choices(range(gaps+1),k=R)); T=set(); off=0
            for k in range(R): T|=set(range(lo+g[k]+off,lo+g[k]+off+ln[k])); off+=ln[k]
        else:
            w=sorted([x,y]+2*list(range(m))); T=set()
            for j in range(m+1):
                t=min(max(w[2*j]+w[2*j+1],lo),hi); k=0
                while t+k in T or not lo<=t+k<=hi: k=-k if k>0 else 1-k
                T.add(t+k)
        tgt=m*(m-1)+x+y
        for _ in range(4000):
            s=sum(T)
            if s==tgt: break
            d=1 if s<tgt else -1; t=rng.choice(list(T))
            if t+d not in T and lo<=t+d<=hi: T.remove(t); T.add(t+d)
        T=sorted(T)
        if sum(T)!=tgt: continue
        s=slacks(T,m,x,y)
        if min(s)>=0: return kind,x,y,T,min(s[:-1])==0
if __name__=='__main__':
    M0,M1,secs,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); many=int(sys.argv[5]) if len(sys.argv)>5 else 5
    rng=random.Random(seed); random.seed(seed); t0=time.time(); C=Counter(); tot=lack=0
    while time.time()-t0<secs:
        m=rng.randint(M0,M1); kind,x,y,T,cut=sample(m,rng); st,L,G=solve(m,x,y,T,many,rng); r=[trail(g,m,x,y) for g in G]; tot+=len(G); lack+=sum(z==0 for z in r)
        C[kind,'cut' if cut else 'uncut',st if not G else 'trail found' if 1 in r else 'NOT FOUND']+=1
        if not G or 1 not in r: print('!!!',st,'m',m,'x',x,'y',y,'T',T,'results',r,G[:1],flush=True)
        elif 0 in r: print('some maximizer lacks it: m',m,'x',x,'y',y,'cut' if cut else 'uncut',T,flush=True)
    print('m',M0,M1,dict(C),'maximizers',tot,'proved to lack the trail',lack)
