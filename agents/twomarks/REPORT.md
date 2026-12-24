# HIT — two missing rows detect all completions, to within one

On `0..n−1` place `n−2` labelled sums D, with distinct rows and
distinct columns. Repeats **among sums** are fine. Set
`k = n(n−1) − sum(D)`. Two new labels X,Y are to have sums `x,k−x`.

**Hand theorem, n≥2.** Count partial placements by the **sum of their
two unused rows**, H(z). Count full permutations with the requested
labels by W(x). Then

    W(x)>0  iff  H(x−1)+H(x)+H(x+1)>0.

This even holds separately in each component of partial placements
under path and cycle reversals at shifts `−1,0,1`. Count a permutation
there if deleting X,Y leaves a placement in that component. Equivalently,
the possible sums of one free row and one free column are exactly the
possible sums of both free rows enlarged by one in both directions.
There is no need to prescribe individual holes or the connecting paths.

## Two exact counts

Draw each cell `(r,c)` as an arc `r → c+d`. Reverse an entire path
or cycle by `(r,c) → (c+d,r−d)` when the result stays on the board.
Include empty paths when a source is also a sink. Transposition reverses
all ordinary (`d=0`) components, so H(z)=H(k−z) even locally.

Among the W(x) permutations:

* **Ordinary:** exactly `2H(x)` have X,Y on the same ordinary cycle.
* **Shifted:** exactly `H(x−1)+H(x+1)` have them on the same component
  at `d=1` (the path `0 → … → n`, or a common cycle).

To see both, let A be the two missing rows and B the two missing
columns of a partial placement. At `d=0,1` look for paths from `b+d`
to a, for `b in B, a in A`. At 0 there are two. At 1 there are one or
two: the only additional source and sink are 0 and n respectively.
Each such path stays on board and is reversible. Write a',b' for the
unused choices in A,B. Reverse the path and add

    X=(a',a−d),   Y=(b+d,b').

These fill exactly the vacancies. The new segment goes X, reversed
path, Y, and X has sum `sum(A)−d`. Conversely, if Y follows X on
the path or they share a cycle, delete them and reverse the intervening
segment from the head of X to the tail of Y. This recovers the placement
and the path choice, also when the segment is empty. Thus d=0 gives
the first count.

At d=1 a placement counted by H(x+1) contributes either one permutation
with X before Y on the path, or two with X,Y on a common shifted cycle:
in the second case the other connection closes that cycle. Hence

    H(x+1) = #(X before Y on path) + ½ #(common shifted cycle).

Exchange X,Y and use H(k−x+1)=H(x−1) to get the other order. This
proves the second count. Compare [one mark](../slide/FLOW.md) and
[two successive switches](../lift/REPORT.md).

## Why these tests are exhaustive

For X,Y let p,q respectively denote `column − row`. Summing over W(x),

    W(x) = Σ_shifted together (p+1)(q+1) − Σ_ordinary together p q.

Indeed, with both sums unrestricted on the right, each summand difference
is `1+p+q`, averaging 1 by transposition. At shift d, if the marks are
separate, at least one is on a cycle. Reverse the cycle of X if possible,
otherwise that of Y: this involution negates `(p+d)(q+d)`. It stays in
the same partial component since deleting the marks cuts a full cycle
into reversible segments. Thus the omitted terms cancel. The two counts
now prove both directions of the theorem. In particular
`W(x) ≤ n² (H(x−1)+2H(x)+H(x+1))`.

## Proposed induction (fails locally for distinct sums)

For `n≥3` set `h=min(min(D)−1, k−max(D)−1)`. The two added marks are
strict extremes for `x≤h`. In a nonempty component put `m=min supp H`;
then `min supp W=m−1`. **Question:** for each `m≤x≤h`, must at least
one of `H(x−1),H(x)` be positive? Even allowing H(x+1) as a third
option suffices for the unrestricted conjecture. Induct on size, then
total internal prefix slack. Split tight cuts. Otherwise move the
extremes apart by one and solve by induction (all internal slacks
decrease by one). Its component has W(x−1)>0, hence x≥m. The question
and theorem would restore the desired pair.

**Finite check:** the two-option question passes through n=12.
H(x) alone fails for the first time at n=10. Take columns in row order

    − − 4 0 1 8 3 5 6 2

Then D sorted is `3 5 6 9 11 12 13 14`, k=17, h=2. The ten placements
of this component give H support `{1,8,9,16}`. Thus `2,15` work but
cannot share an ordinary cycle **in this component**. This is not a
counterexample to the global common-cycle question.

## First three-value failure and an infinite family

**Proved with a ten-state check.** At every `n=13+L`, L a nonnegative
multiple of 12, a component allows the strict extremes `3,2n−4` but
not `4,2n−5`. Even the three-option question thus fails starting at
n=13. This rules out starting from *any given* solution and using
only unit reversals after removing the marks. It does not rule out
choosing a better component.

Begin with the following partial permutation (columns in row order):

    − 4 − 3 9 7 5 1 8 10 0 6 2

Stretch at `(i,j)=(4,5)`: insert L rows starting at i and L columns
starting at j, translating old coordinates ≥ the respective thresholds
by L. Add the L cells `(i+t,j+t)` for `0≤t<L`. The interior sums are

    5,6;    8,10,14 plus L;    11,12,13,16,17,19 plus 2L;
    9,11,...,7+2L (empty at L=0).

They are distinct by parity and range, strictly between the requested
extremes. In the component there are exactly ten states, with
`supp H={2,n−1,n,2n−3}`. Hence W(1),W(3) are positive but W(4) vanishes.
Both complete target lists at 3 and 4 have strict Landau inequalities:
start with the permutation at 1, then every proper prefix increases.

**Why checking L=0 and 12 suffices.** At 12, every reachable state
is a stretch of one of the ten base states, each once, now with
`3≤i≤6, j=9−i`. In arcs at shift d the inserted cells form a strip
of steps `h=j+d−i`. For h=0 they are isolated loops. Otherwise
`1≤|h|≤4`: they form |h| chains, joining the lower and upper copies
of each vertex between the two insertion thresholds i and j+d
(lower inclusive, upper exclusive). Indeed for h positive, starting
at any of `i,...,i+h−1`, exactly `L/h` steps take it to its translate
by L. For h negative start at the translated end and descend.

Thus for all **positive** multiples of 12 the paths and cycles are
identical except for chain lengths; the board boundary tests are
unchanged. In a legal reversal at L=12 either all inserted cells
reverse or none do: a proper nonempty subset for nonzero h would
give two different displacements among the inserted labels, contrary
to the checked stretch form. The same chains are selected for every L.
Reversing all changes the thresholds to `(j+d,i−d)`; reversing none
keeps them. For the old labels each new coordinate is a constant or
a constant plus L. These expressions match the successor stretch at
12 and hence identically: the base coordinates lie in 0…12, and the
untranslated ones in a stretch are below 6, the translated ones at
least L+3 (a unit shift preserves the separation). This proves the
same transition graph. The holes are just translated base holes.

**Escape.** Allow shift −2 once in the starting state. Reverse the
path `9+L → 8+L → 6+L → 3+L → ... → 3 → 1 → 2`, where the descent
to 3 uses the inserted strip. Fill `(0,4),(n−4,n−1)`. Thus both
target lists really have permutations.

Recheck from root with assertions on:

    python3 agents/twomarks/replay.py
    g++ -O3 agents/twomarks/check.cpp -o /tmp/twocheck && /tmp/twocheck

Python completes directly in all four labelled ways, checking the
counts and weighted identity on all labelled placements through n=6,
including repeats, and the examples above (L=0,12,24,120). C++ prints n, components,
placements visited and missing middle values (at n=12: 4390 components,
60,548,053 placements, 4 misses). It enumerates increasing interiors
in `[2,2n−4]`, necessary since x≥m≥1 and both extreme sums move inward
from a permutation. It skips h no larger than the Landau lower bound
on x−1, namely the maximum of 0 and `j(j+1)−sum(first j of D)`.
Seeds need only have row-hole sum ≤h; traversal is unrestricted.
