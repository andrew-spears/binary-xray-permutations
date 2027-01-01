import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from collections import defaultdict
best=defaultdict(lambda:None);rows=[l.split() for l in open('miss17.txt') if l.startswith('MISS')]
for w in rows:   # lowest l that missed => attained maximum is that minus 2
    k=(int(w[1]),int(w[2]),int(w[3]),tuple(map(int,w[7:])));best[k]=min(best[k] or 10**9,int(w[4]))
gap=0;ex=[]
for (m,x,y,T),l in best.items():
    col=[(i,t-b,b) for i,t in enumerate(T) for b in range((t+1)//2,min(m-1,t)+1)]
    R=[];C=[]
    for c,(i,a,b) in enumerate(col):R+=[i,m+1+a,m+1+b];C+=[c]*3
    A=coo_matrix((np.ones(len(R)),(R,C)),shape=(2*m+1,len(col))).tocsr()
    d=[2]*m;d[x]+=1;d[y]+=1
    r=linprog([-(b-a) for _,a,b in col],A_eq=A,b_eq=[1]*(m+1)+d,bounds=(0,1),method='highs')
    if -r.fun>l-2+1e-6: gap+=1;ex.append((m,x,y,T,'integer max',l-2,'LP',round(-r.fun,4)))
print(len(best),'fibres missed; true LP gap in',gap);print(ex[:3])
