# HIT — slack two by adding a forced sum

Use the [guarded induction](REPORT.md). In step 2 order boards of equal
size by **total internal slack** instead of x (the outward move still
decreases it). This note does not assume Slide.

**Reduction.** On a strict B(x,y) with 0 < x < y < n−1 and smallest
target > x, suppose the minimum slack over cuts x…y is 2, attained at
some k ≥ 3. Then the induction hypotheses suffice: G1 and guarded
two-hole boards with fewer cells, plus guarded boards with the same
number of cells and smaller total slack. No claim here for minima
attained only at 1 or 2, or for larger minimum slack.

## Three interfaces

Use unordered edges; we need degree two on [0,n−1] minus one incidence
each at x,y. Orient the path from y to x and all cycles to recover a
permutation of the required margins. With `D(j)` denoting **two** copies
of [0,j], the three prefix options (multiset arithmetic) are

```
L   D(k)   − x − (k−2)
M   D(k+1) − x − (k−1) − k − (k+1)
H   D(k−1) − x + (k+2)
```

Reflect the suffix in n−1 (each endpoint v becomes n−1−v), putting
m=n−1−k and h=n−1−y. Its corresponding options are **H,M,L** respectively
with k,x replaced by m,h. Adding after undoing reflection gives the
required degrees. We produce one suffix option and **all three** prefix
options. Only the selected one must fit within the original board.

## Prefix

Let t be the first k targets, zero based. Their total is k²−x+2.
Indeed k>x since slack at x is at least 2x. Summing t[i] ≥ x+1+i
gives k(k−1)/2−(k+1)x+2 ≥ 0, hence x ≤ k−2, and x ≤ k−4 for k ≥ 6.
Relative to the baseline 2i+[i≥x], every nonempty prefix has slack
at least 2 (before x use the guard). In particular t[k−1] ≤ 2k−1.

**M.** Append the sum 2k+1 and solve B(x,k−1) on [0,k+1].
The holes differ, the guard holds, the first k bounds increase by at
most one over baseline, and the new total is exact. The new cell must be
{k,k+1}; deleting it gives M. If m>1 this is smaller. If m=1 then y=k
and the old final target was 2k. The new board has the same number of
cells, but internal slack drops by one at cut k and is unchanged elsewhere.

**L,H for 3 ≤ k ≤ 5.** Direct finite check `small()` in `double.py`.
It enumerates increasing t with the above total, guard and slack bounds
and verifies both witnesses, including k=3,x=1 where L omits 1 twice.

**L for k ≥ 6.** Smaller B(x,k−2) on [0,k]. Proper prefix bounds
increase by at most one over baseline and the total is exact.

**H for k ≥ 6.** Pair k+2 with z=t[k−1]−k−2. If z=x, use the
penultimate target instead, resetting z=t[k−2]−k−2. Then z ≤ k−3
and z ≠ x. In the first case z ≥ x−2, with a negative value forcing
x=1 and t entirely minimal, inconsistent with the total for k ≥ 6.
In the second case z ≥ x−3. A negative value would imply x ≤ 2 and
t[k−2] ≤ k+1. Hence

    k²−x+2 ≤ (k−1)(k+4)/2 + k+x+2,

or k²−5k+4 ≤ 4x, impossible for k ≥ 6.

Remove that target; solve the remaining guarded B(x,z) on [0,k−1],
transposing if needed. Total equality holds by construction. Cuts i ≤ z
retain the baseline bounds; cuts i ≤ x pass by the guard (the paired
margins sum to at most i² there). For i > max(x,z) subtract the suffix:
at every j ≥ i the remaining target is at most j+z+3 ≤ 2j+2, by
distinctness up to the removed target. The only exception to that
argument, the retained last target in the second case, is k+2+x ≤ 2k−2,
also within the paired margin. This proves Landau.

## Suffix

The m reflected targets have baseline 2i+[i≥h], total m²−h+2, strict
internal slack and slack ≥ 2 at cuts h…m, by reflection. If m=1,
h=1 and the target 2 uses {0,2}, option M.

For **h ≥ 2**, solve smaller G1 with rows [0,m−1], columns [0,m] minus
h−2. This costs one slack at cut h−1 and two thereafter. Draw r → c+2.
The path from h ends at v=m,m+1 or m+2. Reverse it by replacing each
cell with (c+2,r−2); vertices 0,1 cannot occur on this path. The rows
lose h and gain v; columns gain h−2 and lose v−2. This gives L,M,H
respectively, allowing the trivial path if h=m.

For **h=1, m ≥ 2**, use rows [0,m] minus m−1, columns [1,m], smaller
G1 after translation and transpose. This costs one slack at every
internal cut and two at the end. In r → c+1 reverse the path from 1
to m−1 or m+1, allowing the trivial path at m=2. This gives L or M.

## Recheck

`python3 agents/slide/double.py` checks the finite base and replays every
eligible strict guarded board/cut pair through n=13 with labelled cells
(26,045 pairs at 13). The solver enumerates each possible cell on the
first target and recurses. The replay checks all prefix options, reverses
a suffix path, orients the result and verifies the margins and sums.
