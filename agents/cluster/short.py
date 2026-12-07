"""Check: in every chain of the gadgets.py catalogue (L <= 3), each intermediate cumulative offset E_t is a sum of
counts #{U in [a, b)} plus a constant >= 0, i.e. no pin inside a chain lands long.  python3 short.py"""
import subprocess, re, sys
sys.argv = ["", "0"]
src = open("gadgets.py").read().split("for g in sorted(res)")[0]
for L in (1, 2, 3):
    g = {"__name__": "x"}; sys.argv = ["", str(L)]
    exec(src.replace("L = int(sys.argv[1])", f"L = {L}"), g)
    add = g["add"]; bad = 0; consts = set(); tot = 0
    for v in g["res"]:
        acc = ({}, 0)
        for f in v[:-1]:
            acc = (add(acc[0], dict(f[0])), acc[1] + f[1]); tot += 1
            pos = sorted(k for k, c in acc[0].items() for _ in range(c) if c > 0)
            neg = sorted(k for k, c in acc[0].items() for _ in range(-c) if c < 0)
            ok = len(pos) == len(neg) and all(p > q for p, q in zip(pos, neg)) and acc[1] >= 0
            if not ok and not (not acc[0] and acc[1] == 0): bad += 1
            consts.add(acc[1])
    print(f"L={L}: {len(g['res'])} chains, {tot} intermediate offsets, not of the form (counts)+c with c>=0: {bad}; constants {sorted(consts)}")
