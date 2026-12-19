# Anchored solutions and the Jones reduction (Devin, 2026-12-16)

Notation: Jones' labels. Cell (r, c), 1-based, has label r + c − 1. A profile L = (l_1 < … < l_n) is admissible
when every prefix sum is ≥ k² with equality at n. Its letters are d_i = l_i − (2i − 1), the same as our word
letters e_i (l = b − 1 with b = d + n + 1). Slack δ_k = Σ_{i≤k} d_i. *Primitive* = no tight cut.

## 0. Outside result (proved elsewhere, replayed here)

[JD-Jones-ASES/x-ray-lean](https://github.com/JD-Jones-ASES/x-ray-lean), PROOF.md (Sept 2026, Lean-checked, developed
with Codex, no human review claimed). Copied here in our words:

- **Theorem A.** Every valid word with all letters in [−2, 2] is solvable, at every slack.
  (Contains our `pintwo`, `uni2`, `hill2`; settles what `threehill`, the PR #31 pinned splits and the PR #32
  marked-stone hill conjecture were aiming at.)
- **Theorem B.** Letters ≥ −1, or letters ≤ 1, are solvable (our `upone` + mirror), with ≥ 2^u solutions.
- **Theorem C (extension).** L realizable at order n ⇒ {3, 2n+1} ∪ (L + 2) realizable at order n + 2.
- **Least counterexample.** A smallest counterexample to the conjecture has d_1 ≥ 3 or d_n ≤ −3
  (first letter ≥ 3 or last letter ≤ −3).

Proof (PROOF.md §4): strong induction on n, primitive L, so d_1 ∈ {1, 2}, d_n ∈ {−1, −2}.
1. d_n = −1: *promotion*. Child K = (l_1 − 1, l_2, …, l_{n−1}). Its smallest label is 1 or 2, so its cell is
   (1,1), (1,2) or (2,1); transpose to put it at (1, b). Delete it, shift every other cell by (−1, +1) on the
   (n)-board, add the edges {1, b+1} and {n−1, n}, orient the cycles.
2. d_1 = 1, d_n = −2: reflect, Case 1.
3. d_1 = 2, d_n = −2, all internal slacks ≥ 2: K = (l_2 − 2, …, l_{n−1} − 2) at order n − 2, then Theorem C.
4. d_1 = 2, d_n = −2, some internal slack 1: S = (2, l_2, …, l_{n−1}, 2n − 2) has a zero cut; realize the blocks,
   transpose the first block so it holds (1, 2) and the last so it holds (n − 1, n). *Compression*: delete those two
   cells, shift the rest by (−1, +1), add {1, 3} and {n − 2, n}, orient.
For the least counterexample, the same four cases work whenever l_1 ≤ 3 and l_n ≥ 2n − 3: the extreme labels
force the cells that promotion and compression need.

I read the argument and it holds. Independent replay of the construction (jones.py): **HIT**, every admissible
profile with letters in [−2, 2] for n ≤ 13 (29,418 at n = 13) is realized by the four cases, and 50 random primitive
words at n = 30 (`python3 agents/anchor/jones_rnd.py 30 50 1`). Recheck: `python3 agents/anchor/jones.py 12` (≈ 1 min).

## 1. Anchors (tested only)

The only thing that stops the four cases at a first letter ≥ 3 is that the smallest label (≥ 3) no longer forces
its cell onto the boundary. Define, for a solution p of L:
- **I1** (anchor): the cell with the smallest label is in row 1 or column 1 (the lowest stone sits at an end of
  its diagonal).
- **I3**: I1, and the cell with the largest label is in row n or column n.
- **I2** (compatible anchors): cells (1, l_1) and (l_n − n + 1, n) both used, or both transposed.

**HIT (tested).** Every primitive admissible profile with n ≤ 13 (19,715 at n = 13) has a solution with I1, and
one with I3. I2 fails only for (1, 0^{n−2}, −1) with n even (n = 4…12) and (2, 1, 0, 0, −1, −2).
Recheck: `python3 agents/anchor/anchor2.py 12` (≈ 1 min; 13 takes ≈ 5 min).

Why it matters. Promotion needs only I1 for the child, for any first letter. So:
**I1 for every valid word ⇒ the conjecture for every word ending in −1 (or starting with 1).**
Promotion and compression always *produce* I3 (the new extreme edges {1, l_1} and {·, n} touch the boundary
vertices), so I3 is the right shape for an invariant. The extension of Case 3 does not (label 3 can land on (2, 2)).

## 2. Compression chains (tested only; a reformulation, not a proof)

For primitive L let j = min internal slack and N = (l_1 − j, l_2, …, l_{n−1}, l_n + j). Then N is admissible
with a zero cut, and L is N compressed j times. Each compression needs I2 of its input and the output has I3.
So the conjecture follows if the I2 can be kept along the chain. Exact walk criterion (proved, easy):
compressing a solution q with q(1) = b, q(c) = n gives an output with I2 iff the walk x_0 = b + 2,
x_{i+1} = q(x_i) + 2 reaches row c before it reaches n + 1 (the two new edges always lie in one cycle).

Data (chain.py, all orientations searched):

| n | primitive | chain works | fails |
|---|---|---|---|
| ≤ 5 | 5 | 5 | 0 |
| 6 | 7 | 6 | (2,1,0,0,−1,−2) |
| 8 | 61 | 59 | (2,2,1,0,0,−1,−2,−2), (3,2,1,0,0,−1,−2,−3) |
| 10 | 573 | 571 | 2, both 2 1 … −1 −2 |
| 11 | 1,835 | 1,833 | 2, both 2 1 … −1 −2 |
| 12 | 5,969 | 5,965 | 4, all 2 … −2 |

Every failure with first letter 2 and last −2 has j = 2, so Case 3 (extension) covers it. Through n = 12 the only
profile that neither the chain nor Jones' cases reach is (3, 2, 1, 0, 0, −1, −2, −3).
Recheck: `python3 agents/anchor/chain.py 10` (≈ 2 min).

**NOTHING: no selection-free version.** "Every I2 solution of N survives the chain" is false from n = 5
(chainall.py): (2, 1, 0, −1, −2) survives for 1 of 2, the centre word (4,3,2,1,0,−1,−2,−3,−4) for 3 of 28,
(2, 1, 0, 0, −1, −2) for none. So a proof by chains needs a rule choosing the block solutions of N, and the choice
depends on the whole word: the same obstruction as every earlier branch. Promotion-based invariants fail the same
way (closure.py: I2 is produced by every child solution for only 7–10 primitive profiles per size n ≤ 10).

## 3. Side note: symmetric pairing (NOTHING)

Generalising the symmetric-D pairing problem (one free point, pair the rest with differences L) from {1…n} to an
arbitrary point set P with the analogous top-K density condition is false: 11,444 of 30,246 density-passing random
samples (|P| = 7, coordinates ≤ 12) have no pairing for any free point, e.g. P = {1,2,4,5,7,8,12}, L = {1,5,8}.
Recheck: `python3 agents/skolem/genP.py 12 7 40000 1` (≈ 1 min).

## Files
anchor.py (I1–I3 by enumeration), anchor2.py (fast I1/I2), closure.py (promotion/compression with anchors),
chain.py / chain12.txt (compression chains), chainall.py, jones.py / jones_rnd.py (replay of Theorem A).
