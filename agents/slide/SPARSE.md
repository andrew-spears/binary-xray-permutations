# HIT — G1 is equivalent to stretching one loop across a long identity interval

**Proved equivalence, all sizes.** Instead of finding a witness from
scratch, start with a *given permutation*, with all but a bounded number
of vertices fixed. The bound can depend on the instance but not on how
long we make the middle. The following pin statement is **open**.

* Fix a permutation on two finite end intervals. Separate them by an
  interval of fixed points of variable length, keeping the permutation
  of end vertices unchanged. Write n for the resulting size. Fix d≥1.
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
sum H lies **among** sums of long edges, not in a clean gap. In the
small example `p=(1,4,2,0,6,3,5)` the sums are `1,3,4,5,8,10,11`.
Pinning 4 to (0,4) forces the top three sums onto rows 4…6, columns
3,5,6: the one-hole problem `1,3,4` with hole 1.

## Embedding

Induct on m, first proving ordinary m-squares from smaller G1 by
[deleting the smallest sum](REPORT.md#induction) (size one is trivial).
Endpoint holes give squares. Given a valid G1 list t on rows 0…m−1
and columns 0…m except 0<h<m, choose K=h+6, any L≥100K with
H=L−1+h even, n=L+m, d=m−h.

1. Reverse t and subtract each entry from 2m−1. This reflects both
   axes and passes the lower prefix bounds j(j−1), with final excess h.
   Obtain an unbounded partial placement by [lowering and lifting](../escape/REPORT.md#why-partial-placements-exist-in-a-least-counterexample):
   the only square required has size m, already proved. Reflect its
   coordinates by x ↦ n−1−x. These m edges have sums `2L−1+t`.
   On each axis the original partial coordinates in increasing order
   exceeded their indices by nonnegative amounts totaling at most h.
   Thus reflected coordinates are ≥L−h, and all sites ≥L+h were used
   on both axes (a missing index below m−h would cost >h).
2. Work with unordered edges; a loop takes two incidences. Below L−K
   we need two incidences everywhere. At or above L−K we need a multiset
   A of 2K incidences, contained in `[L−K,L+h)`, with sum
   `K(2L−K−1)+h` by subtracting the tail from the board total.
   The first six high sites have two copies each.
3. Join every copy in A to a low site in `[0,10K)` with **distinct odd**
   sums. For h even, give 0 two different odd partners. For h odd, use
   one additional edge (0,1); give 0 an odd partner x and 1 an even
   partner y with y+1≠x. Now both parity classes remaining in A have
   even size by the sum formula. Each nonempty class has ≥4 entries.
   Pair the sorted first half with the second half: partners differ
   since multiplicities are ≤2. For each pair choose a fresh low site
   of opposite parity. Of 5K candidates, at most K are taken and at
   most 2(2K−2) cause sum collisions with previous long edges.
4. Loop every remaining low or middle site below L−K. This adds,
   together with step 3, L edges; call their sums P. They are distinct
   and below 2L−1. The loop at H/2 is present. Orient the degree-two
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
`s ↦ 2l−s`; the latter gives the complementary cuts. In either list:

* The ≤2K long edges have sums ≥L−11K.
* Every other sum at zero-based rank i **among the others** is ≥2i+1,
  and ≥2i+2K for i≥10K. Indeed on the low side 0 is skipped, or
  (0,1) replaces the first two loops, and the net loss of loops by
  site 10K is at least K. On reflection the loops start at site K
  or higher; the possible reflected (0,1) comes last.

If a of the first j are long, the lower bound minus j² is at least

    a(L−11K−2j+a) + (2K−1) max(0,j−a−10K).

This is nonnegative for j≤L/3. Above that, the first term is ≥−22K²
and the second is ≥(2K−1)(L/3−12K)>22K². This finishes the induction
conditional only on the stated pin property.

**Recheck:** `python3 agents/slide/sparse.py` constructs the unpinned
labelled permutations and checks the pin inequalities for every strict
interior G1 input through m=7, at the first allowed L. Two independent
small examples replay extraction from actual pinned witnesses. It does
not solve the large pin instances.
