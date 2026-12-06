const {step,key,central}=require('./core.js');
const B=+process.argv[2]||10, S0=+process.argv[3]||6;
const parse=k=>k.split("|").map(t=>t?t.split(",").map(Number):[]);
const T=l=>{const o=[];for(let j=0;j<(l[0]||0);j++)o.push(l.filter(a=>a>j).length);return o};
const trK=k=>{const[a,b]=parse(k);return T(a).join(",")+"|"+T(b).join(",")};
const nm=k=>{const[a,b]=parse(k);return (a.join("")||"−")+" | "+(b.join("")||"−")};
const SC=new Map();function stepK(k,e){const c=k+"/"+e;if(!SC.has(c))SC.set(c,step(parse(k),e).map(key));return SC.get(c)}
const sit=new Map(),list=[];
function add(S,s,last,par,e){S=[...new Set(S)].sort();const id=S.join(" ")+"#"+s+"#"+last;if(sit.has(id))return;const o={S,s,last,par,e,len:par?par.len+1:0};sit.set(id,o);list.push(o)}
add([key([[],[]])],0,null,null,null);
for(let i=0;i<list.length;i++){const u=list[i];const lo=Math.max(u.last===null?0:u.last-1,-u.s),hi=B-u.s;
 for(let e=lo;e<=hi;e++){const T2=[];for(const k of u.S)for(const v of stepK(k,e))T2.push(v);add(T2,u.s+e,e,u,e)}}
const word=u=>{const w=[];while(u.par){w.push(u.e);u=u.par}return w.reverse().join(" ")};
function parts(n,m){if(m===undefined)m=n;if(n===0)return[[]];const o=[];for(let p=Math.min(n,m);p>0;p--)for(const q of parts(n-p,p))o.push([p,...q]);return o}
const cand=[];for(let i=0;i<=S0;i++)for(const a of parts(i))for(const b of parts(S0-i)){const u=[a,b];if(central(u))cand.push(key(u))}
const sits={1:list.filter(u=>u.s===S0&&u.last===1),0:list.filter(u=>u.s===S0&&u.last===0)};
for(const k of cand){let r=null;
 for(const u of sits[1].sort((a,b)=>a.len-b.len))if(!u.S.includes(k)){r=`missed after ${word(u)} (ends in 1)`;break}
 if(!r)for(const u of sits[0].sort((a,b)=>a.len-b.len))if(!u.S.includes(trK(k))){r=`transpose ${nm(trK(k))} missed after ${word(u)} (ends in 0)`;break}
 console.log(nm(k).padEnd(12),r||"UNIVERSAL")}
