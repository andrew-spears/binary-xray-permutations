"""Exact maximizers for larger fibres: LP bound (HiGHS) + SAT on the LP-tight edges.
   python3 big.py FAMILY N0 N1 SECONDS SEED      FAMILY: rand | runs | near | period | mix"""
import sys, random, time, numpy as np
from collections import Counter, deque
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
def deg(n,y): d={v:2 for v in range(n)}; d[-1]=1; d[y]+=1; return d
def y_of(T,n): return sum(T)-n*(n-1)+1
def valid(T,n):
    """strict prefix bounds (no tight cut), cap, 0<=y<=n-2"""
    T=sorted(T); y=y_of(T,n)
    if len(set(T))!=n+1 or not 0<=y<=n-2 or T[0]<-1 or T[-1]>n-1+y: return None
    m=sorted([-1,y]+2*list(range(n))); s=0
    for j in range(n):
        s+=T[j]-m[2*j]-m[2*j+1]
        if s<=0: return None
    return y
def bound(n,y,T):
    """exact LP: max sum|a-b|, fractional choice of one edge per sum; returns value, edges with zero reduced cost"""
    E=[(t-b,b) for t in T for b in range(max((t+1)//2,0),min(n-1,t+1)+1) if t-b<=b]
    idx={t:i for i,t in enumerate(T)}; r=[];c=[]
    for j,(a,b) in enumerate(E): r+=[a+1,b+1,n+1+idx[a+b]]; c+=[j]*3
    A=coo_matrix((np.ones(len(r)),(r,c)),shape=(2*n+2,len(E))).tocsr()
    d=deg(n,y); rhs=[d[v] for v in range(-1,n)]+[1]*(n+1)
    res=linprog([a-b for a,b in E],A_eq=A,b_eq=rhs,bounds=(0,None),method='highs')
    if res.status!=0: return None
    rc=res.lower.marginals
    return -res.fun,[e for e,z in zip(E,rc) if z<1e-7],E
def sat(n,y,T,E,L=None):
    """solver for 'one edge per sum, right degrees' on the edge list E (if L: with total length >= L by weights)"""
    var={e:i+1 for i,e in enumerate(E)}; top=len(E); S=Cadical153(); byt={t:[] for t in T}; byv={v:[] for v in range(-1,n)}
    for (a,b),x in var.items():
        byt[a+b].append(x)
        if a!=b: byv[a].append(x); byv[b].append(x)
    for t in T:
        S.add_clause(byt[t]); 
        for i,p in enumerate(byt[t]):
            for q in byt[t][:i]: S.add_clause([-p,-q])
    for v,k in deg(n,y).items():
        l=byv[v]; loop=var.get((v,v))
        if loop: top+=1; S.add_clause([-loop,top]); S.add_clause([loop,-top]); l=l+[loop,top]
        if len(l)<k: S.add_clause([]) if False else S.add_clause([1]); S.add_clause([-1]); return None,var
        enc=CardEnc.equals(lits=l,bound=k,top_id=top,encoding=EncType.seqcounter); top=max(top,enc.nv)
        for cl in enc.clauses: S.add_clause(cl)
    return S,var
def side(g,s,y,n,budget=200000):
    """trail s => y+1 : 1 yes, 0 no, -1 unknown"""
    out={v:[] for v in range(-1,n+1)}
    for i,(a,b) in enumerate(g):
        out[a].append((b+1,i)); 
        if a!=b: out[b].append((a+1,i))
    par={s:None}; q=deque([s])
    while q:
        v=q.popleft()
        for w,i in out[v]:
            if w not in par: par[w]=(v,i); q.append(w)
    if y+1 not in par: return 0
    ids=[]; v=y+1
    while par[v]: ids.append(par[v][1]); v=par[v][0]
    if len(set(ids))==len(ids): return 1
    can={y+1}; rev={v:[] for v in out}
    for v in out:
        for w,i in out[v]: rev[w].append(v)
    q=deque([y+1])
    while q:
        for p in rev[q.popleft()]:
            if p not in can: can.add(p); q.append(p)
    cnt=[budget]; used=[False]*len(g)
    sys.setrecursionlimit(10000)
    def go(v):
        if v==y+1: return True
        cnt[0]-=1
        if cnt[0]<=0: return False
        o=out[v][:]; random.shuffle(o)
        for w,i in o:
            if not used[i] and w in can:
                used[i]=True
                if go(w): return True
                used[i]=False
        return False
    if go(s): return 1
    return -1 if cnt[0]<=0 else 0
def analyse(n,y,T,many=40):
    """returns (status, L, #maximizers seen, #bad seen, good maximizer or last one, exhausted?)"""
    T=sorted(T); r=bound(n,y,T)
    if r is None: return ('no fractional block',)+(None,)*5
    f,E,_=r; L=round(f)
    if abs(f-L)>1e-5 or (L-sum(T))%2: return ('LP optimum not an admissible integer: %.4f'%f,)+(None,)*5
    random.shuffle(E); S,var=sat(n,y,T,E)
    if S is None: return ('LP bound not attained',L,0,0,None,True)
    seen=bad=0; g=None; inv={x:e for e,x in var.items()}; unk=0
    while seen<many:
        if not S.solve(): break
        xs=[x for x in S.get_model() if x>0 and x in inv]; g=[inv[x] for x in xs]; seen+=1
        a,b=side(g,-1,y,n),side(g,0,y,n)
        if a==1 and b==1: S.delete(); return ('ok',L,seen,bad,g,False)
        if a and b: unk+=1
        bad+=1; S.add_clause([-x for x in xs])
    S.delete()
    if seen==0: return ('LP bound not attained',L,0,0,None,True)
    return (('COUNTEREXAMPLE' if seen<many and not unk else 'open'),L,seen,bad,g,seen<many)
def swap(T,n,rng):
    T=list(T); i,j=rng.sample(range(n+1),2); d=rng.choice([1,1,1,2,3]); T[i]+=d; T[j]-=d; return T
def family(name,n,rng):
    if name=='mix': name=rng.choice(['rand','runs','near','period'])
    for _ in range(20000):
        if name=='rand': T=rng.sample(range(-1,2*n-2),n+1)
        elif name=='runs':
            R=rng.randint(2,5); c=sorted(rng.sample(range(1,n+1),R-1)); ln=[b-a for a,b in zip([0]+c,c+[n+1])]
            g=sorted(rng.sample(range(0,n-2+R),R)) ; T=[]; off=0
            for k in range(R): s=-1+g[k]-k+off+k; T+=range(s,s+ln[k]); off+=ln[k]
        elif name=='near':   # margins themselves, spread out by a few unit transfers: small slack everywhere
            T=None; y=rng.randint(max(0,n-6),n-2); m=sorted([-1,y]+2*list(range(n))); T=[m[2*j]+m[2*j+1] for j in range(n+1)]
            for _ in range(6*n):
                if len(set(T))==n+1 and valid(T,n) is not None: break
                c=Counter(T); dup=[i for i,t in enumerate(T) if c[t]>1] or range(n+1); i=rng.choice(list(dup)); k=rng.randint(max(0,i-4),min(n,i+4))
                if k!=i and abs(T[i]+1-(T[k]-1))<99: lo,hi=min(i,k),max(i,k); T[lo]+=1; T[hi]-=1; T.sort()
        else:                # periodic pattern
            p=rng.randint(3,9); k=rng.randint(p//2,p); S=set(rng.sample(range(p),k)); T=[t for t in range(-1,2*n-2) if t%p in S]
            while len(T)>n+1: T.pop(rng.choice([0,-1,rng.randrange(len(T))]))
            if len(T)<n+1: F=[t for t in range(-1,2*n-2) if t not in T]; T+=rng.sample(F,n+1-len(T))
        if max(T)>2*n-3: continue
        # repair the sum towards a legal y
        T=set(T)
        for _ in range(4*n):
            y=y_of(T,n)
            if 0<=y<=n-2: break
            d=1 if y<0 else -1; c=[t for t in T if t+d not in T and -1<=t+d<=2*n-3]
            if not c: break
            t=rng.choice(c); T.remove(t); T.add(t+d)
        if valid(T,n) is not None: return name,sorted(T)
    return name,None
if __name__=='__main__':
    fam,N0,N1,secs,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); rng=random.Random(seed); random.seed(seed); t0=time.time(); C=Counter(); badseen=Counter(); worst=0
    while time.time()-t0<secs:
        n=rng.randint(N0,N1); nm,T=family(fam,n,rng)
        if T is None: C[nm,'not built']+=1; continue
        y=valid(T,n); st,L,seen,bad,g,ex=analyse(n,y,T); C[nm,st]+=1; badseen[nm]+=bad or 0
        if bad and bad>worst: worst=bad; print('first good maximizer only after',bad,'bad ones: n',n,'y',y,'T',T,flush=True)
        if st!='ok': print('!!!',st,'n',n,'y',y,'T',T,'block',g,flush=True)
    print(fam,N0,N1,'results',dict(C),'bad maximizers met',dict(badseen))
