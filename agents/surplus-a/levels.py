"""SAT search for a start whose component is closed by nested node sets (REPORT, last section).

python3 levels.py m K mode seconds [x,y ...]; mode none, min (anchored) or split."""
import sys, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from itertools import combinations
from threading import Timer
def solve(m,x,y,K=2,mode='min',cut=None,tl=60,block=(),extra=None):
    """edges e, reachable pairs z, nested node sets U[1]<=..<=U[K] closed under in-arcs."""
    s=x+y; term=max(-1,s-m); vp=IDPool()
    P=[(a,S-a) for S in range(x,m+y) for a in range(max(0,S-m+1),S//2+1)]
    PS=set(P)
    e={p:vp.id(('e',p)) for p in P}; z={p:vp.id(('z',p)) for p in P}
    U=[{v:vp.id(('U',i,v)) for v in range(m+1)} for i in range(K)]
    cl=[]; add=cl.append
    deg=[2]*m; deg[x]+=1; deg[y]+=1
    for v in range(m):
        # loops count twice: split on the loop
        lits=[e[p] for p in P if v in p and p[0]!=p[1]]; l=e.get((v,v))
        for on in ([False,True] if l else [False]):
            k=deg[v]-2*on; g=([-l] if on else [l]) if l else []
            c=CardEnc.equals(lits=lits,bound=k,vpool=vp,encoding=EncType.seqcounter) if k else None
            if k: cl.extend(g+q for q in c.clauses)
            else: cl.extend(g+[-q] for q in lits)
    for S in range(x,m+y):
        T=[e[p] for p in P if sum(p)==S]
        for p,q in combinations(T,2): add([-p,-q])
    if mode=='min': add([e[0,x]])
    if mode=='max': add([e[y,m-1]])
    if mode=='split':
        for a,b in P:
            if a<=cut-2 and b>=cut: add([-e[a,b]])
    for i in range(K-1):
        for v in range(m+1): add([-U[i][v],U[i+1][v]])
    for p in P:
        add([-e[p],z[p]])
        a,b=p
        for i in range(K):
            add([-z[p],-U[i][b+1],U[i][a]]); add([-z[p],-U[i][a+1],U[i][b]])
        for (a,b) in {(a,b),(b,a)}:
            # arc a -> b+1, new pair {a-1,b+1}
            q=tuple(sorted((a-1,b+1)))
            if a==0 or b+1>=m or q==p: continue
            if q not in PS: continue
            # strict iff some level contains a but not b+1
            st=[]
            for i in range(K):
                t=vp.id(('t',i,a,b+1)); st.append(t); add([-t,U[i][a]]); add([-t,-U[i][b+1]])
            add([-z[p],z[q]]+st)
    lo=term; hi=min((s-1)//2,x if mode in('min','max') else 10**9)
    for j in range(lo,hi+1):
        if j==x: continue
        if j<x: src=list(range(j+1,x+1)); snk=list(range(y+1,s-j+1))
        else: src=list(range(s-j+1,y+1)); snk=list(range(x+1,j+1))
        # some level i with #snk in U_i > #src in U_i ; at j=lo source 0 is never usable
        w=[]
        for i in range(K):
            r=vp.id(('w',i,j)); w.append(r)
            lits=[U[i][v] for v in snk]+[-U[i][v] for v in src]
            c=CardEnc.atleast(lits=lits,bound=len(src)+1,vpool=vp,encoding=EncType.seqcounter)
            cl.extend([-r]+q for q in c.clauses)
        if j>x: w+=[e[p] for p in P if sum(p)<j or sum(p)>s-j+m-1]
        add(w)
    if extra: extra(cl,e,z,U,vp)
    for g in block: add([-e[p] for p in g])
    S=Solver('cadical153' if tl is None else 'glucose4',bootstrap_with=cl)
    if tl:
        t=Timer(tl,lambda:S.interrupt()); t.start(); r=S.solve_limited(expect_interrupt=True); t.cancel()
    else: r=S.solve()
    if r is None: return None
    if not r: return False
    M=set(q for q in S.get_model() if q>0)
    return tuple(sorted((p for p in P if e[p] in M),key=sum)),[[v for v in range(m+1) if u[v] in M] for u in U],[p for p in P if z[p] in M]
if __name__=='__main__':
    m,K,mode,tl=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],float(sys.argv[4])
    xy=[tuple(map(int,a.split(','))) for a in sys.argv[5:]] or [(x,y) for x in range(1,m-2) for y in range(x+2,m-1) if mode=='min' or x+y<=m-1]
    for x,y in xy:
        for cut in (range(x+2,y+1) if mode=='split' else [None]):
            t=time.time(); r=solve(m,x,y,K,mode,cut,tl); t=time.time()-t
            if r:
                print('SAT',m,x,y,cut,round(t,1),r[0],r[1],flush=True)
            else: print('unsat' if r is False else 'timeout',m,x,y,cut,round(t,1),flush=True)
