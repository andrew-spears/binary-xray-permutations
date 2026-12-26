# HIT — two extra incidences: only the outermost pair matters

**Hand reduction, all sizes.** Unlike the [two-hole slide](../slide/REPORT.md),
use consecutive margins with repeats. Take distinct increasing sums T
on the margins

    [0..m−1] + one extra x,   [0..m−1] + one extra y,   −1 ≤ x < y ≤ m.

Equivalently pair two copies of the interval and the extras into
unordered edges with the given sums: walk from x until stuck at y,
then orient the remaining cycles. Require Landau (each prefix total
at least that of the two sorted margins, equality at the end) and
the **guards** `min T ≥ x`, `max T ≤ m−1+y`.

Call a pair **terminal** if x=−1 or y=m. In particular (−1,m) is the
ordinary conjecture after adding one to all rows and sums. For fixed
T the sum x+y is fixed and there is just one terminal pair.

**Open implication sufficient for the conjecture.** Start with
`0 ≤ x < y ≤ m−1` and a guarded solution of one of these kinds:

* anchored: contains (0,x) with minimum sum x, or its reflection
  (y,m−1) with maximum sum m−1+y;
* split: some internal Landau bound is tight.

Can the *same sums* be realized at the terminal pair? No intermediate
pair need be realized, and the new solution may change arbitrarily.
Even a constructive rule for just **one** choice of the smaller
solutions below would suffice.

## Why it suffices

Induct on m for **terminal** inputs only. At m=1 the three possible
pairs are immediate. For m≥2 necessarily `y≥1, x≤m−2`: if y=0 then
x=−1 and T must fill [−1,m−1], short of the required total; reflect
by `v → m−1−v` for the other end.

While both guards and all proper prefix inequalities are strict,
contract to `x+1,y−1`. The guards leave room for m+1 distinct integers
only if `y−x≥3`. Slack drops by one exactly at prefix lengths
`x+2..y` (compare the sorted margins). Thus the contraction is valid
and guarded. Stop at the first equality.

* **Lower guard tight.** Use (x,0), removing the extra x and the first
  ordinary column. Subtract one from both coordinates of the remainder:
  this gives m−1 with extras `−1,y−1` and sums `T[1:]−2`. The guards
  follow from strict increase and the old upper guard. Slack at k is
  the old slack at k+1 plus `min(0,k−x)`. For k<x use the unshifted
  remainder directly: its paired margins start `1,3,…,2k−1` or lower
  and its sums start at least at x+1. Solve by induction. Reflect for
  the upper guard.
* **Tight cut k, both guards strict.** Then `k≥x+2`: for `k≤x+1` the
  margins total `k(k−1)` but each sum exceeds x. By reflection `k≤y`;
  strict endpoint inequalities also give `2≤k≤m−1`. The first k rows
  and columns form the smaller problem with parameter k−1 and extras
  `x,k−1`. The remaining part, subtracting k on both axes, has
  parameter m−k and extras `−1,y−k`. Both are terminal. Landau splits;
  the new upper guard on the prefix is `2k−3`, the last paired margin
  sum, so follows by subtracting the preceding prefix bound. Reflect
  for the other new guard. Join the two smaller solutions.

If we contracted at all, invoke the open implication once. Otherwise
we are done already. This proves the reduction.

**Stronger sufficient step.** It would also suffice to move any guarded
solution out to `x−1,y+1`. At x=0 or y=m−1 this always works. Orient
as above and draw arcs `r → c+1`. Net sources are 0,x and sinks
y+1,m with multiplicities. If the sources or sinks coincide there
must be a path from x to y+1. On that path replace `(r,c)` by
`(c+1,r−1)` and transpose the board. The changed extras are exactly
as required. The same construction works whenever such a path exists.

## Why skip pairs? Two finite obstructions

Allow any step changing **each sorted endpoint of each labelled edge**
by at most one, keeping the sums and landing at *any* guarded pair
for this m. This includes the path above, shifted unit cycle reversals
and simultaneous moves. For m=14, x+y=12:

* `3 5 7 8 10 11 12 13 14 16 17 18 19 20 21` has an anchored start
  at (3,9), obtained by the lower-guard deletion above. Its whole
  component has three states there, one at (2,10), **none** at
  (1,11) or (0,12), but four at (−1,13). It can jump straight to
  terminal. Thus even an anchored start need not give the intermediate
  solutions by unit moves.
* `3 5 7 8 9 10 11 13 14 16 17 18 19 21 23` has a six-state
  component entirely at (2,10). This start is **not** anchored: the
  maximum uses (11,12) rather than (10,13). Arbitrary starts can fail
  even for terminal reachability.

In each case from the exhibited (2,10) state, radius two suffices for
(1,11), then unit steps reach terminal. No counterexample to existence.

**Recheck:** `python3 agents/surplus/replay.py` (assertions on).
`trap()` gives the starts. For edge `(u,v)` try every
`(u+d,v−d)` still sorted with d in range, consuming exactly the new
incidences. BFS exhausts both components. Separately the script
replays the stronger step recursively on every guarded valid input
through m=9 (6,195 at m=9), trying radius one then two. It checks
labelled sums and both sorted margins, including actual permutations
for the ordinary cases. This sweep is evidence only.

## Finite classification: every start, not one per T

Through **m=14**, up to reflection the six states above are the
**only** guarded starts failing to reach terminal by radius-one moves.
In particular every anchored or split start works in this range.
The stronger local question for arbitrary m is open for these starts.

**Certificate strategy.** Reflect to `x+y ≤ m−1`, so terminal is at
x=−1. It suffices to descend from each nonterminal state to any smaller
x, except in a closed component. The case x=0 was proved above.
At x>0 enumerate all pairings with the required degrees, distinct
sums and guards. Use either orientation of each edge `(a,b)` to give
an arc `a → b+1`. A trail **not reusing an edge ID** from x to y+1
suffices: changing `(a,b)` to `(a−1,b+1)` along it cancels all internal
incidence changes. A closed trail preserves all degrees. Sorting
endpoints after either operation changes neither sum nor radius bound.

The C++ filter finishes one vertex at a time, choosing its remaining
partners in increasing order (repeats violate distinct sums). Prune
when a trail already works: its edges survive every completion. For
each completed failure try one closed trail then the same test. At
m=14 there are 1,031,189 failures before the closed-trail test and
212 after. Python tries all same-pair radius-one changes on survivors,
looking for a unit descent or a direct terminal jump. It checks the six
exceptions are unanchored, unsplit and closed even under arbitrary
guarded jumps. Thus no descent from outside can get stuck in them:
the moves are reversible.

```
cd agents/surplus
g++ -O3 -std=c++17 filter.cpp -o /tmp/surplus-filter
/tmp/surplus-filter | python3 replay.py classify
```
