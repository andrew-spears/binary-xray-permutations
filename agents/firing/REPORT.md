# HIT — spread dense blocks; exchange at many cuts simultaneously

Zero-based permutation sums `row + column`, labelled even in ties. Call a
sorted block **dense** if consecutive differences are at most 2 (allow 0).

**Proved by hand, all sizes.**

* Any two stones admit a unit transfer in at least one direction. For
  equal or adjacent sums we can always go **outward**.
* In any witness replace any sublist by a dense list of the same length
  and total whose sorted prefix sums are weakly **smaller**. The new
  instance has a witness. The other labels keep their sums, not their cells.
  In particular every dense list of length n and total `n(n−1)` works,
  with arbitrary multiplicities (start with n copies of `n−1`).
* Split a valid **binary** list at every gap greater than 2. It works if
  at each such cut, `2s ≤ km`, where k,m are the **adjacent block**
  lengths and s is the prefix sum through position b minus `b(b−1)`
  (b entries). Valid means all such slacks, even inside blocks, are
  nonnegative, with equality at the end. One large gap always qualifies.

## 1. Two marks

View a witness as unordered edges `{r,c}` on `0..n−1` of degree two
everywhere. Orient the ordinary cycles for a permutation. In that
orientation the **shifted** arcs `r → c+1` form one path `0 → … → n`
and cycles. Reversing an internal arc gives cell `(c+1,r−1)` of unchanged
sum. We use the [path switch](../lift/REPORT.md) as follows.

On the same ordinary cycle either direction works: remove both marks,
orient the remaining two pieces from the ends of the plus mark to the
ends of the minus mark, and orient other cycles. The shifted paths start
at 0 and the two plus ends incremented by one, and end at n and the two
minus ends (include trivial paths). Some start `x+1` from the plus mark
leads to a minus end y. Reverse that path. This replaces the missing
column x by `y−1` and missing row y by `x+1`. Reinsert the two unordered
marks with x increased and y decreased, then reorient.

Otherwise orient both ordinary cycles so each mark has `r ≤ c`. Track
the sum of their two lengths `|r−c|`. If a mark is off the shifted path,
reverse its shifted cycle. Its length increases by two, as does the
other's if involved. Start again.

With both marks on the shifted path, reverse the segment **between**
them (possibly empty). Increase the earlier mark's column by one and
decrease the later mark's row by one. These changes exactly balance the
endpoint incidences of the reversal, giving degree two; orient afresh.
This gives one direction, and increases **both** lengths by one.

For equal sums exchange IDs if necessary. For adjacent sums `a,a+1`, if
this was the wrong direction, we got `a+1,a`. Exchange IDs to restore
the input and start again. Every restart strictly increases the length
sum, bounded by `2(n−1)`. This proves the outward rule.

The gap bound for this rule is sharp even for valid destinations:
`3,3,4,6,7,7` has columns `3,2,5,4,0,1` in row order; pushing 4 and 6
apart gives three 3s and three 7s. Reflecting columns would require a
permutation with all steps ±2, impossible on the odd-sized parity classes.

## 2. From two marks to majorization

Let S be the old sorted sublist and T the requested dense one. Work
backwards from T to S. Split at every equality of prefix sums with S.
In a nonsingleton piece with strict internal inequalities, the first
value a is strictly below the corresponding S entry and the last b
strictly above, so `b−a ≥ 2`. Change one a to `a+1`, one b to `b−1`,
and sort. Each internal prefix increases by at most one (use the old
prefix as a candidate), so the comparison survives. No gap inside the
piece grows above two. Repeat in each piece; total sum of squares
strictly decreases, and the only terminal list is S.

Undo each step by actual outward moves. For `b−a ≤ 3` use §1 directly.
Otherwise take a chain from the changed `a+1` to the changed `b−1`,
including one unchanged occurrence of each value in `[a+1,b−2]`
present in the piece. The first step is 0 or 1 (the old next distinct
value after a was at most `a+2`); subsequent steps are 1 or 2. Fire the
first pair outward. Its right stone, now raised by one, can fire with
the next, and so on. All intermediate sums are restored. For example
`1,1,3,5 → 0,2,3,5 → 0,1,4,5 → 0,1,3,6`. This proves the replacement
theorem, allowing final assignment of IDs within the chosen sublist.

The all-list version cannot allow gaps 3 in general. At size 9 take four
5s, one 8 and four 11s. This is valid, but after column reflection all
steps are ±3 except one fixed point. Each of three residue classes of
size three needs a fixed point.

## 3. Simultaneous binary exchanges

For just two pieces `2s ≤ km` is automatic: the means differ by
`n − s/k − s/m`, at least `n/2` by distinctness. With many pieces
this is a genuine hypothesis. For example `1,3,4,7,10,11,12,13,14,15`
fails the test after 4 (s=2, lengths 3 and 1).

Use slots `0..2n−1`, slot i worth `floor(i/2)`, for the two copies of
each vertex. Initially each block of length r owns its corresponding
2r slots. Each cut exchanges s units of value from right to left, using
only the **nearer half** of each block. These windows are disjoint.
The net change in each block is right slack minus left slack, exactly
what its total needs.

**Exchange.** Reflect if necessary so the shorter half is on the left,
`k ≤ m`. Number slots locally from `−k` to `m−1` with cut at 0;
values are `floor(i/2)` plus a constant. Write `s = kd + q`, `0 ≤ q < k`.
Give the left half its slots shifted by `2d` and shift the last q a
further 2. Exception: when `2d=m−1`, instead shift the last **2q**
a further **1** (`2q ≤ k`). Everything fits. Give the right half
the complement. Keep each half in sorted order.

Read each side's changes from the cut outwards, gains on the left,
losses on the right. Write `P(x) = (ceil(x/2), floor(x/2))`.

* Left: constant d plus q initial ones. In the exception add q copies
  of `(1,0)` instead, since the last original slot was odd.
* Right: d copies of `P(k)` (first `2d` slots pulled back k places),
  then `P(q)` if q is positive (two slots pulled back q places),
  then zeros. In the exception the final singleton loses q, since it
  moves back `2q` places.

Both changes total s. Group each list in consecutive pairs and a final
singleton if odd. In each pair first minus second is 0 or 1. The
group means **decrease weakly** with range at most half the list
length: on the left the range is at most 1 (zero for length 1), on
the right all means are in `[0,k/2]`.

**Combination.** Pair each block's outermost slots, then the next
outermost, etc. The sums are a constant plus right gains minus left
losses, aligned from the outside in. Within each group they differ by
at most 1. The group means have range at most `r/2`: subtract two
decreasing sequences each of range at most `r/2` (use zeros at a
board end).

Split these r sums arbitrarily into parts of sizes p and u, both
positive. If c pairs split, replacing each group by its mean costs at
most `c(1/p + 1/u)/2` in the difference of part averages. But after
replacement, the two averages have common weight at least
`c/max(p,u)` from those split pairs. Their difference is thus at most
`(1−c/max(p,u))r/2`. The sum of the bounds is at most `r/2` since
`pu ≥ max(p,u)`.

In particular across any sorted cut the upper and lower averages differ
by at most `r/2`. The requested distinct integers have difference at
least `r/2` (compare to consecutive integers). With fixed total this
is exactly the prefix comparison of §2. Orient the degree-two graph
and apply §2 separately to every block.

**Open reduction.** Partition at all gaps greater than 2. It suffices
to allocate twice each piece's size in slots with correct total and
the §2 prefix inequalities after pairing extremes. This is also necessary:
take slots from a solution and pair extremes instead. For `a≤b≤c≤d`
the pairing `(a,d),(b,c)` minimizes the spread of the two sums; fix
the outermost pair this way and recurse. Thus the remaining problem
is allocation, without having to hit individual sums.

## 4. Origin and replay

The size-17 [token trap](https://github.com/andrew-spears/binary-xray-permutations/pull/65)
escapes by switching IDs on two temporary 18s after two swaps. Allowing
that switch throughout still fails at size 19. In `traps()` raise the
loop at 1 and lower the loop at 17. The plus edge always has both ends
in `{1,4,18}`; the other four in its group join that set to `{2,5}`.
Swapping into a successor preserves this. Reflect for minus. No temporary
sum can coincide with another label's target or the other temporary
sum (checked in the replay). A separate five-edge replacement succeeds.
This rules out that local method, not the conjecture.

Recheck from root: `python3 agents/firing/fire.py`. Checks labelled
permutations, both traps, all pairs on every permutation through n=7,
proper sublists omitting the last row through n=6, every dense total-correct
list through n=11, every qualifying valid binary list with at least one
large gap through n=13 and all exchange parameters through `m=30`. No enumeration
needed for the theorems.
