# NOTHING — even a distance maximizer can trap the extreme transfer

**Counterexample, n=58.** Both the input and the result of raising
the smallest sum and lowering the largest by one are strict valid
binary lists. On a maximum-distance input witness, the following
procedure can fail even with an unlimited number of moves:

* Mark the two edges with + and − respectively. On the + edge swap
  an endpoint x with any occurrence of x+1 on another edge; move
  the + there. Reflect for −. Meeting cancels both.
* At any time exchange IDs on edges of equal current sum.

`python3 agents/optimaltrap/check.py` is the full example and recheck
(assertions on, under a second). Work on unordered edges, orienting
cycles to give a permutation. `G` is the input, `T` its sums by ID,
`D` the desired sums. The two marks start on IDs 0 and 15.

**Proof.** In the first 15 edges use the disjoint sets

    X = {1,5,16,18,31,43,48,57},    Y = (X+1) minus {58}.

Together they have degree two at every vertex in their union. The
plus edge has both ends in X; the others join X to Y. A plus swap
stays in this group and preserves the rule. The next 15 are reflected
in 57, disjoint and trapping minus. There can be no ID exchange:
the 58 desired sums, 15 possible temporary plus sums and 15 possible
temporary minus sums are all distinct.

For optimality, partition the sorted ranks. From total distance
subtract twice the sum over cuts j of `sum(first j sums)−j(j−1)`.
For a part followed by h more parts this gives coefficients
`−1−2h, 1−2h` on smaller and larger ends. They are nondecreasing
in this order across parts. Sorting the doubled coordinates into this
order maximizes the expression, with cut slacks zero and contribution
`floor(r²/2)` per part of size r. The bound adding the slacks back
is 1088 for cuts 3,29,55, attained by G (the script minimizes over
all cuts by DP).

**Escape.** A sum-preserving trade of just three edges, IDs 6,26,39,
retains the maximum and allows the plus swap sequence at endpoints
1,31,13,40,55. The script replays every intermediate by label,
including row and column checks. Thus this does **not** rule out
choosing a suitable maximizer or allowing trades, and the repaired
output is not claimed optimal.
