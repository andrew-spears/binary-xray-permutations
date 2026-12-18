# HIT — arbitrary sides across zeros; four paths between minima

* **Proved, all sizes:** two arbitrary partial placements can be joined
  across `3s−1` or more consecutive zero letters at slack `s>0`, keeping
  their **unordered** cells. For two hooks `2s` zeros suffice. No bound
  on the heights elsewhere. Thus no least counterexample contains such a
  run, even *away* from its minimum slack.
* **Proved criterion + finite check:** in a least counterexample with
  minimum internal slack 3, consecutive visits to 3 must be **at least
  21 ranks apart**. The middle is a smaller valid word. Every solution
  of it must pass a four-path rigidity test, with the same choice of
  halves. The test itself has no length bound.
* **Open:** independent cycle reversals in a single three-cut obstruction;
  neither bad support has been eliminated in general. The unrestricted
  conjecture is still open.

Why this direction: [the three-cut reduction](https://github.com/andrew-spears/binary-xray-permutations/pull/35)
found an orbit that defeats all path-only repairs on one side, but an
ordinary cycle breaks it. Instead of requiring a particular directed
solution to escape, forget orientations and work on the interval between
two cuts. This permits independent orientations of **all** components
at the end. The two arguments below build the missing edges, not a walk
in the old repair graph.

## 1. Degree interfaces

Zero-based: rank `i` wants sum `2i+e_i`, slack is the running sum of the
letters. A cell is an unordered edge on nonnegative integers; a loop uses
two incidences. Degree at most two suffices for a partial placement:
orient each path and cycle. A board with degree two on every vertex
`0,...,N−1` and no other incidences gives a permutation. This is why we
do **not** have to match prescribed row and column sets separately.

At a cut after m stones subtract m from all coordinates. Compare to
degree two below zero (down to `−m`) and zero above or at zero. Write H
for missing incidences at negative sites, P for extra ones at nonnegative
sites, both multisets of multiplicity at most two. Then

```
|H| = |P|,       sum(P) − sum(H) = s.
```

This follows by subtracting the degrees and the sum of the baseline
loops. In particular the defects are confined to `[-s,s−1]`. Read the
right side backwards with negated letters; flip its coordinates by
`v -> n−1−v` where `n` is the intervening length. At a common cut
(`n=0`) two states fit if one is obtained from the other by swapping H
and P and sending each `v` to `−1−v`. Matching also ensures the placements
fit the board: an extra incidence is matched to an actual missing one.

### Why partial placements exist in a least counterexample

For a proper prefix with slack s, lower the first sum after the **last**
tight cut by one (include the initial cut), as long as s is positive.
All later slacks were positive. If the tight cut is at k>0, its preceding
sum is at most `2k−2` and the next at least `2k+1`, so strict order
survives. At k=0 the first sum stays nonnegative. At slack zero we have
a shorter valid word, hence a witness by minimality. Undo the decreases
one at a time by the following lemma. The same applies to a mirrored
proper suffix.

**Lift lemma.** Increase any one sum by `d>0` in a partial placement.
Orient it and draw shifted arcs `r -> c+d`. If the marked arc is on a
cycle, replace the cycle cells by `(c+d,r−d)` and transpose the whole
board. The row of the mark decreases by d, so iteration places it on a
path. Reverse only the tail strictly after the mark by that same cell
replacement, without transposing, and replace the mark by `{r,c+d}`.
If the path ends at t, the net degree change is `−[t−d]+[t]`, where
`[x]` denotes one incidence. Indeed the tail loses row `c+d` and column
`t−d` and gains row t and column c, with cancellation for an empty
tail. All reversed rows had incoming arcs, hence are at least d. The
sink t had no row and `t−d` had a column. Reorient the result.

In particular at a minimum cut of height s, lower just the first sum
by s and solve the shorter word. One lift by s from a full permutation
gives a **hook**, one hole `−x` and one extra `s−x`, `1≤x≤s`.
This includes a singleton side. See also the
[two-unit construction](https://github.com/andrew-spears/binary-xray-permutations/pull/34).

## 2. Bridge across zeros

The intervening sums are `0,2,...,2n−2` in the translated frame. Assume
`n≥3s−1`. We compress each side to one hook, then join the hooks.

**Compression.** Process centers `t=0,1,...` on the left until only
one hole remains. Use absolute coordinates in this frame, so current
holes lie below t and extras at or above t. Maintain at least one
*original* hole (negative coordinate).

* If t is unused, put a loop there.
* If t has one or two incidences, take the **largest** hole u such
  that `2t−u` is not full. Put the edge `{u,2t−u}`. Delete one copy of
  u and add one extra at `2t−u`. Clear t from the extras and, if t had
  one incidence, add a new hole there.

To see that this works, let h be the number of holes, counting copies.
There are at least `ceil(h/2)` distinct choices of u and at most
`floor((h−1)/2)` full future sites. If there is just one remaining
original hole, all other `h−1` holes are **distinct** (new holes are
created singly at successive centers). For `h>1` they outnumber the
blocked choices, so we keep the original. With more than one original
incidence we can afford to use one. Slack is unchanged. At the start of
step `t=s−1`, even one negative hole already costs at least s against
its paired extra, so no second hole can remain. We stop in at most
`s−1` steps, without needing any progress assumption about collisions.

Now the left hole is `a=−x` and the extra `p=a+s` is at or beyond
the first unprocessed center. Compress the right in its own frame,
obtaining reflected hole `b=n−1+y` and extra `q=b−s`. Here `x,y≥1`.
The two procedures cannot collide: the left uses no site above `s−1`
(every newly added future incidence persists until its site is processed,
and the final extra is at most `s−1`); similarly on the right.

**Euclidean construction.** Start with loops at the unprocessed centers.
The required correction to their degrees is

```
[a] + [b] − [p] − [q] = D(a; s, b−a−s)
D(u; h,w) = [u] + [u+h+w] − [u+h] − [u+w].
```

For `h=w`, replace the loop at `u+h` by `{u,u+2h}`. For `0<h≤w`,
peel a square from either end:

```
D(u; h,w) = D(u; h,h) + D(u+h; h,w−h)
          = D(u; h,w−h) + D(u+w−h; h,h).
```

Swap dimensions freely and stop at a zero side. These identities just
cancel two terms. Peeling the shorter side from the low end leaves all
subsequent centers strictly greater than the square's center; peeling
from the high end leaves them strictly smaller. Thus the algorithm never
asks for a loop twice. The corrections need only hold in total, not
after each replacement.

Here `b−a−s≥2s`. Peel a low square of side s, then a high one of side
s: their centers are p and q, both available. All remaining centers
are strictly between them. This completes the construction. All new
endpoints lie between the two actual holes. For example, `s=4`,
`a=−2,b=12` gives centers `2,8,4,6` with radii `4,4,2,2`.

**Hooks alone.** With no compression, `n≥2s` suffices. After the low
square the residual dimensions are `s` and `b−a−2s≥x+y−1≥y`.
So the high square has side at least y and its center is at most `n−1`.
All subsequent centers fit as before.

**Consequence.** In a least counterexample both sides of a positive
slack run have partial placements by §1. A run as long as the stated
bound would solve the board. This does *not* prove the directed
[zero-mixing conjecture](../weights/REPORT3.md): that requires keeping
the exact row/column assignments, including the parity constraint K.

## 3. Between two visits to minimum 3

At slack 3 the complete degree-state list is

```
     H       P
A   −1       2
B   −2       1
C   −3       0
D   −1,−1    0,1
E   −2,−1    0,0
```

Mirroring swaps A/C and D/E and fixes B. By §1 both sides of a minimum
cut have at least one hook. For clarity, the support argument from the
three-cut reduction works here without counts:

* For each triple `ABD`, `BCE`, exactly one live state is impossible.
  In partition notation (rows | columns), orient the triples as
  `3|, |21, 1|2` and `21|, |111, 11|1` respectively. A partition λ
  means the descending occupied lines are `m−1−i+λ_i` (i from zero).
  These orientations are available by transposition: the singletons
  in the degree list have just two degree-one vertices. One can pad at
  the bottom with forced loops before this calculation; a sum-zero cell
  is forced, and then the next padding cell is forced, etc.
* In either triple the multiset union of rows and columns shifted by
  +1 is fixed. The four singly occurring vertices are 0 and three
  others (`m−1,m,m+2` or `m−2,m,m+1`, respectively). In `r -> c+1`,
  0 is a source; each choice of the other source gives one of the
  three states. Reverse the path from that other source, by replacing
  its cells by `(c+1,r−1)`. This changes the choice, preserving sums.

Consequently a failure to match across a cut forces **both** local
supports to be exactly AD or both exactly CE: if either lacks B it
contains a whole pair, which excludes the opposite pair on the other
side; the triples then exclude B there too.

Let W be the middle word between consecutive visits to 3. It is valid
on its own, with no internal tight cut. Take **any** witnessing
permutation p on `0,...,l−1` for W. Draw `i -> p[i]−4`. The four paths
from `l−4,...,l−1` end at `−4,...,−1`, giving a bijection (include
isolated vertices for `l<4`). Number both lists 0 through 3.

**Four-path test.** In a least counterexample the permutation of these
four ports must carry each half `{0,1}`, `{2,3}` onto a half. Whether
it swaps or preserves the halves must be the same for every witness.

Proof: represent the incoming degree pattern after m cells as the union
of `0..m` minus u and `0..m−2` plus `u+2`. For `u=m−3,...,m` these are
respectively **C,E,D,A**. This is just a bookkeeping split; orientation
may be deferred. Put the middle cells at `(m+1+i,m−1+p[i])`. Switch
along the path from v to `t=u−m−1`, replacing each such cell, writing
`w=p[i]−4`, by `(m+1+w,m+3+i)`. Cell sums stay fixed. The telescope
adds row u, removes column `u+2`, removes row `m+1+v` and adds column
`m+3+v`. Thus the outgoing pattern has exactly the same description
with `m'=m+l`, `u'=m+1+v`, including for a zero-length path. Small
incoming lengths can again be padded. The incoming half is available
in full, so its inverse image must be the forced outgoing half.

**Finite check.** Among all 160,010,838 primitive words of length 1–20
(including singleton `0`), all but three yielded a half-mixing witness
in the search. For the three `1 0^(l−2) −1` of lengths 8, 14, 20 we
directly fill W for **all four** combinations of incoming and reflected
outgoing hooks A,C. The halves test is sufficient for escape, not
necessary. Thus the spacing restriction at the top uses computation;
it is not a proof of rigidity failure at all lengths.

`ports.cpp` enumerates sorted distinct sums with fixed total and strict
internal prefix bounds. It searches permutation witnesses by choosing
an extreme remaining sum and an unused row and column (column mask in
reverse order). A search budget only sends a word to the fallback; a
timeout is never counted as evidence of impossibility. `exceptions.py`
checks the exact fallback list and the degree and sum certificates.

## 4. Recheck and remaining gap

From this directory, without `python -O`:

```
python3 bridge.py
g++ -O3 -std=c++17 ports.cpp -o /tmp/xray-ports && /tmp/xray-ports | python3 exceptions.py
```

First: all 116,844 ordered degree-state pairs at `s=1..12`, `n=3s−1`,
and all hook pairs at `s=1..40`, `n=2s,2s+1,4s`. Second: the finite
spacing check, about 90 seconds here.

**NOTHING for a shortcut to eliminating AD.** Lowering one sum by one
and appending a last letter −2 can give a full board of order m+1.
But the appended sum `2m−2` can use `(m−1,m−1)` rather than an end
of its diagonal. Deleting that loop leaves `1|1`, not the vertical
`11|` needed for the proposed lift. No anchor is justified.

Next test: classify primitive W on which **all** witnesses preserve a
fixed half split up to swap. The only exceptions to finding a mixer
here were shallow and easily handled directly. This would address
repeated minima, not a single isolated minimum.
