"""Rule F: pin stone 1 and, in every unimodal block but the first, the turn stone (last stone before the block's first negative
letter; the block's first stone if it starts negative).  Mirror rule F': the turn stone of every block but the last, and the last
stone.  Counts words accepted by F, by F', by either.  python3 rule3.py N [l22|all]"""
import sys, collections
from pin import words, pinned_ok
N = int(sys.argv[1]); l22 = (sys.argv[2] if len(sys.argv) > 2 else "l22") == "l22"
def blocks(e):
    B = [[0]]; neg = e[0] < 0
    for k in range(1, len(e)):
        if e[k] > 0 and neg: B.append([k]); neg = False
        else: B[-1].append(k)
        neg = neg or e[k] < 0
    return B
def turn(e, b):
    fn = next((k for k in b if e[k] < 0), None)
    return (fn - 1) if fn is not None and fn > b[0] else b[0]
st = collections.Counter(); ex = []
for e in words(N, l22):
    B = blocks(e)
    if len(B) == 1: st["one block"] += 1; continue
    F = sorted({0} | {turn(e, b) for b in B[1:]}); F2 = sorted({turn(e, b) for b in B[:-1]} | {N - 1})
    a = pinned_ok(e, F) is not None; b = pinned_ok(e, F2) is not None
    st[(len(B), a, b)] += 1
    if not (a or b) and len(ex) < 6: ex.append((e, [k + 1 for k in F], [k + 1 for k in F2]))
print(f"n={N}: (blocks, F ok, F' ok) {dict(sorted(st.items(), key=str))}")
for x in ex: print("  fail", x)
