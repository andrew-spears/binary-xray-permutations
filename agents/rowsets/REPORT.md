# NOTHING (branch verdict) + one tested strengthening: universally good solutions for the minimal-move repair

Continues `../hallwalk/REPORT.md` (Claims 2, 3, 5). Board language there: d = c − r; a move takes the stones X, Y on x < y to
x + 1, y − 1; the repair with line s works when s1 = r_X + c_Y − 1 or s2 = r_Y + c_X + 1 is in {n, n + 1, n + 2} (Claim 2).
**Good for a move** = that window holds. Branch question: is there an invariant along moves that a proof could carry?

## 1. Tested: universally good solutions exist (n ≤ 10)
G(D) = solutions of D that are good for **every** move out of D at once. G(D) is nonempty for every valid D with n ≤ 10
(`gclose.py`, 1,486 sets at n = 10); the smallest share of G in all solutions is 0.093 at n = 9 (`one.py`). This is stronger than
Claim 3 (one solution per move) and, like it, implies the conjecture by induction on moves. It is a static class: no rule, no path.

## 2. Tested: how far G is closed under moves (every move P → D, P the parent)
| statement | holds for | first failure |
|---|---|---|
| L1: every p ∈ G(P) has a repair in G(D) | n ≤ 6 | n = 7, P = (−5, −4, −1, 1, 2, 3, 4), move (−4, −1) |
| L2: some p ∈ G(P) has a repair in G(D) | n ≤ 9 | n = 10, 2 of 3,756 moves: P = (−8, −6, −4, −2, −1, 1, 3, 4, 5, 8), move (−4, 1) |
| L2 for the first-run parent of D | n ≤ 9 | n = 10, 1 of 1,485 sets: D = (−8, −6, −3, −2, −1, 0, 3, 4, 5, 8) |
| L3: some parent of D satisfies L2 | n ≤ 10 | — |
| carry only good solutions along the first-run path | n ≤ 7 | n = 8, 15 of 167 sets empty |
| carry only good solutions over every parent | n ≤ 9 | n = 10, 2 of 1,486 sets empty, first (−8, −5, −3, −1, 0, 1, 2, 3, 4, 7) |
| largest self-sustaining class (every member, every move; `hfix.py`) | n ≤ 6 | n = 7: start solution dropped |

In L1 failures the moves that the repaired solution violates are almost always new moves, with an end on x + 1 or y − 1
(324 of 340 at n = 8, `l1fail.py`): goodness for the untouched moves usually survives the repair.

## 3. Static structure of the solution set (the other way to prove Claim 3)
Claim 3 is (A) max over solutions of r_X + r_Y ≥ n − 1 − x and (B) the set of values r_X + r_Y has no gap of 3 or more except
when it is {a, a + 4}. (B) is special to move pairs: for pairs with x + 1 or y − 1 in D gaps of 3 occur (`mv.py`, n ≤ 9).
Single-stone row sets are not intervals (`rs.py`). Loop reflections (Claim 1 (a)) do not give a local ascent of r_X + r_Y: 660 of
2,680 non-maximal (move, solution) pairs at n = 8 have no loop reflection raising it (`asc.py`). So (B) does not come from loops.
Potentials: Σ r·c is constant over the solutions of D (Σ d² is fixed), so it cannot pick a solution; inversions and lexicographic
order pick a universally good solution for 148 of 152 and 50 of 51 sets (n = 8, 7) (`argmax.py`).

## 4. Verdict for the minimal-move branch
Every rule-free closure tried fails at small n (L1 at 7, the self-sustaining class at 7, carried good sets on a fixed path at 8,
L2 and carried good sets over every parent at 10). What survives needs a choice of parent per arrangement (L3, Claim 5 for the first-run rule), which is no easier than
Claim 3 itself, and no tested statistic describes the solutions that work. Together with the dead ends already in
`../hallwalk/REPORT.md` (sources of the repair graph, loops, one solution per arrangement, arbitrary paths), I see no invariant on
this route that a proof could carry. The open cards stay open: Claim 3 (`hallnear`), Claim 5 (`halltree`), and now G(D) ≠ ∅.

## 5. Recheck (from this directory)
```
python3 one.py 9          # G nonempty, n <= 9 (1 min)
python3 gclose.py 9       # L1 / L2 / L3 for n <= 9 (3 min); NMIN=10 python3 gclose.py 10 for n = 10 (about 15 min)
python3 gfirst.py 9       # first-run parent satisfies L2, n <= 9 (2 min)
python3 gtree.py 8        # carrying good solutions along the first-run path fails at n = 8
python3 hfix.py 7         # self-sustaining class loses the start at n = 7
python3 mv.py 8; python3 asc.py 8
```
