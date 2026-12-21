# HIT — minimum number of gaps at a cut, conditional on Twice

Take m distinct increasing sums t with every first i summing to at
least i(i−1). Place them in distinct nonnegative rows and distinct
nonnegative columns, with no upper bound. Count incidences ≥m on
the two axes together, equivalently missing incidences below m.
Write s = sum(t)−m(m−1).

**Rule.** Keep the longest initial segment of t for which every
last q of the segment sum to at most q(2m−q−1). Let p be the number
discarded.

* **Unconditional:** every placement has at least p gaps, and
  `p(3p−1)/2 ≤ s`. The latter bounds the predicted minimum, not the
  gap count of an arbitrary witness.
* **Reduction:** the minimum is exactly p if one explicit valid square
  with sums of multiplicity at most two is solvable. Thus the open
  [Twice](../interface/twice.cpp) conjecture implies the rule. This
  includes p=0, the original binary problem. No general solvability
  claim. With the recorded exhaustive Twice check (map id `twice`),
  this gives exact minima for m≤15 even with arbitrarily large targets.
* **Sharpness:** for any 1≤p≤m and any s at least the threshold,
  use loops on 0…m−p−1, then (m−1−i,m+2i) for i=0…p−1, adding the
  excess above threshold to the last column. All p final sums exceed
  2m−2 and force a gap each. At s=0 use the identity.

## Proof

With d gaps, at least m−d cells lie inside the m-square. Any q of
these sum to at most twice the sum of the largest q coordinates.
The smallest m−d requested sums are componentwise no larger than
this sublist in sorted order, so they too pass the test. Hence d≥p.

### Padding lemma

More generally take **any** k≤m retained distinct sums passing both
the lower prefix and upper suffix bounds. Set p=m−k. If p=0 they
already have the right total. Otherwise append p distinct numbers
of total B=m(m−1) minus the sum retained. Use consecutive integers,
raising a final segment by one to achieve the exact total:

    (b,r) = divmod(B−p(p−1)/2, p)
    added[i] = b+i+[i≥p−r]      (0≤i<p).

The sorted union is valid with multiplicities ≤2. Indeed for fixed
u, take the smallest u retained and smallest v added. Their sum
minus (u+v)(u+v−1) is concave in v since consecutive added values
have gap ≤2. At v=0 use the lower bound, and at v=p use the upper
bound on the remaining k−u retained. Thus every subset has sufficient
sum; the total is exact. This also proves nonnegativity.

### Restoring the discarded sums

Use k=m−p from the rule with p>0. The next sum T=t[k] creates an
upper violation on some final q of the first k+1, so T≥2m−q. Put
r=k+1−q. By the lower bound on r and integrality,

    B ≤ m(m−1) − r(r−1) − q(2m−q−1) − 1 + T
      = T + (p−1)(2m−2q−p) − 1
      ≤ pT − (p−1)(p+q) − 1 ≤ p(T−p).

Thus every added value is strictly below T: the largest exceeds the
mean by at most p−1 (the gaps are at most two). Also

    s ≥ pT + p(p−1)/2 − B ≥ p(3p−1)/2.

Solve the padded square if possible. Pair the p additional **labels**
in order with the p discarded targets. Raise them individually by
the [partial lift](../escape/REPORT.md#1-degree-interfaces). Each
lift only replaces one incidence by a larger one. Hence at most p
gaps result and the lower bound forces equality.

## NOTHING — transporting a single hook

The [level injection](https://github.com/andrew-spears/binary-xray-permutations/pull/58)
can destroy **every** single-hook solution. A hook for hole h and
slack s has degrees given by two copies of 0…m−1, minus h, plus m,
replacing one `m+j−s` by `m+j` for some 0≤j≤s.

For every m≥4 put a=m−3. Use the first a targets `1,2,4,…,2(a−1)`
(just 1 if a=1), then `2m−3,2m−2,2m−1`. Ordinary excesses are 1
through a, then 4,6,7. This is a side at h=m−1,s=6 mapping unchanged
to h=m,s=7. The first has hook j=2: take

    (0,1), (i−1,i+1) for 1≤i<a,
    (m−1,m−2), (m−2,m), (m+2,m−3)

as unordered edges and orient paths and cycles. At h=m a hook would
have just one gap. But the two largest of the first m−1 sum to
4m−5 > 4m−6, so two gaps are necessary (and already attained).
This refutes a transport rule, not Slide or binary solvability.

## Recheck

`python3 agents/overflow/replay.py` checks the family through m=100
and enumerates all lower-valid distinct m-subsets of 0…2m+2 for
1≤m≤8. It solves the padded squares directly and lifts by cell ID,
verifying each intermediate sum, both margins and the exact gap count.
