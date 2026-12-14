# Problem 1 checks: F4 weights vs tie-restricted tournaments.
import itertools, sys
def valid_words(n):
    out=[]
    def rec(w,s):
        if len(w)==n:
            if s==0: out.append(tuple(w))
            return
        lo = 0 if not w else w[-1]-1
        for e in range(lo-0 if w else 0, 2*n):
            if s+e<0: continue
            if s+e> (n-len(w)-1)*(n): break
            rec(w+[e],s+e)
    # letters e_{k+1} >= e_k - 1, first >=0, prefix sums >=0
    def rec2(w,s):
        k=len(w)
        if k==n:
            if s==0: out.append(tuple(w))
            return
        lo = 0 if k==0 else w[-1]-1
        lo=max(lo,-s)
        for e in range(lo, n):
            rec2(w+[e],s+e)
    rec2([],0); return out
def targets(w): return [e+2*(k+1) for k,e in enumerate(w)]
def solutions(b):
    n=len(b); res=[]
    def rec(k,rows,cols,assign):
        if k==n: res.append(tuple(assign)); return
        for r in range(1,n+1):
            if r in rows: continue
            c=b[k]-r
            if 1<=c<=n and c not in cols:
                rows.add(r); cols.add(c); assign.append(r); rec(k+1,rows,cols,assign); assign.pop(); rows.discard(r); cols.discard(c)
    rec(0,set(),set(),[]); return res
def Fnonzero(sols,c):
    N=[0,0,0]
    for rows in sols: N[sum(ci*(r-1) for ci,r in zip(c,rows))%3]+=1
    return not (N[0]%2==N[1]%2==N[2]%2), N
def tau(t,c):
    n=len(t); pairs=list(itertools.combinations(range(n),2)); cnt=0
    def rec(i,sc):
        nonlocal cnt
        if i==len(pairs):
            if sc==list(t): cnt+=1
            return
        a,b=pairs[i]
        opts=[(2,0),(0,2)]+([(1,1)] if c[a]!=c[b] else [])
        for x,y in opts:
            if sc[a]+x<=t[a] and sc[b]+y<=t[b]:
                sc[a]+=x; sc[b]+=y; rec(i+1,sc); sc[a]-=x; sc[b]-=y
    rec(0,[0]*n); return cnt
if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="tau":   # Theorem 1 check: F(u)!=0 iff tau odd
        for n in range(2,int(sys.argv[2])+1):
            bad=0;tot=0
            for w in valid_words(n):
                b=targets(w); t=[x-2 for x in b]; S=solutions(b)
                for c in itertools.product(range(3),repeat=n):
                    nz,_=Fnonzero(S,c); tt=tau(t,c); tot+=1
                    if nz!=(tt%2==1): bad+=1
            print("n",n,"checked",tot,"mismatch",bad)
    if mode=="ex":
        w=tuple(map(int,sys.argv[2:])); b=targets(w); t=[x-2 for x in b]; S=solutions(b)
        print("word",w,"targets",b,"scores",t,"solutions(rows by stone)",S)
        for c in itertools.product(range(3),repeat=len(w)):
            nz,N=Fnonzero(S,c); print(c,"N=",N,"tau count",tau(t,c),"F!=0" if nz else "")
    if mode=="stats":
        for n in range(3,int(sys.argv[2])+1):
            W=[w for w in valid_words(n) if all(sum(w[:k]) >0 for k in range(1,n))]
            two=0; rules={"k mod 3":0,"t mod 3":0,"b mod 3":0}; minfrac=1; worst=None; one=0
            for w in W:
                b=targets(w); t=[x-2 for x in b]; S=solutions(b)
                good=[c for c in itertools.product(range(3),repeat=n) if Fnonzero(S,c)[0]]
                if any(all(x<2 for x in c) for c in good): two+=1
                if tuple(k%3 for k in range(n)) in good: rules["k mod 3"]+=1
                if tuple(x%3 for x in t) in good: rules["t mod 3"]+=1
                f=len(good)/3**n
                if f<minfrac: minfrac=f; worst=(w,len(good))
            print("n",n,"words(no tight cut)",len(W),"two colours suffice",two,rules,"min fraction good",round(minfrac,4),worst)
