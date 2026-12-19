"""Can the game get stuck?  Boundary states (k0, k1): pin k1 placed, previous pin k0, nothing pending (eps depends on
(k0, k1, next pins) only; the pin index cancels).  A state is winning if some sequence of chains from the catalogue
reaches the end.  Count states reachable from a start that are losing.  python3 dead.py filter [words file | n]"""
import sys, functools, collections
from gcat import CAT, index
from sub import F, words
moves_of = {}
def analyse(e, A):
    G = index(A); n = len(e); d = [x + 2 * (k + 1) for k, x in enumerate(e)]
    def epsv(k0, k1, k2, t):
        """(B_{2t}, B_{2t+1}, eps) for the t-th pin of a chain; B's share one base inside a chain, eps does not need it."""
        a = [e[k - 1] for k in range(k0 + 1, k1)]; b = [e[k - 1] for k in range(k1 + 1, k2)]
        c1 = sum(1 for x in a if x <= 0) + sum(1 for x in b if x < -1); c2 = sum(1 for x in a if x <= 1) + sum(1 for x in b if x < 0)
        return (c1 + k0 - t, c2 + k0 - t, d[k1 - 1] - c1 - c2 - 2 * k0 - 2)
    def closes(blk):
        B = [v for b in blk for v in b[:2]]; ep = tuple(b[2] for b in blk)
        return any(tuple(x - sum(c * B[i] for i, c in l) for x, l in zip(ep, lin)) in cs for lin, cs in G.get(len(blk) - 1, ()))
    @functools.lru_cache(maxsize=None)
    def moves(k0, k1):
        """boundary states reachable by one chain from boundary (k0, k1); 'END' if the word can end."""
        out = set()
        def rec(k0_, k1_, blk):
            for k2 in range(k1_ + 1, n + 2):
                if k2 == n + 1 and any(x > 0 for x in e[k1_:]): continue
                blk2 = blk + (epsv(k0_, k1_, k2, len(blk)),)
                if closes(blk2): out.add("END" if k2 == n + 1 else (k1_, k2))
                if len(blk2) < 4 and k2 <= n: rec(k1_, k2, blk2)
        rec(k0, k1, ()); return frozenset(out)
    starts = [(0, k1) for k1 in range(1, n + 1) if all(x >= 0 for x in e[:k1 - 1])]
    reach = set(); stack = list(starts)
    while stack:
        st = stack.pop()
        if st in reach: continue
        reach.add(st)
        for m in moves(*st):
            if m != "END": stack.append(m)
    win = {}
    for st in sorted(reach, key=lambda t: -t[1]):
        win[st] = any(m == "END" or win.get(m, False) for m in moves(*st))
    moves_of[e] = moves
    return reach, win, starts
def xstates(e):
    """X: starts (0, k1), no negative letter before k1, and (k0, k1) with k0 < k1 and N(< k1) = P(<= k0)."""
    n = len(e); P = lambda k: sum(x for x in e[:k] if x > 0); N = lambda k: -sum(x for x in e[:k] if x < 0)
    out = [(0, k1) for k1 in range(1, n + 1) if all(x >= 0 for x in e[:k1 - 1])]
    out += [(k0, k1) for k0 in range(1, n + 1) for k1 in range(k0 + 1, n + 1) if N(k1 - 1) == P(k0)]
    return out
def xtest(W, A):
    tot = collections.Counter(); ex = []
    for e in W:
        reach, win, starts = analyse(e, A)
        X = xstates(e)
        # winning for all of X: extend win to X by the same backward pass
        mv = {}
        for st in sorted(set(X) | reach, key=lambda t: -t[1]):
            if st not in win: win[st] = None
        allst = set(win)
        stack = list(allst)
        # close under moves
        while stack:
            st = stack.pop()
            for m in moves_of[e](*st):
                if m != "END" and m not in allst: allst.add(m); stack.append(m)
        w = {}
        for st in sorted(allst, key=lambda t: -t[1]): w[st] = any(m == "END" or w.get(m, False) for m in moves_of[e](*st))
        lose = [s for s in X if not w[s]]
        tot["words"] += 1; tot["X states"] += len(X); tot["losing X"] += len(lose); tot["X not in closure of starts"] += len(set(X) - reach)
        if lose and len(ex) < 6: ex.append((e, sorted(lose)[:6]))
    return tot, ex

if __name__ == "__main__":
    name = sys.argv[1]; A = {L: [g for g in CAT[L] if F[name](L, g)] for L in CAT}
    args = [a for a in sys.argv[2:] if a != "-X"]
    if not args: W = words()
    elif args[0].isdigit():
        sys.path.insert(0, "../pin"); from pin import words as allwords; W = allwords(int(args[0]), True)
    else: W = [tuple(map(int, l.split())) for l in open(args[0]) if l.strip()]
    tot = collections.Counter(); ex = []
    for e in W:
        reach, win, starts = analyse(e, A)
        lose = [s for s in reach if not win[s]]
        tot["words"] += 1; tot["reachable states"] += len(reach); tot["losing reachable"] += len(lose)
        tot["words with a losing reachable state"] += bool(lose); tot["words won"] += any(win[s] for s in starts)
        if lose and len(ex) < 5: ex.append((e, sorted(lose)[:6]))
    if "-X" in sys.argv:
        t, x = xtest(W, A); print(name, "X test", dict(t))
        for e, l in x: print("  ", " ".join(map(str, e)), "losing X (k0,k1):", l)
        sys.exit()
    print(name, dict(tot))
    for e, l in ex: print("  ", " ".join(map(str, e)), "losing (k0,k1):", l)
