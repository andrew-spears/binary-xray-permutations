# HIT — Catalan counts for one side of a cut; the first correction

Count **inputs, not witnesses**. For m≥1, s≥1 take an increasing
integer list t of length m, with one hole 1≤h≤m. Relative to paired
margins `2i+[i≥h]` (indices from zero), require positive slack at
every nonempty cut, at least s from cut h onward, and exactly s at
the end. This is the reflected suffix condition when a strict
[two-hole board](REPORT.md) is cut at minimum slack s between the
holes. No guard on this side. Sum over h; the total already determines h.

**All lengths.** Write C(m) for the Catalan number `binom(2m,m)/(m+1)`
and T(r) for the number of valid binary x-ray inputs of length r
(equivalently sorted tournament score sequences; T(0)=1, T(−1)=0).
Then the count is

* C(m) for each of s=1,2,3,4;
* C(m)+T(m−2) for s=5;
* nondecreasing in s, with an explicit injection and exact image below.

Example at m=4: 14,14,14,14,15. The new fifth-level list has
h=2 and targets 3,4,5,7. In general the extra lists are **exactly**
3,4 followed by any valid list translated up by 5. This does not
assert that a witness can be transported by the injection.

## Why Catalan?

Use weakly increasing `w[i]=t[i]−i`. Put E(j) equal to the sum of
`w[i]−i` before j, F(j)=E(j)−j, including E(0)=F(0)=0. At s=1
the conditions say

    E(j)>0 for j>0,    F(j)≥F(m) for all j.

Indeed h=1−F(m), and for j<h the second inequality follows from
the first (also at 0). Conversely these conditions give 1≤h≤m.
In particular 1≤w[0] and w[m−1]≤m. Call such words cores, including
the empty core by convention.

Take **any** weakly increasing word of length m in 1…m. Let p,q be
the last minima of E,F respectively. Then p≤q since tilting down
strictly favors p over any earlier cut. Remove the block [p,q) and
subtract p from its letters: this is a core, by the two minima.
Subtract q−p+1 from the letters after the block. The remaining word
has length r=m−(q−p) and lies in 1…r−1:

* if present, the last left letter was ≤p−1 since E(p)≤E(p−1);
* if present, the first right letter was ≥q+2 since F(q+1)>F(q).

Recover p as the last E-minimum of this shortened word: the excesses
relative to p on its right are exactly F(q+i)−F(q)>0 for i>0.
Conversely take any such shortened word and any core of length m−r,
find p this way and undo the translations. The left letters end at
most at p−1, the core letters are in p+1…q, and the right letters
start at least at q+2 since the shortened word rises strictly in E
immediately after p. Hence the result is sorted and in range. The
core inequalities restore p as last E-minimum and q as last F-minimum
(the tilted height strictly exceeds F(p) before p). This also handles
empty pieces.

Thus the core series is the ratio of the series with coefficients
`binom(2m−1,m)` and `binom(2m−2,m)` for m≥1, both constant terms 1.
With D=√(1−4z), these are `(1+1/D)/2` and `(1+D)²/(4D)` by the
binomial theorem. The ratio `2/(1+D)` is the Catalan series.

## Moving one level up

At general s we require E(j)>0 for j>0, F(j)≥s−h for j≥h and
F(m)=s−h. Map level s to s+1:

1. If h<m, keep w and replace h by h+1.
2. If h=m, let a be the last cut with E(a)<s. It exists since
   E(0)=0, and a<m. Add one to w from index a onward and set the
   new hole to a+1. The new E(j) for j>a is at least s+j−a, with
   equality at m, as required.

For a new list with hole a+1, test E(a). If it is at least s, undo
case 1. Otherwise subtract one from the tail starting at a, restoring
E(m)=s and all E(j)≥s for j>a. This undoes case 2 **unless** a>0
and `w[a−1]=w[a]`, precisely the failure of sortedness. This proves
injectivity and characterizes every missed list.

In a miss, `b=w[a]−a` is at least 2 since E(a+1)≥s+1 and E(a)<s.
The preceding increment equals b+1, so E(a)≥3. Thus s≥4. For s=4
we must have E(a)=3, b=2 and E(a−1)=0, hence a=1. The new targets
start with 3,4 and E(2)=5. For the rest subtract 5 from every target:
the ordinary prefix slacks are E(j)−5−(j−2) at old cuts j≥2,
nonnegative with total zero. Conversely any valid remainder works,
since its first translated target is at least 5. This gives the
claimed T(m−2) correction.

## Recheck

`python3 agents/slide/catalan.py` checks the split in both directions
through m=10, compares the injections and exact complements with
independent list enumeration through s=8, and generates tournament
scores directly by Landau. No permutation solvability assumption.
