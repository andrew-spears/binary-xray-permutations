# Rule: B = first stone of each hill (stone 1, and every positive letter whose previous nonzero letter is negative).
import itertools, sys
from marked import tau, words, scores
def hillstarts(w):
    B=[0]; last=w[0]
    for k in range(1,len(w)):
        if w[k]>0 and last<0: B.append(k)
        if w[k]!=0: last=w[k]
    return tuple(B)
if __name__=="__main__":
 for n in range(4,int(sys.argv[1])+1):
      st={}; ex=[]
      for w in words(n):
          cls="[-2,2]" if max(w)<=2 and min(w)>=-2 else "other"
          B=hillstarts(w); ok=tau(scores(w),B)
          st[(cls,len(B),ok)]=st.get((cls,len(B),ok),0)+1
          if cls=="[-2,2]" and not ok and len(ex)<5: ex.append(w)
      print("n",n,{str(k):v for k,v in sorted(st.items())},"[-2,2] failures:",ex,flush=True)
