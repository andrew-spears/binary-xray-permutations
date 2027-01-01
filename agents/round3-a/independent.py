# own test of the A3 theorem: non-nested sorted lists, distinct edges, degrees>=2 (ends >=1). brute trail search.
import sys, random, itertools
sys.setrecursionlimit(10000)
def trail(E,s,t):
    used=[False]*len(E);adj={}
    for i,(a,b) in enumerate(E):
        adj.setdefault(a,[]).append((b+1,i))
        if a!=b: adj.setdefault(b,[]).append((a+1,i))
    budget=[2000000]
    def go(v):
        if v==t:return True
        budget[0]-=1
        if budget[0]<0: raise TimeoutError
        for w,i in adj.get(v,()):
            if not used[i]:
                used[i]=True
                if go(w):return True
                used[i]=False
        return False
    return go(s)
def lists(m,N):
    # all nondecreasing a's and b's, a<=b, distinct edges
    def rec(E):
        if len(E)==N: yield tuple(E);return
        a0,b0=E[-1] if E else (0,0)
        for a in range(a0,m):
            for b in range(max(a,b0),m):
                if E and (a,b)==(a0,b0):continue
                E.append((a,b));yield from rec(E);E.pop()
    yield from rec([])
tot=fail=L=0
for m in range(2,8):
    for N in range(m-1,m+3):
        if m>=7 and N>m+1: continue
        for E in lists(m,N):
            d=[0]*m
            for a,b in E:d[a]+=1;d[b]+=1
            if min(d[1:-1],default=2)<2 or d[0]<1 or d[-1]<1:continue
            L+=1
            low=[0]*m;up=[0]*m
            for a,b in E:low[a]+=1;up[b]+=1
            for s in range(m):
                if max(low[s],up[s])>=2:
                    for t in range(s+1,m+1):
                        tot+=1;fail+=not trail(E,s,t)
                    for q in range(0,s+1):           # reflected: t-1=s, start q<t
                        tot+=1;fail+=not trail(E,q,s+1)
    print('m',m,'lists',L,'trails',tot,'missing',fail,flush=True)
