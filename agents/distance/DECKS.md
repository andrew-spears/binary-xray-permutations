# HIT — two arbitrarily wide parts at cut slack through 24

For valid distinct sums `t[0..n)` write `S(k)=sum(t[:k])-k(k-1)`,
`D(r)=floor(r²/2)`. Use the [rank formula](STRIP.md): the maximum
fractional distance is the minimum over partitions of the ranks of
`sum D(part length) + 2 sum S(internal cut)`.

**Computer-assisted theorem.** A permutation attains that value if
some minimizing partition has two parts and the cut slack is ≤24.
Neither part length nor slack *inside* the parts is bounded.
More generally, take any minimizing partition with all its internal
cut slacks ≤24. It suffices that **each** part `[b,b+r)` has some
`0 ≤ k ≤ r` with

    S(b+k) = ceil(k(r-k)/2).                                (1)

This is automatic in the first and last parts. For a part with positive
slack at both ends it says one can split it at no cost. The
unrestricted distance conjecture remains open.

## One cut (hand reduction, all slacks)

Use slots `0..2n-1` worth `floor(slot/2)` each. Pairing them gives
degree two at each vertex, hence a permutation by orienting cycles.
The standard pairs for a part `[b,b+r)` use slots `2b+i, 2b+r+i`
in rank `b+i`. Their sums and total distance are

    B_i = 2b + floor(i/2) + floor((r+i)/2),    D(r).

`B_i` is `2b+floor(r/2)+i`, minus one when r is even and i is odd.
For a cut after m ranks with q remaining, read **from the cut out**:
let `a` be the target minus standard sums on the left in reverse order,
`c` the standard minus target on the right in forward order. Both total
`s=S(m)`. Write `A_i,C_j` for sums of the first i,j entries.

**Exact optimality test.** The two-part partition minimizes iff

    A_i + C_j ≤ s + ceil(ij/2)     (0 ≤ i ≤ m, 0 ≤ j ≤ q).    (2)

Indeed replace m by cuts `m-i,m+j`, omitting endpoints. The change
in cost is twice the RHS minus twice the LHS (i=j=0 is vacuous).
Use `S(m-i)=s-A_i+ceil(i(m-i)/2)` by summing B, and similarly
on the right. Conversely for a partition not using m take its nearest
cuts on either side, including endpoints. Further subdivisions cannot
improve: by (2) with the opposite index zero, the slack at any cut
inside a side of size r is at least `ceil(k(r-k)/2)` at local rank k.
Splitting a subpart there saves only `2 ceil(uv/2)` in D for adjacent
lengths `u≤k, v≤r-k`. This also handles partitions using m.

**Shapes.** On either side of size r, the list read from the cut is

* odd r: an integer partition of s, padded with zeros;
* even r: a partition of `s-r/2` padded to r, plus `1,0,1,0,...`.

Indeed the smallest left target is ≥`floor(m/2)` by the cut after
one, and distinctness makes its excess over the consecutive baseline
nondecreasing. Reflect for the right. For odd sides remove trailing
zeros. Testing (2) only through the resulting lengths suffices since
further indices only increase the RHS.

**Deck test.** The required distance is attained iff we can assign
each left label one of the first m slots, each right label one of the
last q slots, and each label one of the n middle slots, using all slots
exactly once to obtain the sums. Indeed, sum the distances as `t-2x`
on the left (smaller endpoint x), `2x-t` on the right (larger x).
The bound using the extreme slots is `D(m)+D(q)+2s`, with equality
precisely for these decks, up to ties of slot values.

Each trailing zero on an odd side forces the standard pair, starting
at the outside: it needs the minimum remaining outer plus minimum
remaining middle value (maxima on the right). Thus delete those pairs.
In detail, at index i from the cut, starting at zero, the left
standard values are

    floor((m-1-i)/2),    m-1-floor(i/2).

On the right at index j they are

    n-1-floor((q-1-j)/2),    m+floor(j/2).

After deletion, changing odd side lengths just translates each outer
deck by a constant and the whole middle pool by a common constant;
all target shifts agree. Hence the remaining test depends **only on
the two shapes**, including their odd/even types. Conversely any
compatible shapes give a valid strict test board by padding odd sides
to odd length at least two longer than the positive list. Indeed
`a[0]≤ceil(q/2), c[0]≤ceil(m/2)` by (2), strictly below those bounds
when the opposite side has this padding. This gives strict separation
at the cut; elsewhere use the shape rules and the slack identity above.

**NOTHING — fixing either outer deck in standard order.** At m=q=7
take both shapes `3,3,2,2,1,1,1`. The left sums in increasing order
are `4,5,6,8,9,11,12`; reflect in 26 for the right. Fix the left
outer deck. The remaining middle values, reflected in 13, are
`3,5,5,7,7,9,10`. On the reflected right, 4 must use `1+3`, 5 must
use `0+5`, 6 needs `1+5`, leaving no 1 for `1+7` at 8. By symmetry
neither side can be fixed. The joint test succeeds.

## Several cuts

For each part use (1) to assign its first k labels to the preceding
cut, the rest to the following cut. The standard prefix relative to
the part has exactly the slack in (1). Thus target minus
standard totals `-S(b)` on the first k labels and `S(b+r)` on the rest.
An end of the board with no cut can just take the standard pairs
(choose k=0 at the start and k=r at the end for different end parts).

At each cut this gives the same shapes as before. To see it, in a
part of length r, `S(b+i) ≥ ceil(i(r-i)/2)` by optimality. Hence the
running difference `S(b+i)-ceil(i(r-i)/2)` is nonnegative and zero
at k. So if present, the first target of the suffix is at least its
standard sum. Unless r is even and k odd, this starts at the consecutive
baseline. Distinctness gives the same partition rule throughout the
suffix. Reflect for the prefix. Condition (2) on the assigned lengths
follows by the same replacement of the cut, keeping all other cuts fixed.

If r is even and k odd, the suffix has odd length. If the first
target equals its standard sum, keep that pair and advance k by one
for this suffix only: the running difference is still zero. Otherwise
the first target is at least the consecutive baseline, so the same
even-type rule holds except that it ends on a `+1` position. Append
one zero, making an even length; this is a valid even shape. In the
auxiliary deck test the extra label must take the minimum outer and
minimum middle values, so delete its pair afterwards. The prefix
works by reflection. A side with no assigned labels needs no test:
the slack there is zero, and nonnegative entries on the other side
then also vanish.

The displayed standard values from the cut still apply, translated
by the part origin, using the **full** part lengths. Restrict to the
assigned indices. As before, relative outer values depend only on
parity, and middle values only on distance to the cut. So use each
reduced deck solution independently and put back the standard pairs
for deleted zeros. Slot sets are disjoint. Each cut adds `2s` to
standard distance: the outer totals stay fixed and the left middle
total rises by s while the right one falls by s. A lone part satisfying
(1) is handled directly by the odd shape rule at slack zero (even
length is impossible). This proves the extension.

## Finite lemma

    g++ -O3 -std=c++17 agents/distance/decks.cpp -o /tmp/decks && /tmp/decks

`generate` enumerates every shape above for each `0≤s≤24`, including
all even lengths `2..2s`. `compatible` tests (2); reflection allows
unordered pairs. All **3,753,830** compatible pairs pass. Search
tries a fixed outer deck first, then both free. Seeded branch order
and search budgets are just heuristics: no failure or timeout counts
as success. `replay` checks both decks, the rank minimum by DP,
cycle orientation, every label, row and column, and distance. About
20 seconds locally. The remaining two-part problem is whether (2)
always suffices for the deck test.
