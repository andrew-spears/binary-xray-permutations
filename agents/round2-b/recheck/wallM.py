# (M) on Devin's wall fibres: after the closed moves of twosides/escape.py (same level, same sums) is there an honest trail x => y+1?
import sys; sys.path.insert(0,'agents/twosides')
import escape as e
from wall import wall
from collections import Counter
for r in (3,5,7,9):
    g,x,y,B=wall(r);m=B+r+1;T=sorted(map(sum,g));run=[i for i,(a,b) in enumerate(g) if y<=a==b<B-r];skip={0,*run}
    def deg(h,x,y):
        c=Counter(v for q in h for v in q);return c==Counter([*range(m)]*2+[x,y])
    assert deg(g,x,y)
    for j in range(r+2):
        last=j==r+1
        if not last:
            a,b=B-r+j,y-j;p=e.outside(g,a,b,skip)+e.inside(g,run,b,a)
        else:
            q=y-r-1;p=[(0,x,1)]+e.outside(g,1,q,skip)+e.inside(g,run,q,y+1)
            assert p[0][1]==x and p[-1][2]==y+1 and len({i for i,_,_ in p})==len(p) and all(p[k][2]==p[k+1][1] for k in range(len(p)-1))
            assert all(tuple(sorted((u,v-1)))==tuple(g[i]) for i,u,v in p) and deg(g,x,y) and sorted(map(sum,g))==T
            print('r',r,'m',m,'(x,y)',(x,y),'member with trail x=>y+1: yes, trail length',len(p),flush=True);break
        for i,u,v in p:g[i]=tuple(sorted((u-1,v)))
