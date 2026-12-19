"""Catalogue of chains (width 1, chain length L): pair types and matchings for pins j..j+L that start and end with nothing
pending and leave one pin pending after each of the first L pairs.  Pair t (pin j+t) has beta values x_t = B[2t], y_t = B[2t+1].
Pin j+t has d = x_t + y_t + 2(j+t) + eps_t; a match with row r and column c gives eps_t = r + c - x_t - y_t - 2(j+t).
Output: eps_t as a linear form in the B's (coefficients) plus a constant.  B[a] - B[b] = #{U in [b, a)} (relative indices).
python3 gadgets.py L"""
import sys, itertools, collections
L = int(sys.argv[1])
def add(*fs):
    out = collections.Counter()
    for f in fs:
        for k, v in f.items(): out[k] += v
    return {k: v for k, v in out.items() if v}
def lin(idx, const): return ({("B", idx): 1}, const)
res = set()
def rec(t, delta, pend, R, C, eps):
    # before pair t; pend = pins pending; R, C = leftover (form, const) lists
    pend = pend + [t]
    for typ in ("RR", "RC", "CR", "CC"):
        d = delta; R2 = list(R); C2 = list(C); nR = 0; nC = 0
        # value = beta + #R (or #C) so far, relative: #R so far = (t + d/2) before pair, counted in pair units; global s cancels
        for i, x in enumerate(typ):
            bi = 2 * t + i
            if x == "R": nR += 1; R2.append((bi, t + d // 2 + nR - 1))
            else: nC += 1; C2.append((bi, t - d // 2 + nC - 1))
        d2 = d + nR - nC
        if abs(d2) > 2: continue
        # choose matchings: assign some pending pins to (r, c) pairs
        for k in range(len(pend) + 1):
            for ps in itertools.combinations(pend, k):
                for rs in itertools.permutations(range(len(R2)), k):
                    for cs in itertools.permutations(range(len(C2)), k):
                        left = [p for p in pend if p not in ps]
                        if len(left) > 1: continue
                        last = t == L
                        if last and left: continue
                        if not last and not left: continue
                        e2 = dict(eps)
                        for p, ri, ci in zip(ps, rs, cs):
                            (rb, rc), (cb, cc) = R2[ri], C2[ci]
                            f = add({rb: 1}, {cb: 1}, {2 * p: -1}, {2 * p + 1: -1})
                            e2[p] = (tuple(sorted(f.items())), rc + cc - 2 * p)
                        R3 = [v for i, v in enumerate(R2) if i not in rs]; C3 = [v for i, v in enumerate(C2) if i not in cs]
                        if last:
                            if not R3 and not C3: res.add(tuple(e2[i] for i in range(L + 1)))
                        else: rec(t + 1, d2, left, R3, C3, e2)
rec(0, 0, [], [], [], {})
def show(f):
    lf, c = f
    s = " ".join(f"{'+' if v > 0 else '-'}{'' if abs(v) == 1 else abs(v)}B{k}" for k, v in lf)
    return (s + f" {c:+d}").strip()
print(f"L={L}: {len(res)} distinct eps vectors")
for g in sorted(res): print("  ", " | ".join(show(f) for f in g))
# cumulative offsets E_t = eps_0 + .. + eps_t (E_L must be 0)
cum = set()
for g in res:
    acc = ({}, 0); row = []
    for f in g:
        acc = (add(acc[0], dict(f[0])), acc[1] + f[1]); row.append((tuple(sorted(acc[0].items())), acc[1]))
    cum.add(tuple(row))
print("cumulative E vectors:", len(cum), " all end in 0:", all(r[-1] == ((), 0) for r in cum))
for r in sorted(cum, key=lambda r: [len(f[0]) for f in r]): print("   E:", " | ".join(show(f) for f in r[:-1]))
