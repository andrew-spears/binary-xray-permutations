# HIT — maximum distance is a partition minimum for the relaxed problem

Use sums `T` (distinct, sorted, zero-based, Landau valid), `n=|T|`.
Measure distance **in the sum board**: a cell `(a,b)` contributes `|b-a|`.
The formula below is proved for an integral flow relaxation at every size.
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
Then the **maximum relaxed distance is `#odd(T) + 2M`**. The minimum
takes quadratic time by last-block DP, adding the internal arcs with
tail l when extending `[l+1,r)` to `[l,r)`: `F(l+r)-F(2l+1)`.

Indeed `B(k)=k(k+1)-sum_{d<2k}(2k-d) >= (k-m)(k+1-m) >= 0` by Landau
with `m=F(2k-1)`, and `B(0)=B(n-1)=0`. Exactly `B(k)` arcs must cross k.
So any partition gives an upper bound on arc count, with equality iff
every internal arc is used and none skips a whole block. For nested
solutions this simply forbids a cell `a<=b` with `l<a<=b<r` or
`a<l<r<b` for any block `[l,r)` (respectively, a missing internal
expansion or a used skipping expansion).

**Attainment without nesting.** Fix a minimizing partition. Use all
internal arcs and now allow only arcs to the next block. Remaining net
outflow required at i in `[l,r)` is

```
w_i = b_i + internal indegree - internal outdegree
    = 2(i+1) - F(i+l) - F(i+r).
```

By integral max-flow/min-cut it suffices that for all subsets S,
`Q(S) = sum_{i in S} w_i - #allowed arcs from S to its complement <= 0`
(supply positive w from a source and drain negative w to a sink).

First suppose S is a suffix in each block. Give each block a level
0,1,2,... in order, writing h_i for its level. The charge is

```
 -sum h_i b_i + sum_{available i->j} max(0,1+h_i-h_j).
```

In fact for *any* nondecreasing integer levels this is at least M:
equal levels give the blocks, and extra jumps charge extra copies of
nonnegative B. Raising h by one on S keeps it nondecreasing and changes
the expression by `-Q(S)` (internal terms change linearly; among other
arcs only those to the next block from S to its complement add one).
Hence the inequality for suffixes.

**Why suffixes are worst.** Fix the size of S in each block and put
`G(x)=x+1-F(x)`, counting missing sums among `0..x`. Then
`w_i=G(i+l)+G(i+r)-l-r`. Subtract all possible S-to-complement pairs
across consecutive blocks (a constant), adding back those with missing
sum. At the two exterior boundaries the G terms alone favor suffixes.
At an interior boundary r between L and R, each missing sum d contributes,
with `p=d-r`,

1. the number of selected indices `>=p` in L and R together;
2. one per pair `i in L, j in R, i+j=d-1` with i selected and j not.

If `p>=r`, the first term counts selected indices in the tail `j>=p`
of R. The second adds the previously uncounted members of that tail
obtained by reflecting selected L indices. This union has size at most
the smaller of tail size and total selected in L and R. Suffixes attain
it: the two contributions cover from opposite ends.

If `p<r`, all selected R indices already count. A selected L index
fails to count only if it lies below p and its reflection is either
selected in R or beyond R. At most `# {i in L: i>=p} + |R minus S|`
selected L indices can count. Suffixes realize this up to the number
selected in L: immediately below p the reflections start at r, in the
unselected prefix. Thus sorting simultaneously maximizes every missing
sum contribution. This proves the cut inequalities and the theorem.

## Remaining gap and replay

For `T=(1,4,5,6,7,8,11)`, the maximum flow by arc count can use
`05 12 13 23 24 34` (ij denotes i to j; split at 3 charges six).
It uses 05 but skips 14.
Replace `05 23` by `03 25` for a nested optimum. So arbitrary maximizers
don't work. Inside each sum the free arcs between consecutive blocks
lie on a single block interface (once an expansion crosses one boundary,
it keeps crossing it, and crossing two is forbidden). Can the integral cut proof respect those
orders?

```
g++ -O3 -std=c++17 agents/distance/replay.cpp -o /tmp/distance && /tmp/distance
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
