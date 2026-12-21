# HIT — slack is the degree of the path-reversal graph

Fix m labelled sums, repetitions allowed. Use all placements with distinct
nonnegative rows and distinct nonnegative columns, **no upper bound**.
Write R,C for the two sets, U for their multiset union, and

    s = sum of targets − m(m−1).

**All sizes.** Join placements by single shifted **path** reversals at
any integer shift, including zero. Each nonempty component has:

* degree exactly s at each vertex, with all neighbours having different
  ordered margins (R,C), also different from the original;
* at least s+1 ordered margins, none accounting for more than 1/(s+1)
  of its placements;
* at least floor(s/2)+1 distinct U. More precisely, if p is the maximum
  of |R minus C| in the component, at least
  `1 + ceil((s−p+p(p−1))/2)` occur.

The first two support bounds are sharp at every s: a single sum s gives
a complete graph on its s+1 cells. Combined coordinates can therefore
be forced by the sums alone exactly at slack 0 or 1 (assuming feasibility):
at 0 both margins are initial intervals; at 1 just one last coordinate
is raised by one.

## Counting all shifts at once

Draw the arcs r → c+d for a fixed integer d. Sources are R minus (C+d);
sinks are (C+d) minus R. Each source a starts one path ending at b.
Reverse it, changing (r,c) to (c+d,r−d) along it. This is legal exactly
when a−d and b are nonnegative: all internal vertices are in both sets.
It keeps each labelled sum and changes the margins by

    rows a → b,    columns b−d → a−d.

The two set differences recover a,b,d, and reversing the new path is
the inverse. No cycles are used as moves.

For d>0 the sink test is automatic. Count legal sources over all such d:
for each row r count the missing columns in [0,r). This gives
`sum R − #{(r,c) in R × C : c < r}`. By transpose, negative shifts
contribute `sum C − #{(r,c) in R × C : r < c}` (transpose reverses
the shifted path after translation). Shift zero contributes m−|R∩C|.
Adding gives s. Moreover the closed neighbourhoods of vertices with
the same ordered margins are disjoint by local distinctness, proving
the concentration bound.

## Forgetting which axis

Choose a placement attaining p. Only the p zero-shift moves preserve U.
Indeed a nonzero move removes a,b−d and adds b,a−d, disjoint pairs
since a ≠ b and d ≠ 0. The change of U thus specifies these two
unordered pairs. Given which removed value is the row a and which added
value is the new column a−d, the move is determined.

At most **two** moves can give the same changed U. Otherwise both
choices of removed row and both choices of added column must be possible.
Thus both removed values are distinct and present on both axes, while
both added values are distinct and absent on both axes. This would
create four extra singly occupied coordinates, increasing p by two.

Furthermore for each a > h in R minus C the path starting at a for
d=a−h is legal. Its resulting U determines the move uniquely: the
removed a cannot be the old column, and the added h cannot be the new
row. These are p(p−1)/2 positive-shift moves. Transposing and using
C minus R gives as many **negative**-shift moves with the same uniqueness
property. So of the s−p nonzero moves at least p(p−1) have no collision,
giving the stated bound. Since p(p−2) ≥ −1 this implies floor(s/2)+1.

## Recheck

`python3 agents/regular/replay.py` exhaustively constructs labelled
placements for all nondecreasing lists of 1–5 sums from 0…7, including
repeats. Checks all moves, inverses, labelled sums, margins, components
and bounds. The argument concerns partial placements, not how to force
an interface when both halves must fit.
