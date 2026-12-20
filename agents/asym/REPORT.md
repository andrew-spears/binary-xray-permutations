# HIT — unequal arms by batching path reversals

**All sizes.** Start with any solved middle M (possibly empty), and
put `p,p−1,…,1` on the left. There are at least `2^(p−1)` different
right arms we can use, for p positive. Choose any composition of p.
For each part k, writing h for p minus the sum of preceding parts,
append to the right

    −1,−2,…,−(k−1), followed by h−k+1 copies of −k.

The number of witnesses is at least `W(M) × ∏ (k+1)!` over the parts,
all joining vertices 0 and n−1 on one cycle. For example `5=3+2` gives

    5 4 3 2 1   M   −1 −2 −3 −3 −3 −1 −2      factor 144.

Read back the last part k from the last letter and remove k letters;
thereafter remove k plus the sum of parts already decoded for each
new k. Thus distinct compositions really give distinct arms. One part
recovers the [matched staircase](https://github.com/andrew-spears/binary-xray-permutations/pull/46).
All parts 1 give a run of `p(p+1)/2` minus ones.

As usual, letter e at index i prescribes sum `2i+e` (zero-based);
label the cells by index. The construction allows repeats; check strict
increase separately for binary targets. Here a nonempty binary M
automatically gives a binary target. The [unit transfer](https://github.com/andrew-spears/binary-xray-permutations/pull/45)
can then change any two sums by +1 and −1, respectively.

## General rule

The key is to let one side request releases and the other supply several
at once. The latter need not have a single repeated coordinate.

* Take **any** nonnegative left arm F with drops at most one and
  last letter at most one. Start at level 0. Read F backwards. Before
  prepending a, release down to `max(0,a−1)`, then set the level to a.
  Finally release down to zero. Each release lowers the level by one;
  record the levels **before** the releases.
* Partition this record into consecutive batches. In a batch
  `h_0,…,h_{k−1}` require `k ≤ h_0`. Put `x_j=h_j+j`, nondecreasing
  since between releases the level can only rise. Choose **any** `r≥k`
  and any ordering v of the multiset

      [k,…,r−1] + [x_0,…,x_{k−1}].

  Append the letters `i−v_i` for i from `r−1` down to 0, one such
  block per batch in chronological order. Each batch contributes the
  factor `∏ (c+1)!`, one factor for each distinct x of multiplicity c
  **in the x list alone**. If F starts positive the boundary vertices
  share a cycle.

For the staircase, the releases are `p,…,1`. In each batch all x
equal h; take `r=h` and v sorted to get the displayed family.
For an arbitrary F, a singleton batch at height h with `r=h` can
append **any solved word of length h shifted down by one**: choose
`v_i−1` to be the permutation in reflected coordinates, then relabel
the new sums within that block in the required order. Thus the
right side can itself include many independently solved pieces.

## Proof

At size n and level p keep the following multisets:

    rows                   [p]*p + [p,…,n−1]
    distances n−1−column   [q,…,n−1] + D

Here D is the list of q outstanding requests, empty initially. Start
with an ordinary witness of M. Prepending a shifts both coordinates
by one and adds `(a,0)`, preserving the invariant with new level a
(including a=0). Always `n≥p`.

Just before the first release of a batch, append its r cells in
reflected coordinates `(i,v_i)` about the new top `n+r−1` on both
axes. This gives precisely the declared letters and initializes D
to the x list: old distances increase by r. At release j the pending
list is `x_j−j,…,x_{k−1}−j`, so its first value is the current level
p and `p≥q` since `x_j≥k`. Temporarily allow negative columns if
some later x exceeds the current top. The invariant permits this.

Draw arcs `a → b+p+1` for cells `(a,b)`, using n for the current
size. Every vertex `p+1,…,n−1` has one outgoing and at least one
incoming arc by the ordinary distances `q,…,n−1`. Vertex n has one incoming
arc from the ordinary distance p and one per pending copy of p (the
batch added at least one row, so `p<n`). Trace any of these incoming
arcs backwards, always picking one predecessor. This reaches p:
no tail is below p, and all intermediate vertices have unique successors
and lead to n, so cannot repeat. Stop at p even if a negative column
gives an incoming arc there. Reverse by `(a,b) → (b+p+1,a−p−1)`, then
shift **all** rows by −1 and columns by +1. Sums stay fixed. Before
the shift rows exchange p for n, columns exchange `n−1−p` for −1.
Thus the new level is `p−1`, one request is deleted and all remaining
requests decrease by one.

Undo the global shift and follow the unique outgoing arc at n until
p, reversing back. This recovers the input and choice. Insertions
are also invertible given the schedule. Successive occurrences of
one x supply `c+1,c,…,2` choices, proving the factor. When F starts
positive the last action releases 1 with just one request left.
Before reversal the two paths from 1 to n have disjoint interiors;
after reversal and shift they form an ordinary cycle through 0 and
`n−1`. The final margins are ordinary.

**Recheck:** `python3 agents/asym/batch.py` without `-O`. All nonempty F,
batches, middle permutations and distinct orders v with `r=max(x)`
at final sizes 2–9 (54,161 inputs, 68,354 outputs at 9). Checks
inverse paths, labelled sums, both projections, counts and cycles.
Also all staircase compositions through p=7 with one central zero,
and empty-middle staircases through 7 with first batch length k,
`k≤r≤p+2`, remaining batches singleton with r=1, v sorted.
The argument does not assume that arbitrary equal-area arms work.
