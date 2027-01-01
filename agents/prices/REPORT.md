# HIT — common optimal prices, but a linear loss on a single flip

Use the [surplus problem](../surplus/REPORT.md), `1 ≤ x < y ≤ m−2`,
`n=m+1`. Order the `2n` slots (two of each vertex `0..m−1`, plus x,y).
Write P(k) for the sum of the first k slots and U(j) for the sum of
the first j distinct increasing target sums T. Assume validity
`S(j)=U(j)−P(2j) ≥ 0`, `S(n)=0` and guards `x ≤ min T`, `max T ≤ m−1+y`.
P(2j) is the prefix total of the two sorted margins: their j-smallest
entries together are the 2j cheapest slots. Measure length by `sum |b−a|`.
Call `(x,y)` inner and `(x−1,y+1)` outer.

* **All sizes:** the maximum fractional length at both levels is
  certified by **one common partition**. The integral *flow relaxation*
  can go between optima by one augmenting path.
* **All lengths, peak S ≤ 6** (finite proof): there exists an actual
  inner solution attaining that bound with an edge-distinct trail
  `x ⇒ y+1`. In particular this proves [B's (M)](https://github.com/andrew-spears/binary-xray-permutations/blob/claude/round2-b/agents/round2-b/REPORT.md)
  in this range without assuming nonemptiness.
* **Not even at peak 4** can one insist on landing at an outer maximum.
  The best flip from any inner maximum can fall short by a linear
  amount. This is consistent with (M): it allows choosing afresh.
  Unbounded (M) and binary existence remain open.

## 1. The price certificate

For a partition of the ranks into parts `[i,j)`, the upper bound is

    U(n) − 2 sum_parts [P(i+j) − U(i)].                      (1)

Indeed write each pair `a≤b`. All slots through rank i (i labels),
plus the small ends of this part, cost at least P(i+j). Sum over
parts to bound `sum a` from below. Equality requires exactly the
cheapest slots up to ties in every such test. This works for unordered
fractional cells too: each target gets mass one on cells of its sum,
and total expected incidence counts are prescribed, loops counting twice.
No fractional orientation claim is needed.

**Why the minimum is exact fractionally.** Here are the modifications
to the [flow proof](../distance/REPORT.md) and [rank conversion](../distance/STRIP.md).
Let `G(k)=sum_slots (k−v)_+`, `H(k)=sum_T (k−t)_+`, `F(t)=#targets ≤ t`.
Allow also the midpoint of the two incidence vectors (multiplicities
averaged). The expansion arcs `i→j`, `0≤i<j≤m−2`, `i+j+1 in T` are
unchanged. Starting each cell at its center, a used expansion
`(i+1,j)→(i,j+1)` adds two length units. Prescribe net outflows

    b_i = #slots ≤ i − F(2i) − F(2i+1),
    B(k) = sum_{i<k} b_i = G(k) − H(2k).

B is nonnegative: for r targets below 2k, `G(k)≥2rk−P(2r)≥H(2k)`;
outer prefix costs only decrease, and interpolate G at the midpoint.
`B(0)=B(m−1)=0`. For a partition of the flow vertices into intervals,
charge internal available arcs plus B at internal cuts. The minimum
charge is still attained by a nested fractional flow. In the linked
proof replace `2(i+1)` everywhere by `#slots ≤ i`: the suffix inequality
only uses B nonnegative, and on a pooled group
`#slots ≤ i − F(i+t) − F(i+s)` is nondecreasing because each site has
mass at least two and sums are distinct. This is the only multiplicity
requirement. Nesting means expansion probabilities decrease from
the center out along each label, giving fractional cells of exact sums.
Dropping nesting, integer balances admit an integral optimum by flow
integrality, also for doubled midpoint data with capacity two.

In length units (odd count plus twice charge) the flow partition costs

    sum_[l,r) [G(l)+G(r)−2H(l+r)].

For one block expand every cell to the boundary; splitting a block
at k adds twice B(k) minus twice
`H(k+r)−H(l+r)−H(2k)+H(l+k)`, the internal arcs crossing k.
Replace `−H(l+r)` by `min_j [U(j)−j(l+r)]`, choosing nondecreasing
j's, e.g. F(l+r). Insert virtual ranks 0 and n at the ends.
At the inner and outer levels this gives `U(n)` plus twice the sum
of U at the chosen j's and twice the sum over consecutive i,j of

    G(z) − (i+j)z ≥ −P(i+j)

at the shared boundary z (exterior boundaries 0 and m−1; use
`G(m−1)=2n(m−1)−U(n)`). Thus the cost is at least (1), allowing
empty parts, which can only add `2S(i)`. Together with the upper
bound this proves equality.

**Common partition.** Double an optimal midpoint flow. Split off
one copy of each doubled arc to each level. The single arcs have odd
undirected degree precisely at `x−1,y` because the balance change is
`+1` at x−1 and `−1` at y. Orient them along a path from x−1 to y
and cycles. Assign each single arc to outer if its original direction
agrees with that orientation, inner otherwise. The sum and difference
of the balances are correct. The two lengths average to the midpoint
optimum; averaging endpoint optima gives the reverse inequality.
Hence both flows are optimal, and any minimizing midpoint **flow**
partition minimizes at both ends (each cost is affine in G).
The same choices F(l+r) therefore give a common **rank** partition.
The length gain is twice the number of its parts with
`2x+1 ≤ i+j ≤ 2y+3`, exactly where P(i+j) drops by one.

Each residual cycle in the split has zero gain: exchanging it in
either direction preserves feasibility, so neither optimum can improve.
Thus a single residual path suffices **without nesting**. The split
does not guarantee a simultaneous pair of actual placements.

## 2. Finite proof of (M) through peak 6

**Trail test.** Two placements differing by at most one on each
sorted endpoint certify the trail. Each changed label takes some
`(a,b)` to `(a−1,b+1)` with either original ordering. Draw `a→b+1`.
Counting incidence changes below each threshold gives outdegree minus
indegree `1_x−1_{y+1}`. Take a simple path; every arc has a different
label. Flipping just that path works. If the start is longest, dropping
the remaining cycles cannot decrease the resulting length: those
cycles alone would be a same-level edit. Conversely a trail gives such
a unit edit. All resulting unordered solutions orient as usual from
one odd vertex to the other, then on cycles.

**Invariant.** `closure.py` reads any allowed list left to right.
After k labels store slack h, x and y relative to k (clip x below −1
and y below −3), and the minimum next target relative to 2k. Keep a
set of options for that prefix. Each is a pair of residual slot lists
u,v (inner, outer), offsets from k, and three inner bounds:

* `top` bounds above the ends used before the current part and the
  small ends in it;
* `low` bounds below the large ends in the part;
* `used` bounds above all ends used so far.

Each option witnesses some actual prefix with unit edits and all
closed parts certified by (1). Interning only gives identical tuples
the same number.

**Start.** Use all sites from zero, with an infinite doubled tail.
Represent through offset `high=8`; extras x and x−1 are known since
the first slack is at least x. Insert y and y+1 immediately for y≤6,
otherwise delay until y first reaches offset 6, branching over when
this happens. Initial lower bound is x. Beyond a finite board, sites
from m on are padding; the finish test excludes using any of them.

**Step.** A target `2k+t` has slack increment `d=t−base`, where base
is minus the number of extras strictly below k. Try all t meeting
the lower bound and `0≤h+d≤6`. Successive increments decrease by at
most one, so for positive d also require `h+d+d(d−1)/2≤6` (must
eventually end at zero). Next lower bound is t−1. For each option
try all sorted pairs in u and v of sum t within unit edits. The
largest of the cheapest `2k+2` slots is at most k, so a prefix with
slack ≤6 uses no site above k+6 at this step; outer edits need at
most k+7. Hence the delayed insertion is safe. Remove pairs, shift
offsets by −1 and append two fresh high slots.

Update the three bounds by max, min, max respectively, shifting
them too. Rounding `used` up to the least unused value is safe since
it is an upper bound. Require `top≤low`; allow closing the part
exactly when also `top≤min u` for the new u. Indeed the compared
group is then no larger than any slot outside it, as required for
(1). Future delayed slots are larger too. On closure reset `top`
to `used` and `low` to high. Conservative bounds can only discard
witnesses, not certify false ones.

**Finish and coverage.** At k=n, h=0, y clips to −3 and the lower
bound is at most −4 by the guard. Require an option with both tails
`−1,−1,0,0,1,1,...` and `top≤−1` so the final part can close.
At fixed h and clipped extras (including pending y), a smaller lower
bound with a subset of options is harder: every continuation of the
other record is still tested, transitions preserve inclusion and
acceptance is monotone. Keep only undominated records. The queue
exhausts this cover, not just boards up to a given size.

## 3. Exact linear price of requiring a unit move

First a strict example: m=17, `(1,15)`,

    1 2 4 6 7 9 12 13 14 18 19 20 23 25 26 28 30 31.

The four inner maxima (52) all have trails, but none can reach
any of the nine outer maxima (60) by unit edits. Best landing: 58.

For k≥1 take `m=7+14k`, extras `1,m−2`, and concatenate:

* a cap `1,2,3,4`;
* k copies of `2 3 6 8 9 12 13 15 16 19 20 22 25 26`,
  adding 2v for `v=3,17,...,3+14(k−1)`;
* the cap reflected in `2m−2`, in increasing order.

These are distinct and guarded. Inner slack is `1,1,1,0` on the
cap, `1,1,2,3,3,4,4,4,3,3,2,1,1,0` on each copy and `1,1,1,0`
at the end. Each seam at vertex v (including the last, `3+14k`)
is tight: the prefix gets all lower slots and one of the two v's.
Hence a copy in local coordinates gets `0,1,1,...,13,13,14`.

Outer slack at every seam is one. Relative to the cheapest outer
prefix there are exactly two choices: **0** raise a v−1 to v;
**1** raise a v to v+1. Thus a copy with incoming e and outgoing f
lowers one e to e−1 and raises one `13+f` to `14+f`. The caps take
the corresponding changes at their one seam plus the extra shift
at the board end; reflection swaps bits. Any bit string works when
the local placements exist: these incidence changes telescope.

`loss.py` exhausts the local pairings by choosing the smaller end
of each next label. Either cap has maximum 6 inside, 8 outside,
linked by unit edits for either bit. The copy has maximum 38 inside
and 48 outside for every bit pair. The best outer length within
unit edits of **some** inner maximum is:

| incoming \ outgoing | 0 | 1 |
|---|---:|---:|
| 0 | 46 | 46 |
| 1 | 48 | 46 |

Only `1→0` avoids loss; at most `ceil(k/2)` copies do, attained
by alternating from 1. Thus the maxima are `12+38k` and `16+48k`,
and the **exact deficit** of the best single trail from an inner
maximum is `2 floor(k/2)` by §2. Even allowing arbitrary movement,
linking maxima needs a displacement ≥2 on at least `floor(k/2)`
labels. Radius two suffices throughout by the same local check.

## Replay (Python ≥3.10, assertions on)

    python3 agents/prices/closure.py   # 6 41290 35978 (cap, queued, retained)
    python3 agents/prices/loss.py      # strict, local tables, assembled k=1..12

About a minute locally. The second script also checks (1) by DP,
labelled orientations and actual path-only flips on the assembled examples.
