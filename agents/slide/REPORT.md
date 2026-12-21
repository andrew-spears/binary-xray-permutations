# HIT — shorten G1 to a guarded slide of two distinct holes

Use sums (reflect one axis to convert differences), distinct increasing targets
and zero-based coordinates. Landau means that slack at cut k, the sum of the
first k targets minus the sum of the first k entries of **each** sorted margin,
is nonnegative and ends at zero. Strict means no internal zero. A tight cut
splits both sorted margins and targets there, by equality in the two lower bounds.

**Proved reduction.** The following single implication would give both G1
(one missing column) and the unrestricted conjecture. This route avoids
assuming any specific anchor in a smaller solution; one path chooses it.

Write B(x,y) for rows [0,n−1] except x and columns [0,n−1] except y.

**Slide (open).** For 0 < x < y < n−1 and smallest target > x, solvability
on B(x−1,y+1) implies solvability on B(x,y) for the same targets.
It suffices to consider strict destination boards. This is existential;
it need not follow a prescribed path in a given solution.

## Induction

At each size (number of cells), prove in order:

1. G1, including ordinary squares;
2. Landau suffices on B(x,y) with x < y and smallest target > x.

Size one is immediate. Transposition and translation are free, adjusting
sums by the total translation.

**G1 step.** Take m rows 0…m−1 and columns 0…m except h. A tight cut
leaves smaller G1 boards. If h is an endpoint normalize to the ordinary
square. There, place the smallest sum s at (s,0); s ≤ m−1 by averaging.
The remainder is smaller G1 after transposing. Its slack at k is the old
slack at k+1 plus min(k−s,0): for k < s it is nonnegative directly since
the remaining targets start at ≥ s+1 and increase by at least one.

Now take 0 < h < m and strict input. Again 1 ≤ s ≤ m−1 by strictness
and averaging. Delete s, subtract one from all remaining targets and take

    n = m,   x = min(s,h)−1,   y = max(s,h).

These holes are distinct and the new minimum is ≥ s > x. For k < s
the first k targets now sum to at least ks+k(k−1)/2; the margins sum to
at most k(k+1), since each i-th entry (from zero) is ≤ i+1.
For k ≥ s, writing u+ for max(u,0), the new slack minus the old at k+1 is

    k−s + (k+1−h)+ − (k−x)+ − (k−y)+.

This is −1 if s < h and k < h, zero otherwise. Strictness pays the unit,
and total equality survives. Invoke step 2 at the smaller size.

* If s ≥ h, transpose and raise columns by one. The missing cell is (s,0).
* If s < h, raise rows by one. Draw each cell as a directed edge from row
  to column. Sources are m,h and sinks 0,s. Reverse the path from m to
  its sink v, preserving all sums. Rows now lack s−v and columns lack v
  relative to G1; add (s−v,v).

**Two-hole step.** A boundary hole gives G1. A tight cut k ≤ x is impossible:
the first k sums are each > x and the two margins together sum to k(k−1).
For x < k ≤ y each part has at most one interior hole across both axes.
For k > y only the prefix can have two holes; it retains the guard.
Thus tight cuts reduce by size. On strict boards use secondary induction
on x. Moving the holes outward to x−1,y+1 reduces slack by one at cuts
x through y inclusive and leaves it unchanged elsewhere (the i-th paired
margin sum is 2i + [i≥x] + [i≥y]). Hence that board is valid and still
guarded; solve it and apply Slide. This completes the conditional proof.

## What breaks without the guard?

**Proved obstruction.** Suppose there are internal cuts i ≤ x < y ≤ j
with slack one at both, i,x,y,j all of the same parity, and every target
between the cuts odd (zero-based indices i through j−1). Then no witness exists.

Indeed the first i cells use the lowest i coordinates on each axis except
for one replacement i−1 → i on one axis. The last n−1−j cells likewise
replace j+1 → j on one axis among the largest coordinates. This is forced
by the unit excess and unit deficit. If either replacement is unavailable
we are already done. Thus the middle has two copies of [i,j] minus x,y,
with i replaced by i−1 and j by j+1. Before the replacements the two
parities balance; afterwards they do not. Odd sums require balance.
The guard rules this out since the first i sums give slack at least
i(x+1)−i(i−1) > 1.

For example B(1,3) at n=5 fails for 1,3,5,7 even though B(0,4) has
the four cells (r,r−1), r=1…4. The failed slide is **not** a counterexample
to the original conjecture.

**Empirical converse only.** On every strict Landau board with distinct
interior holes 0 < x < y < n−1 through n=16, this obstruction explains
every failure. At n=16: 76,818,903 instances, 33,218 impossible, all
10,535,460 guarded instances solvable. No inference to arbitrary n.

## Recheck (repo root, assertions on)

```
g++ -O3 -std=c++17 agents/slide/check.cpp -o /tmp/slide && /tmp/slide
python3 agents/slide/lift.py
```

The first enumerates increasing targets by the strict prefix bound and
the minimum possible remaining total. It independently tries every cell
of each sum, pruning only by Landau, and verifies the labelled witness
or checks agreement with the obstruction. Columns: n, total, impossible,
guarded. The second directly solves the reduced boards and replays the
G1 lift for every strict interior-h instance through m=10; columns:
m, number adding (s,0), number adding (0,s).
