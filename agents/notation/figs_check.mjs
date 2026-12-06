// Check the figures of map/labs/figs.html against the machine.
// 1. Its core (between "CORE BEGIN" and "CORE END") gives the same arrows as labs/machine.html and as dimfrac.py.
// 2. Recompute what each figure shows and print it.
// Usage (from the repository root): node agents/notation/figs_check.mjs
import fs from "fs"; import vm from "vm"; import { execFileSync } from "child_process";
const root = new URL("../../", import.meta.url).pathname;
const figs = fs.readFileSync(root + "map/labs/figs.html", "utf8"), mach = fs.readFileSync(root + "map/labs/machine.html", "utf8");
const core = figs.slice(figs.indexOf("// CORE BEGIN"), figs.indexOf("// CORE END"));
const F = {}; vm.runInNewContext(core + ";Object.assign(OUT,{beadsOf,partOf,step,arrowsOf,key,nameOf,slackOf,central,patterns,tr,sw,rev,EMPTY,uniq,fwd,bwd,walks,isArrow})", { OUT: F });
const mcore = mach.slice(mach.indexOf("function beadsOf"), mach.indexOf("const $=id=>"));
const M = {}; vm.runInNewContext(mcore + ";Object.assign(OUT,{step,key})", { OUT: M });
let fails = 0; const ok = (c, msg) => { if (!c) { fails++; console.log("FAIL", msg); } };
const keys = L => L.map(F.key).sort().join(" ; ");

// 1a. same arrows as machine.html, slack <= 6, letters -4..4
let n = 0;
for (let s = 0; s <= 6; s++) for (const g of F.patterns(s)) for (let e = -4; e <= 4; e++) { if (s + e < 0) continue;
  const a = keys(F.step(g, e)), b = keys(M.step(g, e)); ok(a === b, `step ${F.key(g)} ${e}`); n += F.step(g, e).length;
  ok(keys(F.arrowsOf(g, e).map(x => x.h)) === a, `arrowsOf ${F.key(g)} ${e}`);
  for (const x of F.arrowsOf(g, e)) ok(x.p + x.q === e && !F.beadsOf(g[0], 20).includes(x.p) && !F.beadsOf(g[1], 20).includes(x.q), "bead rule"); }
console.log(`1a. ${n} arrows from slack <= 6, letters -4..4: same as machine.html`);
// 1b. same arrows as agents/notation/dimfrac.py (the research code's port), slack <= 5, letters -3..3
const py = `import json,sys;sys.path.insert(0,${JSON.stringify(root + "agents/notation")});from dimfrac import step,patterns
print(json.dumps([[list(map(list,g)),e,sorted([list(map(list,h)) for h in step(g,e)])] for s in range(6) for g in patterns(s) for e in range(-3,4) if s+e>=0]))`;
const PY = JSON.parse(execFileSync("python3", ["-c", py]).toString());
for (const [g, e, hs] of PY) ok(keys(F.step(g, e)) === keys(hs), `python ${F.key(g)} ${e}`);
console.log(`1b. ${PY.length} (pattern, letter) pairs agree with dimfrac.py`);

// #arrow: the default arrow and the dice range
const g0 = [[1], []], A0 = F.arrowsOf(g0, 1);
console.log("#arrow  1 | − with letter +1:", A0.map(x => `p=${x.p} q=${x.q} -> ${F.nameOf(x.h)}`).join(";  "));
let withArrow = 0; for (let s = 0; s <= 3; s++) for (const g of F.patterns(s)) for (let e = -2; e <= 2; e++) if (s + e >= 0 && F.step(g, e).length) withArrow++;
console.log(`        dice range: ${withArrow} (pattern, letter) pairs with slack <= 3, letters -2..2, at least one arrow`);
// #walk
const W = F.walks([1, 0, 0, -1]);
console.log("#walk   1 0 0 −1:", W.map(p => p.map(F.nameOf).join(" → ")).join("   and   "));
ok(W.length === 2 && W.some(p => p.map(F.key).join(" ") === "| 1| |1 1| |") && W[1].every((u, i) => F.key(u) === F.key(F.sw(W[0][i]))), "walk");
// #images: graph edges and examples
const P = ["-|-","1|-","-|1","11|-","2|-","1|1","-|2","-|11","111|-","21|-","3|-","-|3","-|21","-|111","11|1","2|1","1|2","1|11"].map(t => t.split("|").map(x => x === "-" ? [] : x.split("").map(Number)));
const PK = new Set(P.map(F.key)); let E = 0; for (const u of P) for (let e = -3; e <= 3; e++) for (const v of F.step(u, e)) if (PK.has(F.key(v))) E++;
ok(E === 85 && P.length === F.patterns(0).length + F.patterns(1).length + F.patterns(2).length + F.patterns(3).length, "graph");
console.log(`#images graph: ${P.length} patterns, ${E} arrows (machine.html says 85)`);
console.log("        {∅}·(1 1) =", F.fwd([F.EMPTY], [1, 1]).map(F.nameOf).join(", "));
const G2 = F.patterns(2).filter(F.central); console.log("        G(2) =", G2.map(F.nameOf).join(", "), "; G(2)·(−1) =", F.fwd(G2, [-1]).map(F.nameOf).join(", "));
// backward image directly = mirror formula w·T = (Tᵀ·w̄)ᵀ, on random words and sets within slack <= 3
let tested = 0;
for (let t = 0; t < 3000; t++) { const s0 = Math.floor(Math.random() * 4), S = F.patterns(s0).filter(() => Math.random() < .5); if (!S.length) continue;
  const w = []; let s = s0; for (let k = 0; k < 1 + Math.floor(Math.random() * 4); k++) { const lo = -Math.min(2, s), hi = Math.min(2, 3 - s); const e = lo + Math.floor(Math.random() * (hi - lo + 1)); w.push(e); s += e; }
  const T = F.fwd(S, w), B = F.bwd(T, w, s), Bm = F.uniq(F.fwd(T.map(F.tr), F.rev(w)).map(F.tr));
  ok(keys(B) === keys(Bm), "w·T mirror " + w); ok(S.filter(u => F.fwd([u], w).length).every(u => B.some(v => F.key(v) === F.key(u))), "live part of S ⊆ w·(S·w)"); tested++; }
console.log(`        w·T direct = (Tᵀ·w̄)ᵀ and every pattern of S with a walk along w lies in w·(S·w), on ${tested} random (S, w)`);
// #cut
const w5 = [1, 1, 0, -1, -1];
for (let k = 0; k <= 5; k++) { const x = w5.slice(0, k), y = w5.slice(k);
  const Fx = F.fwd([F.EMPTY], x), Ay = F.uniq(F.fwd([F.EMPTY], F.rev(y)).map(F.tr)), Ad = F.bwd([F.EMPTY], y, 0), both = Fx.filter(u => Ay.some(v => F.key(v) === F.key(u)));
  ok(keys(Ay) === keys(Ad) && both.length > 0, "cut " + k);
  console.log(`#cut    k=${k}: ∅·x = {${Fx.map(F.nameOf).join(", ")}}  y·∅ = {${Ay.map(F.nameOf).join(", ")}}  both ${both.length}  direct=mirror ${keys(Ay) === keys(Ad)}`); }
// #mirror: every arrow the figure cycles through obeys both laws
let L = 0; for (let s = 0; s <= 3; s++) for (const g of F.patterns(s)) for (let e = -2; e <= 2; e++) if (s + e >= 0) for (const h of F.step(g, e)) {
  L++; ok(F.isArrow(F.tr(h), -e, F.tr(g)), "mirror"); ok(F.isArrow(F.sw(g), e, F.sw(h)), "swap"); }
const D0 = []; for (let s = 0; s <= 3; s++) for (const g of F.patterns(s)) for (let e = -2; e <= 2; e++) if (s + e >= 0) for (const h of F.step(g, e)) D0.push([g, e, h]);
const [mg, me, mh] = D0.find(([g, e, h]) => e !== 0 && [g, h].every(u => F.key(u) !== F.key(F.tr(u)) && F.key(u) !== F.key(F.sw(u))));
console.log(`#mirror ${L} arrows (slack <= 3, letters -2..2): mirror and swap laws hold for all; default ${F.nameOf(mg)} →(${me}) ${F.nameOf(mh)}, mirror ${F.nameOf(F.tr(mh))} →(${-me}) ${F.nameOf(F.tr(mg))}, swap ${F.nameOf(F.sw(mg))} →(${me}) ${F.nameOf(F.sw(mh))}`);
console.log(fails ? `${fails} FAILURES` : "all checks pass"); process.exit(fails ? 1 : 0);
