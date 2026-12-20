# HIT — wrap any core, count the choices, and anchor both ends

For a word `e` prescribe sums `2i+e_i` at zero-based indices. Write
`W(e)` for the number of witnesses (label the cells by i if sums repeat).

**All sizes.** Take any solved middle `M`, possibly empty. Let `F` be
nonnegative, with drops of at most one and last letter at most one.
Write `-rev F` for the negated reversal. Then

    W(F M (-rev F)) ≥ W(M) × product(a+1 for a in F).

If F starts positive, **all the constructed permutations join 0 and n−1
on one cycle**. We can additionally require the outermost two cells to
touch 0 and n−1 respectively (then the count may decrease). No bound on
letters or number of hills. Check strict increase separately if needed.

Example: `3 2 2 1` around `1 0 -1 1 0 -1` gives at least `72 × 4`
witnesses; the two middle blocks each have two orientations. For the
center `r r−1 … −r` the bound is `(r+1)!`. The [unit transfer](https://github.com/andrew-spears/binary-xray-permutations/pull/45)
also gives existence after adding 1 to any one sum and subtracting 1
from any other when F starts positive. That implication is not used below.

## Two operations

At level p (`0 ≤ p < n`) allow repeated coordinates. The required
sorted rows and columns are

    A_p = [0]*p + [0,…,n−1−p]       B_p = [p,…,n−1] + [n−1]*p.

Level zero is ordinary. Also allow the empty board at level zero.

**Release p to p−1, p positive.** Draw `r → c−p+1`, on `0..n−p`.
There are `p+1` outgoing at 0, the same number incoming at `n−p`,
and indegree and outdegree one at every interior vertex. Reverse
any one of the `p+1` source-to-sink paths, replacing its cells by
`(c−p+1,r+p−1)`. Sums stay fixed; rows lose a 0 and gain `n−p`,
columns lose an `n−1` and gain `p−1`, exactly as required.

This multiplies the count by **at least p+1**. In the same coordinates
the result has a unique outgoing arc at `n−p`. Following it to 0
recovers the reversed path, hence both input and choice. At p=1 the
two paths together are now an ordinary cycle through both boundaries.

**Enclose.** To add `a` and `−a` at the ends, start with a board of
size `n−2` at level `max(0,a−1)`. If `a>0`, add 2 to every column;
if `a=0`, add 1 to both coordinates. Adjoin `(0,a)` and
`(n−1−a,n−1)`. Direct substitution gives `A_a,B_a` at size n.
This is injective by deleting the two new labels.

## Induction

For nonempty F starting with a, construct at level a. The inner frame
starts at least at `a−1`, so release its output down to the required
input level before enclosing. At the empty frame the solved middle is
at level zero, enough by the last-letter condition. Levels fit since
each letter is at most the number of frame letters remaining including
itself. Finally release to zero.

Each letter a supplies `(a+1)!` choices if released fully, but needs
the inner construction to forgo `max(1,a!)` choices. Multiplying
leaves the stated product. For anchors, in the outermost release
sequence avoid the two new labels at each level p≥2: there are at
least three paths. At p=1 reversal just transposes cells; the two
labels remain incident with their respective boundaries.

## HIT (empirical) — what might replace the frame hypothesis

Let A,B be arbitrary sorted integer lists with successive gaps 0 or 1.
Conjecture: distinct sorted sums D are realizable on these margins iff
every prefix sum of D dominates that of `A+B` (pointwise addition),
with equal totals. Necessity follows by taking the smallest sums.
For `A_1,B_1` this is exactly strict ordinary Landau at internal cuts;
the release above would solve the unsplit problem. The general case
includes ordinary margins and is **open**. The induction above needs
matching end letters, not just the inequalities.

Recheck from root, assertions enabled:

* `python3 agents/margins/wrap.py` — all frames and all middle
  permutations at final sizes 2–10. Checks inverse, margins, labelled
  sums, distinct choices, cycles and anchors (146,565 outputs at 10).
* `python3 agents/margins/consecutive.py` — all margins up to
  translation and transpose and every qualifying D at sizes 2–10
  (391,462 triples at 10). At each rank bound the next sum below by
  prefix validity and strict increase, above by leaving room for unit
  increments to the end. Check actual solutions by both projections
  and all sums.
