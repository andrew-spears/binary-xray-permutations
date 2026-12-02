// Deficit repair along falling steps. Situations = (reachable set, slack, last letter), slack <= B.
const {step,key}=require('./core.js');
const B=+process.argv[2]||10;
function parts(n,m){if(m===undefined)m=n;if(n===0)return[[]];const o=[];for(let p=Math.min(n,m);p>0;p--)for(const q of parts(n-p,p))o.push([p,...q]);return o}
const fact=[1];for(let i=1;i<=40;i++)fact[i]=fact[i-1]*i;
function f(l){const n=l.reduce((a,b)=>a+b,0);let h=1;const c=[];for(let j=0;j<(l[0]||0);j++)c.push(l.filter(a=>a>j).length);l.forEach((r,i)=>{for(let j=0;j<r;j++)h*=(r-j-1)+(c[j]-i-1)+1});return fact[n]/h}
const parse=k=>k.split("|").map(t=>t?t.split(",").map(Number):[]);
const dimK=new Map();const dim=k=>{if(!dimK.has(k)){const[a,b]=parse(k);const x=a.reduce((p,q)=>p+q,0),y=b.reduce((p,q)=>p+q,0);dimK.set(k,fact[x+y]/(fact[x]*fact[y])*f(a)*f(b))}return dimK.get(k)};
const TOT=[];for(let s=0;s<=B;s++){let t=0;for(let i=0;i<=s;i++)for(const a of parts(i))for(const b of parts(s-i))t+=dim(a.join(",")+"|"+b.join(","));TOT[s]=t}
const SC=new Map();function stepK(k,e){const c=k+"/"+e;if(!SC.has(c))SC.set(c,step(parse(k),e).map(key));return SC.get(c)}
const phi=(S,s)=>S.reduce((t,k)=>t+dim(k),0)/TOT[s];
const sit=new Map(),list=[];
function add(S,s,last,par,e){S=[...new Set(S)].sort();const id=S.join(" ")+"#"+s+"#"+last;if(sit.has(id))return null;const o={S,s,last,par,e,phi:phi(S,s)};sit.set(id,o);list.push(o);return o}
add([key([[],[]])],0,null,null,null);
const worst={};let negloss=[];let fallZeroToPos=[];
for(let i=0;i<list.length;i++){const u=list[i];
 const lo=Math.max(u.last===null?0:u.last-1,-u.s),hi=B-u.s;
 for(let e=lo;e<=hi;e++){const T=[];for(const k of u.S)for(const v of stepK(k,e))T.push(v);
  const s2=u.s+e;const Tn=[...new Set(T)];const p2=phi(Tn,s2);
  const d0=1-u.phi,d1=1-p2;
  if(u.last!==null&&e===u.last-1){ // falling step
    const r=d0>1e-12?d1/d0:(d1>1e-12?Infinity:0);
    const w=worst[e]||(worst[e]={r:-1,n:0});w.n++;if(r>w.r){w.r=r;w.at=[u,e,d0,d1]}}
  if(e<0&&p2<u.phi-1e-12)negloss.push([u,e,u.phi,p2]);
  add(Tn,s2,e,u,e)}}
function word(u){const w=[];while(u.par){w.push(u.e);u=u.par}return w.reverse()}
console.log("B",B,"situations",list.length);
for(const e of Object.keys(worst).map(Number).sort((a,b)=>b-a)){const w=worst[e];const[u,,d0,d1]=w.at;
 console.log(`falling step to letter ${e}: ${w.n} cases, worst deficit ratio ${w.r.toFixed(3)} (deficit ${d0.toFixed(3)} -> ${d1.toFixed(3)}) after word ${word(u).join(" ")}`)}
negloss.sort((a,b)=>(b[2]-b[3])-(a[2]-a[3]));
console.log("negative letters that lower the share:",negloss.length);
for(const [u,e,p0,p1] of negloss.slice(0,5))console.log("  ",word(u).join(" "),"then",e,":",p0.toFixed(4),"->",p1.toFixed(4),"slack",u.s,"->",u.s+e);
// worst deficit after last letter 1 and 0, per slack
const W={};for(const u of list){if(u.last===1||u.last===0){const k=u.s+"/"+u.last;if(!W[k]||1-u.phi>W[k].d)W[k]={d:1-u.phi,w:word(u)}}}
for(let s=1;s<=B;s++){const a=W[s+"/1"],b=W[s+"/0"];if(a&&b)console.log(`slack ${s}: worst deficit after a 1 = ${a.d.toFixed(3)} (${a.w.join(" ")}), after a 0 = ${b.d.toFixed(3)} (${b.w.join(" ")}), sum ${(a.d+b.d).toFixed(3)}`)}
