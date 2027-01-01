"""Replay for B2.   python3 agents/round2-b/replay.py            (about 2-3 minutes, needs g++, scipy, python-sat)
Part 1 is pure Python from the definitions (no LP, no bounds, no shared code); part 2 runs the C++ sweeps; part 3 checks
the explicit examples; part 4 samples large fibres."""
import os, subprocess, sys, tempfile, random
from collections import defaultdict
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); sys.setrecursionlimit(10000)
def members(lo,n,deg,top,low):
    """all sets of edges on lo..n-1 with these degrees and distinct sums in [low,top]"""
    deg=dict(deg); E=[]; S=set()
    def rec():
        v=next((v for v in range(lo,n) if deg[v]),None)
        if v is None: yield tuple(sorted(E,key=sum)); return
        for w in range(E[-1][1]+1 if E and E[-1][0]==v else v,n):
            if v+w in S or not low<=v+w<=top or deg[w]<(2 if w==v else 1): continue
            deg[v]-=1; deg[w]-=1; E.append((v,w)); S.add(v+w)
            yield from rec()
            deg[v]+=1; deg[w]+=1; E.pop(); S.discard(v+w)
    yield from rec()
def trail(g,s,t):
    used=set()
    def go(v):
        if v==t: return True
        for i,(a,b) in enumerate(g):
            if i in used: continue
            for p,q in {(a,b),(b,a)}:
                if p==v:
                    used.add(i)
                    if go(q+1): return True
                    used.discard(i)
        return False
    return go(s)
def flip(g,s,t):
    """a trail s => t, flipped; returns the new edge set"""
    used={}
    def go(v):
        if v==t: return True
        for i,(a,b) in enumerate(g):
            if i in used: continue
            for p,q in {(a,b),(b,a)}:
                if p==v:
                    used[i]=(p-1,q+1)
                    if go(q+1): return True
                    del used[i]
        return False
    assert go(s); return sorted((tuple(sorted(used.get(i,e))) for i,e in enumerate(g)),key=sum)
L=lambda g: sum(b-a for a,b in g)
def nested(g): return any(a<c and d<b for a,b in g for c,d in g)
def blocks(n,y): return members(-1,n,{v:1 if v<0 else 3 if v==y else 2 for v in range(-1,n)},n-1+y,-1)
def level(m,x,y): return members(0,m,{v:2+(v==x)+(v==y) for v in range(m)},m-1+y,x)
def optimum(gen):
    F=defaultdict(lambda:[-1,[]])
    for g in gen:
        f=F[tuple(map(sum,g))]; l=L(g)
        if l>f[0]: f[0]=l; f[1]=[]
        if l==f[0]: f[1].append(g)
    return F
def brute():
    print('blocks, from the definitions')
    for n in range(3,10):
        fib=mx=miss=uniq=0
        for y in range(n-1):
            for T,(l,G) in optimum(blocks(n,y)).items():
                r=[trail(g,-1,y+1) and trail(g,0,y+1) for g in G]; assert any(r); fib+=1; mx+=len(G); miss+=r.count(False); uniq+=len(G)==1
                assert (len(G)==1)==(not nested(G[0])) and (len(G)==1 or all(map(nested,G)))
        print('  n=%d fibres %d maximizers %d missing a side %d, unique %d (exactly the nonnesting ones)'%(n,fib,mx,miss,uniq))
    print('levels (m,x,y), x+y<=m-1, from the definitions')
    for m in range(3,10):
        fib=mx=miss=0
        for x in range(m):
            for y in range(x+1,m-x):
                for T,(l,G) in optimum(level(m,x,y)).items():
                    r=[trail(g,x,y+1) for g in G]; assert any(r); fib+=1; mx+=len(G); miss+=r.count(False)
        print('  m=%d fibres %d maximizers %d without the trail %d'%(m,fib,mx,miss))
def run(tmp,src,*args):
    exe=os.path.join(tmp,src[:-4])
    if not os.path.exists(exe): subprocess.run(['g++','-O3','-std=c++17','-I',here,os.path.join(here,src),'-o',exe],check=True)
    out=subprocess.run([exe,*map(str,args)],capture_output=True,text=True,check=True).stdout; print(out,end=''); assert '***' not in out and 'MISSING SIDE' not in out and 'undecided 1' not in out
def parse(s): return [tuple(map(int,e.split(','))) for e in s.split()]
def examples():
    import biglevels as B
    # a maximizer of a block fibre that misses side 1, beside good ones
    bad=parse('0,1 -1,3 1,2 0,4 2,4 3,5 4,5'); G=optimum(blocks(6,4))[tuple(map(sum,bad))]; print('block n=6 y=4: maximum',G[0],'maximizers',len(G[1]),'bad one',bad)
    assert tuple(bad) in G[1] and not trail(bad,-1,5) and trail(bad,0,5) and sum(trail(g,-1,5) and trail(g,0,5) for g in G[1])==len(G[1])-1
    # an uncut level whose maximizers do not all have the trail
    for m,x,y,T in ((15,1,13,[1,3,4,6,8,12,13,14,15,16,17,18,22,24,25,26]),(16,3,14,[4,5,6,7,8,9,10,12,17,18,19,20,21,22,23,27,29])):
        st,l,G=B.solve(m,x,y,T,10**6,random.Random(1)); r=[trail(g,x,y+1) for g in G]; assert min(B.slacks(T,m,x,y)[:-1])>0
        print('uncut level',(m,x,y),'maximum',l,'maximizers',len(G),'without the trail',r.count(False),':',[sorted(g,key=sum) for g,z in zip(G,r) if not z][0])
    # the trapped fibre of agents/surplus: walk out by maximizer + flip
    T=[3,5,7,8,9,10,11,13,14,16,17,18,19,21,23]; x,y=2,10
    while x>=0:
        st,l,G=B.solve(14,x,y,T,10**6,random.Random(1)); r=[trail(g,x,y+1) for g in G]; g=G[r.index(True)]; h=flip(g,x,y+1); x,y=x-1,y+1
        d=defaultdict(int)
        for a,b in h: d[a]+=1; d[b]+=1
        assert sorted(map(sum,h))==T and d=={v:c for v,c in ((v,(2 if 0<=v<14 else 0)+(v==x)+(v==y)) for v in range(-1,15)) if c}
        print('trapped fibre: level',(x+1,y-1),'maximum',l,'maximizers',len(G),'with the trail',r.count(True),'-> level',(x,y))
if __name__=='__main__':
    brute()
    with tempfile.TemporaryDirectory() as tmp:
        run(tmp,'fibres.cpp',3,12); run(tmp,'sweep.cpp',14); run(tmp,'levels.cpp',10,13,'all'); run(tmp,'nonnest.cpp','all',3,17); run(tmp,'nonnest_levels.cpp',6,17)
    examples()
    subprocess.run([sys.executable,os.path.join(here,'biglevels.py'),'20','60','25','7'],check=True)
    subprocess.run([sys.executable,os.path.join(here,'big.py'),'mix','20','60','15','7'],check=True)
    print('replay finished')
