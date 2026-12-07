"""Row sums r_x + r_y over all solutions of D for pairs x < y, by pair class:
 move: x+1, y-1 not in D, everything in [x+2, y-2] in D;  open: x+1, y-1 not in D (anything between);  other.
Prints the distribution of the largest gap, and for move pairs whether max(r_x + r_y) >= n - 1 - x (Claim 3 (A) in row form)
and whether Claim 3 holds (some solution has r_x + r_y in {n+1-y, n+2-y, n+3-y} or {n-1-x, n-x, n+1-x}).  python3 mv.py n"""
import sys, itertools, collections
n = int(sys.argv[1]); sols = collections.defaultdict(list)
for p in itertools.permutations(range(1, n + 1)):
    D = tuple(sorted(p[r] - (r + 1) for r in range(n)))
    if len(set(D)) == n: sols[D].append(p)
G = {k: collections.Counter() for k in ("move", "open", "other")}; A = c3 = mv = 0; ex = {}
for D, S in sols.items():
    Ds = set(D); row = [{s[r] - (r + 1): r + 1 for r in range(n)} for s in S]
    for x, y in itertools.combinations(D, 2):
        if x + 1 in Ds or y - 1 in Ds or y - x < 3: k = "other"
        elif all(z in Ds for z in range(x + 2, y - 1)): k = "move"
        else: k = "open"
        V = sorted({rw[x] + rw[y] for rw in row}); g = max((b - a for a, b in zip(V, V[1:])), default=1)
        G[k][g] += 1
        if g > 2 and (k, g) not in ex: ex[k, g] = (D, x, y, V)
        if k == "move":
            mv += 1; A += V[-1] >= n - 1 - x
            c3 += bool(set(V) & {n + 1 - y, n + 2 - y, n + 3 - y, n - 1 - x, n - x, n + 1 - x})
print(f"n={n}: largest gap by class {{k: dict(v) for k, v in G.items()}}".replace("{k: dict(v) for k, v in G.items()}", str({k: dict(sorted(v.items())) for k, v in G.items()})))
print(f"  move pairs {mv}: (A) holds {A}, Claim 3 holds {c3}")
for k in sorted(ex): print("  ", k, ex[k])
