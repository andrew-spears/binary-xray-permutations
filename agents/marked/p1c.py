# |B| <= 2 test for larger n.
import itertools, sys
from p1 import valid_words, targets
def sols(b):
    n=len(b); out=[]; rows=[0]*n
    def rec(k,rm,cm):
        if k==n: out.append(tuple(rows)); return
        for r in range(1,n+1):
            if rm>>r&1: continue
            c=b[k]-r
            if 1<=c<=n and not cm>>c&1:
                rows[k]=r; rec(k+1,rm|1<<r,cm|1<<c)
    rec(0,0,0); return out
if __name__=="__main__":
    n=int(sys.argv[1]); W=[w for w in valid_words(n) if all(sum(w[:k])>0 for k in range(1,n))]
    fail=[]; hist={}
    for w in W:
        S=sols(targets(w)); best=None
        for size in (1,2):
            for B in itertools.combinations(range(n),size):
                N=[0,0,0]
                for rows in S: N[sum(rows[k]-1 for k in B)%3]+=1
                if not (N[0]%2==N[1]%2==N[2]%2): best=size; break
            if best: break
        hist[best]=hist.get(best,0)+1
        if not best: fail.append(w)
    print("n",n,"words",len(W),"hist",hist,"fail(|B|<=2)",len(fail),fail[:5],flush=True)
