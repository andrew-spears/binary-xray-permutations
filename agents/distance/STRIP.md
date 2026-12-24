# HIT — simultaneous integrality and nesting on narrow strips

Use [the distance notation](REPORT.md). All targets here are valid
binary sum lists. **At every size the maximum fractional distance is**

```
min over partitions of the n ranks:
   sum floor(size²/2) over parts + sum 2*slack(j) over internal cuts j.
```

**A permutation attains it** if some minimizing partition **of the flow
vertices** in the original formula has every adjacent pair of block
lengths summing to at most 10 (computer-assisted). In particular this
holds if a minimizing **rank** partition above has parts of size at most
5, hence whenever peak slack is at most 5. This is about optimality,
not just existence. Neither width restriction is asserted necessary.

Example: `1 4 7 11 12 13 14 15 16 17 19 20 21 22 23 26 31` has peak
slack 21. Flow lengths `2 4 6 4` attain the minimum 100 in distance
units; the strip criterion applies.

## Changing partitions (hand proof)

Let `H(x)=sum_d (x-d)_+`. In distance units (odd count plus twice
the charge) each flow block `[l,r)` contributes

```
L(l,r) = l(l+1)+r(r+1)-2H(l+r)
       = min_j [ 2*slack(j) + f(l-j) + f(r-j) ],  f(x)=x(x+1).
```

Indeed for one block we use every expansion, counting
`sum_d min(d,2n-2-d) = n(n-1)-2H(n-1)`. Splitting at k adds twice
`B(k)` minus twice the number of internal arcs crossing k. The latter
number of arcs is `H(k+r)-H(l+r)-H(2k)+H(l+k)` by summing the counts
for tails `l..k-1`. This gives exactly the change in L. For the second
formula maximize `j(l+r)-sum(first j sums)` to compute H.

Choose a minimizing j per block, nondecreasing since one can take
`F(l+r)`. Insert 0 and n at the ends. Between successive chosen i,j
the common boundary x costs `f(x-i)+f(x-j)`, at least `floor((j-i)²/2)`
by minimizing at `floor((i+j)/2)`. The exterior boundaries 0 and n-1
work the same way since `f(0)=f(-1)=0`. Dropping repeated j's only
removes nonnegative costs. Conversely given rank cuts including 0,n,
use these minimizing midpoints as flow boundaries, with 0 and n-1
outside them. Drop empty blocks, again only losing nonnegative charges.
This proves equality of the minima.

If rank parts have size at most 5 then consecutive midpoints are at
most 5 apart, including the exterior gaps. For peak slack at most 5
take a minimizer with most parts: splitting any size at least 6 after
three entries saves at least 10 before paying the new cut, so none
remain.

## The finite implication

Fix a minimizing flow partition. Regard each consecutive pair of blocks
`[l,r), [r,s)` as the closed rectangle `[l,r] x [r,s]`, writing cells
with the smaller endpoint first. Add virtual blocks of size zero on
the two ends. Use in each rectangle the sums from `l+r` inclusive to
`r+s` **exclusive**, putting a possible last sum `2n-2` at `(n-1,n-1)`.
These are exactly the choices after forcing internal expansions and
forbidding skipping expansions: the free arcs for each sum are the
successive steps in its rectangle. The shared corner goes to the
following rectangle.

The fractional theorem ensures such a placement with expected degree
two. Thus if a block of size m has neighbors p,q, its `m-1` interior
vertices can only pair to `p+q+2` vertices (the two ends and the
neighbors outside the block). Comparing total degrees gives
`m <= p+q+3`. With pair sums at most 10 this forces `m <= 7` (also
for a single block). If every neighboring pair has a member of size
at most 2, a block larger than 2 has both neighbors at most 2, so that
case automatically qualifies too.

We compare two machines on this same sequence of rectangles and marks:

* **Free:** use any subset of the available arcs between adjacent
  blocks. A run will exist by network rounding.
* **Nested:** require every used arc to include its predecessor on
  the same sum if present. An accepting run gives cells of degree two,
  hence an optimal permutation.

### State and transition

Before the rectangle let `m=r-l`, `k=s-r`, P the number of marks
already processed, and `g=r-P`. For `0<=i<m` store `A_i`, the number
of first endpoints in this rectangle that must be at most `l+i` so
that total incidences through `l+i` reach `2(l+i+1)`. The earlier
rectangles have first endpoints at most l and second endpoints at
most r. Later rectangles contribute nothing through `l+i`.

Read k and the `m+k` bits W for the current sums. Write u for the
number of marks, `C(i)` for marks at offsets 0 through i inclusive.
Use matrix X of shape m by k with bits allowed only at `W[i+j+1]=1`;
these are precisely the free arcs `l+i -> r+j`. Nesting requires
`X[i,j] <= X[i+1,j-1]` whenever both indices are in range.

```
A_i = C(i) + row_i(X)                       (must match)
D_j = C(m+j) - column_j(X)
h = g+k-u
A'_j = 2(g+j+1) - u - D_j
```

Before the free steps each local sum d starts at `(min(d,m),max(0,d-m))`
in local coordinates. Thus the first two equations count first endpoints
through `l+i` and second through `r+j`: each expansion adds one to a
row prefix and subtracts one from a column prefix. For free nonnested
choices use these equations formally. Through `r+j` all P old cells
contribute twice, the current first endpoints contribute u, and the
current seconds D_j. This gives the last equation; the next state is
`(k,h,A')`. Start at `(0,0,())` and end on returning to size zero with
`h=-1` or `0`, according as the final corner is absent or present.
Indeed `h=n-1-(number processed)` then. The prefix tests ensure degree
two through `n-2`, and the last degree follows by total count.

### Safe pruning

In a true or fractional solution, A is nondecreasing with increments
at most two, `0 <= A_i <= 2(i+1)`, and `A_(m-1)` is `2g` plus the
number of earlier second endpoints equal to r, between zero and two
extra. Thus `-1 <= g <= m` and

```
max(0, 2g-2(m-1-i)) <= A_i <= min(2(i+1), 2g+2).
```

There is a free integral run with each A coordinate within strictly
one of the corresponding fractional value. Indeed split each flow
vertex into in and out, putting its prescribed net supply on the in
side and passing the outgoing total through a new arc bounded by
floor and ceiling of its fractional value. The fractional flow fits;
integral network feasibility gives an integer flow. Outgoing totals
are exactly the row counts in the current rectangle, so the same
rounding holds for A. (Forced internal arcs have already been removed
from the balances.) This preserves all integer single-coordinate bounds
and gives `-1 <= A_j-A_i <= 2(j-i)+1` for `i<j`. Apply these loose
tests to both machines.

### Exhaustion

```
g++ -O3 -std=c++17 agents/distance/strip.cpp -o /tmp/strip && /tmp/strip
```

About one minute. Start with one free profile and the singleton set of
nested profiles, both empty. Advance the free profile nondeterministically
on every possible letter; carry **all** nested profiles on that same
input by union. Equal combined states have identical continuations.
The closure has 287,578 states, 39,731,116 transitions including 194
accepting free endings; every such ending admits a nested run.
This comparison does not test Landau or minimality: they are needed
only to supply the initial fractional solution for the argument.
