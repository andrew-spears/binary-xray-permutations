import json, random, sys
from itertools import permutations, accumulate
from replay import *
from check import translate

def tags_of(state, last):
    """free on-board lines with tag: returns rows {x1:'L'/'H'}, cols."""
    A,B,C,D=state
    rows={}; cols={}
    for x in range(-3,last+4):
        lowr=(x<0)!=(x in A); highr=((last-x)<0)!=((last-x) in C)
        lowc=(x<0)!=(x in B); highc=((last-x)<0)!=((last-x) in D)
        if lowr: rows[x]='L'
        if highr: rows[x]=rows.get(x,'')+'H'
        if lowc: cols[x]='L'
        if highc: cols[x]=cols.get(x,'')+'H'
    return rows, cols

def pre_translate(state,k,src,dst):
    out=[]
    for end,(a,b) in enumerate((state[:2],state[2:])):
        sign=1 if end==0 else -1
        for tag,x in (src,dst):
            if tag==end:
                a=a^{x}; b=b^{x-sign*k}
        out+=[a,b]
    return tuple(out)

def build(w, seed, last_override=None):
    n=len(w); last=n-1
    u,a,b=setup(w); assert not a<b
    e=rand_solution(sums_of(u),random.Random(seed))
    r=transfer_log(e,a,b)
    wins=T[a,b]
    site=lambda tag,x: last-x if tag else x
    # stone ids by target in u (unique)
    stones0=sorted(e,key=sum)
    tid={}
    out=dict(n=n,word=list(w),word_u=list(u),targets=[t+2 for t in sums_of(w)],targets_u=[t+2 for t in sums_of(u)],
             u_sol=[dict(t=r_+c_+2,r=r_+1,c=c_+1) for r_,c_ in stones0],
             lift_low=[dict(t=x+y+2,r=x+1,c=y+1) for x,y in r['lo']], lift_high=[dict(t=x+y+2,r=x+1,c=y+1) for x,y in r['hi']],
             place_low=[s+2 for s in a], place_high=[2*last-s+2 for s in b], moves=[])
    state=r['steps'][0]['state'] if r['steps'] else None
    for s in r['steps']:
        k=s['k']; st=s['state']
        rows,cols=tags_of(st,last)
        sources,sinks=ports(st,k)
        chains=[]
        for c in s['chains']:
            chains.append(dict(src=[c['src'][0], site(*c['src'])+1], dst=[c['dst'][0], site(*c['dst'])+1],
                               stones=[dict(t=x+y+2,r=x+1,c=y+1,to=[y+k+1,x-k+1]) for x,y in c['path']],
                               chosen=(c is s['pick']), wins=c['ok']))
        # all pairings analysis
        pair=[]
        srcs=sources; snks=sinks
        for perm in permutations(range(len(snks))):
            opts=[]
            for i,j in enumerate(perm):
                tgt=turn(st,k,srcs[i],snks[j]); d=wins.get(tgt,(None,None))[1]
                opts.append(dict(s=i,e=j,depth=d))
            pair.append(opts)
        pre=pre_translate(st,k,s['pick']['src'],s['pick']['dst'])
        prow,pcol=tags_of(pre,last)
        mid=[]
        ps=set(s['pick']['path'])
        for x,y in s['core']:
            mid.append((y+k,x-k) if (x,y) in ps else (x,y))
        out['moves'].append(dict(k=k,z=s['z'],depth=s['depth'],
             depth_after=wins[turn(st,k,s['pick']['src'],s['pick']['dst'])][1],
             core=[dict(t=x+y+2,r=x+1,c=y+1) for x,y in s['core']],
             mid=[dict(t=x+y+2,r=x+1,c=y+1) for x,y in mid],
             after=[dict(t=x+y+2,r=x+1,c=y+1) for x,y in s['newcore']],
             free_rows={str(x+1):v for x,v in rows.items()}, free_cols={str(x+1):v for x,v in cols.items()},
             mid_rows={str(x+1):v for x,v in prow.items()}, mid_cols={str(x+1):v for x,v in pcol.items()},
             sources=[[t,site(t,x)+1] for t,x in sources], sinks=[[t,site(t,x)+1] for t,x in sinks],
             chains=chains, pairings=pair))
    # final
    fstate=None
    out['final_core']=[dict(t=x+y+2,r=x+1,c=y+1) for x,y in r['core']]
    out['fill_low']=[dict(t=x+y+2,r=x+1,c=y+1) for x,y in r['fill_lo']]
    out['fill_high']=[dict(t=x+y+2,r=x+1,c=y+1) for x,y in r['fill_hi']]
    # final free tags
    # recompute final state by replaying turn
    stt=r['steps'][0]['state']
    for s in r['steps']:
        stt=turn(stt,s['k'],s['pick']['src'],s['pick']['dst'])
    fr,fc=tags_of(stt,last)
    out['final_rows']={str(x+1):v for x,v in fr.items()}; out['final_cols']={str(x+1):v for x,v in fc.items()}
    s0=r['steps'][0]['state']; r0,c0=tags_of(s0,last)
    out['start_rows']={str(x+1):v for x,v in r0.items()}; out['start_cols']={str(x+1):v for x,v in c0.items()}
    out['start_depth']=r['steps'][0]['depth']
    # sanity: final solution
    allc=r['core']+r['fill_lo']+r['fill_hi']
    assert sorted(x for x,y in allc)==list(range(n)) and sorted(y for x,y in allc)==list(range(n))
    assert sorted(x+y for x,y in allc)==sorted(sums_of(w))
    return out

if __name__=='__main__':
    small=build((3,2,1,0,0,-1,-2,-3),36)
    big=build((4,3,4,4,4,3,2,1,1,0,-1,-2,-3,-4,-4,-4,-4,-4),650000)
    json.dump(dict(small=small,big=big),open('data.json','w'))
    for ex in (small,big):
        print('n',ex['n'],'targets',ex['targets'],'u',ex['targets_u'])
        print('lift',ex['lift_low'],ex['lift_high'],'place',ex['place_low'],ex['place_high'])
        print('start free rows',ex['start_rows'],'cols',ex['start_cols'],'depth',ex['start_depth'])
        for m in ex['moves']:
            print(' move k',m['k'],'z',m['z'],'depth',m['depth'],'->',m['depth_after'],'free rows',m['free_rows'],'cols',m['free_cols'])
            for c in m['chains']:
                print('   ', 'CHOSEN' if c['chosen'] else '      ', c['src'],'->',c['dst'],[(s['t'],(s['r'],s['c']),tuple(s['to'])) for s in c['stones']], c['wins'])
            print('   mid rows',m['mid_rows'],'cols',m['mid_cols'])
        print(' final rows',ex['final_rows'],'cols',ex['final_cols'],'fill',ex['fill_low'],ex['fill_high'])
