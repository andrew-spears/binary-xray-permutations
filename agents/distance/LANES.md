# HIT — cut slack ≤8 with arbitrary parts and no free-split condition

Use the [rank formula and standard slots](DECKS.md). **If some minimizing
rank partition has slack ≤8 at its internal cuts, a permutation attains
the maximum fractional distance.** Computer-assisted, all lengths, no
bound on the number of parts or on slack between cuts. This includes
peak slack ≤8. Unlike the two-part result, a part can transmit slack
straight through to the next cut.

The key is a *single* lower bound on the unused coordinates after a
prefix of parts. At all slacks the bound is attained simultaneously
for every prefix length of those coordinates if we allow averaging
the label sums. Through 8 it is attained with exact sums. The latter
assertion for arbitrary slack would prove the distance conjecture,
hence binary existence.

## Lanes and demands (hand proof)

In part `[b,b+r)` write L,R for the standard left and right ends, at
slots `2b+i,2b+r+i` for `0≤i<r`. Each slot v has value `floor(v/2)`.
The two runs R of one part and L of the next form **one lane**; first
L and last R stand alone. Permit any permutation of slots within
each lane. Pair each label's resulting L and R.

These are exactly the assignments attaining the partition bound (up
to ties). Indeed in an arbitrary assignment put the smaller end first.
From total distance subtract twice the sum of the cut slacks. The
coefficients on L,R in a part followed by h more parts are
`-1-2h, 1-2h`. They are increasing in slot order, tied precisely in
lanes. Rearrangement maximizes this expression at standard slots,
where cut slacks vanish and distances total `sum floor(r²/2)`.
This linear bound also works for averaged sums, even without sorting
the sums across parts. As usual orient cycles to obtain a permutation.

Write `c(x,y)=ceil(xy/2)` and

    H(k) = S(b+k) - c(k,r-k),    0 ≤ k ≤ r.

Thus `H(k+1)-H(k)` is target minus standard sum at label `b+k`.
Start with incoming demand `d(j)=0` for `j≥0`. Use this rule in each
part, with `s=H(r)`:

    require H(k) ≥ d(k) for every k,  d(r)=0;
    d_new(j) = max_{0≤k≤r} [s - H(k) + d(k) - c(r-k,j)].        (1)

**These tests characterize minimizing partitions.** For necessity,
choose one rank cut k in each part, permitting endpoints and keeping
duplicates as zero-size parts (which cannot improve the minimum).
Compared with the original cost, half the change is

    sum H(k) + sum c(r-k,k_next) - sum original internal cut slacks.

This follows by splitting every part at k then merging across the old
cuts. Minimizing from the left gives (1): for current k, the least
contribution up to here including H(k) but not yet subtracting s is
`H(k)-d(k)`. Take all later cuts at their left endpoints to see this
must be nonnegative. Take k=r and all later cuts at their right
endpoints to see `d(r)≤0`. Starting from zero, each new demand is
nonnegative (k=r), nonincreasing, starts at s (k=0), and vanishes
from `2s` onwards. Sufficiency will follow by constructing an averaged
assignment.

## Why demand is sharp

After a part, measure positions relative to its right boundary b+r.
Allow an infinite continuation of the lane, starting at slot `-r`.
After using r values for R, let `u_j` be the sorted unused values,
indexed from zero. Their **profile** is

    g(j) = s + sum_{i<j} (u_i - floor(i/2)).

The used values total s above standard, by summing over the processed
parts (all earlier lanes have been exhausted). Thus g is eventually
zero. If the next part has length m, no slots beyond the lane are
needed exactly when `g(m)=0`, since `u_i≤floor(i/2)`.

Let `V(k)` be the excess of the k smallest used R values over their
standard total. Then

    V(k) + g(j) ≥ s - c(r-k,j),  with equality for some j at each k.

Indeed the two initial segments together cost at least the first
`k+j` values of the lane, with equality by merging the sorted lists.
The last j of these standard values start `r-k` slots before zero,
saving `c(r-k,j)` against starting at zero. The incoming L values
for any first k labels similarly cost at least `g_in(k)-H(0)` above
standard. Hence `H(k)≥g_in(k)+V(k)`. Induction now gives `g≥d_new`.
This reasoning allows averaging permutations **within each part's
two fixed decks** to realize each target in expectation.

Conversely, take `g=d_new`. It really specifies a sorted list: write
`P(0)=0`, `P(j+1)-P(j)=floor(j/2)` for all integer j. Then

    g(j)+P(j) = max_{0≤x≤r} [s-H(r-x)+d(r-x)+P(j-x)-P(-x)].

This is convex, with integral differences `u_j` at least
`floor((j-r)/2)`. No three consecutive differences are equal: on
such an affine interval a maximizing term at an interior point would
itself have to be affine throughout, impossible for P. Thus these are
available lane values, multiplicity ≤2, including at most one copy of
the first value when r is odd (use the lower bound at j=1).
Eventually `u_j=floor(j/2)`, so exactly r values are omitted. Use
these for R; their excess is s by telescoping.

The equality for V and (1) give `V(k)≤H(k)-d(k)`. Thus with incoming
profile d and outgoing profile g, the first k targets total at least
the k smallest L plus k smallest R values, with equality at r.
By ordinary majorization, the target vector is a convex combination
of permutations of the componentwise sum of the two sorted decks.
This constructs the required averages; `d(r)=0` ensures the incoming
lane ends correctly. At the end `s=0` leaves the standard unused tail.
The linear distance bound for every partition proves sufficiency.

This is a relaxation of **label sums**, not a fractional x-ray
witness. The exact-sum proof below must keep *all* reachable profiles:
using only d at each boundary can fail (the fixed-deck example in
[DECKS](DECKS.md) fixes the first part's minimum profile).

## Exact sums through 8 (finite proof)

Run `g++ -O3 -std=c++17 agents/distance/lanes.cpp -o /tmp/lanes && /tmp/lanes`
with assertions. About 25 seconds, 0.9 GB. Result:

    1043 heads, 18636495 states, 8839857 endings, 90517 lists

**Invariant.** Track the full set of possible pairs of open lane
records after the labels read so far, together with (1). In each lane
compare used counts with the standard counts so far, relative to
the next standard slot value. Record the differences `a[x]` by value
offset x. At parity p of the slot, a negative offset is full in the
standard counts, offset zero has p copies used, positive offsets none.
Treat all slots before the lane as already used. The excess cost
`sum x a[x]` is nonnegative. The two costs sum to H(k) by telescoping.
If cut slacks are ≤K=8, then `0≤H≤K`: the unrounded expression
`S(b+k)-k(r-k)/2` is convex by strictness, and (1) supplies the lower
bound. Thus only offsets `-K..K` need recording.

**Start and step.** Both lanes start empty. `take` consumes a value
with unused capacity, subtracts the standard use at zero and shifts
offsets when passing an odd slot. `step` takes every pair of offsets
adding to `e=H(k+1)-H(k)`; `intern` deduplicates. Guess the parity
of r, starting slot parities `(0,r mod 2)`. With parities p,q before
a step, the next standard sum increases by `p+q`, so the next e must
be at least `e+1-p-q`. No strictness check across parts is needed.

`part` explores every such height sequence above the incoming demands.
The queue f holds remaining demands; w holds the newest `H-d` first,
using `K+1` for absent entries. Only distances i with `ij<2s` can
raise (1) above zero for j positive; j=0 gives s. Hence these bounded
arrays suffice. Stop at any positive length with next R parity zero
and incoming demand exhausted. `finish` requires the L record zero
(so no borrowing beyond that lane), makes R the next L, and starts
a fresh R. Identical states have identical continuations.

**Closure.** At each resulting head `submit` verifies that some
surviving record realizes (1) exactly: `demand` fills the cheapest
unused values for `2K` steps and checks that none remain displaced.
All new heads are processed until closure. In particular at final
slack zero both records are zero, so all lanes were used exactly,
and each label got its prescribed sum. This is a finite implication
over states, not enumeration up to a board size.
