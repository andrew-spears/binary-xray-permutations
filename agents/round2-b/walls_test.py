"""Maximizers in large fibres adapted from the price walls (agents/walls, agents/twosides).   python3 walls_test.py [r ...]"""
import sys, random, time
from big import bound, analyse, side, valid, y_of, sat
def wall1(r):                      # agents/walls: permutation edges on 0..N
    k,D=4*r+2,12*r+10; A=[r+i*D for i in range(k+1)]; R=[A[i]+2*r+1+2*i for i in range(k)]; N=A[k]; g=[]
    layers=[-r,1,0]+[d for d in range(1-r,r+1) if d not in(0,1)]; pairs=[(1,2),(k-2,k-1),(0,3)]+[(s,s+1) for s in range(4,k-2,2)]
    for d,sh in zip(layers,pairs):
        for s in sh:
            for i in range(k):
                j=(i+s)%k
                if j==d==0: j=k
                g.append((R[i]-d,A[j]+d))
    used={x for e in g for x in e}; g+=[(x,x) for x in range(N+1) if x not in used]; return N+1,g
def wall2(r,D,c):                  # agents/twosides with spacing D and offset c; returns the deleted-anchor block
    k=4*r+4; A=[i*D for i in range(k+1)]; A[2]=D+8*r+2; B=A[k]; N=B+r; x=4*r; y=B-3*r
    R=[4*r+1,D+2*r+1]+[i*D+c+2*i+1 for i in range(2,k-1)]+[B-4*r-1]
    if not all(A[i]+2*r<R[i]<A[i+1]-2*r for i in range(k)): return None
    g=[(0,x),(y,B)]; shifts=[1,3]+[s for s in range(2*r+2) if s not in(1,3)]+list(range(2*r+4,k)); layers=[0]+list(range(-r,0))+list(range(1,r+1))
    for h,d in enumerate(layers):
        for s in shifts[2*h:2*h+2]:
            for i in range(k):
                j=(i+s)%k
                if d<=0 and j==0 and not(d==0 and s==1): j=k
                if d>0 and j==1: j=k
                g.append(tuple(sorted((R[i]-d,A[j]+d))))
    C=3*D+6*r+1
    for v in range(r+1,3*r+1): g+=[(v,v+C),(v,v+2*C),(v+C,v+2*C)]
    used={v for e in g[2:] for v in e}; g+=[(v,v) for v in range(N+1) if v not in used]; g.sort(key=sum); t=[a+b for a,b in g]
    if len(set(t))!=N+2 or t[0]!=x or t[-1]>N+y or g[0]!=(0,x): return None
    return N,y-1,[(a-1,b-1) for a,b in g[1:]]
def is_block(n,y,g):
    d={v:0 for v in range(-1,n)}
    for a,b in g: d[a]+=1; d[b]+=1
    return d=={v:1 if v==-1 else 3 if v==y else 2 for v in range(-1,n)} and len({a+b for a,b in g})==n+1 and max(a+b for a,b in g)<=n-1+y
def report(name,n,y,g):
    assert is_block(n,y,g); T=sorted(a+b for a,b in g); t0=time.time(); st,L,seen,bad,h,ex=analyse(n,y,T,many=10)
    print(name,'n',n,'y',y,'given length',sum(b-a for a,b in g),'maximum',L,st,'maximizers looked at',seen,'bad',bad,'(%.0fs)'%(time.time()-t0),flush=True)
    if st=='ok': assert is_block(n,y,h) and sorted(a+b for a,b in h)==T and sum(b-a for a,b in h)==L
if __name__=='__main__':
    for r in [int(a) for a in sys.argv[1:] if a.isdigit()] or [1]:
        n,g=wall1(r); T={a+b for a,b in g}; lo=max(T)-(n-1); ys=[y for y in range(max(lo,0),n-1) if y-1 not in T]
        for y in ys[:1]: report('wall r=%d + edge {-1,y}'%r,n,y,[(min(e),max(e)) for e in g]+[(-1,y)])
    if 'huge' in sys.argv:      # n=1027, LP with about half a million unknowns: not run
        for D in range(20,301):
            w=next((w for c in range(6,D,2) for w in [wall2(3,D,c)] if w and is_block(*w)),None)
            if w:
                n,y,g=w; print('smallest spacing D',D,'n',n,flush=True)
                if 'find' in sys.argv: break
                import biglevels as B; x=12; T=sorted([x]+[a+b+2 for a,b in g]); t0=time.time()   # the same wall with its anchor {0,x}: level (n+1,x,y+1)
                st,L,G=B.solve(n+1,x,y+1,T,1,random.Random(1)); print('twosides r=3, level',(n+1,x,y+1),st,'maximum',L,'given',x+sum(b-a for a,b in g),'outward trail',[B.trail(h,n+1,x,y+1) for h in G],'(%.0fs)'%(time.time()-t0),flush=True)
                report('twosides r=3, deleted block',*w); break
