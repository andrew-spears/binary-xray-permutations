"""Starting with the first pin at k1 = 1: are all boundary states reachable from (0, 1) winning?  (dead.py, one start only.)
python3 first.py filter [words file | 'zeros' z]   ('zeros': every pm_in.txt word with 0^z inserted at every position)"""
import sys, collections
from dead import analyse
from sub import F, words
from gcat import CAT
filt = sys.argv[1]
A = {L: [g for g in gs if F[filt](L, g)] for L, gs in CAT.items()}
if len(sys.argv) > 3 and sys.argv[2] == "zeros":
    z = int(sys.argv[3]); base = [tuple(map(int, l.split())) for l in open("pm_in.txt") if l.strip()]
    W = sorted(w for w in {e[:i] + (0,) * z + e[i:] for e in base for i in range(1, len(e))}
               if all(b >= a - 1 for a, b in zip(w, w[1:])))
elif len(sys.argv) > 2:
    W = [tuple(map(int, l.split())) for l in open(sys.argv[2]) if l.strip()]
else:
    W = words()
tot = collections.Counter(); bad = []
for e in W:
    reach, win, starts = analyse(e, A)
    r1 = set(); stack = [(0, 1)]
    from dead import moves_of
    mv = moves_of[e]
    while stack:
        st = stack.pop()
        if st in r1: continue
        r1.add(st); stack += [m for m in mv(*st) if m != "END"]
    lose = sorted(s for s in r1 if not win[s])
    tot["words"] += 1; tot["states reachable from (0,1)"] += len(r1); tot["losing"] += len(lose); tot["words with a losing state"] += bool(lose)
    tot["words won"] += win[(0, 1)]
    if lose and len(bad) < 5: bad.append((e, lose))
print(filt, sys.argv[2:], dict(tot), flush=True)
for e, l in bad: print("  ", " ".join(map(str, e)), l)
