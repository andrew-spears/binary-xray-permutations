"""Flow-block setting of PROOF.md in exact integers: fibres, common flow partitions, J and its moves."""
def slots(m,x,y):
    return sorted([v for v in range(m)]*2+[x,y])

def fibres(m,x,y):
    """all valid T (prefix slack >= 0, total 0, guards)"""
    n=m+1;s=slots(m,x,y);P=[0]
    for a in s:P.append(P[-1]+a)
    top=m-1+y;T=[0]*n
    def go(j,u):
        if j==n:
            if u==P[2*n]:yield tuple(T)
            return
        k=n-j
        for t in range(T[j-1]+1 if j else x,top-k+2):
            v=u+t
            if v<P[2*j+2]:continue
            if v+(k-1)*t+k*(k-1)//2>P[2*n]:break
            if v+sum(top-i for i in range(k-1))<P[2*n]:continue
            T[j]=t;yield from go(j+1,v)
    yield from go(0,0)

def outflow(m,x,y,T):
    """prescribed net outflow b_i, i=0..m-2"""
    F=lambda t:sum(a<=t for a in T)
    return [2*(i+1)+(x<=i)+(y<=i)-F(2*i)-F(2*i+1) for i in range(m-1)]

def partitions(m,x,y,T):
    """all minimizing flow partitions for the doubled midpoint data (they minimize at both levels)"""
    Ts=set(T);N=m-1;b2=[p+q for p,q in zip(outflow(m,x,y,T),outflow(m,x-1,y+1,T))];B=[0]
    for b in b2:B.append(B[-1]+b)
    assert B[N]==0 and min(B)>=0
    ch=lambda l,r:2*sum(i+j+1 in Ts for i in range(l,r) for j in range(i+1,r))
    best=[0]+[10**9]*N;fr=[[] for _ in range(N+1)]
    for r in range(1,N+1):
        for l in range(r):
            c=best[l]+B[l]+ch(l,r)
            if c<best[r]:best[r]=c;fr[r]=[l]
            elif c==best[r]:fr[r].append(l)
    def rec(r):
        if r==0:yield []
        else:
            for l in fr[r]:
                for p in rec(l):yield p+[(l,r)]
    return list(rec(N))

def inst(m,x,y,T,blocks):
    """(wI,wO,labels): outflow still required after all internal arcs; free arcs of each label, innermost first"""
    Ts=set(T);wI=outflow(m,x,y,T);wO=outflow(m,x-1,y+1,T)
    for l,r in blocks:
        for i in range(l,r):
            for j in range(i+1,r):
                if i+j+1 in Ts:
                    for w in (wI,wO):w[i]-=1;w[j]+=1
    labs=[]
    for (l,r),(r2,s) in zip(blocks,blocks[1:]):
        for t in T:
            ar=[(i,t-1-i) for i in range(r-1,l-1,-1) if r<=t-1-i<s]
            if ar:labs.append(ar)
    assert sum(wI)==0==sum(wO)
    return wI,wO,labs

def profile(ar,u):
    f=[0]
    for i,j in ar:f.append(f[-1]+u[i]-u[j])
    return f

def optima(ar,a,b):
    """value and all optimal linked level pairs (K inner, H outer)"""
    f=profile(ar,a);g=profile(ar,b);n=len(f)
    P=[(k,h) for k in range(n) for h in range(max(0,k-1),min(n,k+2))]
    M=max(f[k]+g[h] for k,h in P)
    return M,[p for p in P if f[p[0]]+g[p[1]]==M]

def J(I,a,b):
    wI,wO,labs=I
    return sum(optima(ar,a,b)[0] for ar in labs)-sum(p*q for p,q in zip(a,wI))-sum(p*q for p,q in zip(b,wO))

def fold(a,b,k):
    """(alpha,beta) -> (min(alpha,beta+k), max(alpha,beta+k)-k)"""
    return [min(p,q+k) for p,q in zip(a,b)],[max(p,q+k)-k for p,q in zip(a,b)]
