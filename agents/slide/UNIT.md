# HIT — only slides with strict outer board are needed

Use the [guarded induction](REPORT.md), with B(x,y) missing row x and
column y on 0…n−1. All indices zero based.

**Reduction, all sizes.** Assume G1 and the guarded two-hole statement
(step 2 there) at smaller numbers of cells. On a strict guarded B(x,y)
with 0 < x < y < n−1, any cut k in [x,y] with slack 1 suffices for a
witness. Thus in the induction we only need Slide when **both** boards
are strict: the outer board loses one slack exactly on [x,y].
This is not an unconditional proof of Slide.

## Let the suffix choose

The outer board, oriented with missing row y+1 and column x−1, splits
at k. Solve just its suffix by smaller G1: rows [k,n−1] minus y+1,
columns [k+1,n−1]. In the shifted arcs r → c+1 there are paths from
k,k+1 to y+1,n (including trivial paths at overlaps). Reverse the one
ending at y+1, with source v, replacing each cell by (c+1,r−1).
It cannot meet n, and v ≥ 1. The rows now omit v from [k,n−1],
the columns omit y from {v−1} ∪ [k+1,n−1]. So the prefix needs:

```
v       rows                           columns
k       [0,k] minus x                  [0,k] minus k−1
k+1     ([0,k−1] minus x) plus k+1     [0,k−1]
```

We prove **both** choices available. For example at n=6, x=1, y=k=4,
sums 2,3,5,6,9, the suffix path is trivial at 5. The second row of the
table works by placing 5 at (5,0); the remaining sums 2,3,6 use
(0,2),(2,1),(3,3). Placing 6 at (5,1) instead would leave equal holes.

## Proof of the two choices

Write the prefix targets as t[0]…t[k−1]. The guard forces k > x:
at cut x the slack is at least 2x. The prefix total is k²−x+1 and
t[i] ≥ x+1+i, so

    k(k−1)/2 − (k+1)x + 1 ≥ 0.

In particular k ≥ x+2 (substitute k=x+1); equality k=x+2 is possible
only at x=1, k=3 with targets 2,3,4.

For v=k take the first row of the table directly by smaller step 2.
The two holes differ and every proper prefix has the original Landau
bound; the last coordinate change accounts for the one extra unit.

For v=k+1 use (k+1,z) for the largest target, putting z=t[k−1]−k−1.
We have x−1 ≤ z ≤ k−1 by the guard and Landau at k−1. If z=x,
take the penultimate target instead. Indeed then t[k−2] = k+x:
the only other possibility is k+x−1, forcing the first k−1 targets
to their minima and the last to one above its minimum. The total would
give k(k−1) = 2(k+1)x, impossible since k+1 would divide 2.
So in this case reset z=x−1. In both cases remove the chosen target.

The residual board is B(x,z) on 0…k−1. Its holes differ, the guard
holds after ordering them, and the total is correct. Up to cut z
the old prefix bounds suffice. From index j=z+1 on, each remaining
target is **at most** the paired margin value 2j+1+[j≥x]:
in the usual case t[j] ≤ j+z+2 by distinctness. In the exceptional
case this same bound follows from the penultimate target except for
the new last entry k+x+1, which is ≤ 2k−2 since k ≥ x+3 in that case.
Thus all later cuts follow by subtracting suffixes from the total.
Apply smaller step 2 and put back the removed cell.

## Recheck and limitation

`python3 agents/slide/unit.py` builds and checks both options, then
glues the one selected by the suffix, on every eligible strict guarded
board through n=13 (25,715 board/cut pairs at 13). The proof does
not use enumeration.

**NOTHING for a single shifted path on strict outer boards.**
For x=1,y=2,n=5 and targets 2,3,5,7 the outer board oriented as above
has only (0,2),(1,4),(2,1),(4,3): sum 7 forces (4,3), then 5 forces
(1,4), then 2 forces (0,2). Both boards are strict. Source x leads
to n, not y+1, so that one reversal cannot slide. Yet replacing (2,1)
by (3,0) gives the transposed destination. Other moves remain possible.
