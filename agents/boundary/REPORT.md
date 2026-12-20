# HIT — one boundary cycle permits every unit transfer

**Theorem, all sizes.** If a permutation of `0..n−1` has 0 and `n−1`
in one cycle, increase the sum of **any** cell by one and decrease the
sum of **any other** cell by one. The result is realizable. No ordering,
distinctness or slack assumptions. The output need not retain the cycle.

This changes the [end-cycle question](../rare/REPORT.md#3-next-conjecture-and-rechecks):
we needn't control which sums go on the cycle. **Open:** does every
solvable unsplit binary target have a witness joining the boundary
vertices? This suffices for the unrestricted conjecture: induct on size
and then total internal slack. Split at tight cuts. Otherwise decrease
the smallest sum and increase the largest by one. This preserves strict
order and lowers each internal slack by one. Solve by induction. If
the predecessor splits, use [one-unit gluing](../lift/REPORT.md);
otherwise apply the question and theorem.

## Proof

View each cell as a labelled unordered edge on `0..n−1`. Degree two
everywhere suffices: orient the cycles, including loops and double
edges. Mark the edge that needs +1 with an up token. Pick one endpoint
x and exchange it with an occurrence of `x+1` on another edge, passing
the token to that edge. The old sum is repaired and the new edge needs
+1 instead. A down token works symmetrically. Stop on meeting: the
errors cancel. Unlike a row/column chase, either incidence can be used.

**1. Solo route to the top.** Ignoring any down token, one can always
bring the up token onto an edge incident with `n−1`. Orient the cycles
and draw the shifted arcs `r → c+1`. There is one path `0 → … → n`
and otherwise cycles. Starting with the marked arc `(r,c)`, follow its
successors: exchange column c with the next row `c+1`, then that
edge's original column with the next row, etc. These are unordered
endpoint swaps; no orientation condition is needed after a swap.
On the path we finish at column `n−1`.

On a shifted cycle go all the way around, returning the token to the
mark. Each involved edge `(a,b)` now has ends `{a−1,b+1}`. For a
one-arc cycle this means no change. Orient the new ordinary cycle of
the mark so its row is `r−1` (either endpoint can be the row). Repeat.
The row strictly decreases and row zero is on the path. This implements
the exposure argument by actual token moves, in at most `n²` swaps.
Reflecting gives a down route to 0.

**2. Same ordinary cycle suffices.** Cut the two marked edges and
direct both remaining paths from the up ends to the down ends,
including empty paths. Orient unrelated cycles. Rows now omit the two
down ends and columns omit the two up ends. In shifted arcs, the three
sources are 0 and the two up ends plus one; the sinks are n and the two
down ends. Include trivial paths at overlaps. Thus some up end plus
one leads to a down end. Pass the up token along this path as in §1,
including a final swap onto the down edge. This is the second switch
of the two-unit proof, written as swaps.

**3. Intersection lemma.** Record for each solo route the **initial**
ordinary cycles of its successive token edges, including the start.
If the lists intersect, we win. Take the first cycle C on the down list
that occurs on the up list. Stop both routes just before their first
entry into C; a token starting there stays there. The two approach
prefixes touch disjoint initial cycles outside C, so can be replayed
together. Every changed edge has carried the moving token.

An entry into C swaps an incidence on the token's current cycle with
one on C. Exchanging endpoints between distinct cycles merges them;
the token is now on that merged cycle. Perform the entries one at a
time. If the second wanted an incidence moved by the first entry,
use **any** incidence at the same vertex instead: the whole vertex
is on the merged cycle. Either the tokens meet or they now share a
cycle, so §2 finishes. The theorem follows since the two terminal
vertices in §1 lie on the same initial cycle.

## Cut version

Partition the sites at k. Suppose one ordinary cycle meets both sides,
all others are confined to one side, and the crossing cycle contains
`k−1` or k. A transfer from **any** edge touching the low side (+1)
and any other touching the high side (−1) works: each solo route must
visit the crossing cycle. Until it does, all touched vertices are on
the starting side; even an adjacent swap crossing the cut must use
that cycle. With no crossing cycle both routes visit the initial cycle
of `k−1` (to cross they must use the two adjacent sites).

In particular, at slack 3 try a predecessor with one low sum reduced
and one high sum increased. If its first k edges use two copies of
`0..k−1` with **one** site replaced by a site two higher across the
cut, it works: the two sites with one incidence of each colour are
on the same mixed cycle (colour changes come in pairs), one is `k−1`
or k, and all other cycles are confined. Thus among slack-2 shapes
only the double replacement `k−1,k−1 → k,k` can obstruct this test.
This does not establish that a single replacement is available.

**NOTHING for arbitrary starting witnesses.** Take the unordered edges

```
11 23 34 2a 4a    06 08 67 78 99    55       (a = 10)
```

Raise `11`, lower `99`. Both sum lists are binary. The up edge always
has both ends in `{1,3,10}`, the other four edges of its group join
that set to `{2,4}`. This is invariant since the next higher sites
on board are precisely `{2,4}`. The down group has the reflected
invariant. No sequence of these swaps can succeed from this witness.
This is not an obstruction to other witnesses.

Recheck: `python3 agents/boundary/transfer.py` without `-O`. Replays all
ordered distinct marks on all permutations with connected boundaries
through n=7 (105,840 at 7), plus all row-separated pairs passing the
cut test on the rest (42,835 at 7). Checks margins and sums by ID.
Also solves the [size-14 loop trap](../lift/REPORT.md#4-nothing--blindly-iterating-does-not-give-three-units)
in seven swaps. The proof does not depend on enumeration.

**Next:** joining the boundary vertices is equivalent to realizing
the same sums with rows `0,0,1,…,n−2` and columns `1,…,n−1,n−1`:
orient both paths from 0 to `n−1`, or undo this. The sorted-margin
lower bounds are exactly strict Landau. Try arbitrary sorted margins
with consecutive support, repetitions allowed, retaining distinct sums.
