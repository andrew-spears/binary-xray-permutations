# HIT — exact transport between adjacent G1 holes

Instead of fixing two holes as in [Slide](REPORT.md), let the paths
choose **both** missing columns. A single path condition then counts
solutions on two different boards, with no loss and no factor of two.

## Bijection (all sizes, repeats allowed)

G(h) uses rows 0…m−1 and columns 0…m except h. All cells have permanent
labels. Fix m−1 other sums D, and a mark with sum s=m²−h−sum(D).
Write W(h) for the witness count. For 0≤h<m these counts are equal:

1. Witnesses at h with mark on the path h→m in arcs `r → c`.
2. Placements of D on rows 0…m−1 except h, using any m−1 distinct
   columns in 0…m.
3. Witnesses at h+1 (mark now s−1) with mark on the path h→−1 in
   arcs `r → c−1`.

Call the common count E(h), with E(−1)=E(m)=0. In (2) the two free
columns x,y satisfy x+y=s. For k=0,1 use arcs `r → c−k`. The sources
are x−k and y−k, the sinks h and (m if k=0, −1 if k=1), counting
overlaps as length-zero paths. Name x so x−k leads to h. Reverse
that path by `(r,c) → (c−k,r+k)`, then add `(x−k,y)` as the mark.
The reversed path starts at h; the mark connects its end to the
other path. All reversed coordinates are legal since the path stays
in 0…m−1. This gives (1) for k=0 or (3) for k=1. In reverse erase
the mark and reverse exactly the path prefix before it. This also
explains why the inverse preserves IDs even at repeated sums.

## Propagation (proved)

At a fixed h, sum over all W(h) witnesses, using the mark (r,c):

    W(h) = sum_{mark on ordinary path} (c−r)
         + sum_{mark on shifted path} (r+1−c).

Indeed the two weights add to 1. Off the indicated path the mark is
on a cycle: reversing just that cycle negates its weight. At h=m the
ordinary path is empty, and at h=0 the shifted path is empty.
In particular `W(h) ≤ m(E(h)+E(h−1))`. A nonempty fibre has a neighbour
with at least `W(h)/(2m)` witnesses, without requiring distinctness.
There is also a constructive way to find a neighbour: on neither path,
reverse the ordinary cycle then the shifted cycle of the mark, stopping
on exposure. If both reversals run, the marked row decreases by one.

## Missing step (open for binary neighbours)

Conjecture: E(h)>0 whenever **both** labelled inputs are binary and
Landau valid. This would prove G1. In fact it suffices to require the
implication from W(h)>0 and only for s strictly largest with s−1 still
strictly largest. Induct on m, first solving squares from smaller G1
as in [Slide](REPORT.md), then on the hole H starting at 0. Split
tight cuts into smaller boards. For strict G(H) with H>0, increase
the largest target by one and set h=H−1. Proper prefix needs rise by
at most one, paid by strictness; the total is exact. Solve by induction,
expose that largest label if possible and apply the bijection.

Equivalently the full conjectured E test takes increasing D, with
neither s nor s−1 present, and requires the lower and upper bounds
from the margins in (2): for each j,

    sum(first j) ≥ j(j−1) + max(0,j−h),
    sum(last j)  ≤ j(2m−j) − max(0,j−(m−1−h)).

Indeed among subsets omitting the mark the stronger lower bound is
G(h)'s and the stronger upper bound G(h+1)'s. Subsets containing it
are covered by complements. At j=m−1 these imply 1≤s≤2m−1.

**Stronger finite observation.** Through m=14 every binary pair passing
these bounds admits (2) with |x−y|≤4. For an extreme mark (in particular
the largest, all the induction needs), **the closest possible distinct
pair works**: x=floor((s−1)/2), y=s−x. Thus the search for an exposure
can conjecturally be replaced by one prescribed board. At an interior
mark 4 is necessary: m=5,h=1,D=(1,5,6,8) has only the columns
`1,3,5,2` in row order, missing 0 and 4 (try both choices for sum 5
after 1 forces (0,1)).

**NOTHING — automatic iteration.** At m=5, h=1, targets 2,3,5,6,8
marked at 8, the complete permutation lists are
`25304, 34052, 35024, 52034` (row order). Only the second exposes 8
to the right; only the first and fourth expose it to the left.
Thus one cannot cross two successive edges by this bijection alone,
even with all three lists binary. And the binary restriction matters:
at m=3,h=1,D=(1,3),s=4 the bounds pass but (2) needs rows 0,2,
forcing column 1 twice.

**Recheck from repo root:**

* `python3 agents/slide/flow.py` replays both directions by label on
  all permutations with every hole and every exposed mark through
  m=7, including repeats. Checks the weight identity independently.
* `g++ -O3 -std=c++17 agents/slide/ports.cpp -o /tmp/xray-flow && /tmp/xray-flow`
  enumerates increasing D satisfying both bounds through m=14 and
  verifies each returned witness (28,477,042 binary pairs at m=14).
  Columns: m, binary pairs passing the stronger test, failures with
  unrestricted distance when at least one neighbour repeats. At each
  search node the omitted pair must still sum to s. For lower-bound
  pruning remove the closest such pair: this minimizes every retained
  prefix sum. Indeed replacing a closer omitted pair by a wider one
  puts the closer pair back instead of the wider, which can only
  increase the minimum sum of each subset size. Finite evidence only.
