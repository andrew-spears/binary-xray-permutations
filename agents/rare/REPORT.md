# HIT — one ordinary cycle, two holes on each side, and rare fibres

Zero-based throughout. Flip the original row numbering. The prescribed
sums are now `d_i = 2i + e_i`, strictly increasing (`e` drops by at most
one per step). Valid means the running sum of `e` (slack) is nonnegative
and ends at zero. Unsplit means every internal slack is positive. A hill
starts at the first positive letter and whenever a positive follows a
negative, ignoring zeros. `W` counts permutations, *not* unoriented graphs.

**Results, all sizes.**

* An unsplit word in `[-2,2]` with at most two hills has a witness with
  **one nontrivial cycle plus fixed points**. So does `3 M -3` with
  `M` in `[-2,2]`, at most two hills in the whole word and minimum slack
  at least 3. The latter conclusion about **existence** holds already at
  minimum 2. Section 2 gives a more general sufficient condition.
* The only unsplit word with exactly two witnesses is `1 0^b -1`, `b≥1`
  (the family P_n). More generally `W ≡ 2 mod 4` exactly for
  `2^a 1 0^b -1 (-2)^a`, `a≥0, b≥1`, up to padding with zeros.
  See [the counting argument](COUNT.md), including a higher divisibility
  bound. These statements don't assume the conjecture.
* **Open:** if an unsplit target has a solution, can we get its first
  and last sums onto the same ordinary cycle? This *conditional* question
  would suffice for the conjecture (§3). Even the stronger one-cycle
  version with both ends on it passes through size 13 and, independently,
  at every length with peak slack ≤13.

Why this detour from the machine: the small fibres show exactly what an
interface forgets. Reversing components costs nothing; if we can ensure
two particular stones are on one component, we can transfer a unit. This
is different from asking to connect all solutions by local moves.

## 1. Examples and mechanism

Read a permutation as edges `{r,c}` on the numbers `0,…,n−1`. A loop
uses two incidences. A complete degree-two graph orients to a permutation;
there are no doubled edges because sums are distinct. Each non-loop cycle
gives two choices. The graph needn't be connected even for an unsplit word.

At size 6 the sums `1 2 5 6 7 9` admit the cycle `0 1 5 4 3 2` (close it
back to 0). One minimal move `2,5 → 3,4` gives `1 3 4 6 7 9`. There is
no spanning cycle: edges 01 and 45 are forced; sums 3 and 7 respectively
require 03 or 12, and 25 or 34. Without loops sums 4 and 6 need
04 or 13, and 15 or 24. Checking the choices gives only the two triangles
013 and 245 without loops. But allowing a loop at 3 gives `0 1 2 5 4`.
This convinced us to keep fixed points, not to bound all components.

**Two missing rows L and two missing columns R.** Put all but two stones
on the board. As directed edges row → column, the core has paths from
R to L (possibly length zero at common holes), plus cycles. If the
number of such cores is odd, some core has *no* nontrivial cycle: otherwise
reverse the one with smallest vertex, a fixed-point-free involution. Add
an edge joining L and one joining R. They close both paths into a single
cycle, with sums `sum L, sum R`. Distinct target sums rule out a 2-cycle.
Even without oddness these two edges always end up on the same cycle.

**One more unit in either direction.** We can instead increase `sum L`
by 1 and decrease `sum R` by 1. This is the second switch of
[the two-unit proof](https://github.com/andrew-spears/binary-xray-permutations/pull/34).
Transpose the core so its missing columns are L and missing rows R.
Use shifted edges `r → c+1` on `0,…,n`. Sources are `0` and `L+1`,
sinks are `n` and R, counting common endpoints as trivial paths.
Some `a+1` with `a in L` ends at `t in R` since only one path ends at n.
Reverse that path (`(r,c) → (c+1,r−1)`); the path avoids 0 and n.
With `L={a,b}, R={t,z}`, missing rows are now `a+1,z`, missing columns
`b,t−1`. Insert unordered edges `{a+1,b}` and `{z,t−1}` and orient.
This uses each missing incidence once, even when holes overlap. Starting
without the transpose gives the other direction. **No one-cycle guarantee
after this extra step.**

## 2. The two-pin test

Set `H = sum of positive letters = sum of absolute negative letters`.
Assume `|e|≤4`. On the left take positive positions `i` before the first
negative with **no later letter >2**. List, in order,

    X_i = e_i + sum_{t<i} min(e_t,2).

Do the same on the negated reversal, writing `Y_j` with `j` the original
position of the negative stone. Require both lists nonempty. Write
`[A,B]` and `[C,D]` for their respective ranges (not necessarily filled).

**Theorem.** If `A+C ≤ H+2` and `B+D ≥ H`, there is a witness.
If some `X_i+Y_j = H+1`, there is a one-cycle witness with both named
stones on the cycle.

*Choosing pins.* Each list increases by 1 or 2 per step. Indeed the last
letter >2, if present, must be 3 followed by 2, giving increment 1;
thereafter just add each positive letter. Thus the sums along a staircase
from the two minima to the two maxima cannot skip `[H,H+2]`. Choose
`i,j` giving `X_i+Y_j = H+k`, `k in {0,1,2}`. Necessarily `i<j`.

*Core.* Remove both stones. For each remaining position t put
`u_t = e_t + 2[t>i] + 2[t>j]`, the new deviation in the shorter list
of sums. All `0≤u≤4` by the pin conditions. Set

    β_v = #{u < v}  for v=1,2,3,4
    L = {β_1, β_2+1},     R = {β_3, β_4+1}.

The crucial change from [ordinary pins](../pin/REPORT.md) is to put
the **first two holes in the rows**, the **last two in the columns**.
Each pair is distinct and within the board. For the sorted available
rows r and columns c, `r_q+c_q−2q = #{v: β_v≤q}` (zero-based q):
each hole has exactly its β value of free lines below it. Thus this
profile is the sorted multiset of u. By [Lemma R′](../oddsplit/REPORT3.md#1-the-criterion-proved)
the number of cores is odd. For an elementary alternative proof see below.

*Sums.* `β_1+β_2 = Σ max(2−u,0)`. Before i this contributes
`2i−Σ_{t<i} min(e_t,2)`, between the pins the negative mass, and after
j the excess negative mass beyond 2 per letter. The latter two terms
together equal `H−Y_j`. Thus `d_i = β_1+β_2+k`; by total sums
`d_j = β_3+β_4+2−k`. At `k=1` close the paths, otherwise apply the
extra switch of §1. This proves the theorem.

*Elementary parity check.* Work mod 2 with independent variables x_t
for free stones. The coefficient of the desired monomial in the product
of the two alternants with exponent sets r and c counts the cores.
Factor out the two Vandermondes. Their product is `V(x²)`, and the
remaining Schur polynomials have shapes `r_q−q, c_q−q` in decreasing
order. Every monomial in their product has exponent multiset dominated
by the sorted profile (each column uses distinct symbols); its top
multiset occurs with coefficient one per ordering (the highest-weight
tableau in each factor, then permute variables). To use a term of
`V(x²)` we subtract a permutation of `0,2,…` from the increasing free
sums. The increasing assignment gives u. Every other assignment strictly
increases dispersion in dominance order: uncrossing a pair strictly
balances its two differences. So only the increasing assignment contributes.

**Specializations.** Let P be the positive mass before the first negative
and Q the negative mass after the last positive. For one hill `P=Q=H`;
for two hills `P+Q−H` is the valley slack.

* In `[-2,2]` we have `B=P, D=Q`. Aim at `H+1` by taking X=B.
  The required Y is in `[1,D]` for an unsplit word. If absent, one more
  is available (first value ≤2, gaps ≤2). Take `B−1` instead, available
  since the last positive of the first rise is 1. If B=1 the required
  Y was already D since it equals H.
* For `3 M -3` as above, `A=C=3, B=P−1, D=Q−1` and `H≥6`.
  The test passes if the valley slack is ≥2, or for a single hill.
  At minimum slack ≥3, taking X=B now asks for Y in `[2,D]`.
  The same adjustment works since Y starts at 3 and `B−1` exists
  (the first rise starts `3 2` and ends in 1). This is beyond the
  earlier two-unit recursion, which stalls at minimum 3.

Example: `3 2 1 0 -1 1 0 -1 -2 -3` gives `H=7`, lists `3,4,5`
on both sides. Use positions 0 and 7, `L={0,3}, R={5,8}`.
The two core paths `5→7→0`, `8→6→9→2→4→1→3` close into one cycle.
The interval test also passes `4 3 2 1 0 -1 -2 -3 -4`. It misses
`3 2 3 2 1 0 -1 -2 -3 -2 -3`: both minima are 7 but `H=11`.

## 3. Next conjecture and rechecks

**End-cycle question:** given *any solvable unsplit word of size ≥3*,
does some witness put the smallest and largest sums on one ordinary
cycle? No condition on the other cycles. If yes, induct on size, then
total internal slack. A tight cut factors; minimum 1 is covered by the
first switch of [the two-unit proof](https://github.com/andrew-spears/binary-xray-permutations/pull/34)
applied to the smaller blocks after lowering all internal slacks by 1.
At minimum ≥2, subtract 1 from the first sum and add 1 to the last:
still distinct, valid and unsplit, with smaller total slack. Apply the
question to this solvable predecessor. Delete its two extreme edges and
orient the two remaining paths from one edge's ends to the other's;
§1 restores the desired sums. **Caution:** §2 usually puts *interior*
pins on the cycle. Even having one nontrivial cycle is not enough if
an extreme stone is a loop. Nor can we demand arbitrary pairs: in the
size-6 example sums 4 and 6 cannot both lie on one cycle.

`paths.py` checks a stronger version by a finite walk. After i sums,
relative to i, store the degrees minus `2[v<0]` and the endpoint pairs
of all open paths. Try each edge `a≤b, a+b=e` with degree capacity;
splice at endpoints, then shift the origin. No untracked negative vertex
has capacity. Disallow closing a cycle while other paths exist, or having
no paths with nonzero defects (so no initial or terminal loops). At
positive slack the defects cannot vanish: their first moment is the
slack. At zero slack require the empty state. A successful walk therefore
has both extremes on the sole nontrivial cycle; negative absolute vertices
are saturated initially and any vertex beyond the board would leave a
defect. The BFS stores slack, last letter and the whole reachable set,
not length. It tries every next letter within the cap and drop rule,
restarting at tight cuts. At bound 12 it exhausts
26,992 keys; at 13, 55,488. Width one (at most one open path) fails on
`2 1 1 0 0 -1 -1 -2` with the same endpoint requirement.

Recheck from `agents/rare`:

```
python3 pins.py
python3 paths.py
python3 -c 'from paths import test; print(test(13))'  # optional, more memory
g++ -O3 -std=c++17 fibres.cpp -o /tmp/rare-fibres && /tmp/rare-fibres | python3 check.py
```

`pins.py`: all unsplit words n=3…15, direct core parity through 10,
then profile and sums. At 15 the criterion certifies 197,816 of 223,971,
184,628 with k=1. Among the 12,294 with every internal slack ≥3
(the region where the two-unit recursion stalls immediately), the test
certifies 9,295. This is coverage of the criterion, not a new size record.
`fibres.cpp` lists permutations by rows with distinct
columns and sums. `check.py` independently enumerates valid sum sets,
including tight cuts, n=3…13. On all 19,715 unsplit words at 13 both
extremes can be on the sole nontrivial cycle; separately, each single
prescribed stone can be on such a cycle. 1,474 lack a spanning cycle.
The prime family, centres and all minimal-move targets in this range
are included; no restriction on witnesses being simple. No general
proof of end-cycle or of the binary x-ray conjecture is claimed.
