import json
D=json.load(open('data.json'))
COL=['#2b8a3e','#7048e8','#a0661c','#0c8599']
CH='#c2255c'
def P(r,c): return f"({r},{c})"
def tagged(d):  # {str:tag} -> {int:tag} on-board only filter later
    return {int(k):v for k,v in d.items()}
def frees(rows,cols,n):
    R={x:t for x,t in tagged(rows).items() if 1<=x<=n}
    C={x:t for x,t in tagged(cols).items() if 1<=x<=n}
    return R,C
def room(R,C):
    out={}
    for tg in 'LH':
        out[tg]=sum(x for x,t in R.items() if t==tg)+sum(x for x,t in C.items() if t==tg)
    return out
def names(R,C,tg):
    rs=sorted(x for x,t in R.items() if t==tg); cs=sorted(x for x,t in C.items() if t==tg)
    return rs,cs
def lst(xs): return ', '.join(map(str,xs)) if xs else 'none'

def build(ex, key, cap):
    n=ex['n']; F=[]
    needL=sum(ex['place_low']); needH=sum(ex['place_high'])
    def frame(stones, R, C, chip, caption, **kw):
        f=dict(stones=stones, rows={str(k):v for k,v in R.items()}, cols={str(k):v for k,v in C.items()},
               chip=chip, caption=caption)
        rm=room(R,C) if R is not None else None
        if kw.pop('showroom',True) and R:
            f['room']=dict(L=[rm['L'],needL],H=[rm['H'],needH])
        f.update(kw); F.append(f)
    st=lambda L,cls='': [dict(t=s['t'],r=s['r'],c=s['c'],cls=cls) for s in L]
    # frame: u solution
    frame(st(ex['u_sol']), {}, {}, 'start', cap['u'], showroom=False)
    R,C=frees(ex['start_rows'],ex['start_cols'],n)
    lifted=ex['lift_low']+ex['lift_high']
    core0=ex['moves'][0]['core']
    frame(st(core0)+[dict(t=s['t'],r=s['r'],c=s['c'],cls='ghost') for s in lifted], R, C, 'lift', cap['lift'], depth=ex['start_depth'], sums=True)
    for i,m in enumerate(ex['moves']):
        k=m['k']; chip=f'm{i+1}'
        R,C=frees(m['free_rows'],m['free_cols'],n)
        # options frame
        chains=[]; ci=0
        for c in m['chains']:
            col=CH if c['chosen'] else COL[ci%len(COL)]
            if not c['chosen']: ci+=1
            startcol=c['src'][1]-k; endrow=c['dst'][1]
            chains.append(dict(col=col, chosen=c['chosen'], start=startcol, end=endrow, ids=[s['t'] for s in c['stones']]))
        stones=[]
        cid={}
        for j,c in enumerate(chains):
            for idx,t in enumerate(c['ids']): cid[t]=(j,idx+1)
        for s in m['core']:
            d=dict(t=s['t'],r=s['r'],c=s['c'],cls='')
            if s['t'] in cid:
                j,idx=cid[s['t']]; d['ring']=chains[j]['col']; d['idx']=idx
            stones.append(d)
        plugs=[]
        for c in chains:
            plugs.append(dict(kind='col',x=c['start'],col=c['col'],lab='start'))
            plugs.append(dict(kind='row',x=c['end'],col=c['col'],lab='end'))
        frame(stones,R,C,chip,cap[f'm{i+1}opt'],k=k,plugs=plugs,depth=m['depth'],sums=False)
        # walk the chosen chain
        ch=[c for c in m['chains'] if c['chosen']][0]
        pos={s['t']:(s['r'],s['c']) for s in m['core']}
        moved=[]
        path=ch['stones']
        startcol=ch['src'][1]-k
        for j,s in enumerate(path):
            pos[s['t']]=tuple(s['to'])
            moved.append(s['t'])
            nxt=path[j+1]['t'] if j+1<len(path) else None
            stones=[]
            for t,(r,c) in pos.items():
                d=dict(t=t,r=r,c=c,cls='')
                if t in moved: d['fill']=CH
                if t==nxt: d['bump']=True
                stones.append(d)
            arrows=[dict(a=[pp['r'],pp['c']],b=pp['to'],col=CH) for pp in path[:j+1]]
            old=[dict(t=pp['t'],r=pp['r'],c=pp['c'],cls='old') for pp in path[:j+1]]
            fr,tc=s['to']
            prevcol = startcol if j==0 else path[j-1]['c']
            prevwho = f"free column {startcol}" if j==0 else f"column {prevcol}, which stone {path[j-1]['t']} just left"
            if nxt is not None:
                capj=(f"Stone <b>{s['t']}</b> at {P(s['r'],s['c'])} jumps to its mirror image {P(fr,tc)}. "
                      f"It lands in {prevwho}. Row {fr} already holds stone <b>{nxt}</b>, so {nxt} is bumped.")
            else:
                capj=(f"Stone <b>{s['t']}</b> at {P(s['r'],s['c'])} jumps to its mirror image {P(fr,tc)}. "
                      f"It lands in {prevwho}. Row {fr} was free, so the chain stops here.")
            if (key,i,j) in cap.get('walk',{}): capj=cap['walk'][(key,i,j)]
            frame(stones+old,R,C,chip,capj,k=k,arrows=arrows,showroom=False,sums=False,
                  plugs=[dict(kind='col',x=startcol,col=CH,lab='start'),dict(kind='row',x=ch['dst'][1],col=CH,lab='end')])
        # after chain (mid state)
        R2,C2=frees(m['mid_rows'],m['mid_cols'],n)
        mid=[dict(t=s['t'],r=s['r'],c=s['c'],cls='') for s in m['mid']]
        for d in mid:
            if d['t'] in moved: d['fill']=CH
        frame(mid,R2,C2,chip,cap[f'm{i+1}done'],k=None,sums=(m['z']==0),**({'depth':m['depth_after']} if m['z']==0 else {}))
        if m['z']!=0:
            dr=-m['z']; dc=m['z']
            arrows=[dict(a=[s['r'],s['c']],b=[s['r']+dr,s['c']+dc],col='#555') for s in m['mid']]
            frame(mid,R2,C2,chip,cap[f'm{i+1}slide'],arrows=arrows,showroom=False,sums=False)
            R3,C3=frees(ex['moves'][i+1]['free_rows'],ex['moves'][i+1]['free_cols'],n) if i+1<len(ex['moves']) else frees(ex['final_rows'],ex['final_cols'],n)
            frame(st(m['after']),R3,C3,chip,cap[f'm{i+1}slid'],sums=True,
                  depth=m['depth_after'])
    R,C=frees(ex['final_rows'],ex['final_cols'],n)
    fill=[dict(t=s['t'],r=s['r'],c=s['c'],cls='new') for s in ex['fill_low']+ex['fill_high']]
    frame(st(ex['final_core'])+fill,{},{},'fill',cap['fill'],showroom=False,depth=0)
    return F
