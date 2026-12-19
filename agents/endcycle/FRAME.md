# HIT — an unbounded staircase around an arbitrary permutation

For each positive integer `b`, put `F = (3b, 3b−1, …, b+1)` of
length `2b`. If `W` has a witness, so does

    F  W  (−b−1, −b−2, …, −3b).

This is an all-size proof **without** a finite case check. Even repeated
sums and an empty `W` are allowed. As usual only the strictly increasing
instances are binary targets. For example, the center word
`b, b−1, …, −b` fits as W; the new minimum internal slack is `3b`.
The construction is not restricted to center words.

At `b=1` this wraps `3 2` and `−2 −3`. We need one of five paths to
start and finish at usable sites; at each end only one site is bad.
At general `b` the same argument has `5b` paths and `b` bad sites on
each side. The issue is how to fill the larger set of holes.

## 1. Local pairing lemma

Take the multiset `0..4b−1`, replace any one `x` by `x+b`. It can
be paired to give the `2b` consecutive sums `3b..5b−1`.

Write `x=hb+t`, `0≤t<b`, `0≤h≤3`. Pair the band `hb+[0,b)` with
the band `(3−h)b+[0,b)`, and similarly the remaining two bands.
Each pair of bands contributes a constant `3b` to each sum. On
the residues `0..b−1` we need two permutations giving together the
sums `0..2b−1`, including an extra `b` added to exactly the cell
of the first permutation in row `t`.

Let `a=min(t,b−1−t)`. On the first permutation, keep the identity
outside `a..b−1−a`. Inside, send `a` to `b−1−a` and each other
row to one less than itself. If `t≠a`, reflect both coordinates by
`v→b−1−v` (this preserves the multiset of sums here). Thus row `t`
has sum `b−1`; after the replacement it gives `2b−1`. The rest give

* the even sums `2i` for `i<a` or `i≥b−a`;
* the odd sums `2i+1` for `a≤i<b−1−a`.

The complementary sums are exactly `2i+e_i` for the word
`1^a 0^(b−2a) (−1)^a`. This valid word is solved by the elementary
[two-unit induction](../lift/REPORT.md) (only one-unit steps and
splits are needed). This gives the second permutation and proves the
lemma. Multiplicities simply mean two incidences, possibly a loop.

## 2. Lift one path

Work directly on `0..n−1` where `m=len(W)` and `n=m+4b`. Let `p` be
a permutation of `0..m−1` witnessing W. Place the core cells
`(r,p[r]+4b)` so the sums have increased by `4b` as required. Viewed
as undirected edges, a permutation is degree two at each vertex (a
loop counts twice). The missing incidences are one copy of `0..4b−1`
and one copy of `m..m+4b−1`, **added** even where these overlap.

Draw instead the auxiliary arcs `r→p[r]+5b`. They give disjoint paths
from `u=0..5b−1` to `m+v`, `v=0..5b−1`, in some bijection (include
isolated sites as empty paths). Choose one with `u≥b` and `v<4b`;
at least `3b` choices remain. On this path change

    (r,p[r]+4b) → (p[r]+5b,r−b).

Rows and columns stay on board: tails are at least `b` and heads
are either internal or the selected terminal site. Sums do not change.
By telescoping, the core loses row `u`, gains row `m+v`, loses
column `m+v−b`, gains column `u−b`. For an empty path these cancel.
The **missing** incidences can therefore be grouped as

* left `0..4b−1`, replacing `u−b` by `u`;
* right `m..m+4b−1`, replacing `m+v` by `m+v−b`.

Reflect the right list in `n−1` to obtain the same replacement with
`x=4b−1−v`. Apply the pairing lemma at each end, reflecting the right
pairs back. The sums on the left are `3b..5b−1`, precisely `2i+F_i`;
the right sums are their reflections in `2n−2`. The graph now has
degree two everywhere. Orient its cycles and read off a permutation.
No assumption on the directions of the original edges is needed.

**Recheck:** `python3 frame.py` in this directory. All `x` for
`b=1..50`; entire construction for every permutation of each size
`m=0..8` and each `b=1..5`, including repeats and overlapping ends.
