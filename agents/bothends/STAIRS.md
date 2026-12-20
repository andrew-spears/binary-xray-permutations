# HIT — halve the depth of the holes, then pair the remaining sites

**Hand lemma, all slacks.** Take any partial placement: `M` cells
in distinct nonnegative rows and distinct nonnegative columns. Its
slack `s` is the sum of the cell sums minus `M(M−1)`. We can keep
all sums and make every site **below `M−ceil(s/2)`** used as both a
row and a column. Neither a bound on coordinates nor distinct sums
are required.

**Application with a finite check.** For `1 ≤ p ≤ 17`, put `m=2p−1`.
The `m` consecutive sums `p..3p−2` fit next to **any** reflected
partial placement at slack `m`. This rules out these sums as a subset
of any least binary counterexample (also from the high end). No bound
on the size or the other letters. The pairing step for general `p`
is open.

## 1. One path fills the deepest hole

Compare the two axes with two copies of `0..M−1`. The slack is the
sum of `M−x` over missing sites `x<M` plus `y−M` over extra sites
`y≥M`, counting multiplicities. Suppose the deepest hole has depth
`d>ceil(s/2)`, at `x=M−d`. Another hole at or below `x+1` would
cost at least `2d−1>s`. Thus the hole is single, and after transposing
if needed, column `x` is absent and row `x+1` present.

Draw the arcs `r → c+1`. Site `x+1` is a source. Its path must end
at some `t≥x+2` because no smaller site lacks a row. Reverse the
whole path, replacing each cell by `(c+1,r−1)`. All tails are positive
(the initial one is, the others had incoming arcs). This preserves
sums, loses row `x+1` and column `t−1`, and gains row `t` and column
`x`. So the deepest hole disappears and any new holes are strictly
shallower. Iterate.

## 2. The residual problem

**Pairing conjecture.** For `m=2p−1`, take any multiset of `2m`
integers in `0..m+p−1`, multiplicities at most two, with sum `m²`.
They can be paired to give the sums `p..3p−2`, once each.

Example: `p=3`, start with two copies of `0..4`, replace a 2 by
7. One pairing is
`(1,2) (0,4) (1,4) (3,3) (0,7)`.

To see why this suffices, take a partial placement of `M` cells at
slack `m` and put `n=M+m`. By the slack formula every extra site is
at most `M+m−1` (an extra requires at least one hole). Apply §1,
then reflect both axes in `n−1`. Every site at least `m+p` on
the board now has both incidences. Of two copies of `0..n−1` there
remain `2m` unused incidences. They sum to

```
n(n−1) − (2M(n−1) − M(M−1) − m) = m².
```

Pair them as conjectured. In the resulting graph of unordered cells
every vertex has degree two, loops counting twice. Orient each cycle
to get a permutation. This may reorient cells of the original partial
placement, but does not change their sums.

In a least counterexample containing the indicated sums, delete them
and reflect the rest. Every prefix of those remaining sums still
satisfies the lower Landau inequality (its ith smallest sum is no
smaller than before deletion in the reflected target). The total slack
of the remainder is `m`, by the same calculation. This shorter list
has a partial placement by [the lowering and lifting argument,
§1](../escape/REPORT.md): lower to total slack zero while preserving
valid prefixes and strict order, solve by minimality and undo each
lowering by a path lift. Thus the conjectured pairing would contradict
minimality. The selected sums need not have been first in the list.

## 3. Finite proof for p through 17

Run `python3 stairs.py 17` here (about two minutes, no packages).
The number of input multisets for successive `p` is

```
1 4 11 29 69 149 307 605 1142 2092 3730 6485 11045 18464 30337 49100 78379
```

Relative to two copies of `0..m−1`, list the `h` missing sites by
their depths `m−x` and the `h` extra sites by their offsets `y−m`.
These nonnegative lists together sum to `m`, depths positive and
offsets at most `p−1`, so `1≤h≤m`. This enumerates each multiset
once. A separate coefficient recurrence checks the count directly,
choosing 0, 1 or 2 copies of each successive integer. The pairing
search removes the largest site and tries every possible partner
until successful. The output pairs are checked against **both**
the original multiset and the exact interval of sums.
