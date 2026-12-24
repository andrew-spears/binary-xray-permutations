# HIT — rectangle factorization and the exact strength of minimum gaps

Take k strictly increasing integer targets on an R by C rectangle, both
dimensions ≥k. Use distinct rows and columns starting at zero; unused
lines are **not prescribed**. Put h=R+C−2k. The necessary bounds are

    sum(first i) ≥ i(i−1),    sum(last i) ≤ i(2k+h−i−1).

**All sizes, proved reductions (not sufficiency).**

* Sufficiency on all rectangles is equivalent to [G1](../slide/REPORT.md),
  the problem with one missing column. The construction works for
  every ordering of the R−k spare rows and C−k spare columns.
* Sufficiency just on squares, allowing any number of unused lines, is
  equivalent to the ordinary full-square conjecture with **at most one**
  doubled sum (all others distinct). Both are equivalent to attainment
  of the [minimum gap bound](REPORT.md) in general, even if one tests
  attainment only for predicted minimum one. So G1 would give the gap
  result without the full Twice conjecture.
* The number of input lists passing the bounds is `[z^k] T(z) C(z)^h`,
  with T the ordinary valid binary input series (constant 1), C Catalan.
  Thus the number of full valid lists of length m with **exactly one**
  doubled sum is `[z^(m−1)] T C² − m [z^m] T`. These count inputs,
  not witnesses, and need no solvability hypothesis.

The reason to look at rectangles rather than pad with more sums is that
the bounds depend only on the **total** number of spare lines. We can
decide which axis gets each spare line *after* splitting the list.

## Split by integer slopes

Put E(j)=sum(first j)−j(j−1), including E(0)=0. For d=0,…,h let b[d]
be the **last** minimum of E(j)−dj. These cuts are nondecreasing
(tilting strictly favors later cuts) and b[h]=k by the upper bound.
Through b[0] we have an ordinary valid list since the minimum is zero.
For each d=1,…,h take the block from a=b[d−1] up to b[d] (half-open),
subtracting 2a+d−1 from every sum. In local coordinates, length l,
its excess is

    e(j) = E(a+j)−E(a)−(d−1)j.

Thus e(j)>0 for j>0, and e(j)−j is minimized at l. This is exactly a
[Catalan core](https://github.com/andrew-spears/binary-xray-permutations/pull/58)
(subtract local index i from each local target to get that report's w).
Empty blocks count. For instance the 5-square partial list `1,5,6`
has E=`0,1,4,6`, cuts `0,1,1,3,3` and cores `1; empty; 1,2; empty`.

Conversely concatenate an ordinary list and h arbitrary cores with
the translations above. Order across blocks is strict: a nonempty
core starts at ≥1 and ends at ≤2l−1 by the two inequalities; the
ordinary part ends at ≤2l−2. On a core numbered r≤d the tilt by d
is minimized at its right end, while on r>d it is strictly minimized
at the left. The ordinary part has a minimum at its right end at
every tilt d≥0. Hence all last minima are as prescribed and the two
bounds hold. This proves the product formula.

## Placing the blocks

Use consecutive disjoint intervals on both axes. Give the ordinary
block a square. Give each core l lines on one axis and l+1 on the
other, in any prescribed order of the spare axes. The two starting
offsets sum to 2a+d−1, exactly the translation. In the larger axis
omit index u=l−e(l), which lies in [0,l]. The G1 lower test is
e(j)≥max(0,j−u) with equality at the end, precisely what we have.
Thus G1 (including ordinary squares) suffices. Conversely on a
k by k+1 rectangle the total forces the missing column; the same
calculation identifies the bounds with G1.

For an m-square group the cores in consecutive pairs instead. Give
each pair with q targets a (q+1)-square. Its local list satisfies the
two bounds for h=2 by the converse above with empty ordinary part.
Append the unique sum making the total q(q+1). Subsets omitting the
new label meet the lower bound directly; for subsets containing it
use the upper bound on the complement. This valid square has at most
one repeat. Solve it if possible and erase the extra label. No call
needs more than k+1 cells, or more than m. In reverse, deleting one
copy of a repeat produces a distinct partial list with one line free
on each axis. Any placement completes by the forced total. Deleting
one sum from an ordinary list works identically. In counting partial
lists of size m−1, each ordinary list arises m ways and each list
with a double arises once, giving the second count.

## Minimum gaps

In the notation of [the gap test](REPORT.md), solve the retained k=m−p
targets in the m-square as above. Pair the unused rows and columns
arbitrarily. If p>0 every new sum is below the first discarded T:
otherwise the retained list plus that sum passes the upper bound,
so replacing the sum by T still passes, a contradiction. Lift those
p labels to the discarded targets as before. This gives at most p
gaps, hence exactly p by the test.

Conversely start with any valid full list of length m with at most
one repeat. Delete a copy of the repeat, or any sum if distinct,
and append 2m−1. This distinct list still passes the lower bound,
and its predicted minimum is one. In a one-gap placement the appended
label must use the gap. The rest lie in the square, so fill the free
row and column to restore the deleted sum. This proves equivalence.

**Recheck** `python3 agents/overflow/rectangles.py` enumerates all
lists for k≤8, h≤4, checks the counts and builds labelled witnesses
for every spare-axis order. It separately uses paired cores and
one-repeat solves to replay the gap construction through m=8 with
targets in 0…2m+2, checking both margins, sums and gaps at each lift.
