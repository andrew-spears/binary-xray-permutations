"""Does a fixed rule for choosing the next chain avoid the losing states of dead.py?  Rules pick the start (0, k1) and
then one move from moves(k0, k1) with no backtracking; END is taken when available.  python3 policy.py filter [words file]"""
import sys, collections
from dead import analyse, moves_of
from sub import F, words
from gcat import CAT
RULES = {
    "start first, next leftmost": (min, lambda ms: min(ms, key=lambda m: m[1])),
    "start first, next rightmost": (min, lambda ms: max(ms, key=lambda m: m[1])),
    "start last, next leftmost": (max, lambda ms: min(ms, key=lambda m: m[1])),
    "start last, next rightmost": (max, lambda ms: max(ms, key=lambda m: m[1])),
}
filt = sys.argv[1]
A = {L: [g for g in gs if F[filt](L, g)] for L, gs in CAT.items()}
W = [tuple(map(int, l.split())) for l in open(sys.argv[2]) if l.strip()] if len(sys.argv) > 2 else words()
fails = collections.Counter(); ex = collections.defaultdict(list)
for e in W:
    reach, win, starts = analyse(e, A); mv = moves_of[e]
    for name, (pick_start, pick) in RULES.items():
        st = pick_start(starts, key=lambda s: s[1])
        while True:
            ms = mv(*st)
            if "END" in ms: break
            ms = [m for m in ms if m != "END"]
            if not ms: fails[name] += 1; len(ex[name]) < 3 and ex[name].append((e, st)); break
            st = pick(ms)
print(filt, len(W), "words; failures per rule:")
for name in RULES:
    print(f"  {name}: {fails[name]}", ex[name][:2])
