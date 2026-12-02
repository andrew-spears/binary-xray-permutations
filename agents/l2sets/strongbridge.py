# Covering form of BRIDGE: G(s2)^T ⊆ G(s1)·m. Run from agents/l2sets: python3 strongbridge.py (n ≤ 11; edit the two 11s for 13, 2 min).
import sys; sys.argv=["bridge.py","11"]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import bridge as b
import l1
tot=strong=0; ex=None
def rec(w,s,N):
    global tot,strong,ex
    n=len(w)
    if n and s==0:
        sp=b.split(w)
        if sp:
            x,m,y=sp; s1=sum(x); s2=s1+sum(m); R=b.push(s1,tuple(m)); T=b.conjG(s2)
            tot+=1
            if T<=R: strong+=1
            elif ex is None or len(w)<len(ex[0]): ex=(w,s1,s2,len(T-R),len(T))
    if n==N: return
    L=N-n-1
    for e in range(max((w[-1]-1) if w else -N,-s),2*N):
        if s+e+L*e-L*(L+1)//2>0: break
        rec(w+(e,),s+e,N)
rec((),0,11)
print("bridge words",tot,"strong form holds",strong,"smallest failure",ex)
