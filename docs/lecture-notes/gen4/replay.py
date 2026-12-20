import sys, pickle, random
from itertools import accumulate
sys.path.insert(0,'../../../agents/bothends')
sys.path.insert(0,'../../../agents/lift')
from check import placements, ports, select, turn
T=pickle.load(open('./tables.pkl','rb'))

def valid(w):
    h=list(accumulate(w)); return h[-1]==0 and min(h)>=0 and all(w[i+1]>=w[i]-1 for i in range(len(w)-1))

def rand_solution(sums, rng, tries=200):
    """random permutation (0-indexed) with given multiset of sums (distinct)."""
    n=len(sums); S=set(sums)
    order=sorted(sums)
    for _ in range(tries):
        usedr=[False]*n; usedc=[False]*n; cells=[]
        def bt(i):
            if i==n: return True
            s=order[i]; opts=[r for r in range(max(0,s-n+1),min(n-1,s)+1) if not usedr[r] and not usedc[s-r]]
            rng.shuffle(opts)
            for r in opts:
                usedr[r]=usedc[s-r]=True; cells.append((r,s-r))
                if bt(i+1): return True
                usedr[r]=usedc[s-r]=False; cells.pop()
            return False
        if bt(0): return cells
    return None

def transfer_log(edges, a, b):
    """edges: physical cells (0-idx) solving u. Returns list of steps and final board. Assumes a>=b (no reflection)."""
    last=len(edges)-1
    refl=lambda cells:[(last-x,last-y) for x,y in cells]
    assert not a<b
    by_sum={sum(e):e for e in edges}
    lo=[by_sum.pop(s) for s in (a[0]-3,)+a[1:]]
    hi_phys=[by_sum.pop(2*last-s) for s in (b[0]-3,)+b[1:]]
    hi=refl(hi_phys)
    state=tuple(map(frozenset,zip(*lo)))+tuple(map(frozenset,zip(*hi)))
    core=list(by_sum.values())
    wins=T[a,b]
    steps=[]
    site=lambda tag,x: last-x if tag else x
    while True:
        k,depth=wins[state]
        if k is None: break
        sources,sinks=ports(state,k)
        arcs={x:y+k for x,y in core}
        rowof={x:(x,y) for x,y in core}
        chains=[]
        for src in sources:
            x=site(*src); path=[]
            while x in arcs:
                path.append(rowof[x]); x=arcs[x]
            dst,=[p for p in sinks if site(*p)==x]
            tgt=turn(state,k,src,dst)
            ok = tgt in wins and wins[tgt][1]<depth
            chains.append(dict(src=src,dst=dst,path=path,ok=ok,tdepth=wins.get(tgt,(None,None))[1]))
        pick=next(c for c in chains if c['ok'])
        z=pick['dst'][0]-pick['src'][0]
        pathset=set(pick['path'])
        new=[(c+k-z,r-k+z) if (r,c) in pathset else (r-z,c+z) for r,c in core]
        steps.append(dict(core=list(core),k=k,depth=depth,chains=chains,pick=pick,z=z,state=state,newcore=new))
        core=new
        state=turn(state,k,pick['src'],pick['dst'])
    fa=placements(a)[state[:2]]; fb=refl(placements(b)[state[2:]])
    return dict(lo=lo,hi=hi_phys,steps=steps,core=core,fill_lo=list(fa),fill_hi=list(fb),last=last)

def sums_of(w): return [2*i+e for i,e in enumerate(w)]

def setup(w):
    n=len(w); h=list(accumulate(w)); s=min(h[:-1]); assert s>=3
    u=(w[0]-3,)+tuple(w[1:-1])+(w[-1]+3,)
    p=tuple(2*i+w[i] for i in range(4)); q=tuple(2*i-w[-1-i] for i in range(4))
    a,b=select(p,q)
    return u,a,b
