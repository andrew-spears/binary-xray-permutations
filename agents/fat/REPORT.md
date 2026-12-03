# T11 (universal cut states): where the cut intersections come from

Notation as in `docs/notation.md`. For l ∈ {0, 1} let I_l(s) = ⋂ ∅·x over legal beginnings x with σ(x) = s, last
letter l and all prefix slacks ≤ B. A universal cut state at slack s is a pattern in I_1(s) ∩ I_0(s)ᵀ (T11).
Everything below is TESTED only.

## HIT (empirical): nonnegative beginnings decide I_0(s) and I_1(s), slack ≤ 26

**Claim (NONNEG-∩).** For l ∈ {0, 1}, I_l(s) is unchanged if x ranges only over beginnings whose letters are all ≥ 0.

**Range.** Every s ≤ 26, all beginnings with prefix slacks ≤ 26 (bound B = 26).

This is weaker than NONNEG (`agents/nonneg/NOTES.md`: each ∅·x contains some ∅·x′ with x′ nonnegative), which fails at
slack 26 for l = 1 (`agents/peak/REPORT.md` §2). The one set at (26, 1) that no nonnegative set lies inside (1,194
inclusion-minimal sets in all versus 1,193 from nonnegative beginnings) does not shrink the intersection. So the
intersection form survives where the inclusion form dies.

**Consequence.** If NONNEG-∩ holds for all s, T11 only has to be checked against beginnings with letters ≥ 0 and
(by the mirror law) endings with letters ≤ 0.

**Recheck.** `cd agents/fat && g++ -O2 -o cutpos cutpos.cpp && ./cutpos 22 0` (about 3 minutes, all s ≤ 22, both
l). Bound 26: `./cutpos 26 0` (7 minutes, 3.8 GB). Outputs: `cp22_0.txt`, `cp26_0.txt`.

## Observations (tested, no claim yet)

- **The ending-in-1 side binds.** |I_1(s)| = 2, 4, 4, 8, 6, 2, 8, 18, 12, 18, 22, 32, 40, 62, 60, 126, 190, 248, 356,
  460, 542, 1330, 2078, 2972, 3916, 5898 for s = 1…26, against |I_0(s)| = 518 at s = 12 and 48,129 at s = 26.
  Slack 6 is the tightest point: U(6) = {21 | 3, 3 | 21}.
- **Positive beginnings almost decide I_1.** Restricting to letters ≥ 1 leaves I_1(s) unchanged for every s ≤ 22 except
  s = 5, 15, 20, 22, where 4, 2, 2, 2 extra patterns survive (e.g. 3 | 11 at s = 5, killed by 1 1 1 1 0 1;
  3 | 5331 at s = 15). `./cutpos 22 1`, output `cp22_1.txt`. The non-positive beginnings that matter end in … 0 1.
- **The restrictive beginnings are steep.** The inclusion-minimal sets at s = 12 come from words such as 3 2 1 3 2 1,
  4 3 2 2 1, 3 3 3 2 1, 2 4 3 2 1 (`minimal.py 12`). In the bijection picture (row set A, column set B, sums
  d_k = 2k + e_k), a falling run k, k−1, …, 1 asks for k consecutive sums, so the binding words ask for long blocks of
  consecutive sums.
- `fat.py B`: universal states sit among central patterns with largest part 4–5 at s = 12; no shape rule found.
- `dom.py B`: the per-word form with positive x′ fails already at s = 5 (1 1 1 1 0 1), as expected from NONNEG.

## Files
`cutpos.cpp` (copy of `../peak/cut_check.cpp` with a lower letter bound LOW and the intersection comparison),
`pos.py`, `dom.py`, `minimal.py`, `fat.py`, `pyr.py` (Python, small slack), `cc20.txt` (`../peak/cut_check 20 1 0 0 0 1`).

## NOTHING (2026-12-03): no rule for U(s) from neighbouring slacks, dimension or a box
All from `dump22.txt` (bound 22). Much of this repeats `../universal/REPORT.md` §2 by a different route; it confirms it.
- **Neighbouring slacks do not feed U.** |U(s)·e ∩ U(s+e)| is 0 for e = 1 at s = 5, 10, 12 and small elsewhere
  (e.g. 4 of 78 at s = 15 → 16); the same for e = −1, 0, 2, 3 (`python3 chain.py dump22.txt`).
- **Not the most balanced states.** The best-ranked universal state by dim(λ|μ) is rank 0 only for s ≤ 4 and
  rank 4–84 for 5 ≤ s ≤ 20 (`python3 canon.py dump22.txt`, 4 min).
- **The trivial conditions explain about 3 %.** B(s) = both diagrams in an (a+1)×(a+1) box (a+1 = fewest letters of a
  beginning ending in 1), charges in {−1, 0, 1} with sum ≡ s mod 2, λ ≠ μ. U(s) ⊆ B(s) for every s ≤ 22, but
  |U|/|B| = 0.02–0.04 from s = 9 on (I_1 alone: 0.03–0.06) (`python3 box.py dump22.txt`).
- **Greedy covers are long.** `GREEDY=1 ./cutpos 18 1`: the first two words are always the shortest beginning
  (a staircase with a small first letter) and 1^s; after that the cover keeps needing new steep words (20+ at s = 12).
