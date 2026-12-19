# HIT — exactly two witnesses, and the first bits of any fibre size

As in [REPORT](REPORT.md), `d_i=2i+e_i`, zero-based, distinct sums.
We allow tight cuts. No existence conjecture is used here.

## 1. One marked odd sum gives W modulo four

If all sums are even they fill `0,2,…,2n−2`, forcing the identity,
`W=1`. Otherwise let t be the number of odd sums (positive and even by
the total). Pick an odd sum d. In the involution transposing the board,
one of each pair has its stone d in row `r<d/2`. Thus **W/2 mod 2** is
the parity of the number with that row restriction.

Here is the one-stone formula of [thirds, Proposition 3](../thirds/REPORT.md)
with a derivation to make the use of parity explicit. Write the remaining
sums as `m_0<…<m_{n−2}`. If some `m_i` is outside `[2i,2i+2]`, the count
with any particular row r for d is even. Otherwise the generating
polynomial in u for that row, modulo 2, is

    u^a (1+u)^(t−1),     a = #{i : m_i=2i}.

Indeed, index two permutations (row and column) by stone. Give each
stone a separate variable raised to its sum and multiply the variable
for d in the row permutation by u. Modulo 2 the permutation sums are
Vandermondes. Denote d's variable by z and the others by x. The product
is `V(x²) ∏_i (x_i²+(1+u)x_i z+u z²)`. To extract the prescribed powers
we must assign the even exponents of `V(x²)` to m within the band.
Uncrossing preserves feasibility, so the sorted assignment works if
any does; an inversion actually requires two distinct m's to fit in
the intersection of two width-2 intervals with distinct even starts,
impossible. The z exponent is automatic by total degree. This gives
the formula, with `2a+t−1=d` by summing the residual exponents.

The sum of coefficients below the midpoint is therefore `2^(t−2)`
modulo 2 when the band holds, by binomial symmetry. Thus W is divisible
by four unless `t=2` and the band holds, in which case `W ≡ 2 mod 4`.
In the latter case the formula at **either** odd sum must be nonzero.
Before the first odd stone the letters must be in `{0,2}`, between the
two they must be 0 (apply the band at both stones), and after the last
they must be in `{0,−2}`. The first odd letter is +1 and the last −1
by the band at the other stone. Dropping by at most one and balancing
leave precisely

    0^p  2^a  1  0^b  −1  (−2)^a  0^q     (p,q,a≥0, b≥1).

Conversely these words pass the band test, proving the classification.
For example `1 0 −1`, `2 1 0 −1 −2`, `2 2 1 0 −1 −2 −2` have 2, 6, 26
witnesses. Graphically, the same test tells when an odd number of
unoriented graphs have just one nontrivial cycle: each such graph
contributes 2, all others contribute multiples of 4.

## 2. W = 2

Padding with zeros forces singleton blocks; discard them. Suppose W=2
and `a>0` in the display. The two solutions are transposes. Stone `2a`
(the last +2) cannot have an odd count in *any* cell, by the same
one-stone calculation: after removing it, the following +1 exceeds the
band. Thus the transposes coincide on it, forcing the loop at vertex a.
But the formula for the first odd sum `2a+1` forces a witness using
`{a,a+1}`. Contradiction.

For `a=0` every internal slack is one. After i stones the rows and
columns would each be `0,…,i−1` at minimum total; exactly one of the
two sets must replace `i−1` by i. There are two initial choices. The
exceptional side must switch at each successive internal cut, since
otherwise the new set would lose the already present i. Either alternating
sequence is nested, ending with both full sets, and the newly added lines
give the requested sums by differencing the totals. Hence exactly two
witnesses. This also covers size 3. For n≥2 the number of targets with
W=2 is the number of intervals of length at least 3, `binom(n−1,2)`.

## 3. A general bound from the least number of pins

Let k be the least number of stones one must remove so the sorted
remaining sums satisfy `2i ≤ m_i ≤ 2i+2k` (i starts at zero). Equivalently
the free deviations are in `[0,2k]`. It is a *necessary* condition for
an odd completion count with fixed cells, not a sufficient one.

**Claim.** If `k>0`, then

* either `W=0` or `W≥2^k`;
* `2^min(k,1+ceil(k/2))` divides W, including when W is zero.

The gain over evenness can grow without
bound: for the odd centre `n=2m+1`, sums `m,…,3m`, even the least
remaining sum forces `2k≥m`.

*Proof of the size bound.* With l fixed stones, take Vandermondes on
all stone variables as in §1, first extracting the fixed row and column
powers separately. The free variables contribute `V(x²)` and each
receives at most `2l` additional powers from cross factors. Uncrossing
gives the band condition, so fewer than k fixed cells always give an
even count. Starting from any nonempty fibre, choose a stone varying
between the remaining solutions and fix its cell to a least frequent
occurring choice, at least halving the count. Until k pins there are
at least two solutions, so this can be repeated k times.

*Proof of divisibility.* Now work over the integers. Let
`F(x)=Σ_σ ∏ x_i^σ(i)` with exponents `0,…,n−1`; W is the coefficient
of the prescribed monomial in `F²`. For a set E of index pairs let
`V_E` be the signed permutation sum restricted to inversions on every
pair in E. Expanding the sign as a product of `1−2[inversion]` gives

    F = Σ_E (−2)^|E| V_E.

In `F²` group ordered pairs `E,G` with their exchange. Write
`h=|E|+|G|`, and mark all endpoints in the union (l distinct indices).
There is a factor `2^h`, and another 2 if `E≠G`. For each of `V_E,V_G`
fix just the exponents on these l marked variables and sum over allowed
choices. Each such slice is a coefficient extraction on the ordinary
Vandermonde, hence factors as `V(x_free)` times a polynomial of degree
at most l in **each** free variable (only the cross factors remain).
So the product still contains `V(x_free)²`.

Expand this last square pair by pair using

    (x_i−x_j)² = (x_i²−x_j²) + 2x_j(x_j−x_i).

Choosing p correction terms gives another `2^p`. Mark one endpoint of
each corrected pair, at most p new indices. On the remaining variables
we still have the complete `V(x_remaining²)`; all other factors together
give each such variable at most twice the total number of marked indices
in extra degree. Thus a contribution requires `k≤l+p` by the same
uncrossing. For `E=G`, `l≤h`, so `h+p≥k`. Otherwise `l≤2h`, so
`h+p+1≥ceil(k/2)+1`. This proves the bound.

The bounds constrain *nonempty* fibres without proving nonemptiness.
The recheck in [REPORT](REPORT.md) compares them and the exact rules
against all valid targets of sizes 3 through 13. The next open small
case: are the unsplit W=4 words precisely the one-minimal-move successors
of P_n? The count alone won't see this: e.g. `1 1 0 −1 −1` and
`1 1 0 0 −1 −1` are both 0 modulo 4 but have counts 4 and 8.
