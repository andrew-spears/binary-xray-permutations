# Does some maximizer at (x,y) flip (one trail x => y+1) to a maximizer at (x-1,y+1)?   python3 link.py M
import sys,random,itertools
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import biglevels as B
from collections import Counter
rng=random.Random(3)
def fibres(m,x,y):
    w=sorted([x,y]+2*list(range(m)));pre=[0]
    for j in range(m+1):pre.append(pre[-1]+w[2*j]+w[2*j+1])
    def rec(T,s):
        j=len(T)
        if j==m+1:
            if s==pre[-1]: yield list(T)
            return
        for t in range((T[-1]+1) if T else x, m+y):
            if s+t<pre[j+1]: continue
            r=m-j
            if s+t+r*t+r*(r+1)//2>pre[-1]: break
            T.append(t); yield from rec(T,s+t); T.pop()
    yield from rec([],0)
def trailbest(g,x,y,m):
    out={v:[] for v in range(m+1)}
    for i,(a,b) in enumerate(g):
        out[a].append((b+1,i,a,b))
        if a!=b: out[b].append((a+1,i,b,a))
    best=[-99]; used=set()
    def go(v,w):
        if v==y+1: best[0]=max(best[0],w)  # may continue through y+1 but ends counted here
        if v==m: return
        for h,i,t,o in out[v]:
            if i in used: continue
            used.add(i); go(h,w+abs((o+1)-(t-1))-abs(o-t)); used.discard(i)
    go(x,0); return best[0]
C=Counter()
for m in range(5,int(sys.argv[1])+1):
    for x in range(1,m):
        for y in range(x+1,m-1):
            if x+y>m-1: continue
            for T in fibres(m,x,y):
                st,L,G=B.solve(m,x,y,T,500,rng); st2,L2,G2=B.solve(m,x-1,y+1,T,1,rng)
                bs=[trailbest(g,x,y,m) for g in G]
                C[m,'some maximizer flips to a maximizer' if max(bs)==L2-L else 'NO', 'all' if min(bs)==L2-L else 'not all']+=1
                if max(bs)!=L2-L and C[m,'NO','not all']<3: print(m,x,y,T,L,L2,bs)
    for k,v in C.items():
        if k[0]==m: print(k,v,flush=True)
