"""Words with letters in [-2, 2] not covered by Theorem H: least extreme split (S inside m) of 1^s1 m (-1)^s2.
Prints each distinct (s1, m) with its least S (positions inside m, 1-based) and split type.  python3 l22.py N"""
import sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../hybrid")); sys.path.insert(0, os.path.join(H, "../oddsplit"))
os.chdir(os.path.join(H, "../hybrid"))
sys.argv = [sys.argv[0], sys.argv[1]]
import normal
N = int(sys.argv[1]); seen = {}
def rec(w, s):
    n = len(w)
    if n and s == 0:
        sp = normal.split(w)
        if sp and not normal.unimodal(sp[1]):
            k = (sum(sp[0]), sp[1])
            if k not in seen: seen[k] = normal.least(*k)
    if n == N: return
    for e in range(max((w[-1] - 1) if w else 0, -2, -s), 3):
        rec(w + (e,), s + e)
rec((), 0)
for (s1, m), r in sorted(seen.items(), key=lambda t: (len(t[0][1]), t[0])):
    print(s1, " ".join(map(str, m)), "|", r)
print(len(seen), "pairs;", sum(r is None for r in seen.values()), "without extreme split")
