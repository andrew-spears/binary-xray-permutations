# NOTHING (for the target) + one proved reformulation: letters in [−2, 2] by odd splits

**Target.** Every valid word with all letters in {−2, …, 2} is solvable. One hill is proved (Theorems A/H, card `uni2`, `hill2`);
several hills are open. The route: an RR-split (Theorem E of `../oddsplit/REPORT.md`) chosen by an explicit rule.

**Verdict.** No rule found. Every family of RR-splits simple enough to describe fails at the next length, and the size of S
needed grows (4–5 stones for three hills at n = 16). Full RR-splits still exist in every case tested. This is the "simultaneous
repair of jumps" obstruction of `../oddsplit/REPORT2.md` §7, now with explicit counterexamples for letters in [−2, 2].

## 1. Proved: the σ form of an I-split for letters in [−2, 2]
Let S = k_1 < … < k_m cut the word into gaps A_0 k_1 A_1 … k_m A_m; P(A), N(A) = sum of positive letters / of |negative letters|
of A; σ(k) = slack through stone k. For letters in [−2, 2] every clamp in REPORT2 Proposition 1 is 0 or the letter itself
(σ ≥ 1 stone of S in between kills a letter ≤ 2), so S is an I-split (interleaved pairing) iff
- A_0 has no negative letter and A_m no positive letter (window), and
- **N(A_j) = σ(k_j) for every j** (the j-th balance equation e_{k_j} + P(A_{j−1}) = N(A_j), summed over 1..j).

Equivalently, with P(p), N(p) the cumulative positive / negative masses through p and N′(p) = N(p − 1):
**N′(k_{j+1}) = P(k_j) for j = 0..m**, k_0 = 0, k_{m+1} = n + 1. So an I-split is a staircase between the two cumulative mass
curves, and it fails exactly when every reachable value P(k_j) is skipped by N′ (a letter −2 takes N from v − 1 to v + 1).
(`bal.py`: every S it finds passes `ext.crit`.)

## 2. Tested: how far the simple families go (valid words, letters in [−2, 2], no tight cut)
| family of S | n ≤ 12 | n = 14 | n = 16 |
|---|---|---|---|
| σ form (interleaved pairing) | all | fails 7 of 28,606 | — |
| σ form + one isolated swap (below) | all | all | fails 12 of 248,158 |
| any RR-split | all (`l22.py`, `../oddsplit`) | all (`../oddsplit` esplit, all words) | the 12 failures: all have one, least \|S\| = 4 (11 words) or 5 (1) |

*Swap:* pair (N_{2i−1}, N_{2i+1}), (N_{2i}, N_{2i+2}) instead of the interleaved pairs. For letters in [−2, 2] this changes the σ
equation of one stone k_j to σ(k_j) − N(A_j) = δ_j, δ_j = #0(A_j) + #2(A_{j−1}) + #(−2)(A_{j+1}); no two consecutive swaps,
j < m. Sound for every (word, S) with n ≤ 9 (`sound.py`: 1,927 pairs at n = 9, all RR).

First failures: σ form, `2 1 0 −1 2 1 0 −1 −2 0 1 0 −1 −2` (RR-split S = {3, 5, 14}, pairing LGLLGG); swap form,
`2 1 0 −1 0 0 2 1 0 −1 −2 0 1 0 −1 −2` (S = {1, 5, 7, 16}, pairing LGLLGLGG: a chain of swaps) and
`2 1 0 −1 0 2 1 0 0 −1 −2 0 1 0 −1 −2` (least |S| = 5, S = {1, 5, 8, 11, 13}). All failures are three-hill words.

## 3. Why the families keep failing
With T_i = number of letters in gaps of level > i (level = stones of S after the gap), the 2m values N_i are T_{i−1} plus a
local correction in [−2, 2], and the targets are 2T_{i−1} + e. A non-interleaved pairing mixes two levels, so it only works
across short gaps; a run of short gaps is a cluster of stones whose equations are solved jointly. In RR-splits with dense S the
mismatch σ(k_j) − N(A_j) is always ≥ 0 and goes up to 7 on empty gaps (`measure.py 9`), so clusters are common. Each larger
cluster type fixes the failures of the previous family and fails at the next length; a proof needs the full pairing problem.

Also ruled out: S = {k : e_k ∈ X} for a fixed letter class X covers at most 158 of 417 words at n = 10 (`canon.py`).

## 4. Recheck (from this directory, about 4 minutes in total)
```
python3 bal.py 14     # sigma form: 7 failures at n = 14, every split found is RR
python3 gen.py 14     # with swaps: no failure at n = 14 (5 s)
python3 gen.py 16     # 12 failures at n = 16 (1 min)
python3 least16.py    # each of the 12 has an RR-split, least |S| 4 or 5 (2-3 min)
python3 sound.py 9    # swap form is sound for n <= 9
```
