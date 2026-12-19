# HIT — two units across a cut, without anchors

**Theorem.** Every valid word with **no letter ≥ 3 followed anywhere later by a
letter ≤ −3** has a permutation witness. In particular one bound suffices:
all letters ≤ 2 **or** all letters ≥ −2. There is no bound on the other side,
the size, the slack or the number of hills. Section 3 gives a larger family.

**Reduction.** In a least counterexample every internal slack is at least
3. In particular the first letter is ≥ 3 **and** the last is ≤ −3. Even a
single internal cut of slack 1 or 2 would suffice for induction, regardless
of the extreme letters. This is not a claim that small minimum slack by
itself solves an arbitrary instance: the smaller instances must be solved.

Background: [Jones' proof](https://github.com/JD-Jones-ASES/x-ray-lean/blob/main/PROOF.md)
gives the two-sided bound [−2,2] and the **or** restriction on a least
counterexample. [PR 33](https://github.com/andrew-spears/binary-xray-permutations/pull/33)
tried to carry specified boundary cells through compression. We don't prove
that invariant. Instead we use the shifted reflections of `../hallwalk/REPORT.md`
with **different orientations on two successive steps**. In particular
there is no need to find compatible block witnesses.

## 1. Notation and the switch

Zero-based rows, columns and ranks throughout. Stone i needs sum
`s_i = r+c = 2i + e_i` (Jones' label minus 1). A valid word has strictly
increasing sums and heights `h_k = sum(e_i, i<k)` nonnegative, with
`h_0 = h_n = 0`. These are precisely Landau's inequalities and total.

Use two graphs; the difference matters.

* **Ordinary:** cell `(r,c)` is the edge `{r,c}` on `0,...,n-1`. A full
  permutation gives degree two everywhere (count loops twice). Conversely
  any such multigraph gives a permutation by orienting its cycles. Thus to
  complete a partial board we can count missing incidences, ignoring
  whether they came from rows or columns.
* **Shifted:** a directed cell `(r,c)` is the arc `r -> c+1` on `0,...,n`.
  A partial permutation gives indegree and outdegree at most one. Its
  sources are 0 and each missing column plus one; its sinks are n and
  each missing row. A vertex on both lists is a length-zero path.
  Source paths end at distinct sinks and cannot enter a cycle.

Reverse a shifted cycle, or a whole shifted path `s -> ... -> t` with
`s > 0, t < n`. This replaces each involved cell by `(c+1,r-1)`, keeping
its sum. No arc reversed can touch 0 or n, so this stays on the board.
A cycle changes no margins. For a path, in the missing lists replace

```
row t       by row s
column s−1  by column t−1.
```

This follows by cancellation of internal vertices; also true if `s=t`.

**Exposure lemma.** Given *any* permutation of a block and *any* marked
stone, we can put that stone on the block's unique shifted path (0 to
block size in local coordinates), keeping all sums. If it is off that path,
reverse its shifted cycle, then transpose the whole block. The marked cell
`(r,c)` becomes `(r−1,c+1)`. Repeat: its row strictly decreases and row 0
is on the path. This descent replaces the unproved anchor lemma.

## 2. Two-unit gluing lemma (proved)

Take two nonempty permutation blocks in direct sum. Mark X in the first
and Y in the second. For **either j = 1 or j = 2**, we can increase X's
sum by j and decrease Y's by j, preserving all other sums. The marks need
not be extreme. Repeated sums are allowed; track stones by ID.

**First unit.** Expose X and Y independently. The two shifted paths
concatenate at the cut, so X = `(x,u)` occurs before Y = `(y,v)`.
Delete both. The segment from `u+1` to `y` is now a complete shifted path.
Reverse it. The core's missing rows and columns are now

```
rows     x, u+1    = L
columns  y−1, v    = H.
```

Add ordinary edges with endpoints L and H respectively. This fills all
incidences and gives the desired sums `x+u+1` and `y+v−1`. For j = 1 orient
and finish. **For j = 2 keep the directed core, not just the permutation.**

**Second unit.** Transpose the core. Now its missing columns are L and
its missing rows H. Each pair has two distinct entries (they were actual
missing lines); L and H may overlap. Its shifted paths match

```
sources  {0} ∪ {a+1 : a in L}
sinks    H ∪ {n}.
```

At most one of the two sources `a+1` can end at n. Choose the other,
ending at `t in H`, and reverse this path. Write `L={a,b}`, `H={t,z}`.
The new missing rows are `a+1,z`, the missing columns `b,t−1`. Add the
edges `{a+1,b}` and `{z,t−1}` and orient. Their sums have changed by
another +1 and −1. Overlaps cause no issue: each occurrence fills one
incidence. This proves the lemma, including singleton blocks.

**Reusable form.** The first step only needs X before Y on the shifted
path (or both on one shifted cycle, using the segment after X up to Y).
The second only needs X and Y on one ordinary cycle: delete them and
orient the two remaining paths from X's ends to Y's ends, orienting
unrelated cycles arbitrarily. This gives exactly the required missing
columns L and rows H. After the first step this common cycle is automatic:
the transposed core has two paths from L to H, joined by the new edges.

## 3. Induction and exact scope

**Start:** a singleton has letter 0. **Step:** for `n>1`, let j be the
minimum internal height and k a cut attaining it. Subtract j from the
first letter and add j to the last. This preserves increasing sums,
lowers all internal heights by j and makes k tight. The two subwords
are valid separately (the right sums are rebased by `−2k`). Given their
witnesses, direct sum and glue with X first and Y last to restore the
target whenever `j ≤ 2`; j = 0 needs no switch. This proves the
least-counterexample restriction by strong induction on size.

**Invariant for the stated family:** the first letter is ≥ j and the
last ≤ −j. If j were ≥ 3 they would already violate the hypothesis.
Both modifications move letters toward zero, so neither creates a
forbidden pair. Both children inherit the hypothesis. This proves the
theorem. For example, one can concatenate arbitrarily many copies of
`3 2 1 0 −1 −2` and then balance with `−2` and possibly a final `−1`;
the positive slack accumulated per copy is 3.

**Larger family.** This recursion succeeds exactly when there are no
indices `0 ≤ a < b ≤ n`, `b ≥ a+2`, with

```
min(h_{a+1}, ..., h_{b−1}) ≥ max(h_a,h_b) + 3.                 (*)
```

Indeed if j ≥ 3 take the full interval. Otherwise a violating interval
cannot contain k strictly inside it. On each side all interior heights
drop by j, the two endpoints staying at zero. A violation on the parent
side persists in the child: in original coordinates the only endpoint
that can have been raised is an outer endpoint from 0 to j, and the
opposite endpoint already had height ≥ j. Conversely any child
violation persists in the parent, since undoing that raise only lowers a
boundary. Induct. Example `1 3 2 1 0 −1 −1 −2 −3` has the forbidden letter
pair but passes this height test. Each violation of (*) necessarily
starts with a rise ≥ 3 and ends with a fall ≥ 3.

The proof works even for nondecreasing sums, and in fact uses only the
height test and zero total for the recursive construction. No brute-force
search is needed: at most n cycle reversals per exposure, O(n) work per
reversal and fewer than n internal nodes, hence O(n³) time suffices.

**Recheck (not the proof):** `python3 agents/lift/construct.py 15` from
repo root. All binary valid words, n = 1…15. It checks (*) independently,
both margins and every target sum. At 15: 531,469 valid, 392,787 with no
forbidden pair, 459,886 constructed by the height test. Remaining words
are outside this recursion, not counterexamples. The generator prunes
with `s + m*d − m*(m−1)/2 ≤ 0` at slack s with m letters left, since each
letter after d can fall by at most one.

## 4. NOTHING — blindly iterating does not give three units

After the second unit the missing lines are mixed. We need not get the
marks on a common ordinary cycle or in the right shifted order. Even
allowing **all** loop reflections `r -> c+k` for arbitrary integer k,
repeated in any order, need not repair the output.

Exact example (zero-based):

```
target word  3 2 1 0 −1 1 0 1 1 0 −1 −2 −2 −3
```

Lower by 3, split at the first cut, use `solve` on both blocks and apply
the first two units. The resulting permutation is
`(5,1,2,3,13,6,9,0,4,10,8,11,12,7)`. The two marks are separate loops
at 1 and 12. The only nontrivial loop flip gives its inverse; in both
permutations the +1 path visits 12 **before** 1. Thus neither sufficient
condition in §2 can fire. This is a failure of the rule, not of the
three-unit existence statement. A single −1 loop flip **in the right
child instead**, before gluing, lets the construction finish.

Recheck this one case: `python3 agents/lift/third.py`. It enumerates the
full loop-flip orbit (only `|k| < n` can have cycles), checks both
conditions and prints a repaired witness. Next target: choose the block
solutions *before* the second unit, or find a three-unit switch not
factoring through these two conditions. A three-unit gluing lemma would
automatically raise both 2's in the one-sided theorem to 3.
