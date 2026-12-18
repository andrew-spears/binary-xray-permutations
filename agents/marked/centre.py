import itertools, sys
from p1c import sols
for n in range(3,int(sys.argv[1])+1):
    D=[d for d in range(-(n//2),n//2+1) if n%2 or d!=0]
    b=[d+n+1 for d in D]; w=tuple(x-2*(k+1) for k,x in enumerate(b))
    S=sols(b); best=None
    for size in range(1,n):
        for B in itertools.combinations(range(n),size):
            N=[0,0,0]
            for rows in S: N[sum(rows[k]-1 for k in B)%3]+=1
            if not (N[0]%2==N[1]%2==N[2]%2): best=(size,tuple(x+1 for x in B)); break
        if best: break
    print(n,w,"solutions",len(S),"least |B| and a B (stones 1-based)",best,flush=True)
