# dim-weight share of the central patterns C(s) (pairs of partitions, a(λ)+a(μ) = s mod 2, a = 2-core charge)
from math import comb, factorial
from functools import lru_cache
def parts(n,m=None):
    if n==0: yield (); return
    m=m or n
    for p in range(min(n,m),0,-1):
        for q in parts(n-p,p): yield (p,)+q
def f(l):
    n=sum(l); c=[sum(1 for a in l if a>j) for j in range(l[0] if l else 0)]; h=1
    for i,r in enumerate(l):
        for j in range(r): h*=(r-j-1)+(c[j]-i-1)+1
    return factorial(n)//h
def charge(l):
    D=len(l)+6+(len(l)%2); S={(l[i] if i<len(l) else 0)-(i+1) for i in range(D)}
    return sum(1 for x in S if x>=0 and x%2==0)-sum(1 for x in range(-D,0) if x%2==0 and x not in S)
import sys
if __name__!="__main__": sys.argv=[sys.argv[0],"0"]
P={}; 
for s in range(0,int(sys.argv[1])+1):
    P[s]=[(l,f(l),charge(l)) for l in parts(s)]
for s in range(1,int(sys.argv[1])+1):
    tot=cen=0
    for i in range(s+1):
        for la,fa,ca in P[i]:
            for mu,fm,cm in P[s-i]:
                d=comb(s,i)*fa*fm; tot+=d
                if ca+cm==s%2: cen+=d
    print(s, round(cen/tot,4))
