# check: two-colour parity = parity of #cross matrices M (B x B^c -> {0,1,2} points to B-player) with residual scores
# of B = 2*{0..b-1} and of B^c = 2*{0..n-b-1} as sets.
import itertools
from p1 import valid_words, targets, solutions, Fnonzero
def mcount(t,B):
    n=len(t); A=[k for k in range(n) if k not in B]; cnt=0
    for M in itertools.product(range(3),repeat=len(B)*len(A)):
        rB=[t[p]-sum(M[i*len(A)+j] for j in range(len(A))) for i,p in enumerate(B)]
        rA=[t[q]-sum(2-M[i*len(A)+j] for i in range(len(B))) for j,q in enumerate(A)]
        if sorted(rB)==list(range(0,2*len(B),2)) and sorted(rA)==list(range(0,2*len(A),2)): cnt+=1
    return cnt
bad=tot=0
for n in range(2,7):
    for w in valid_words(n):
        b=targets(w); t=[x-2 for x in b]; S=solutions(b)
        for size in range(0,n+1):
            for B in itertools.combinations(range(n),size):
                c=[1 if k in B else 0 for k in range(n)]
                tot+=1; bad+= (Fnonzero(S,c)[0] != (mcount(t,B)%2==1))
print("checked",tot,"mismatch",bad)
