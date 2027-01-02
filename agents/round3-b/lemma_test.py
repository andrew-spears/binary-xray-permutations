"""Exact integer test of the steps of PROOF.md on every small fibre (random block-monotone prices).
usage: lemma_test.py m0 m1 samples_per_fibre"""
import random,sys
from prices_lib import *
rng=random.Random(11);m0,m1,rep=map(int,sys.argv[1:4])
for m in range(m0,m1+1):
    n=steps=0;kinds=[0,0,0]
    for x in range(1,m-1):
        for y in range(x+1,min(m-1,m-x)):
            for T in fibres(m,x,y):
                ps=partitions(m,x,y,T)
                for _ in range(rep):
                    bl=rng.choice(ps);I=inst(m,x,y,T,bl);wI,wO,labs=I
                    assert [q-p for p,q in zip(wI,wO)]==[(i==x-1)-(i==y) for i in range(m-1)]
                    R=rng.choice([1,2,4,8]);a=[];b=[]
                    for l,r in bl:
                        a+=sorted(rng.randint(0,R) for _ in range(l,r));b+=sorted(rng.randint(0,R) for _ in range(l,r))
                    v=J(I,a,b);assert v>=0;n+=1
                    a,b=fold(a,b,a[y]-b[y]);w=J(I,a,b);assert w<=v;v=w
                    while True:                       # walk to constant theta, never increasing J
                        th=[p-q for p,q in zip(a,b)];top=max(th);Y={i for i in range(m-1) if th[i]==top}
                        assert y in Y
                        for l,r in bl:
                            assert a[l:r]==sorted(a[l:r]) and b[l:r]==sorted(b[l:r])
                        if len(Y)==m-1:break
                        # double the scale so that half steps are integral, then move by 1
                        D=[0,0,0];D[0]+=sum(wI[i] for i in Y);D[1]-=sum(wO[i] for i in Y);D[2]=D[0]+D[1]
                        allone=False
                        for ar in labs:
                            yy=profile(ar,[i in Y for i in range(m-1)]);O=optima(ar,a,b)[1]
                            nn=[yy[k]-yy[h] for k,h in O];assert min(nn)>=0
                            if min(nn)>=1:allone=True
                            else:assert max(yy[h] for k,h in O)<=min(yy[k] for k,h in O)
                            D[0]+=max(-yy[k] for k,h in O);D[1]+=max(yy[h] for k,h in O);D[2]+=max(-c for c in nn)
                        assert D[2]<=0 if allone else min(D[0],D[1])<=0
                        g=min(k for k in range(3) if D[k]<=0);kinds[g]+=1;steps+=1
                        # scale by 4 and take a step of 1 (gap of theta is then >=4); J is checked exactly
                        a=[4*p for p in a];b=[4*p for p in b];v*=4
                        if g!=1:a=[p-(i in Y) for i,p in enumerate(a)]
                        if g!=0:b=[p+(i in Y) for i,p in enumerate(b)]
                        w=J(I,a,b)
                        assert w<=v,(m,x,y,T,bl,g,w,v)
                        v=w
                        if max(map(abs,a+b))>10**6:break
    print(f'm={m}: {n} price pairs, {steps} descent steps (alpha down {kinds[0]}, beta up {kinds[1]}, both {kinds[2]}): ok',flush=True)
