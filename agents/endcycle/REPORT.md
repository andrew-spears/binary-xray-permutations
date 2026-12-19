# HIT — every valid word in [−3,3], at every size

**Theorem.** If the prescribed sums `d_i = 2i + e_i` are strictly
increasing, every prefix sum of the letters `e` is nonnegative, the full
sum of the letters is zero, and **every letter lies in [−3,3]**, there
is a permutation with exactly these sums. There is no restriction on
length, peak slack or number of hills. Indices, rows and columns start
at zero. A cell `(r,c)` has sum `r+c`. A witness uses each row and
column of `0..n−1` once.

This is a **computer-assisted proof**: a short induction and a finite
case analysis independent of length. [reverse.py](reverse.py) is the
entire finite part (Python, no dependencies). [solve.py](solve.py)
constructs the permutations. This strengthens the [Jones
theorem](https://github.com/JD-Jones-ASES/x-ray-lean) for [−2,2].
It does **not** settle the unrestricted conjecture.

**Separate HIT, by hand.** For every `b ≥ 1`, wrap **any** solved
middle in the letters `3b, 3b−1, …, b+1` and their negated reversal.
This works even for repeated sums. See [the staircase proof](FRAME.md).

**Origin of the argument.** The [end-cycle question](../rare/REPORT.md)
suggested studying the holes left by two stones instead of constructing
an entire permutation at once. That led to working with two holes at the
*same* end. In retrospect the [previous two-sum SAT
test](../minima/REPORT.md) already implies the crucial extension: in a
putative counterexample bounded by 3, the two visits to minimum 3 occur
right after the first letter and right before the last. The first two
sums between them are always among the excluded pairs. To avoid relying
on the SAT computation or any global minimality assumption, here is a
direct construction by at most four path reversals. It works starting
from **any** permutation of the interior.

## 1. The induction

Call the sum of the first `k` letters the slack at cut `k`.

* **Invariant:** the hypotheses of the theorem.
* **Start:** length one has the single letter 0.
* **Step:** let `s` be the smallest internal slack. The first and
  penultimate cuts give `s ≤ e_first` and `s ≤ −e_last`. Thus `s ≤ 3`.
  If `s ≤ 2`, subtract `s` from the first letter and add it to the
  last. This moves the two extreme sums apart, lowers all internal
  slacks by `s` and keeps the letters in range. Split at the resulting
  zero cut. Each part satisfies the invariant (subtract twice the left
  length from the right sums). Solve both by induction and use
  [two-unit gluing, §2](../lift/REPORT.md) to restore `s` units, or
  direct sum for `s=0`. This step only uses the gluing lemma, not a
  recursive assumption that the resulting parts always have low cuts.
* Otherwise `s=3`, so the word is `3 W −3`. The slacks inside `W` are
  the corresponding old slacks minus 3. Thus `W` satisfies the invariant.
  Since letters drop by at most one per step, the full length is at least
  7. The first letter of `W` is 2 or 3; its second is at least the
  first minus one and at most 3. The first two **sums of W** therefore
  form one of

      (2,3)  (2,4)  (2,5)  (3,4)  (3,5).

  Solve `W` by induction. Apply the extension below. This finishes the step.

The use of both bounds matters: minimum 3 need not be attained at
both ends for a one-sided bound. A least unrestricted counterexample
must now have a letter of absolute value at least 4, not necessarily
at an end.

## 2. The extension and its exact finite check

**Lemma.** Given any permutation on `0..m−1` whose sums contain one
of the five pairs `i,j` above, extend to `−1..m` preserving all old
sums and adding `1, 2m−3`. Translating both coordinates up by one gives
exactly the wrapper `3 W −3`. Neither the order nor distinctness of
the other sums matters.

Delete cells of sums `i,j`. Call the remaining cells the core. We will
change the core without changing any of its sums, until four cells
can be inserted. A temporary core may go outside the final board.

### What has to be recorded

Write `N={v<0}`. All four sets below are copies of `N` with finitely
many changes. Store the **exceptions**, i.e. symmetric difference with
`N`. In this paragraph use the actual sets, not the stored bits.

```
  low boundary    A, B       blocked rows, columns
  high boundary   C, D       allowed rows, columns, relative to m
  core rows       (m+C) minus A,       A ⊆ m+C
  core columns    (m+D) minus B,       B ⊆ m+D
```

* **Start.** `C=D=N`. For `A,B` start with `N,N` and block one row
  and one column per removed cell. `holes(0,(i,j))` enumerates every
  possibility, even ones that would not fit at a given `m`.
* **Goal.** For `A,B`, start with all sites below −1 blocked and
  reserve distinct rows and distinct columns ≥−1 for three cells of
  sums `1,i,j`. For `C,D` start with all sites below 1 allowed and
  remove respectively `−r, r−3` for any `0 ≤ r ≤ 3`. In absolute
  coordinates the latter two sites give the cell of sum `2m−3`.
  Containment guarantees that the three low reservations fit, and that
  the high reservation does not overlap them or fall below −1.
  Filling these cells therefore gives a permutation. `holes(-1,...)`
  and `top(3)` enumerate these two parts independently.

No assumption that the two boundary regions are spatially separated
is made. The code never needs to know `m`. Translating any set of
exceptions by `k` requires also toggling the interval between 0 and
`k` (include the smaller endpoint, exclude the larger); this is `move`.

### One step of the game

Choose `k` from −3 through 3. Shift both column boundaries by `k`,
and draw each core cell as an arc `r → c+k`. There is at most one
incoming and one outgoing arc at each site. Use `B',D'` for the shifted
sets. At the high boundary use coordinates relative to `m`:

| tagged endpoints | source | sink |
|---|---|---|
| low (tag 0) | `B' \ A` | `A \ B'` |
| high (tag 1) | `C \ D'` | `D' \ C` |

Indeed outdegree minus indegree is the high row-minus-column indicator
minus the low one. Opposite tags at the same physical site with opposite
roles pair by a zero-length path: containment forces both incidences
absent. All remaining endpoints pair by directed paths. We don't know
the pairing, so we allow **every** bijection, including impossible ones.

Pick one paired path. Reverse its arcs. Equivalently, before the final
translation, replace `(r,c)` along that path by `(c+k,r−k)`. At each of
its two tagged endpoints swap membership in the corresponding row and
shifted-column sets. Interior sites keep both incidences. This gives
exactly the new core margins, still with containment: at a source a
used row becomes a used shifted column, at a sink vice versa. An empty
path swaps membership at both boundaries identically.

Finally translate **all** core rows by `−z` and columns by `+z`,
where `z = sink tag − source tag`. This keeps sums unchanged and
recenters the boundaries (the low row set just gained `z` sites net).
In the shifted representation the translations are `−z, z−k`.
This is `turn`. The translated core witnesses the resulting state.

### Finite certificate

`strategy` computes this recursion:

1. A goal wins immediately.
2. Otherwise at depth zero, or when the sum of absolute values of
   the exceptions in the two high lists exceeds 3, give up.
3. Win if there is a shift with two or three sources such that **for
   every pairing there exists one path** leading to a win with one
   fewer step.

All cutoffs only throw away possible wins. By induction on depth every
reported win is a construction on *any actual core* with those margins.
There are at most six pairings to inspect per shift. No classification of
all possible interiors and no heuristic or solver verdict is required.

Number of starting boundary pairs **not** certified at depth:

| i,j | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| 2,3 | 6 | 6 | 2 | 0 | 0 |
| 2,4 | 9 | 9 | 7 | 0 | 0 |
| 2,5 | 12 | 12 | 12 | 2 | 0 |
| 3,4 | 12 | 12 | 10 | 0 | 0 |
| 3,5 | 16 | 16 | 16 | 4 | 0 |

The last column proves the lemma. This is not a claim of minimal depth.

### Worked example

For `3 3 3 2 1 0 −1 −2 −1 −2 −3 −3`, strip the outer letters.
On `0..9` one solution of the interior in sum order is

```
(1,2) (4,1) (3,3) (7,0) (0,8) (2,7) (5,5) (9,4) (8,6) (6,9).
```

Remove the first two cells, of sums 3 and 5. Use these shifts, paths
(in shifted coordinates) and final translations of the whole core:

```
 k     directed path                   (row shift, col shift)
−3     9 → 1                                 (+1,−1)
 0     1 → 7 → 8 → −1                        ( 0, 0)
−2     7 → −1 → 6 → 2 → 9 → 3 → 4 → 0         (+1,−1)
```

The core becomes `(1,5) (7,0) (0,8) (5,4) (3,7) (10,3) (4,10) (9,6)`.
Insert `(−1,2) (2,1) (6,−1) (8,9)` and translate up by one in both
coordinates. Here the actual pairing needed only three steps.

## 3. Companion results and limits

**Tested only: common cycle with anchors.** For every unsplit word of
sizes 3–15 there is a solution with both extreme stones on one ordinary
cycle, each touching the boundary. With `N=n−1`, reserve `{0,e_first}`
as rows and `{N+e_last,N}` as columns. If the remaining stones can be
placed, interpreting the cells as directed edges gives two paths from
the missing columns to the missing rows (possibly empty), plus cycles.
Join the missing row pair by an edge and similarly the missing column
pair: both edges are on the same cycle, which can be oriented. Conversely
cutting such a cycle and directing the two paths gives this placement.
Subtract one from the remaining rows: this is a square `0..N−1`
missing row `e_first−1` and column `N+e_last`, with interior sums
decreased by one. This is not the compatible *orientation* condition
of [the earlier anchor search](../anchor/REPORT.md).
Neither the induction nor the staircase proof establishes the cycle
claim in general.

**NOTHING for the literal next extension.** The lemma with `4 W −4`
and required sums `3,4` in an otherwise arbitrary permutation is false.
Take `p=(3,2,1,6,0,5,4)`, sums `3,3,3,4,9,10,10`. The enlarged sums
`4,5,5,5,6,11,12,12,12` are impossible (all `9!` permutations checked).
This uses repetitions, not a binary counterexample. The next step
should exploit more of the binary input, e.g. reserve additional sums
at the *other* end too. Even a 4-wrapper would still leave minimum 3
with unequal ends.

## 4. Rechecks

From this directory, Python 3.10+ without `-O`, no package installs:

```
python3 reverse.py    # proof table above; only finite check the theorem needs
python3 solve.py      # actual witnesses, every valid word in [−3,3], n=1..15
python3 examples.py   # extension on all permutations m=1..8, repeated-sum
                      # failure at four, all unsplit words n=3..15
python3 frame.py      # staircase, ranges in FRAME.md
```

At size 15: 457,578 bounded words, 4,509 using the wrapper at the
outermost step; 223,971 unsplit words without any letter bound in the
anchor check. `solve.py` checks each witness's sums and both margins.
The extension replay picks the first occurrence of each selected sum
in row order if there are ties. These numerical ranges are regression
tests, not bounds on the theorem.
