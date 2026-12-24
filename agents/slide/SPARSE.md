# HIT — G1 is equivalent to stretching a loop past a single triangle

**Proved equivalence, all sizes.** Instead of finding a witness from
scratch, start with a *given permutation*, with all but a bounded number
of vertices fixed. The bound can depend on the instance but not on how
long we make the middle. The following pin statement is **open**.

* Fix a permutation on the last b vertices together with 0. Its cycle
  at 0 must be a triangle `{0,u,u+2}`. Insert an arbitrarily long run
  of fixed points between 0 and the last b vertices, keeping the end
  permutation unchanged relative to those ends. Write n for the size.
  Fix d≥1 with H=n−1−d **above** u+2.
* Suppose for all sufficiently large n with H=n−1−d even, the cell sums
  are distinct, and pinning the loop of sum H to (0,H) passes Landau:
  delete H, row 0 and column H; every first j remaining sums total at
  least the first j rows plus the first j columns. Coordinates start at 0.
* **For arbitrarily large such n**, the sums have a permutation
  witness containing (0,H). No other cells are prescribed.

G1 implies this immediately: after pinning, translate rows down by one.
Conversely, this existential statement implies G1, hence the unrestricted
binary conjecture. Even a failure at *every* sufficiently large length
for one fixed choice of ends would be necessary for a G1 counterexample.

Why this version: the [ordered split barrier](https://github.com/andrew-spears/binary-xray-permutations/pull/62)
concerns a bounded number of reserved labels on the original board.
Here the additional loop labels are unlimited. The catch is that the
pin has to reach beyond both long edges. To illustrate the split
alone (not the triangle hypothesis), in the
small example `p=(1,4,2,0,6,3,5)` the sums are `1,3,4,5,8,10,11`.
Pinning 4 to (0,4) forces the top three sums onto rows 4…6, columns
3,5,6: the one-hole problem `1,3,4` with hole 1.

## Embedding

Induct on m, first proving ordinary m-squares from smaller G1 by
[deleting the smallest sum](REPORT.md#induction) (size one is trivial).
Endpoint holes give squares. Take a valid G1 list t on rows 0…m−1
and columns 0…m except 0<h<m.

1. Reverse t and subtract each entry from 2m−1. This reflects both
   axes and passes the lower prefix bounds j(j−1), with final excess h.
   Obtain an unbounded partial placement by [lowering and lifting](../escape/REPORT.md#why-partial-placements-exist-in-a-least-counterexample):
   the only square required has size m, already proved.
   **Make h even:** if odd, prepend 0 to t after shifting t up by 2,
   and increase m,h by one. This just adds a forced (0,0) to G1.
   The reversed list appends `2m_old+1`; before lifting, extend the
   solved square by the loop at m_old and lift this label too by one.
2. Set `K=h+8, M=40K²`. Choose any even l≥4M and put
   `L=l+1, H=l+h, n=L+m, d=m−h`. Reflect the partial coordinates
   by x ↦ n−1−x. These m edges have sums `2L−1+t`.
   On each axis the original partial coordinates in increasing order
   exceeded their indices by nonnegative amounts totaling at most h.
   Thus reflected coordinates are ≥L−h, and all sites ≥L+h were used
   on both axes (a missing index below m−h would cost >h).
3. Work with unordered edges; a loop takes two incidences. Below L−K
   we need two incidences everywhere. At or above L−K we need a multiset
   A of 2K incidences, contained in `[L−K,L+h)`, with sum
   `K(2L−K−1)+h` by subtracting the tail from the board total.
   The first eight high sites have two copies each.
4. Make the triangle with `u=L−K`, consuming both copies each of u
   and u+2. Both parity classes remaining in A have even size by
   the sum formula and each has ≥4 entries.
   Within each class pair the sorted first half with the second half: partners differ
   since multiplicities are ≤2. Join each pair to a fresh site l−w
   of opposite parity, `M<w≤M+10K`. Of 5K candidates, fewer than K
   are taken and at most 2(2K−4) cause collisions with earlier such
   sums. These 2K−4 odd sums fall strictly above u+2 and below 2l.
5. Loop every remaining site below L−K. This adds, together with
   step 4, L edges; call their sums P. They are distinct: u,u+2 are
   odd and the third triangle sum is twice the unused loop site u+1.
   All are below 2L−1. The loop at H/2 is present. Orient the degree-two
   graph cycle by cycle. This is a genuine starting permutation. As L
   grows by twos the high sites translate together, so all choices,
   including orientations, can be kept fixed relative to the ends.

## Why the pin passes

Put l=L−1. The l sums U=P minus H total `L(L−1)+h−H=l²`.
On deleting row 0 and column H they must therefore use exactly rows
1…l and columns 0…l−1. The remaining board translates to the requested
G1 board by subtracting L from rows and l from columns. Thus any
successful pin solves t, and **only** the prefix bounds on U need proof.

Check first j sums ≥j² for j≤l/2 on both U and its reflection
`s ↦ 2l−s`; the latter gives the complementary cuts. From below,
only u,u+2 can enter besides loops starting at 1. If a≤2 enter,
the excess is at least `j+a(l−K−2j+a)`, nonnegative since either
2j≤l−K or j>2K.

From above, in reflected coordinates first **restore** the missing
loop of sum H; deleting it later only helps. Ignore the two long
edges for now. We have:

* the third triangle edge of reflected sum `2K−4`;
* `2K−4` special sums ≥M−K (edges to the w sites);
* loops at K through l−1 except the K−2 sites w.

Through any site j≥M+11K up to l/2, these give exactly j edges
with reflected sum ≤2j (all specials are ≤M+11K). Their total is
`j(j+1)−h−(2K−4)`: compared with loops on 0…j, A in reflected
coordinates has sum `K(K−1)−h` and two of those incidences, at K−1
and K−3, went into the long edges. This exceeds j². In particular
the ignored long edges, with reflected sums >l, cannot enter the
first l/2.

For j≤M+11K suppose a special sums enter. The other b=j−a terms
sum to at least `b²+(2K−3)b−2`, using the triangle edge and loops
from K. Thus the excess is at least

    (2K−3)j − 2 + a(M−3K−2j+a).

For j≥1 this is positive: if the coefficient M−3K−2j is negative,
drop a² and substitute a=2K−4. The result decreases with j and
is still positive at M+11K by M=40K². This finishes the induction
conditional only on the stated triangle pin property.

**Recheck:** `python3 agents/slide/sparse.py` constructs the unpinned
labelled permutations and checks the pin inequalities for every strict
interior G1 input through m=7, at the first allowed L. Two independent
small examples replay extraction from actual pinned witnesses. It does
not solve the large pin instances.
