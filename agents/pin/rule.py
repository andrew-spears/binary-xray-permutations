"""Rule K: pin S = {k : e_k >= 0 and e_{k+1} < 0} (the stone just before each run of negative letters; for one hill this is the
stone of Theorem A).  Does pin.pinned_ok accept it?  python3 rule.py N [l22|all]"""
import sys, collections
from pin import words, pinned_ok
N = int(sys.argv[1]); l22 = (sys.argv[2] if len(sys.argv) > 2 else "l22") == "l22"
st = collections.Counter(); ex = []
for e in words(N, l22):
    S = [k for k in range(N - 1) if e[k] >= 0 and e[k + 1] < 0]
    ok = pinned_ok(e, S) is not None; st[(len(S), ok)] += 1
    if not ok and len(ex) < 6: ex.append(e)
print(f"n={N}: (|S|, accepted) {dict(sorted(st.items()))}")
for e in ex: print("  fail", *e)
