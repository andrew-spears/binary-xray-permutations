# HIT (proved): every valid word made of two hills with letters in [−2, 2] is solvable

Words as in `docs/notes.md`: e_k = d_k − 2k, d = r + c (rows, columns 1..n). A **hill** (unimodal block) is a maximal stretch
that rises (letters ≥ 0) and then falls (letters ≤ 0); a new hill starts at each positive letter that follows a negative one.
P(A), N(A) = sum of the positive letters / of |negative letters| of A; σ(k) = slack after stone k.

## 1. The criterion: pinned stones plus one chain (special case of Theorem M, `../oddsplit/REPORT3.md`)
Pin a set S of stones on cells, the rest must be a chain (Lemma R′ there). For |S| = m write b_k = #(S before k),
U = multiset {e_k + 2b_k : k ∉ S} and β_v = #{u ∈ U : u < v} (v = 1..2m). If 0 ≤ U ≤ 2m, putting the free rows/columns
around pinned rows {β_{2j−1} + j} and pinned columns {β_{2j} + j} makes the free stones a chain automatically (the free row i has
#{j : β_{2j−1} < i} pinned rows below it, and similarly for columns, so the profile λ_i + γ_i = #{v : β_v < i} has the multiset U).
So the word is solvable if the pinned stones fit on those rows and columns with their own sums d_k.

**Lemma (σ form).** Letters in [−2, 2], pins k_1 < … < k_m cutting the word into gaps G_0 k_1 G_1 … k_m G_m, with G_0 free of
negative letters and G_m free of positive letters. Stone k_j on (β_{2j−1} + j, β_{2j} + j) has sum d_{k_j} exactly when
**N(G_j) = σ(k_j)**. *Proof:* for letters in [−2, 2], β_{2j−1} + β_{2j} = 2|G_{<j−1}| + 2|G_{j−1}| − P(G_{j−1}) + N(G_j), so the sum
condition is e_{k_j} + P(G_{j−1}) = N(G_j); summed over 1..j it is N(G_j) = σ(k_j). ∎
In the mass plane (x = negative mass, y = positive mass so far) the condition reads N(before k_{j+1}) = P(through k_j): a cobweb
staircase between the path of the word and the diagonal. It gets stuck only when a letter −2 skips the x-value it needs.

## 2. Theorem (two hills)
**Every valid word with all letters in [−2, 2] that consists of at most two hills is solvable, at every slack.**

*Proof.* Tight cuts split the word into shorter valid words with fewer hills (one hill: Theorem A, card `uni2`), so assume none.
Hill 1 has positive mass P1 and negative mass N1, first negative letter at f1; hill 2 has last positive letter at l2. Use two pins,
k1 < f1 and k2 ≥ l2 (so G_0 ≥ 0, G_2 ≤ 0). Then σ(k1) = P(≤ k1) and N(G_1) = N1 + b, b = negative mass of l2 … k2 − 1, so the
Lemma needs P(≤ k1) = N1 + b.
- b = 0 (k2 = l2) and b = 1 (k2 just after the first negative letter of hill 2, which is −1 because a letter drops by at most 1,
  and is not the last letter because hill 2 has negative mass P2 + s ≥ 2) are both available.
- The values P(≤ k), 1 ≤ k < f1, run from e_1 to P1 in steps of 0, 1, 2, so they miss no two consecutive integers in [e_1, P1].
- N1 + 1 ≤ P1 (the slack P1 − N1 at the end of hill 1 is ≥ 1, no tight cut) and N1 + 1 ≥ 2 ≥ e_1. If N1 ≥ e_1, one of N1, N1 + 1 is a
  value; otherwise N1 + 1 = e_1 is. ∎

Explicitly (`thm2.py`): k1 = the first stone with P(≤ k1) ∈ {N1, N1 + 1}, b = P(≤ k1) − N1, k2 = the first stone ≥ l2 with
b units of negative mass from l2 to k2 − 1; pin stone k_j on (β_{2j−1} + j, β_{2j} + j); the number of completions is odd.

**New:** the two hills may both contain ±2, so the middle (first letter ≥ 2 to last letter ≤ −2) has two pyramids, which
Theorems 0′ and H do not cover: 18, 371, 5,407 of the 60, 927, 11,144 two-hill words without a tight cut at n = 10, 12, 14
(`newcov.py`), e.g. 1 2 1 0 −1 −1 1 0 −1 −2.

## 3. Tested beyond two hills (letters in [−2, 2], no tight cut)
- Least number of pins (`hills.py`, `pin.py`): ≤ the number of hills for every word with n ≤ 14 (one hill: 1; two hills: 2;
  three hills: 2 or 3; four hills: 2 or 3). All letters, n ≤ 10: at most 2 pins.
- The σ form alone (cobweb, one pin per hill) fails for three hills: 7 words at n = 14 (`../l22`, PR 28); they and the 12 hard
  words of n = 16 have pinned splits with 4 pins, using pin pairs close together whose matching is not the σ one (`hard16.py`).
- Fixed choices of one pin per hill (turn stone, first stone, last positive; with or without stone 1) fail from n = 8–10
  (`rule.py`, `rule2.py`, `rule3.py`).

## 4. What a proof for h hills needs
The cobweb from a pin at height y continues at x = y. Across a vertical run (a rise) every height is available (steps ≤ 2), and every
fall starts with −1, so x = X_j and X_j + 1 are always attained. The two-hill proof uses exactly these facts once. With three or more
hills the staircase can land on a single top height and then on an x skipped by a −2; the failures need two pins close together
(a cluster). A rule for clusters is the open step.

## 5. Recheck (from this directory, about 3 minutes)
```
python3 thm2.py 10        # construction + brute-force odd counts for every two-hill word, n <= 10
python3 thm2.py 14        # construction (with its assertions) for all 11,144 two-hill words at n = 14
python3 check.py 8 all    # pinned splits found by pin.py give odd counts (brute force)
python3 hills.py 12       # least number of pins by number of hills
python3 newcov.py 12      # two-hill words outside Theorems 0' and H
```
