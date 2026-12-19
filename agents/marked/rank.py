import itertools, sys
from marked import tau, words, scores
def rank2(rows):
    rows=[int("".join(map(str,r)),2) for r in rows]; r=0
    for bit in reversed(range(64)):
        piv=next((i for i in range(r,len(rows)) if rows[i]>>bit&1),None)
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i]>>bit&1: rows[i]^=rows[r]
        r+=1
    return r
if __name__=="__main__":
 for n in range(4,int(sys.argv[1])+1):
      hist={}
      for w in words(n):
          t=scores(w); T=[[0]*n for _ in range(n)]
          for p,q in itertools.combinations(range(n),2):
              T[p][q]=T[q][p]=tau(t,(p,q))
          r=rank2(T); hist[r]=hist.get(r,0)+1
      print("n",n,"rank of pair matrix over F2:",dict(sorted(hist.items())),flush=True)
