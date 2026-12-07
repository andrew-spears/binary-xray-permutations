// I1 restricted to nonnegative beginnings with at most k hills (maximal runs of letters >= 2), slack <= B.
const {step,key}=require('./core.js');
const B=+process.argv[2]||14, S0=+process.argv[3]||9;
const parse=k=>k.split("|").map(t=>t?t.split(",").map(Number):[]);
const nm=k=>{const[a,b]=parse(k);return (a.join("")||"−")+" | "+(b.join("")||"−")};
const SC=new Map();function stepK(k,e){const c=k+"/"+e;if(!SC.has(c))SC.set(c,step(parse(k),e).map(key));return SC.get(c)}
const sit=new Map(),list=[];
function add(S,s,last,h,par,e){S=[...new Set(S)].sort();const id=S.join(" ")+"#"+s+"#"+last+"#"+h;if(sit.has(id))return;const o={S,s,last,h,par,e};sit.set(id,o);list.push(o)}
add([key([[],[]])],0,null,0,null,null);
const H=4;
for(let i=0;i<list.length;i++){const u=list[i];const lo=Math.max(u.last===null?0:u.last-1,0),hi=B-u.s;
 for(let e=lo;e<=hi;e++){const h=u.h+((e>=2&&!(u.last!==null&&u.last>=2))?1:0);if(h>H)continue;
  const T=[];for(const k of u.S)for(const v of stepK(k,e))T.push(v);add(T,u.s+e,e,h,u,e)}}
const word=u=>{const w=[];while(u.par){w.push(u.e);u=u.par}return w.reverse().join(" ")};
const I={};const kill={};
for(const u of list){if(u.s!==S0||u.last!==1)continue;for(let k=u.h;k<=H;k++){const set=new Set(u.S);if(!I[k])I[k]=set;else I[k]=new Set([...I[k]].filter(x=>set.has(x)))}}
for(let k=0;k<=H;k++)console.log("hills<=",k,"|I1|=",I[k]?I[k].size:"-");
// patterns surviving all one-hill beginnings but killed with more hills; shortest killer
const one=I[1],all=I[H];const extra=[...one].filter(x=>!all.has(x));
for(const p of extra){let best=null;for(const u of list){if(u.s===S0&&u.last===1&&!u.S.includes(p)){const w=word(u);if(!best||w.split(" ").length<best.split(" ").length)best=w+"  [hills "+u.h+"]"}}console.log(nm(p),"killed by",best)}
console.log("survivors all:",[...all].map(nm).join(", "));
