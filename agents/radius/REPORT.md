# HIT — radius two beats all token swaps and three-edge trades

Compare labelled edges `(x,y)` with the smaller coordinate first.
**Radius** is maximum absolute change of any coordinate, **motion**
the sum of those changes. Ignore cycle orientation throughout.

**Proved.** For every `N=6m, m≥40` there is a witness on `0..N`
with strict binary sums such that increasing the smallest sum by one
and decreasing the largest by one gives another strict binary list and:

* No sequence of unit token swaps, equal-sum ID switches and
  sum-preserving trades of up to three edges works.
* The minimum repair radius is exactly **two**. The minimum motion
  is between `2N−76` and `2N−28`, even without a radius restriction.

This concerns a specified starting witness, not just a pair of lists.
**Open:** does radius two suffice for every such extreme transfer?
That would prove binary existence: for strict input move the extremes
out one, solve by induction on total internal slack (split tight cuts
by size), and apply the transfer. Include possibly split predecessors
in the question.

## Construction

`python3 agents/radius/replay.py` checks the finite tables and replays
the labelled permutations. Here are the rules for reading it. Put
`h=N/2`. Use `left` on 0..12, its reflection in N, `middle` on
`h−7..h+7` and a loop at each intervening site. The four additional
long edges are `(2,N),(5,N)` and their reflections. These tables use
each coordinate twice (orient the cycles). Extremes are 2 and `2N−2`.

Replace left and middle by `new_left` and `new_middle` and reflect
the left replacement also. Leave the four long edges alone. This
changes only the two extreme sums as required. On the left it replaces
one occurrence of 12 by 13; in the middle it replaces the two outer
sites once each by their outward neighbours. Balance this by replacing
every intervening loop at i by `(i−1,i+1)`: over a run `[a,b]` this
replaces one copy of a,b by a−1,b+1. The finite tables have radius
two; the runs have radius one and each extra loop adds two motion.
Both boards have positive internal slacks: the unchanged long edges
cross every coordinate cut collectively, precluding a tight rank cut.

**Motion lower bound.** At every cut after `12..h−8` and its reflection
some labelled coordinate must cross. Otherwise all short edges stay
on their respective sides and each long edge keeps one low end. The
short edges below the cut increase in total by one, but the low
ends of the long edges are already as small as their sums permit.
This contradicts the fixed total below the cut. Crossings balance,
so at least two per cut, and there are `N−38` such cuts.

## Why the local method fails

Put a plus token on `(1,1)` and minus on its reflection. A plus swap
exchanges x with x+1 on another edge, moving the token there; reflect
for minus. Meeting cancels both. **Every radius-one repair implies
success by swaps alone**: across each coordinate cut match increasing
ends to decreasing ends bijectively. Draw arrows from the increasing
labels to their partners. The plus label has just an outgoing arrow,
minus just an incoming one; the rest have either both or neither.
Follow the simple path between the marks, swapping the indicated
endpoints in turn. Each incidence is used only once.

Here the first five labels `head` use two copies of
`X ∪ Y`, `X={1,4,N}`, `Y={2,5}`. The plus edge stays within X,
the others join X to Y. Indeed x+1, when available, belongs to Y.
Project Y back by one: every labelled projected pair stays fixed
under swaps. Hence the possible pairs are contained in `options`
(only the token may have both ends in X). The minus group is reflected
and disjoint. All desired sums and the ten possible temporary sums
are mutually distinct, so no ID switch can occur.

**Finite trade test.** A nontrivial trade cannot share an endpoint
between a label's old and new edges, since the sum fixes the other
end. Two labels therefore cannot trade distinct sums. For three, each
must use an endpoint from each of the others. Up to naming endpoints:

    (x,u) (y,v) (z,w)  ->  (y,w) (z,u) (x,v)
    z=y+v−u,    w=x+u−y.

`no_trade` tries every pair of options on different labels and both
orientations, and checks for the forced third edge on another label.
There is no nontrivial trade, even ignoring compatibility of options.

**Why checking m=40 suffices.** Call everything except the intervening
loops core. Core coordinates are `a h + b` with `a=0,1,2` and
`|b|≤12`. With at least two core edges, take these first. Forced
coordinates have offsets at most 36, so all comparisons for equality,
ordering and membership in the runs stabilize for `h≥120` (differences
of offsets at most 72). The same argument checks distinct sums and
temporary sums: core offsets are at most 25 in absolute value; a
collision with a run needs an even sum whose half lies in the run.
Here h is even, and the interval comparisons stabilize as well.

Three loops cannot change (e.g. the sum of squared edge lengths is
fixed by incidences and sums). With two intervening loops and one
core edge `(x,u)`, their sites must trisect `[x,u]`: in the equations
put `v=y,w=z`. Long options have lengths `N−1,N−2,N−4,N−5`, none
divisible by three. Short options lie entirely in one core interval.
Thus no additional trades arise. The extra sizes in the replay are
sanity checks only.
