# HIT — two arbitrary large gaps, by shortening a dense block

**Hand theorem.** Every valid binary list with at most **two** gaps
larger than 2 has a permutation. Equivalently the letters `e_i` can
rise twice, with no bound on the rises, lengths or slacks.

Write the strictly increasing sums as `t_i = 2i+e_i`, zero based.
Validity means `H(j) = sum(e[:j]) ≥ 0`, `H(n)=0`. Cut at gaps larger
than 2 to form dense blocks. Inside a block the letters are weakly
decreasing, so H is concave there. We use [dense replacement](../firing/REPORT.md):
in a permutation one may replace any selected sublist by a dense list
of the same total with weakly smaller sorted prefix sums. Other labels
keep their sums, not necessarily their cells.

## Shortening lemma (any number of blocks)

Choose one whole block T of length m, at ranks `[l,u)`. Choose one line:

| new row, column | shift d | pivot P |
|---|---:|---:|
| 0, 0 | 2 | m−1 |
| 0, n−1 | 1 | n−1 |

Require `min T ≤ P ≤ max T` (the pivot need not occur), and

* `H(j) ≥ dj` at block boundaries `j ≤ l`;
* `H(j) ≥ (2−d)(n−j)` at block boundaries `j ≥ u`.

Then we can reduce to a valid binary list of length n−1 with no more
large gaps. **Every solution of the smaller list lifts.** Reflection
gives the other end. In particular a first block longer than the
smallest sum always shortens by the first line.

**Reduction.** Drop P from T. If absent, first change `P−1,P+1` to
`P,P` and drop one. This gives a distinct list B of length `k=m−1`.
Take B as concentrated as possible at fixed total among distinct
integers: whenever the span exceeds k, move two entries one step
towards one another into separate empty sites (use the two outermost
holes and their exterior neighbours). This increases sorted prefix sums
weakly and decreases the sum of squares. At span at most k the list
is unique: consecutive except possibly one gap of 2, the total fixing
the starting point and gap. Leave empty and singleton lists alone.
Thus `B ∪ {P}` with multiplicity is no more spread than T.

Use **B minus 1** for the shorter block, and subtract d from every
outside sum. This preserves strict order at the joins (old gaps ≥3;
B stayed inside the old range) and creates no new large gap. Slack
at a cut j on the left becomes `H(j)−dj`; on the right, at new index
j−1, it becomes `H(j)−(2−d)(n−j)` by the choice of P. This gives
validity by concavity, including the total at the end. For instance
`1,4,5,6,8,9,10,13` shortens at the missing pivot 7 to
`0,4,5,6,7,8,12`.

**Lift.** Insert the indicated row and column: old cells shift by
`(1,d−1)`. Re-pair the shorter block's rows and columns in opposite
order. This only concentrates their sums, since for `a≤b, c≤d'`
the two sums `a+d', b+c` are between `a+c, b+d'`. Thus before
shifting their sums are no more spread than B minus 1.

For opposite ends, add `(0,n−1)` to these shifted cells. The resulting
block sums are no more spread than `B ∪ {P}` and we are done.

For two low ends, the new cell `(0,0)` by itself would be too low.
Write the **unshifted** selected rows and columns in increasing order
as `i+x_i` and `i+y_i`, `0 ≤ i < k`. Both offset lists are nonnegative
and nondecreasing. Opposite pairing gave sums `k−1+x_i+y_{k−1−i}`.
After shifting and adjoining the new row and column the offset lists
are exactly **`(0,x)` and `(0,y)`**. Pair in opposite order again:
the common base is now k. Pairing offsets oppositely only concentrates
their sums compared with keeping the old offset pairs and pairing the
two new zeros together. That comparison list, including the base k,
is the old sums plus 1 and a single k, hence no more spread than
`B ∪ {P}`. This also works for k=0.

In either case use dense replacement on just these m labels to get T.
Comparison by sorted prefix sums is preserved on adjoining a common
entry: minimize over including or excluding that entry.

## Why three blocks always admit a step

Induct on n, starting at `0` (one stone). If neither end shortens by
the first line, the first block length a is at most `t_0` and the last
length b at most `2n−2−t_{n−1}`. One block is impossible by the total.
The first a letters are at least `a,a−1,…,1` termwise; in particular
`H(a) ≥ a`, and symmetrically `H(n−b) ≥ b`.

The center `n−1` cannot lie strictly in the gap after the first
block. Otherwise the remaining `q=n−a` sums are distinct and at
least n, so their excess over the center is at least `q(q+1)/2`.
The first block's deficit is at most `a(q−1)−a(a−1)/2` since it
starts at least at a. The difference of these bounds is
`((q−a)²+n)/2 > 0`, contradicting the total. Reflect for the last gap.
These are all possible large gaps, so a block spans the center.

If this is the middle block, the two slack bounds above give the
second line. If it is the first, we also need `H(a) ≥ n−a`.
For `2a ≥ n` this follows from `H(a) ≥ a`. Otherwise the last letter
of that block is at least `n−2a+1`, hence so are all its letters.
Now `a(n−2a+1)−(n−a) = (a−1)(n−2a) ≥ 0`. Reflect for the last block.
The reduction preserves the induction hypothesis.

**Limit.** With three large gaps the center can lie in the *second*
gap, e.g. `1,4,5,6,7,11,12,13,14,17`. Neither orientation permits
either line, even on an interior block. The list is solvable; this
is not a counterexample to the unrestricted conjecture.

**Recheck:** `python3 agents/twogaps/shorten.py` from root, assertions
on. All qualifying block choices in the two displayed orientations on
all valid binary lists through n=12 (search only on the shorter list),
then the recursive proof without search on every valid list with at
most two large gaps through n=13 by default. Pass a larger limit as
the first argument to extend the recursive sweep. Checks sums by
label and both axes.
