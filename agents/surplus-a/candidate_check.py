# own check of A's candidate and of its component: full radius-1 BFS over all guarded pairs, from definitions
from itertools import accumulate
from collections import Counter
m=15;x0,y0=1,10
g0=[(0,1),(1,2),(0,4),(2,3),(4,7),(6,6),(5,9),(1,14),(8,8),(3,14),(5,13),(7,12),(9,11),(10,11),(10,12),(10,13)]
g0=tuple(sorted((tuple(sorted(e)) for e in g0),key=sum));T=[sum(e) for e in g0];s=x0+y0
def deg(x,y):
    c=Counter({v:2 for v in range(m)});c[x]+=1;c[y]+=1;return c
assert Counter(v for e in g0 for v in e)==deg(x0,y0) and len(set(T))==m+1 and T[0]>=x0 and T[-1]<=m-1+y0
def sl(x,y):
    a=sorted([*range(m),x]);b=sorted([*range(m),y]);return list(accumulate(t-p-q for t,p,q in zip(T,a,b)))
print('T',T,'slack',sl(x0,y0),'anchored',(0,x0) in g0)
levels=[(j,s-j) for j in range(-1,s) if j<s-j<=m and T[0]>=j and T[-1]<=m-1+s-j]
print('levels',levels)
def step(g,x,y):
    left=deg(x,y);out=[]
    def rec(i):
        if i==len(g):yield tuple(out);return
        a,b=g[i]
        for d in(-1,0,1):
            p,q=a+d,b-d
            if p>q:continue
            if left[p]<1 or left[q]<(2 if p==q else 1):continue
            left[p]-=1;left[q]-=1;out.append((p,q));yield from rec(i+1);out.pop();left[p]+=1;left[q]+=1
    yield from rec(0)
D={(x0,g0):0};Q=[(x0,g0)]
for X,g in Q:
    for x,y in levels:
        for h in step(g,x,y):
            if (x,h) not in D:D[x,h]=D[X,g]+1;Q.append((x,h))
    if len(Q)>200000:print('cap');break
c=Counter(x for x,_ in D);print('component states by x',dict(c),'first terminal at step',min((d for (x,_),d in D.items() if x==-1 or s-x==m),default=None))
print('own level states by distance',Counter(d for (x,_),d in D.items() if x==x0))
