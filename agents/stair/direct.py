"""∅·x computed directly: k = |x| stones, stone i needs row + column = b_i = 2i + e_i (rows, columns positive
integers, all distinct).  The state is (λ|μ) with λ_i = r_i - (k+1-i) for rows sorted decreasingly (same for μ).
Usage: python3 direct.py "3 2 1"   (prints the set; compare with ../fat/pyr.py)"""
import sys, itertools
def part(S):
    S = sorted(S, reverse=True); k = len(S)
    return tuple(x for x in (S[i] - (k - i) for i in range(k)) if x)
def reach(w):
    k = len(w); b = [2 * (i + 1) + e for i, e in enumerate(w)]; out = set()
    def go(i, R, C):
        if i == k: out.add((part(R), part(C))); return
        for r in range(1, b[i]):
            c = b[i] - r
            if r not in R and c not in C: go(i + 1, R | {r}, C | {c})
    go(0, frozenset(), frozenset()); return out
def show(l): return ''.join(map(str, l)) or '-'
if __name__ == '__main__':
    for w in sys.argv[1:]:
        S = reach(list(map(int, w.split())))
        print(f"[{w}] {len(S)}:", ' , '.join(sorted(show(a) + ' | ' + show(b) for a, b in S)))
