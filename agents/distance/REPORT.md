# HIT — maximum distance is a partition minimum for the relaxed problem

Use sums `T` (distinct, sorted, zero-based, Landau valid), `n=|T|`.
Measure distance **in the sum board**: a cell `(a,b)` contributes `|b-a|`.
The formula below is proved at every size for **fractional permutations**
and also for an integral flow relaxation. The fractional solution can
even be a mixture of monotone lattice paths.
**Conjecture:** the same maximum is attained by a permutation. This would
imply unrestricted binary existence. Verified through `n=18`.

## Outward moves

Start sum `d` at `(floor(d/2),ceil(d/2))`. Each expansion
`(i+1,j) -> (i,j+1)` adds two distance units. Encode it by a unit arc
`i -> j` on `0..n-2`, available iff `i<j` and `i+j+1 in T`. Only one
copy is available. For each d we must use an initial segment of its
expansions from the center out: call this **nesting**.

Write `F(x)=# {d in T: d<=x}`. Count endpoint incidences in `0..i`.
There are initially `F(2i)+F(2i+1)`, and the change is exactly net
outflow at i. Thus prescribe

```
b_i = 2(i+1) - F(2i) - F(2i+1),    B(k) = sum_{i<k} b_i .
```

Nesting plus these balances is equivalent to a witness: each vertex has
degree two (loop contributes two), so orient each cycle. Drop nesting
and keep the balances and unit capacities for the relaxed problem.

## Formula (proved)

Partition `[0,n-1)` into consecutive nonempty intervals. Charge one for
each available arc internal to a block, plus `B(k)` at each internal
boundary k. Let M be the minimum charge (zero on the empty partition).
Then the **maximum distance in both relaxations is `#odd(T) + 2M`**.
In a fractional permutation, each sum has unit mass distributed over
cells on that sum, and each row and column has mass one. This gives
a nested fractional flow by averaging expansions. Conversely a flow
with weights decreasing weakly along each expansion sequence gives
probabilities of taking at least that many steps. Split each resulting
unordered cell equally between its two orientations for row and column
mass one. The minimum
takes quadratic time by last-block DP, adding the internal arcs with
tail l when extending `[l+1,r)` to `[l,r)`: `F(l+r)-F(2l+1)`.

Indeed `B(k)=k(k+1)-sum_{d<2k}(2k-d) >= (k-m)(k+1-m) >= 0` by Landau
with `m=F(2k-1)`, and `B(0)=B(n-1)=0`. Exactly `B(k)` arcs must cross k.
So any partition gives an upper bound on arc count, with equality iff
every internal arc is used and none skips a whole block. For nested
solutions this simply forbids a cell `a<=b` with `l<a<=b<r` or
`a<l<r<b` for any block `[l,r)` (respectively, a missing internal
expansion or a used skipping expansion).

**Attainment.** Fix a minimizing partition. Use all
internal arcs and now allow only arcs to the next block. Remaining net
outflow required at i in `[l,r)` is

```
w_i = b_i + internal indegree - internal outdegree
    = 2(i+1) - F(i+l) - F(i+r).
```

First take S a suffix in each block. Give each block a level
0,1,2,... in order, writing h_i for its level. The charge is

```
 -sum h_i b_i + sum_{available i->j} max(0,1+h_i-h_j).
```

In fact for *any* nondecreasing integer levels this is at least M:
equal levels give the blocks, and extra jumps charge extra copies of
nonnegative B. Raising h by one on S keeps it nondecreasing and changes
the expression by `#allowed arcs leaving S - sum_{i in S} w_i`
(internal terms change linearly; among other
arcs only those to the next block from S to its complement add one).
Hence the inequality for suffixes.

**The averaging trick.** We show w belongs to the convex hull of
net outflows z of nested choices of the allowed arcs. For any real
weights u it suffices to exhibit one such z with `u·(w-z) <= 0`.

In each block separately, pool adjacent groups whenever their means
decrease, starting with singletons, obtaining nondecreasing means v.
In each final group every prefix has mean at least the group's mean:
this holds initially and is preserved on merging two groups in decreasing
order (for a prefix entering the second, use the complementary suffix).

Take **all** allowed arcs `i->j` with `v_i > v_j`. This is nested:
moving inward along a sum either stays at that interface, making the
test only easier, or reaches a forced internal arc. For each superlevel
set S of v, `sum_S z` counts exactly all allowed arcs leaving S. The
suffix inequality gives `v·(w-z) <= 0` by summing over levels (total
net outflow is zero for both).

On a constant group in `[l,r)`, these choices take outgoing arcs to
a fixed prefix `[r,s)` of the next block and incoming arcs from a fixed
suffix `[t,l)` of the previous one, possibly empty. Consequently

```
w_i - z_i = 2(i+1) - F(i+t) - F(i+s)
```

is nondecreasing **because the sums are distinct**. The prefix property
then gives `(u-v)·(w-z) <= 0` by summation by parts. This proves the
convex hull claim, giving fractional attainment. Dropping nesting, the
same fractional flow gives integral attainment by ordinary max-flow
integrality on the allowed arcs (supply positive w and drain negative w).

**Path picture.** For a block `[l,r)` and the next `[r,s)`, the sums
from `l+r` through `r+s` are placed on one monotone path in
`[l,r] x [r,s]` from `(l,r)` to `(r,s)`. Indeed take the steps advancing
the first and second coordinates, each list internally in order, merged
by increasing v with first-coordinate steps first on ties. On sum
`i+j+1` the first coordinate is at most i exactly when the step advancing
j came before the step advancing i, i.e. `v_i > v_j`. This is exactly
the expansion test. The two exterior path segments run along `a=0`
and `b=n-1`. Thus the random unordered cells before symmetrization
are coordinatewise increasing (weakly) in the sum, in every sample.
The endpoint degrees need only average to two.

## Also: fractional positive margins (proved)

Here is the same trick without optimizing distance. Take sorted lists
A,B of n coordinates using **every** integer in `[0,p]`, `[0,q]`
respectively, with arbitrary positive multiplicities. For distinct
sorted T, assume every prefix dominates the corresponding prefix of
the pointwise sum A+B, with equal totals. This puts T in `[0,p+q]`.
Then a random monotone path from `(0,0)` to `(p,q)` realizes the
requested row and column counts **in expectation** at times T.
This recovers the ordinary fractional result (Li–Yao, Li–Liu–Yao)
and gives a fractional version of [the positive margins question](https://github.com/andrew-spears/binary-xray-permutations/pull/46).

Label each step by `F(time before the step)`. The step advancing
coordinate i to i+1 in the first list has label equal to the number
of marked times with first coordinate at most i. So our target H
for expected step labels consists of the cumulative counts in A
and in B, omitting the last count of each.

For any first i and first j steps in their respective lists,
their H sum is at least `sum_{x<i+j} F(x)` (indices start at zero):

```
sum_a (i-a)_+ + sum_b (j-b)_+ >= sum_k (i+j-A_k-B_k)_+
                               >= sum_d (i+j-d)_+ .
```

The second inequality is prefix dominance (maximize over prefix
length); totals agree at p,q. To show H is in the hull of path labels,
take any u, pool within each list as before, and merge by increasing v,
keeping each group together. For the resulting label vector Z, each
sublevel of v gets the smallest labels, so `v·(H-Z) <= 0` by the
prefix inequalities. Within a group, H increases by at least one per
step, Z by at most one. Again `(u-v)·(H-Z) <= 0`, proving the claim.

## Remaining gap and replay

For `T=(1,4,5,6,7,8,11)`, the maximum flow by arc count can use
`05 12 13 23 24 34` (ij denotes i to j; split at 3 charges six).
It uses 05 but skips 14.
Replace `05 23` by `03 25` for a nested optimum. So arbitrary maximizers
don't work. Inside each sum the free arcs between consecutive blocks
lie on a single block interface (once an expansion crosses one boundary,
it keeps crossing it, and crossing two is forbidden). Can integrality
and nesting hold simultaneously?

```
g++ -O3 -std=c++17 agents/distance/replay.cpp -o /tmp/distance && /tmp/distance
python3 agents/distance/paths.py
```

Enumerates every strict target through 18 (9,240,766 at 18), intersects
the equality tests from all minimizing partitions, finds cells, orients
and checks every label, row, column and total distance. The recursion
uses strict prefix slack and a loose upper bound from the remaining
average. Tight targets follow by concatenation: at a tight cut k
the first k sums are at most `2k-2`, the rest
at least `2k`; the separator vertex `k-1` can be isolated for free
when `B(k-1)=B(k)=0` (both vanish by tightness). Internal arc counts
and B on the two remaining intervals are exactly the smaller instances'.

The Python check independently solves for path mixtures on all strict
ordinary targets through size 8 and all positive-margin inputs through
size 6 up to transpose. It verifies the mixtures with rational arithmetic.
