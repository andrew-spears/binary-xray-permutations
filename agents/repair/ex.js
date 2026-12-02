const {step,key,nameOf,central}=require('./core.js');
function parts(n,m){if(m===undefined)m=n;if(n===0)return[[]];const o=[];for(let p=Math.min(n,m);p>0;p--)for(const q of parts(n-p,p))o.push([p,...q]);return o}
const fact=[1];for(let i=1;i<=40;i++)fact[i]=fact[i-1]*i;
function f(l){const n=l.reduce((a,b)=>a+b,0);let h=1;const c=[];for(let j=0;j<(l[0]||0);j++)c.push(l.filter(a=>a>j).length);l.forEach((r,i)=>{for(let j=0;j<r;j++)h*=(r-j-1)+(c[j]-i-1)+1});return fact[n]/h}
const dim=u=>{const x=u[0].reduce((p,q)=>p+q,0),y=u[1].reduce((p,q)=>p+q,0);return fact[x+y]/(fact[x]*fact[y])*f(u[0])*f(u[1])};
const all=s=>{const o=[];for(let i=0;i<=s;i++)for(const a of parts(i))for(const b of parts(s-i))o.push([a,b]);return o};
function run(w,show){let F=[[[],[]]],s=0,rows=[];for(const e of w){const M=new Map();for(const u of F)for(const v of step(u,e))M.set(key(v),v);F=[...M.values()];s+=e;
 const A=all(s),tot=A.reduce((t,u)=>t+dim(u),0),have=new Set(F.map(key));const miss=A.filter(u=>!have.has(key(u)));
 rows.push({e,s,phi:F.reduce((t,u)=>t+dim(u),0)/tot,miss:miss.map(u=>nameOf(u)+"("+dim(u)+")"),tot})}
 return rows}
const a=process.argv[2];
if(a==="neg"){const r=run([1,1,1,1,1,1,1,0,-1]);for(const x of r.slice(-2))console.log(x.e,x.s,x.phi.toFixed(4),"tot",x.tot,"missing:",x.miss.join(", "))}
else{const w=JSON.parse(a);console.log(JSON.stringify(run(w).map(x=>[x.e,x.s,+x.phi.toFixed(4)])))}
