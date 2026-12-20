# HIT — unequal arms at every height k

**Theorem.** Fix any k ≥ 2. Take two equal-total positive arms F,G.
Each ends in `k,k−1,…,1`. Before that tail allow

* F: any letters from k through k+3, with drops at most one including
  the transition to the tail;
* G: any letters k or k+1.

Then `F M (−reverse G)` has a witness with 0 and n−1 on one ordinary
cycle, for **any** solved M, including empty or with repeated sums.
This includes right arms with 3s at k=2, but not arbitrary mixtures
of 1s, 2s and 3s. There is no length or slack bound.

Use the moves and first placement lemma of [the one-carry proof](REPORT.md).
The idea is to keep k outstanding distances. Their spread, not their
size, matters. At the end we can turn all but at most one of them
into missing rows, choosing which one to keep by a parity walk.

## Schedule

Read F from the left as before: pay up to the current letter, then
delete it. The first k payments are consecutive `1,…,k`; make them
directly. Later payments h satisfy `k ≤ h ≤ k+3`. At a block boundary,
with board size n and remaining G of length m, distances are

    k,…,n−1   plus   k carries X, initially k copies of k.

Write B for the number of remaining letters k+1, H for the sum of
future payments. Maintain

    min X ≥ k,   max X − min X ≤ 3,   sum X + H = km + B.

Indeed direct payments give these distances by induction; the mass
identity follows from `sum F = sum G = km + B − k(k−1)/2` initially
and the first k payments totalling `k(k+1)/2`. Left deletions trim an
ordinary high distance. We always retain at least the k-letter tail of G.

At payment h take the shortest prefix reaching length `N = min X − k + 1`
**or** count `b = h−k` of letters k+1, including the empty stop. It stops
before touching the tail: if `min X ≥ m` then `B ≥ H ≥ h`; otherwise the
length stop suffices. Write `r=N−b`. Use the first placement lemma on
the prefix minus k−1, adding k−1 back to columns. This gives rows
`0,…,N` except r, columns `k,…,k+N−1`, sums `2i+g_i`. Delete in row
order, paying h after r right deletions. As before at deletion q use
distance `c−q` before payment and `c−q+1` afterwards.

In original distance coordinates payment needs the interval starting
at `r+h ≥ k+N`, untouched, and replaces the ordinary top by `r+h−1`.
There are at least h left letters and k unconsumed right letters beyond
this block, so sizes suffice. After shifting back, the new carries are

    {x+1−N : x in X} plus {h−b}, removing one copy of k.

All entries are ≥ k and a stop gives equality; the removed copy starts
the new ordinary interval. The sum changes by `h−kN−b` as needed. If
`h−b=k` just remove that entry; otherwise the shifted minimum is k
and the extra entry is at most k+3. This proves the invariant.

## Last block

After F is gone write `z = x−m` for each carry. These offsets sum to B.
We need rows `0,…,m−1`, columns `k,…,m−1` plus the carries, and sums
`2i+g_i`. This placement suffices: delete in reflected row order as in
the one-carry proof, leaving ordinary margins for M. Reversing the
schedule gives the cycle claim from the first payment.

The j-th stone from the end, `1 ≤ j ≤ k`, needs sum `2m−j`. Give it
column `m+v` from an offset v and row `m−(j+v)`. We will do this for
all k or just the first k−1 such stones. The remaining word after
subtracting k from columns has letters 0,1; in the latter case it
ends with one extra 0.

First cancel zero offsets, then use these ordered groups as available:

    (1,1,−2)   (1,−1)   (2,−1,−1).

Each group's `j+v` permute its positions. If −2 occurs, all positive
offsets are 1; cancel all −2 first. Otherwise the only possible negative
is −1 and positives are at most 2. By nonnegative total the only possible
leftover with negatives is a single −1 and one or more 2s. In this
case use `(2,−1)` next: locally positions 1,2 become 3,1, the same
**set** as for `(0,1)`. Treat that 1 as compulsory, followed by the
remaining 2s.

Thus we have positive parts t summing to B. Optionally reserve one
actual part d (never the compulsory 1) for the shorter problem. Use the
rest a in increasing order after the cancellations. Up to reordering,
the deleted row depths `j+v` are j plus nondecreasing offsets (zeros
then a); they are distinct and ≤ m since `B ≤ m−k`.

Use [L1, §1 Corollary 1](../l1sets/REPORT.md), in coordinates `(λ,ν)`
where ν is the conjugate column diagram. For the remaining length L
the required state is

    λ = conjugate(descending a),   ν = (1^d) or empty if no reservation.

Indeed each removed row of offset v has exactly v surviving rows above
it (larger numbers), giving the stated conjugate by counting missing
rows below each survivor. After subtracting k, columns are ordinary,
or have just their largest increased by d. So it suffices that the
state belongs to the L1 family at slack B.

## Choosing the reservation

For a descending list t write `c = ε₁−ε₂+ε₃−…` where ε is part parity.
This is the even-bead charge (compare the parity of `t_i−i` to `−i`),
unchanged by conjugation. We need total charge `p=B mod 2`. If `c=p`
try no reservation. Otherwise reserving part j gives charge `2q−c`,
where q is the alternating sum through j for odd j and through j−1
for even j. The odd-index partial sums start at 0 or 1, change by at
most one, and end at c or c+1. They hit `(c+p)/2` when `c>p` or
`c<p` (in the latter case `c+1 ≤ (c+p)/2`). For the compulsory case
`t=(2,…,2,1)` either c=1 or reserving a 2 works.

Check the L1 exclusions:

* Without reservation, positive slack excludes equality `λ=ν`. The
  paired exception E⁰ with empty ν means λ is two equal even rows
  (one extra bead pair above the shifted vacuum), so t consists of
  an even number of 2s. Reserve one 2 instead.
* With reservation, E⁰ is impossible since a nonempty column ν is not
  doubled. Equality means `t=(d,d)` with d even by centrality. Use no
  reservation, which works unless `t=(2,2)`.
* For the odd exception A, L1 Lemma 4 gives a 1-predecessor of two
  doubled staircases of orders l and l−1. Its second diagram has width
  at most one: the beads of ν are ≤ 0 and the bead added before shifting
  down one is adjacent to a bead of ν. Hence l=1, and among the four
  listed states at slack 5 only `(λ,ν)=(11,111),(111,11)` have ν a
  column or empty. Both mean `t=(3,2)`; use the unsplit state instead.

Finally for two 2s, if the shorter word without reservation ends in 1,
`(22,∅)` has 1-predecessor `(2,1)` in the family (digits denote parts).
If it ends in 0 reserve one 2, giving `(11,11)` and **two** final zeros.
Two 0-predecessors in succession give `(1,111)` then `(∅,1111)` in
the family at the end. This completes the proof.

## Limit and recheck

The same greedy schedule **cannot** simply allow arbitrary heights in F.
For `F=7654321`, `G=332332222321` at k=2, it leaves `2321` with carries
2,7. Rows 0–3 and columns 2,3,2,7 cannot give sums 2,5,6,7: the 7
requires row 0, also needed for sum 2. This only refutes the schedule.

`python3 agents/carry/many.py` (assertions on, about 80 seconds):
all such pairs with k=2–8 and up to 5 and 6 letters respectively before
the tails, every core permutation of size 0–3. Checks intermediate
margins, labelled sums, permutations and cycles. Also 34,803 terminal
tests (k=2–7, offsets −2 to 8, spread restriction only when negative,
all ones then 0–2 zeros before the tail after subtracting k), and the
failed schedule above. These are replays, not the induction.
