# HIT — wrap arbitrary solved pieces using two clocks

**All sizes, finite-state proof.** Take positive words F,G on 1,2,3
with drops of at most one, each ending in 1, and with the same total.
Then

    F M (−reverse G)

is solvable for any solved M. Moreover, immediately **after every 1**
on either arm (reading from outside in), we may independently insert
any solved block. Thus on the right insert just *before* a −1 in the
displayed word. All blocks may be empty and may have repeated sums.
Sums are `2i+e_i` from i=0; check distinctness separately.

The point beyond a bounded-letter result is that the inserted pieces
and middle have **no** letter bound. In a smallest binary counterexample
there can be no such decomposition with valid pieces: all of them
would be smaller. Unlike a slack-only interface test, this proof chooses
path reversals using **both** arms. No global odd-count condition or
claim about a common boundary cycle is needed.

Example: `F=21111`, `G=321`. One schedule, omitting inserted blocks, is

    pay 2, L, pay 1, L, R, pay 1, L, pay 1, L, R, pay 1, L, R.

This starts with a direct 2 rather than paying through 1. After the
first L the left side is already ordinary and the right side still
has two copies of 2. The next payment serves both.

## Geometric moves

Reduce from outside in. At size N keep sorted margins A of rows and B
of distances `N−1−column`, initially both ordinary `0,…,N−1`. To solve
undo the reduction from the middle. As in the
[one-carry construction](https://github.com/andrew-spears/binary-xray-permutations/pull/48),
intermediate coordinates may be nonstandard.

* L deletes first letter a at `(a,0)`, removing a from A and N−1 from
  B, decrementing all surviving A entries. Remaining cells lose one
  from row and column. R symmetrically deletes the last letter −b at
  `(N−1,N−1−b)`, removing N−1 from A and b from B and decrementing
  surviving B entries. Other cells then keep their coordinates.
* Pay h (positive, less than N) replaces N−1 by h in each margin and
  increments all other entries. Require a unique top N−1 beforehand,
  and both new margins C,E in `1,…,N−1` containing every value from h
  through N−1. Use the payment only when

      multiplicity_C(h) + multiplicity_E(h) > h+1.

**Why the test works.** Draw arcs `r → c+h+1` of the reduced solution.
Vertex h has `multiplicity_C(h)` outgoing. No incoming endpoint is ≤ h.
Each interior vertex h+1 through N−1 has at least one incoming and
one outgoing arc. Set aside one incoming per interior vertex and all
`multiplicity_E(h)` arcs ending at N. This leaves just
`N − multiplicity_E(h) − (N−1−h)` arcs, including those ending above N.
If N were unreachable from h, sum outdegree minus indegree over the
reachable set. The set-aside interior arrivals there are covered by
interior departures, and the remaining arrivals are strictly fewer
than the departures from h by the test. The sum is positive, impossible
for a set with no outgoing cut edge.

Reverse a simple path from h to N by `(r,c) → (c+h+1,r−h−1)`. This
exchanges h for N on each margin. Shift **all** rows down one and
columns up one, restoring A,B without changing any sum.

## Finite induction

`python3 agents/sync/clock.py` (assertions on): **76 basis sets, 221
transitions**. This is the proof calculation, independent of length.

Read the two arms simultaneously at one unit of area per tick. A
letter a takes a ticks. Its clock reads `(a,a−1),…,(a,0)`; only the
first tick appends a to the side's queue. Start both clocks at `(1,0)`
without appending anything. `choices` lists every continuation including
all allowed rises. Equal area and final 1s mean both clocks end at
`(1,0)`. Ignore the optional insertions for now.

Each state stores two margins, two queues of announced but undeleted
letters, and a debt. Start ordinary with empty queues and zero debt.
Add one to debt per tick; spend h on a payment. `advance` tries all
orders of the permitted payments and front-of-queue deletions within
that tick. At tick boundaries retain only states with queues and debt
each ≤ 2. Whenever a clock is `(1,0)`, require its side ordinary and
its queue empty. These are search restrictions, not necessary conditions.

**Why the size checks suffice.** Represent a margin by its first four
entries followed by `4,5,…`; actual size N takes the first N entries.
At clocks of heights a,b with i,j letters queued, use the lower bound

    n = i+j+a+b−2 ≤ N.

The last announced heights force at least a−1 and b−1 further letters
by the drop rule. This bound decreases by one per deletion and cannot
decrease when announcing letters. It ignores all optional blocks.

`allowed(x,n)` checks consecutive support, entries from index n onward
ordinary, and first n entries in `[0,n)`. These conditions persist at
any larger size. At payment both inputs pass at n−1, so have unique
ordinary top at N; `pay` implements the infinite-list update (shift up
and insert h). Its new minimum is at least one; consecutive support
and the inserted h give all required entries. Since `h<n` and h ≤ 3,
the multiplicity in the first four entries is exact. For deletion,
the letter is present among the first n entries; removing it and
shifting down gives the displayed four-entry update. The opposite
margin must agree with ordinary from index n−1 on, so trimming its
top leaves that infinite list unchanged. It may now have an extra
copy of the old top, harmless between deletions. Both margins pass
`allowed` again at tick end.

Now insert the optional blocks at the **end** of each corresponding
tick. The side just finishing a 1 has ordinary margin. For a left block
of length t use its witness in the low t rows and columns; the other
margin supplies the t largest ordinary distances since at least n
cells remain. Remove it, shifting the rest down by t on both axes.
Neither infinite list changes. The right case uses the high t rows
and columns, and no shift. This also works for two simultaneous blocks.

**Invariant.** For each pair of clocks, the set of states reachable on
the actual input contains at least one whole stored basis set. Initially
use the singleton start state. `proof` takes each stored set through
each clock continuation and unions its possible successors. It checks
the image is nonempty and includes the start state whenever both clocks
end at 1. If the image does not contain an already stored set it is
itself stored and queued for checking. This proves the invariant by
monotonicity of taking images. Thus at the end we can leave ordinary
margins for M and undo the moves.

**Separate replay:** `python3 agents/sync/replay.py` (~10 seconds).
All 8,976 ordered pairs through area 10, first with empty pieces, then
with all six size-3 middle permutations and fixed size-3 and size-4
insertions at every opportunity. Reconstruct paths on actual labelled
cells and check both projections and every sum. The finite induction,
not this sample, gives the all-size assertion.
