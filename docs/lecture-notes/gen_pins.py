def bars(e,pins,hills,u=0.32,w=0.55,extra_rows=True):
    n=len(e);out=[r"\begin{tikzpicture}"]
    hill={}
    for i,h in enumerate(hills):
        for k in h: hill[k]=i
    sig=0;S=[]
    for x in e: sig+=x;S.append(sig)
    for k in range(1,n+1):
        x=(k-1)*w; v=e[k-1]; col="hillA" if hill[k]%2==0 else "hillB"
        if k in pins: out.append(rf"\fill[black!8,rounded corners=1pt] ({x-0.04},{-2*u-0.25}) rectangle ({x+w-0.08+0.04},{2*u+0.4});\node[font=\tiny,pinc] at ({x+(w-0.08)/2},{2*u+0.25}) {{pin}};")
        if v==0: out.append(rf"\fill[{col}] ({x},-0.02) rectangle ({x+w-0.08},0.02);")
        else: out.append(rf"\fill[{col}] ({x},0) rectangle ({x+w-0.08},{v*u});")
    out.append(rf"\draw[black!40] (-0.1,0) -- ({n*w},0);")
    rows=[("stone",[str(k) for k in range(1,n+1)]),("letter",[str(x).replace('-','$-$') for x in e]),("slack",[str(s) for s in S])]
    for j,(lab,vals) in enumerate(rows):
        y=-2*u-0.55-j*0.38
        out.append(rf"\node[font=\tiny,anchor=east] at (-0.15,{y}) {{{lab}}};")
        for k,vv in enumerate(vals,1):
            out.append(rf"\node[font=\tiny] at ({(k-1)*w+(w-0.08)/2},{y}) {{{vv}}};")
    out.append(r"\end{tikzpicture}");return "\n".join(out)
def board(n,cells,pinned=(),pins=(),stair=(),cs=0.36,lab=True):
    o=[r"\begin{tikzpicture}"]
    for (r,c) in pinned:
        o.append(rf"\fill[black!8] (0,{(r-1)*cs}) rectangle ({n*cs},{r*cs}); \fill[black!8] ({(c-1)*cs},0) rectangle ({c*cs},{n*cs});")
    o.append(rf"\draw[step={cs},black!35] (0,0) grid ({n*cs},{n*cs});")
    for (r,c,t) in stair:
        o.append(rf"\draw[hillA,line width=0.8pt] ({(c-1)*cs+0.03},{(r-1)*cs+0.03}) rectangle ({c*cs-0.03},{r*cs-0.03}); \node[font=\tiny,hillA] at ({(c-0.5)*cs},{(r-0.5)*cs}) {{{t}}};")
    for k,(r,c) in cells.items():
        col="pinc" if k in pins else "black!45"
        o.append(rf"\fill[{col}] ({(c-0.5)*cs},{(r-0.5)*cs}) circle ({cs*0.4}); \node[font=\tiny,white] at ({(c-0.5)*cs},{(r-0.5)*cs}) {{{k}}};")
    if lab:
        o.append(rf"\node[font=\tiny] at (-0.2,{0.5*cs}) {{1}}; \node[font=\tiny] at ({0.5*cs},-0.2) {{1}};")
    o.append(r"\end{tikzpicture}");return "\n".join(o)
E3=(1,2,1,0,-1,-1,1,0,-1,-2); H3=[[1,2,3,4,5,6],[7,8,9,10]]
sol3={1:(2,1),2:(1,5),3:(3,4),4:(5,3),5:(7,2),6:(4,7),7:(6,9),8:(10,6),9:(9,8),10:(8,10)}
E4=(2,2,1,0,-1,-2,1,0,-1,-2)
sol4={1:(1,3),2:(2,4),3:(5,2),4:(7,1),5:(4,5),6:(3,7),7:(6,9),8:(10,6),9:(9,8),10:(8,10)}
T=(2,1,0,-1,2,1,0,-1,-2,0,1,0,-1,-2); HT=[[1,2,3,4],[5,6,7,8,9,10],[11,12,13,14]]
open("fig_bars3.tex","w").write(bars(E3,[2,10],H3))
open("fig_bars4.tex","w").write(bars(E4,[2,10],H3))
open("fig_barsT.tex","w").write(bars(T,[1,9,14],HT,w=0.48))
stair=[(2,1,1),(3,2,1),(4,3,1),(5,4,1),(6,6,2),(7,7,2),(9,8,3),(10,9,3)]
open("fig_stair3.tex","w").write(board(10,{2:(1,5),10:(8,10)},pinned=[(1,5),(8,10)],pins=(2,10),stair=stair))
open("fig_sol3.tex","w").write(board(10,sol3,pinned=[(1,5),(8,10)],pins=(2,10)))
open("fig_sol4.tex","w").write(board(10,sol4,pinned=[(2,4),(8,10)],pins=(2,10)))
