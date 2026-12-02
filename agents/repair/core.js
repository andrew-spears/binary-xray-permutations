// hole-pattern machine core (rows diagram | columns diagram), bead rule
function beadsOf(l,D){const b=[];for(let i=1;i<=D;i++)b.push((l[i-1]||0)-i);return b}
function partOf(bs){bs=[...bs].sort((a,b)=>b-a);const l=[];bs.forEach((b,i)=>{const v=b+i+1;if(v>0)l.push(v)});return l}
function step(u,e){const[la,mu]=u;const D=Math.max(la.length,mu.length)+Math.abs(e)+4;
  const R=new Set(beadsOf(la,D)),C=new Set(beadsOf(mu,D));const out=new Map();
  for(let p=-D;p<=e+D;p++){const q=e-p;if(q<-D)continue;if(R.has(p)||C.has(q))continue;
    const R2=[...R,p].map(x=>x-1),C2=[...C,q].map(x=>x-1);const v=[partOf(R2),partOf(C2)];out.set(key(v),v)}
  return [...out.values()]}
function key(u){return u[0].join(",")+"|"+u[1].join(",")}
function nameOf(u){const f=l=>l.length?l.join(""):"−";return f(u[0])+" | "+f(u[1])}
function charge(l){const D=l.length+6+(l.length%2);const S=new Set(beadsOf(l,D));let a=0;
  for(const x of S)if(x>=0&&x%2===0)a++;for(let x=-D;x<0;x++)if(x%2===0&&!S.has(x))a--;return a}
function slackOf(u){return u[0].reduce((a,b)=>a+b,0)+u[1].reduce((a,b)=>a+b,0)}
function central(u){return charge(u[0])+charge(u[1])===slackOf(u)%2}
if(typeof module!=="undefined")module.exports={step,key,nameOf,central,slackOf};
