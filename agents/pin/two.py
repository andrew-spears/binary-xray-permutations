"""Two-block words (letters in [-2,2]): which pinned pairs work.  H1: some pair (1, k) or (k, n).  H2: some (1, k), k in block 2.
H3: some (k, n), k in block 1.  Prints counts and first failures.  python3 two.py N"""
import sys, itertools, collections
from pin import words, pinned_ok
from hills import blocks
N = int(sys.argv[1]); st = collections.Counter(); ex = collections.defaultdict(list)
for e in words(N, True):
    B = blocks(e)
    if len(B) != 2: continue
    P = [S for S in itertools.combinations(range(N), 2) if pinned_ok(e, S)]
    b2 = set(B[1]); b1 = set(B[0])
    h = {"H1": any(S[0] == 0 or S[1] == N - 1 for S in P), "H2": any(S[0] == 0 and S[1] in b2 for S in P),
         "H3": any(S[1] == N - 1 and S[0] in b1 for S in P), "H2|H3": any((S[0] == 0 and S[1] in b2) or (S[1] == N - 1 and S[0] in b1) for S in P),
         "one pin per block": any(S[0] in b1 and S[1] in b2 for S in P)}
    st["words"] += 1
    for k, v in h.items():
        st[k] += v
        if not v and len(ex[k]) < 2: ex[k].append((e, [(a + 1, b + 1) for a, b in P]))
print(f"n={N}:", dict(st))
for k in ex: print("  fail", k, ex[k])
