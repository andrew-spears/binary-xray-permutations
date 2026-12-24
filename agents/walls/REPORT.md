# HIT — no fixed radius suffices for the extreme transfer

**Hand proof.** For every integer `r≥1` there is a specified solution on
`n=48r²+65r+21` vertices with distinct sums and no tight cut. Increase
its smallest sum by one and decrease its largest by one. The new list is
also distinct, unsplit and solvable. The minimum repair radius is between
`r+1` and `7r+6`. Compare unordered pairs sorted within each label;
radius is the maximum absolute coordinate change. This refutes `radiustwo`,
not existence or the possibility of choosing a better starting solution.

The idea is to price each coordinate by a function F. Any permutation
has the same total price `2Σ F(x)`. Make every unchanged stone locally
price-minimizing on its diagonal, but force one marked stone to pay more.

## Construction

Set `k=4r+2, D=12r+10`, and use vertices `0..N`, where

    A_j = r+jD           (0≤j≤k),    N=A_k,
    R_i = A_i+2r+1+2i    (0≤i<k).

Successive centers `A_0,R_0,A_1,R_1,...,R_{k-1},N` are at least
`2r+1` apart. Assign two shifts to each layer d in `[-r,r]`:

    -r : 1,2       1 : k-2,k-1       0 : 0,3

Pair the remaining shifts `4..k-3` consecutively in order of remaining
layers. For each i and each shift s of layer d, put in the edge

    (R_i-d, A_j+d),    j=(i+s) mod k, except replace j=0 by k when d=0.

Give every untouched vertex a loop. Each layer uses each of its sites
twice by cyclic translation. Different layers are disjoint. Thus every
degree is two, so orienting cycles gives a permutation. In particular
`A_0` and `N-1` have loops.

The nonloop sums are odd, of the form `4r+1+2i+(i+j)D`.
They determine i modulo D via `2i<D`, then j, hence s and d. There is
no collision with a loop. All lie between `4r+1` and `R_{k-1}+N`;
the two extreme sums are the loops at `r` and `N-1` (all sites below
r are used). Both inward steps preserve strict ordering.
The edge from 0 to `R_{k-1}+r` (shift 1) and the edge from `R_0` to N
(shift 0) cross every internal cut between them. A tight prefix would
have to use exactly the two copies of each smallest vertex, impossible.
The transfer increases all internal slacks by one.

## Price barrier

Start `F(0)=0`; give F slope one on every `[A_i,R_i]`, zero elsewhere.
For a nonloop, changing coordinates by at most r at fixed sum replaces
d by some t with `|t|≤2r`. For `j<k` its new price is

    F(R_i-t)+F(A_j+t) = F(R_i)-max(t,0)+F(A_j)+max(t,0),

unchanged. For `j=k`, d is zero and t must be nonpositive, so the
price is again unchanged. Unmarked loops lie on affine neighborhoods
of radius r (clipped to the board), so their prices are fixed as well.
The loop at `N-1` stays in a flat region even at its decreased sum.
At r, the two new offsets sum to one, so their positive parts total at
least one. The total price would strictly increase, a contradiction.
This even excludes fractional mixtures of the permitted pairs per label.

## Escape

Swap one r of the minimum loop with `r+1` of
`P=(R_1-1,r+1)` (shift `k-1`). Now P is one short.
Starting at the maximum loop, swap one endpoint down by one with
the next loop, then its **other** endpoint with the next, following
this list:

    loops N-1 down to R_{k-1}+r+1,
    Q=(R_{k-1}+r,A_1-r) (shift 2),
    loops A_1-r-1 down to z=(R_1+r-1)/2 = r+7r+6.

Enter Q at its first coordinate and leave at its second. These are
indeed loops in the two gaps: `R_0+r < z ≤ A_1-r-1` and
`R_{k-1}+r < N-1`. This fixes the maximum, with just the last loop
one over. P originally summed to `2z+1`, so exchanging its label
with that last loop finishes. The two labels now go from
`(r+1,R_1-1),(z,z)` to `(z,z+1),(r,R_1-1)` respectively, giving
radius `z-r`; all other changes are unit or zero.

**Recheck:** `python3 agents/walls/replay.py` checks both labelled
permutations and every local price inequality for `r=1..5,10,20,40`.
**Open:** can a bounded radius work from a suitably chosen predecessor?
