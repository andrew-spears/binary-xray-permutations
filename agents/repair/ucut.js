// Universal cut states U(s) = I1(s) ∩ I0(s)^T, intersections over legal beginnings with all slacks <= B.
const {step,key}=require('./core.js');
const B=+process.argv[2]||12, SMAX=+process.argv[3]||10;
const parse=k=>k.split("|").map(t=>t?t.split(",").map(Number):[]);
const T=l=>{const o=[];for(let j=0;j<(l[0]||0);j++)o.push(l.filter(a=>a>j).length);return o};
const trK=k=>{const[a,b]=parse(k);return T(a).join(",")+"|"+T(b).join(",")};
const SC=new Map();function stepK(k,e){const c=k+"/"+e;if(!SC.has(c))SC.set(c,step(parse(k),e).map(key));return SC.get(c)}
const sit=new Map(),list=[];
function add(S,s,last){S=[...new Set(S)].sort();const id=S.join(" ")+"#"+s+"#"+last;if(sit.has(id))return;const o={S,s,last};sit.set(id,o);list.push(o)}
add([key([[],[]])],0,null);
const I={};
for(let i=0;i<list.length;i++){const u=list[i];
 if(u.last===0||u.last===1){const k=u.s+"/"+u.last;const set=new Set(u.S);I[k]=I[k]?new Set([...I[k]].filter(x=>set.has(x))):set}
 const lo=Math.max(u.last===null?0:u.last-1,-u.s),hi=B-u.s;
 for(let e=lo;e<=hi;e++){const T2=[];for(const k of u.S)for(const v of stepK(k,e))T2.push(v);add(T2,u.s+e,e)}}
const nm=k=>{const[a,b]=parse(k);return (a.join("")||"−")+" | "+(b.join("")||"−")};
const out={};
for(let s=1;s<=SMAX;s++){const i1=I[s+"/1"]||new Set(),i0=I[s+"/0"]||new Set();
 const U=[...i1].filter(k=>i0.has(trK(k)));
 out[s]={i1:i1.size,i0:i0.size,U:U.map(nm),I1:[...i1].map(nm)};
 console.log(`s=${s}: |I1|=${i1.size} |I0|=${i0.size} |U|=${U.length}: ${U.map(nm).join(", ")}`)}
require('fs').writeFileSync(`ucut_${B}.json`,JSON.stringify(out));
