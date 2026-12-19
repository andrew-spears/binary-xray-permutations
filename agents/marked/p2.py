# Problem 2: odd n, L = D ∩ (0,∞), pair {1..n}\{f} with differences L.
import itertools, sys
def landauL(L,n):
    Ls=sorted(L,reverse=True)
    return all(sum(Ls[:K])<=K*(n-K) for K in range(1,len(Ls)+1))
def landauD(D,n):
    D=sorted(D); s=[d+n-i-1 for i,d in enumerate(D)]  # s_i = d_i + n - i (1-based i)
    return all(sum(s[:k])>=k*(k-1)//2 for k in range(1,n+1)) and sum(s)==n*(n-1)//2
def pairings(points,L):
    # count pairings of the set `points` using each difference in L once
    points=sorted(points)
    if not points: return 1
    a=points[0]; tot=0
    for l in L:
        if a+l in points:
            rest=[p for p in points if p!=a and p!=a+l]; L2=list(L); L2.remove(l)
            tot+=pairings(rest,L2)
    return tot
if __name__=="__main__":
    for n in range(3,int(sys.argv[1])+1,2):
        m=(n-1)//2; cnt=0; bad=0; mism=0; rules={"f=n":0,"f=1":0,"f=(n+1)/2":0,"f in {1,n}":0}; ex=[]
        for L in itertools.combinations(range(1,n),m):
            D=[0]+list(L)+[-x for x in L]
            if landauL(L,n)!=landauD(D,n): mism+=1
            if not landauL(L,n): continue
            cnt+=1
            F=[f for f in range(1,n+1) if pairings([p for p in range(1,n+1) if p!=f],list(L))]
            if not F: bad+=1
            if n in F: rules["f=n"]+=1
            if 1 in F: rules["f=1"]+=1
            if (n+1)//2 in F: rules["f=(n+1)/2"]+=1
            if 1 in F or n in F: rules["f in {1,n}"]+=1
            if n<=7: ex.append((L,F))
        print("n",n,"valid L",cnt,"no pairing",bad,"L-condition != Landau",mism,rules)
        for L,F in ex: print("   L",L,"working f",F)
