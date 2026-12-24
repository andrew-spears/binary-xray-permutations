# HIT — a dense subset can absorb arbitrary other stones

Zero-based sums, all distinct. Valid means every first j sum to at
least `j(j−1)`, with equality at the end. Take **any** nonempty subset
T of r targets with successive gaps ≤2; write q for the number outside.

**Proved by hand.** Neither condition below is possible in a shortest
binary counterexample:

1. `r ≥ 2q−1`.
2. `sum(T) ≤ r²`, in either reflection of the board.

For (1) the only smaller binary calls have size ≤q, and for (2) size
q. If we already have a partial placement of the other q targets on
the board, (1) needs **no induction**. For (2) any partial placement of
their reflections on the nonnegative quadrant suffices. We preserve
their sums, **not** necessarily their cells.

In particular (2) excludes `p,…,3p−2` for every p: `r=2p−1` and the
sum is exactly `r²`. This removes the `p ≤ 17` bound for the application
in [STAIRS](../bothends/STAIRS.md), not for its fixed-site pairing
conjecture. We allow the sites to change via [dense replacement](../firing/REPORT.md).

## 1. The rounding bound

Suppose the 2r unused incidences (vertices have capacity two) lie in an
interval of `r+h` sites with `h ≤ ceil(r/2)`. Pair outermost with
outermost and continue inwards. The resulting sums have **range ≤h**.

Indeed, translate the interval to start at zero. Represent the available
incidences by distinct slots in `0,…,2(r+h)−1`, slot j worth `floor(j/2)`.
The sorted slots are `i+d_i`, with `0 ≤ d_i ≤ 2h` nondecreasing.
The pair at `i,2r−1−i` has value `r−1` plus half the sum of its two
d's, rounded either way. These d-sums differ by at most `2h` since
one summand increases and one decreases. Equality requires one summand
to go all the way from 0 to `2h` and the other to stay still; by
monotonicity that other is then 0 or `2h`, so both sums are even.
Thus rounding cannot give a difference of `h+1`.

Let A be the least pair sum. Their total equals that of T. If the
smallest u pairs had strictly smaller total than the first u targets,
the latter would average strictly above A. Distinctness then makes the
last of these targets at least `A+ceil(u/2)`. Similarly the remaining
v targets average strictly below `A+h`, so start at most at
`A+h−ceil(v/2)`. This contradicts strict order since `u+v=r`.
Orient the degree-two graph and spread the r new labels to T by dense
replacement. This proves (1) for a given partial board: take h=q.

## 2. Getting the other stones

**For (2)** reflect the q outsiders in `2(n−1)`, where `n=q+r`.
Their slack over `q(q−1)` is `s=sum(T)−r(r−1) ≤ r`. They meet the
lower prefix bounds as a subset of a reflected valid list. Use the
[partial lift](../escape/REPORT.md#1-degree-interfaces): lower to a
valid q-square, solve it and lift on the nonnegative quadrant. Every
extra incidence at `y ≥ q` costs `y−q` plus at least one unit for
a corresponding missing incidence below q, so `y ≤ q+s−1 < n`.
By [hole compression](../bothends/STAIRS.md#1-one-path-fills-the-deepest-hole)
we may fill both copies of every site below `q−ceil(s/2)`. The same
slack bound keeps the result on board. Reflect back: the free sites
lie in the first `r+ceil(s/2)` positions. Use §1.

**For (1)** we prove a partial-board lemma. Any k selected targets
with `n ≥ 3k−1` can be placed, using smaller squares of size ≤k.
Work by induction on k, empty case immediate. If a selected x lies in
`[2k−2,2n−2k]`, remove it and recurse. Then try

    (floor(x/2)−j, ceil(x/2)+j),   j=0,…,k−1.

They are on board with disjoint supports. Blocking each costs two
used incidences except possibly one loop costing one. We only used
`2k−2`, so insert x.

Otherwise split into low targets ≤`2k−3` and high ones ≥`2n−2k+1`.
Handle low targets in increasing order and high ones by reflection.
For a nonempty side of length a and largest local sum L, place through
the last index i (one-based) with `t_i < 2i−2` by partial lift as
above, or start empty if none. Its coordinates are ≤`t_i`, hence at
most `L/2+a−1/2`. For each subsequent sum at index j use the same
greedy rule with j choices; its coordinates obey that bound too.
The bound is at most `2k−2`, on board. When both sides occur, their
two bounds sum to at most `2k−3+k−1 < n−1`, so they cannot overlap
after reflection. This proves the lemma. Apply it with k=q.

## 3. Sharp limit of the arbitrary-board argument

Take `q ≥ 4`, `r=2q−2`, `n=q+r`. Place loops at `1,…,q`, asking
for the remaining r sums to be consecutive starting at `3q−3`, with
the last `q−3` raised by one. This is binary and valid: the total is
`n(n−1)`, the loop prefixes pass and slack is concave on the final
block. Both unused zeros must meet sites ≤`n−1=3q−3`, so **any**
pairing has its two smallest sums totaling less than the first two
requested. (A zero-zero pair also fails.) Thus we cannot always start
from arbitrary outside cells and then spread only the remaining labels.
The target itself is solvable by the one-large-gap result.

**Recheck:** `python3 agents/absorb/replay.py`. All qualifying proper
dense subsets of all valid lists through n=10, testing (2) in the low
orientation (reflection permutes the inputs), plus the sharpness
examples through q=50. Search only for the smaller induction calls;
all final witnesses checked by label, row and column.
