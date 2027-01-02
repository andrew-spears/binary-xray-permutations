# A linked optimal pair whose cumulative margins are right on average over each block

Setting and facts used from `agents/prices` §1 and `agents/distance`.
`1 ≤ x < y ≤ m−2`, T valid, common minimizing **flow** partition of the sites
`0..m−2` into blocks `[l,r)`. For label t the arcs are `i→j`, `i<j`,
`i+j+1=t`. Using the first k arcs from the center out moves the cell k steps
outward. So two cells of sum t have sorted endpoints within one iff their
levels differ by at most one. (Starting cell `(c,c)` or `(c,c+1)`; loops and
parity need no separate case.)

*Tight* cells use all arcs inside blocks and none that skips a block. The
remaining (*free*) arcs of a label join one pair of consecutive blocks. List
them innermost first as `(i_1,j_1),(i_2,j_2),...`; i_k decreases by one, j_k
increases by one. A tight cell is a level K = number of free arcs used.

`w^I, w^O` are the net outflows still required of the free arcs at the two
levels. They are integral, have total zero, and

    w^O − w^I = e_{x−1} − e_y.                                       (1)

**Cuts.** (distance, "suffix inequality"; prices: valid at both levels.) If S
is a union of suffixes of blocks and N(S) is the number of free arcs leaving S,
then `N(S) ≥ w^I(S)` and `N(S) ≥ w^O(S)`.

**Theorem.** There is a random choice, for every label, of a linked pair
(tight inner cell, tight outer cell) such that, with C(i) the expected number
of endpoints ≤ i, at each of the two levels:

* for every block `[l,r)`: `sum_{i=l}^{h} (#slots≤i − C(i)) ≥ 0` for `l≤h<r`,
  with equality at h=r−1;
* the expected total length is exactly the maximum of that level.

If every block is a single site the margins are exact, and this is the full
fractional linkage. In general C(i) may be wrong at single sites.

The second item follows from the first: each free arc crosses exactly one
block boundary, so the block totals fix the expected number of free arcs, and
all other arcs are forced.

## 1. Duality

For prices α, β on the sites let `F(α,β)` be the sum over labels of the
maximum over linked levels (K,K') of

    sum_{k≤K} (α_{i_k}−α_{j_k}) + sum_{k≤K'} (β_{i_k}−β_{j_k}),

and `J(α,β) = F(α,β) − α·w^I − β·w^O`. Call a price *monotone* if it is
nondecreasing on each block. Let M be the cone of pairs of monotone prices.

The theorem says: some z in the convex hull Z of linked outflow pairs has
`u·(w−z) ≤ 0` for all u in M. (Take u = ± the indicator of a block, and of
suffixes of blocks.) Z plus the polar cone of M is closed and convex. If w is
not in it, a separating u is in M and has `u·w > max_Z u·z`, i.e. J(u)<0.
So we must prove

    J(α,β) ≥ 0 for all monotone α, β.                                 (2)

Full fractional linkage is the same statement for **all** α, β.

Note J does not change if a constant is added to α or to β. J is convex and
piecewise linear.

## 2. Equal prices

If β = α − const then J ≥ 0: take K=K' optimal for α alone, with value f.
For monotone α, `f = sum over level sets S of α of gap·N(S)` (an arc is used
iff α_i>α_j, which is an initial segment of the label's arcs), and
`α·w = sum gap·w(S)`. The level sets are unions of suffixes. Use the cuts at
both levels.

## 3. Folding

Let κ be real, `β'=β+κ`, `m=min(α,β')`, `M=max(α,β')`. Then `F(α,β) ≥ F(m,M)`.
Take an optimal pair (K,K') for (m,M). If K=K', the same pair has the same
value for (α,β'), since m+M=α+β'. If K'=K+1, the single arc i→j contributes
`M_i−M_j ≤ u_i−u_j`, where u is the one of α,β' with u_i=M_i. Put the single
arc on u. If K=K'+1, it contributes `m_i−m_j ≤ u_i−u_j` with u_j=m_j. Same.

Hence, by (1) and total zero,
`J(α,β) ≥ J(m,M−κ) + (M−β')_{x−1} − (M−β')_y`. Choose `κ=α_y−β_y`. The last
term vanishes and the one before is ≥0. Write `θ=α−β`. The new pair is
monotone and has θ ≤ κ = θ_y. So in (2) we may assume **θ_y = max θ**.

## 4. Descent

Let θ be nonconstant, θ_y = max θ, `Y={θ = max θ}`, so y∈Y. We show that one of

* (a) lower α on Y, (b) raise β on Y, (c) both at equal speed

does not increase J, for a small step. By (1), `w^O(Y)−w^I(Y)` is −1 or 0.

For a label put `p_k=α_{i_k}−α_{j_k}`, `q_k=β_{i_k}−β_{j_k}`, both nonincreasing
in k by monotonicity. So `p_k−q_k=θ_{i_k}−θ_{j_k}`. Let y(K) be the sum over
k≤K of `1[i_k∈Y]−1[j_k∈Y]`. Arc k is *crossing* if this term is ±1; then
p_k≠q_k. Let S be the set of optimal linked pairs of the label.

**4.1. y(K) ≥ y(K') on S.** Trivial if K=K'. If K=K'+1=k, moving the single arc
to β does not help, so p_k≥q_k and θ_{i_k} ≥ θ_{j_k}; hence j_k∈Y implies
i_k∈Y. If K'=K+1=k, then q_k≥p_k and i_k∈Y implies j_k∈Y.

**4.2. Either y(K) ≥ y(K')+1 on all of S, or `max_S y(K') ≤ min_S y(K)`.**
S is closed under componentwise min and max. By concavity of the two profiles
it also has this property: if P,Q∈S and m≥0 is an integer then
`(P+m(1,1)) ∧ Q ∈ S` (and `P ∨ (Q−m(1,1)) ∈ S`; the two new values add up to at
least the old ones, and linking is kept). Let (a,a') and (b,b') be the minimum
and maximum of S. So S contains `c_m = (a+m,a'+m) ∧ (b,b')` for all m≥0.

*Suppose some crossing arc k has a<k≤b and a'<k≤b'.*

* a=a'. Then (k−1,k−1),(k,k)∈S, so p_k+q_k=0. (k,k−1) and (k−1,k) are no
  better, so p_k,q_k≤0. Both are zero, but p_k≠q_k. Contradiction.
* a=a'+1. Then (k−1,k−2),(k,k−1)∈S, so p_k=−q_{k−1}. As (k−1,k−1) is no better,
  q_{k−1}≤0. Put P=p_k≥0. If b=k, the next c_m is (k,k), so q_k=0, and
  q_k≤q_{k−1}≤0 gives q_{k−1}=0=p_k=q_k. Contradiction. So b>k and the next one is
  (k+1,k): p_{k+1}=−q_k ≥ −q_{k−1} = p_k ≥ p_{k+1}. All are equal:
  p_k=p_{k+1}=P, q_{k−1}=q_k=−P, and P>0 as p_k≠q_k.
  By concavity the value of (K,K') exceeds that of (k,k−1) by at most
  P(K−K'−1). So every pair in S is (K,K−1), with equality throughout. If K>k
  this gives p_K=P, and monotonicity gives equal α at i_K,i_k and at j_K,j_k.
  As β_{i_K}≤β_{i_k} and β_{j_K}≥β_{j_k}: θ_{i_K}≥θ_{i_k}, θ_{j_K}≤θ_{j_k}. If K<k it
  gives q_K=−P, equal β at these sites, and the same two inequalities from α.
  Now θ_{i_k}−θ_{j_k}=2P>0 and k crosses, so i_k∈Y, j_k∉Y. Hence i_K∈Y, j_K∉Y and
  y(K)−y(K−1)=1. This is the first alternative.
* a'=a+1. The same with α and β exchanged: now θ_{i_k}−θ_{j_k}=−2P, so j_k∈Y,
  i_k∉Y, every pair is (K'−1,K'), and arc K' has j∈Y, i∉Y. Again the difference
  is 1.

*Suppose there is no such arc.* If S is one pair, use 4.1. Otherwise
`c=max(a,a') ≤ d=min(b,b')` and y is constant, =y_0, on [c,d]. K ranges in [a,b];
outside [c,d] it can only be a (if a'=a+1), where y(a)≥y(a')=y_0 by 4.1 for the
minimum pair, or b (if b=b'+1), where y(b)≥y(b')=y_0. Likewise y(a')≤y(a)=y_0 if
a=a'+1, and y(b')≤y(b)=y_0 if b'=b+1. So y(K)≥y_0≥y(K') for all values that occur.

**4.3. One of the three moves works.** The one-sided derivatives of J are

    (a)  w^I(Y) − sum_t min_S y(K)
    (b)  sum_t max_S y(K') − w^O(Y)
    (c)  sum_t max_S (y(K')−y(K)) + w^I(Y) − w^O(Y).

If some label has the first alternative of 4.2, its term in (c) is ≤−1, the
others are ≤0, and (c) ≤ −1+1 = 0. Otherwise
`sum max_S y(K') ≤ sum min_S y(K) =: s`. If (a)>0 then, **by integrality**,
s ≤ w^I(Y)−1 ≤ w^O(Y), so (b) ≤ 0.

**4.4. Monotonicity is kept by small steps.** Let i,i+1 be in one block. If
α_i=α_{i+1} then θ_i≥θ_{i+1}, so i+1∈Y implies i∈Y: lowering α on Y is safe. If
β_i=β_{i+1} then θ_i≤θ_{i+1}, so i∈Y implies i+1∈Y: raising β on Y is safe.

**4.5. End.** Let g be the gap from max θ to the next value of θ. Among all
(s,r) with s,r≥0, s+r≤g such that lowering α by s and raising β by r on Y gives a
monotone pair with J no larger than at the start, take one with s+r largest
(compact set). If s+r<g then Y is still the set where θ is maximal, and 4.3–4.4
give a further step (J is linear for a short time in a fixed direction). So
s+r=g, and the top set grows. It always contains y. After finitely many rounds
θ is constant, and §2 gives J≥0. This proves (2) and the theorem. ∎

## 5. What is missing for full linkage

J≥0 for prices that are not monotone on blocks. §3 holds for all prices, and
§2 does too (by the fractional theorem at each level). Only 4.2 fails: without
concavity, a label can have two far apart optimal levels.

It cannot be repaired from (1), integrality and the cuts alone. `abstract.py`
has four labels and integral outflows z, z+e_1−e_4. Each comes from a nested
choice, but no linked mixture has this pair (integer dual vector, J=−1). A full
proof must use that sums are distinct and every site has at least two slots.
The one-level proof uses this by averaging prices inside blocks, separately
at each level. For the linked problem such averaging can increase J.
