# independent: enumerate blocks (n,y) by definition; side = simple-edge trail in arc graph; components by full radius-1 steps
import sys
sys.setrecursionlimit(10000)
def states(n,y):
    deg={v:2 for v in range(n)};deg[-1]=1;deg[y]=3
    out=[];E=[];S=set()
    def rec():
        v=next((v for v in range(-1,n) if deg[v]),None)
        if v is None: out.append(tuple(sorted(E,key=sum)));return
        # match v with w >= v ; to avoid duplicates require increasing partner for the same v
        lo=E[-1][1]+1 if E and E[-1][0]==v else v
        for w in range(lo,n):
            if v+w in S or v+w>n-1+y: continue
            if deg[w]<(2 if w==v else 1): continue
            deg[v]-=1;deg[w]-=1;E.append((v,w));S.add(v+w)
            rec()
            deg[v]+=1;deg[w]+=1;E.pop();S.discard(v+w)
    rec();return out
def trail(g,s,t):
    used=[False]*len(g)
    def go(v):
        if v==t:return True
        for i,(a,b) in enumerate(g):
            if used[i]:continue
            for p,q in ((a,b),(b,a)):
                if p==v:
                    used[i]=True
                    if go(q+1):return True
                    used[i]=False
                if a==b:break
        return False
    return go(s)
def nbrs(g,n,y):
    left={v:2 for v in range(n)};left[-1]=1;left[y]=3;out=[];res=[]
    def rec(i):
        if i==len(g):res.append(tuple(out));return
        a,b=g[i]
        for d in(-1,0,1):
            p,q=a+d,b-d
            if p>q and not(p-1==q and False):continue
            if p<-1 or q>=n:continue
            if p==q:
                if left[p]<2:continue
            elif left[p]<1 or left[q]<1:continue
            left[p]-=1;left[q]-=1;out.append((p,q));rec(i+1);out.pop();left[p]+=1;left[q]+=1
    rec(0);return res
for n in range(2,int(sys.argv[1])+1):
    tot=comps=one=both=0
    for y in range(0,n-1):
        st=set(states(n,y));tot+=len(st);seen=set()
        for g in st:
            if g in seen:continue
            comps+=1;q=[g];seen.add(g);s1=s2=False
            for h in q:
                a,b=trail(h,-1,y+1),trail(h,0,y+1);assert a or b
                both+=a and b;s1|=a;s2|=b
                for k in nbrs(h,n,y):
                    assert k in st
                    if k not in seen:seen.add(k);q.append(k)
            if not(s1 and s2):one+=1;print('ONE-SIDED',n,y,g)
    print(n,'states',tot,'both at once',both,'components',comps,'one-sided',one,flush=True)
