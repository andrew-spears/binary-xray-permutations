const {step,key,nameOf}=require('./core.js');
function parts(n,m){if(m===undefined)m=n;if(n===0)return[[]];const o=[];for(let p=Math.min(n,m);p>0;p--)for(const q of parts(n-p,p))o.push([p,...q]);return o}
const fact=[1];for(let i=1;i<=40;i++)fact[i]=fact[i-1]*i;
function f(l){const n=l.reduce((a,b)=>a+b,0);let h=1;const c=[];for(let j=0;j<(l[0]||0);j++)c.push(l.filter(a=>a>j).length);l.forEach((r,i)=>{for(let j=0;j<r;j++)h*=(r-j-1)+(c[j]-i-1)+1});return fact[n]/h}
const dim=u=>{const x=u[0].reduce((p,q)=>p+q,0),y=u[1].reduce((p,q)=>p+q,0);return fact[x+y]/(fact[x]*fact[y])*f(u[0])*f(u[1])};
const tot=s=>{let t=0;for(let i=0;i<=s;i++)for(const a of parts(i))for(const b of parts(s-i))t+=dim([a,b]);return t};
const target="3,3|3";
function run(w){let F=[[[],[]]],s=0,out=[];for(const e of w){const M=new Map();for(const u of F)for(const v of step(u,e))M.set(key(v),v);F=[...M.values()];s+=e;
 out.push(`${e}:${(F.reduce((t,u)=>t+dim(u),0)/tot(s)).toFixed(2)}`)}return {F,out}}
for(const w of [[3,2,1,0,2,1],[3,3,2,1],[3,2,1,1,1,1],[2,2,2,1,1,1],[1,1,1,1,2,2,1],[3,2,1,0]]){const r=run(w);console.log(w.join(" "),"contains 33|3:",r.F.some(u=>key(u)===target),"| share:",r.out.join(" "),"| size",r.F.length)}
// backward image of {33|3} along "2 1": predecessors at slack 6
function back(T,w){let S=T;for(let i=w.length-1;i>=0;i--){const e=w[i];const P=new Map();
  // enumerate candidate predecessors of slack s-e among all patterns
  const s=S[0][0].reduce((a,b)=>a+b,0)+S[0][1].reduce((a,b)=>a+b,0)-e;const keys=new Set(S.map(key));
  for(let j=0;j<=s;j++)for(const a of parts(j))for(const b of parts(s-j)){const g=[a,b];if(step(g,e).some(v=>keys.has(key(v))))P.set(key(g),g)}
  S=[...P.values()]}return S}
const pre=back([[[3,3],[3]]],[2,1]);
const r=run([3,2,1,0]);const R=new Set(r.F.map(key));
console.log("(2 1)·{33|3} at slack 6:",pre.map(nameOf).join(", "));
console.log("∅·(3 2 1 0):",r.F.map(nameOf).sort().join(", "));
console.log("overlap:",pre.filter(g=>R.has(key(g))).map(nameOf));
