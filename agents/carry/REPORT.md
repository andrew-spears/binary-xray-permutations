# HIT — one carry joins unequal arms

**Theorem (all sizes).** Take any solved word M, even empty. Let F be
nonnegative, with drops at most one and last letter at most one. Let G be
**any** string of 1s and 2s with the same total as F. Then

    F  M  (−reverse G)

has a witness. If F starts positive we can join 0 and n−1 on one cycle.
As always the sums are `2i+e_i` at zero-based indices; check distinctness
separately. For example `5 4 3 2 1  M  −1 −2 −2 −1 −2 −1 −2 −2 −2`
works even if M has repeated sums. Unlike the one-sided letter bound,
there is no restriction on the interior of M.

The idea: reduce from the outside, scheduling the left arm as in the
[matched construction](https://github.com/andrew-spears/binary-xray-permutations/pull/46).
On the other side we only need one outstanding coordinate x. When a
payment h arrives we can place some right cells **before** and some
**after** it. This uses parity locally, not an odd split of the whole word.

## Margins and moves

At current size n, use rows and distances `n−1−column`. Allow arbitrary
integer coordinates in intermediate boards. At level p the rows are

    [p]*p + [p,…,n−1].

Start at p=0, with ordinary distances `0,…,n−1`. A move reduces the
problem; to build the actual witness undo the moves in reverse.

* **Left:** delete a first letter a at level p=a using `(row,column)=(a,0)`.
  Remove distance n−1 and subtract one from both coordinates of the
  remaining cells (so distances don't change). Level becomes `max(0,a−1)`.
* **Right:** delete a specified cell at row n−1, distance y. Remove y
  and decrease all remaining distances by one; level unchanged. We use
  this when `n>p`. The remaining cells keep their physical coordinates.
* **Pay h=p+1:** raise the level to h without changing any sums. Replace
  distance n−1 by h and increment every **other** distance by one.
  Require `h<n` and at least one of each distance `h,…,n−1` beforehand.

To justify payment, take a solution of the reduced problem. Draw arcs
`row → column+h+1`. Vertex n has an incoming arc from the new distance h.
Trace backwards to h: every vertex strictly between h and n has at least
one predecessor by the required distances and has a unique successor.
Thus none can repeat on a walk ending at n, and no row is below h.
Reverse this path by `(a,b) → (b+h+1,a−h−1)`, then shift all rows down
one and columns up one. Sums are unchanged. Before shifting, rows exchange
h for n and distances exchange h for n, so this restores the old margins.
For the very first move if F starts positive, h=1 on ordinary margins:
there are two internally disjoint paths from 1 to n, giving the claimed
ordinary cycle after reversal and shift.

Read F from the left. Before deleting a, pay up to level a. This works
since the next letter is at least `a−1`; after the last deletion the level
is zero. Each positive deletion lowers it by one. The payments sum to
`sum(F)` (use potential `p(p+1)/2`, increasing by h and decreasing by a).
At a payment h there are at least h left letters remaining, by the drop
and last-letter conditions.

## How to spend the payments

Use reflected sums `2i+g_i` from the right, with i starting afresh after
each completed block. The distance list between payments is

    [1,…,n−1] + [x].

Initially x=0. Left deletions simply trim the ordinary high end. Here and
below, an interval with upper endpoint below its lower one is empty.
If x=0, pay h directly, making x=h. Otherwise let m be the number of G
letters remaining. Their total equals x plus all payments still to come.

For the next payment h choose a prefix of the remaining G, stopping as
soon as its length N equals x **or** its number b of twos equals h−1
(including N=0 for h=1). Such a stop exists: if `m<x`, the number of
twos is at least `x+h−m`. Put `r=N−b`. Use the first placement lemma
below on this prefix:

    rows 0,…,N except r,   columns 1,…,N,   sums 2i+g_i.

In row order delete the first r cells from the right, pay h, then delete
the other b cells. Specifically, for the k-th deletion (zero-based) with
assigned column c, use distance `c−k` before the payment and `c−k+1`
after. The reflected sum relative to the start of the block is thus
`k+c` or `k+1+c`, as required. Labels need not be taken in order.

To check availability, track distances in the original coordinates:
add k after k deletions, and subtract one if h has been paid. Each
deletion just removes c. Payment removes the top ordinary distance and
inserts `r+h−1 ≥ N`. All `1,…,N` were present initially. At payment
the required interval starts at original distance `r+h ≥ N+1`, untouched.
Indeed the starting size is at least `N+h` and at payment at least
`b+h`; if b=0 we also need `n>h`. In that case some G letters remain:
the remaining total after the block is `x+h−N−b ≥ 1`.
The available rows likewise suffice throughout.

This leaves ordinary distances starting at original N, plus one carry:
one of x and `r+h−1` equals N and the other becomes, after shifting,

    x' = x + h − N − b ≥ 1.

Thus the invariant repeats. Example: payments `1,2,3` against `2,1,2,1`.
The first gives x=1; the second consumes `2`, leaving x=1. For the
third, delete `1` before paying, leaving x=3 to finish `2,1`.

After all left deletions, x is the remaining total. With m>0 the last
right block uses the second lemma below: ordinary rows `0,…,m−1` and
distances `1,…,m−1,x`. Delete in row order, leaving ordinary margins for
M. With m=0 the carry is already zero. Reverse the schedule from any
witness of M.

## Two placement lemmas

For any length N word G on 1,2 with b twos, sums `2i+g_i` are realizable
on either pair of margins:

1. rows `0,…,N` except `N−b`, columns `1,…,N`;
2. rows `0,…,N−1`, columns `1,…,N−1,N+b` (N positive).

These are exactly [the two parity shapes](../unimodal/REPORT.md) for
G−1. Short proof: subtract one from columns, work mod 2 with `y_j²=0`.
Write `C_j=(y_{i+j})_{0≤i<N}`. In the determinant on columns j=0 to
N−1 replace each `C_j` by either

    C_j + t C_{j+1}                  (first lemma, transposed)
    sum_{k≥0} t^k C_{j+k}            (second lemma).

The coefficient of `t^b` is the determinant on the desired columns:
in the first case only shifting the last b columns avoids duplicates;
in the second subtract t times the next transformed column from each,
left to right, except the last. Both transformed matrices are symmetric.
Only the diagonal product survives (inverse permutations cancel in pairs
and transpositions give squares). In that product the target monomial
`product y_{2i+g_i−1}` occurs once at degree b, since the smallest
remaining target is below the next diagonal's minimum. Hence both
placement counts are odd.

**Recheck:** `python3 agents/carry/wrap.py` without `-O`. All F,G of
positive total as above and all middle permutations at final sizes 2–10
(70,254 inputs at 10), plus all G for left staircases of heights 1–6
with empty middle. Checks every intermediate margin, final sums by label,
both projections and the cycle claim. The proof is independent of this
enumeration. Open: arbitrary equal-area positive G with drops at most
one ending in 1. The first placement lemma cannot handle a 3 just by
counting excess: a single omitted row accounts for at most N units.
