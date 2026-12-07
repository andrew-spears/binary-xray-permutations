"""Rule K2: cut the word into unimodal blocks (a new block starts at each positive letter that follows a negative letter of the
current block); in each block pin one stone: variant 'last0' = the last stone before the block's first negative letter
(Theorem A's stone), 'first' = the first stone of the block, 'peakend' = the last stone with a positive letter.  Is it accepted?
python3 rule2.py N [l22|all] [variant]"""
import sys, collections
from pin import words, pinned_ok
N = int(sys.argv[1]); l22 = (sys.argv[2] if len(sys.argv) > 2 else "l22") == "l22"; VAR = sys.argv[3] if len(sys.argv) > 3 else "last0"
def blocks(e):
    B = [[0]]; neg = e[0] < 0
    for k in range(1, len(e)):
        if e[k] > 0 and neg: B.append([k]); neg = False
        else: B[-1].append(k)
        neg = neg or e[k] < 0
    return B
def pick(e, b):
    if VAR == "first": return b[0]
    if VAR == "peakend": return max((k for k in b if e[k] > 0), default=b[0])
    fn = next((k for k in b if e[k] < 0), None)
    return (fn - 1) if fn is not None and fn > b[0] else b[0]
st = collections.Counter(); ex = []
for e in words(N, l22):
    S = sorted({pick(e, b) for b in blocks(e)})
    ok = pinned_ok(e, S) is not None; st[(len(S), ok)] += 1
    if not ok and len(ex) < 6: ex.append((e, [k + 1 for k in S]))
print(f"n={N} {VAR}: (|S|, accepted) {dict(sorted(st.items()))}")
for e in ex: print("  fail", e)
