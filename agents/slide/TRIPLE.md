# HIT — four hooks at a guarded minimum of three

In the [guarded induction](REPORT.md), order equal-size two-hole boards
by total internal slack as in [DOUBLE](DOUBLE.md). Suppose B(x,y) on
0…n−1 is strict, 0 < x < y < n−1, smallest target > x. If the minimum
slack on cuts x…y is three and occurs at some k ≥ 5, **earlier induction
cases suffice**. This is a reduction, not a proof of Slide. It uses two
finite bases below. It does not cover minima only at earlier cuts or
larger minimum slack.

Write D(r) for two copies of 0…r. For a side of length b and low hole
u, define four incidence multisets (j = 0,1,2,3):

    Q(j) = D(b−1) − u + b − (b+j−3) + (b+j).

These are signed multiset operations; only use nonnegative results.
Reflect the suffix in n−1, reversing the target order. Its length is
m=n−1−k and its low hole is h=n−1−y. A suffix Q(j) matches a prefix
Q(3−j) with b=k, u=x: the two coordinate changes cancel on reflection.
Together they give D(n−1) minus x,y, so all endpoints fit. Orient the
open path from y to x and the cycles cyclically.

Each side's heights are prefix excesses over `2i+[i≥u]`, zero-based.
They are positive on nonempty prefixes, at least three from cut u on,
and end at three. These follow directly from the original bounds and
reflection. The total on a side is b²−u+3.

## All four prefix choices

For k=5…9 use the finite check below. For k≥10 write t for the prefix.
Summing `t[i] ≥ x+1+i` gives `(k+1)x ≤ k(k−1)/2+3`, so x ≤ (k−2)/2.
The cut k−1 gives `t[k−1] ≤ 2k−1`.

* Q(0): solve B(x,k−3) on 0…k.
* Q(1): append 2k+1, solve B(x,k−2) on 0…k+1, then delete the
  necessarily forced pair {k,k+1}.

The extra cost at the first k cuts is at most three and begins after x;
totals agree. If m=1 the second board has the original size, but y=k
and the new second hole lowers internal slack at k−1 and k.

For j=2,3 place the largest target as {k+j,z}, unless this gives z=x,
in which case use the penultimate target instead. Both targets are at
least k+3: otherwise the total is at most `(k−1)(k+6)/2 + 2k−1`,
less than k²−x+3. Thus 0 ≤ z ≤ k−3 and z differs from x.

* Q(3): solve the remainder on B(x,z) on 0…k−1.
* Q(2): append 2k−1 to the remainder, solve B(x,z) on 0…k, then
  delete the forced pair {k−1,k}. This uses a smaller board even though
  we added a target.

Both are guarded, with exact totals by the displayed multisets. If we
kept the largest original target it is `k+j+x ≤ 2k−2`, so the appended
sum is distinct. Cuts i ≤ x pass since the paired margins there sum to
at most i² and the guard gives more. For i>x through z+3 the extra cost
over baseline is at most three; removing a target cannot lower prefix
sums. For i>max(x,z+3) subtract the suffix instead: at each index
r ≥ i the paired margin is 2r+2. Original targets before the removed
one are at most `r+z+j+2 ≤ 2r+2` by distinctness; the retained largest
target, if any, is at index k−2 and the appended target, if any, at
k−1. Both meet the same bound.

## One suffix choice

For m≤4 use the finite check. Otherwise write H for the heights of the
reflected suffix t. Use shifted paths r → c+d; reversing from source v
to sink w replaces row v by w and column w−d by v−d, preserving each
sum via (c+d,r−d). Here v≥d, so no negative coordinates arise. Allow a
trivial path if v is absent on both sides of the shifted graph.

1. **h≥3 and H(h−1)≥2.** Solve smaller G1, rows 0…m−1, columns
   0…m except h−3. This costs one at h−2, two at h−1, three thereafter.
   Reverse from h with d=3. The sink is m+j for some j=0…3, giving Q(j).
2. **h=1, or h=2 with H(1)≥2.** Solve B(m−2,h−1) on 0…m. This
   is G1 for h=1, guarded after transposition otherwise. The extra cost
   is `[i≥h]+max(0,i−(m−2))` at cut i. Reverse from h with d=1.
   The sink m−2 or m+1 gives Q(0) or Q(1), respectively.
3. **h≥2 and H(h−1)=1.** Put a=h−1. Solve the first a by G1 with
   rows 0…a−1, columns 0…a except a−1. This costs one only at the end.
   Their degrees are D(a−1)−(a−1)+a. Also `t[a] ≥ 2a+2`.

   If h<m−2 solve the rest on [a,m] with row m−2 and column h
   removed. After translation the low hole is 1 and the minimum target
   at least 2. At old cuts i>a the slack is H(i)−1−max(0,i−(m−2)),
   nonnegative and ending at zero. Reverse from a with d=1 in original
   coordinates. Again sink m−2 or m+1 gives Q(0) or Q(1) after joining:
   the row a lost and column a−1 gained cancel the first part's excess.

   If h≥m−2, compress the first a to one cell: take target 1 followed
   by the remaining targets reduced by 2(a−1). This has length m−a+1 ≤ 4,
   hole 2, first height 1 and remaining heights unchanged. Use the finite
   check, translate back by a−1 on each axis and replace {a−1,a} by
   the solved first part. This adds exactly D(a−2) (empty if a=1),
   restoring the required Q(j).

## Recheck

`python3 agents/slide/triple.py` (assertions on). `sides()` enumerates
all side lists through length 13, in particular the two finite bases.
It uses strict lower bounds and the minimum total of the remaining
distinct targets, then checks the heights from the low hole on. For
prefixes of length 5…9 it builds all four labelled placements; for
suffixes of length 1…4 it builds at least one. Larger sizes replay
the reductions. `replay()` joins and orients on every eligible board
and cut through n=13, checking each row, column and labelled sum.
