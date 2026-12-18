# HIT — low peaks between two minimum cuts, independent of length

Suppose a **least** binary counterexample has minimum internal slack 3.
Take the word W between two visits to 3. Height in this report is slack
**minus 3**. Number W from 0; its target sums are `2i + e_i`.

**Necessary conditions (path lemma below + finite SAT checks):**

* Every `1,0` in W has height **at least 8** immediately after the 1.
  In particular every positive excursion must reach 8 (absolute slack
  11): letters can drop by at most one, so a positive run ends in `1,0`.
  A single `0` between minima is also excluded.
* W cannot contain two target sums `i < j` with `1 ≤ i ≤ 4` and
  `j−i ≤ 3`. They need not be adjacent. Also apply this to the reversed,
  sign-negated word (sums reflected about `length(W)−1`).

Neither the lengths nor the heights elsewhere are bounded. These are
exclusions by computation, **not** a classification of four-path mixers
or a proof that repeated minima are impossible. The motivation is to
avoid enumerating whole words as in the
[spacing check](https://github.com/andrew-spears/binary-xray-permutations/pull/36):
expose one or two stones and use path reversals on both remaining pieces.
There is a general limit to this approach (§4).

Recheck here with Python 3.10+ (no `-O`, about 7 minutes total here):

```sh
python3 -m pip install python-sat==1.8.dev24
python3 cuts.py
python3 check.py
```

## 1. What would failure require?

Use the [interface walk](../../docs/notes.md). At a cut, subtract the
number of stones already placed from both coordinates. A state is two
occupied sets of integers, rows and columns. Each differs from the
negative integers by replacing finitely many negatives with the same
number of nonnegatives. Its size is the total increase of their sums.
Equivalently these are two partitions: the ith highest site, i from 1,
is `−i + λ_i`. A letter e inserts two free sites with sum e and shifts
both sets down one; size increases by e. Empty means both partitions
empty. Empty to empty is exactly a permutation witness: initially all
negative sites are blocked, finally all sites below board size are used.
Reversing and negating a word reverses the walk with each set complemented
and reflected by `x → −1−x` (call this operation F).

At the two cuts, consider the prefix before W and the mirrored suffix
after W. By the [three-cut reduction, §§2–3](https://github.com/andrew-spears/binary-xray-permutations/blob/devin/1797530526-three-cut/agents/threecut/REPORT.md),
each of their supports must be one of

```
AD = {3|, 2|1, and transposes}
CE = {111|, 11|1, and transposes}.
```

Indeed, at either cut both sides have partial placements by lowering
the first sum by 3, solving by minimality and lifting. The path triangles
force both supports there to be AD or both CE if they fail to match.
The two different cuts need not have the same type. `cuts.py` generates
the displayed sets by walking the formal words `3` and `3,1,−1`.

W is itself valid: all intervening heights are nonnegative, the total
is zero and its sums are strictly increasing. It is shorter than the
counterexample, so it has an empty-to-empty walk. But for some X,Y
from the display it has **no** walk from X to F(Y), or we could join.
This uses *ordered* row and column sets throughout.

Write `W = L M reverse_negate(R)` where M is explicit. Let a,b be
the two walk relations for L,R; their net heights are h and
`g = h + sum(M)`. For entrance states of size at most 3 record all
possible exits, of size increased by the net height. The SAT question:

1. Can some `p --M--> q` have `a(empty,p)` and `b(empty,F(q))`?
2. Simultaneously, for every `p --M--> q`, `x in X`, `y in Y`, can we
   forbid `a(x,p)` and `b(y,F(q))` from both holding?
3. Require transposition symmetry and the path implications below,
   **not** actual realizability of a,b.

Thus UNSAT excludes the case. SAT by itself says nothing about actual W.
We may first permute **sums**, recomputing letters by subtracting twice
the new index. Walk existence between any fixed states is unchanged:
in absolute coordinates this only reorders insertions of distinct rows
and columns. No induction on the reordered word is needed.

## 2. Path lemma for a relation

Consider a real transition through a piece of length l. Use one common
coordinate system, adding l back to the exit. Shift all columns by k.
Write `(A,B)` for entrance and `(C,D)` for exit in this convention, so
`A ⊆ C, B ⊆ D`. Draw each inserted cell as `row → column+k`.
The tails are `C \ A`, the heads `D \ B`.

The paths give a pairing of two lists of **tagged** ports:

```
sinks:   A \ B  (entrance),   D \ C  (exit)
sources: B \ A  (entrance),   C \ D  (exit).
```

Indeed at a site, tails minus heads is `(C−D) − (A−B)` in indicators.
Opposite ports at the same site pair by an empty path. All remaining
ports are the ends of directed paths, since both degrees are at most
one. Cycles need not change. The lists can be computed in the two
**local** frames without knowing l; allow *every* bijection.

For any subset of the pairs, reverse those paths, i.e. replace inserted
cells by `(column+k,row−k)`. At both boundaries toggle ownership of
each selected port between the two sets. This still realizes a walk:
at a source the single tail becomes a head, at a sink the reverse;
at a selected empty path both boundaries toggle identically. Internal
vertices keep both incidences. Cell sums do not change.

The row charge (number of extras minus holes) has now changed by
`j = selected entrance sources − selected entrance sinks` at **both**
boundaries, since the number of inserted rows is unchanged. Translate
rows by `−j`, shifted columns by `j−k` to get back to charge zero.
This also preserves sums. Keep the resulting implication if the new
entrance size is at most 3. This proves the disjunction used in
`switches`: for a live transition there exists a pairing for which **all**
the retained transitions are live. Restricting to subsets of size at
most half the pairs only weakens it. No claim about independent choices
of directed paths on different witnesses is needed.

## 3. Exact scope of the checks

Use k = 0..4 and only lists of equal length n = 2..4. For each pairing,
`require_one` uses a Boolean label implying its required transitions;
a live parent forces at least one alternative. Each query activates its
own existence and incompatibility clauses by assumptions. Inactive
queries can be turned off. No search timeout is treated as UNSAT.
Bit B represents site 0; B = 24. Sizes in the SAT runs are at most 12
so all defects lie in `[-12,11]`; even the intermediate toggles and
translations (shift ≤4 and |j|≤2) fit. Unknown pieces are **not** walked
inside this window.

Each line ends with one character for each of `(AD,AD), (AD,CE),
(CE,AD), (CE,CE)` in that order: `X` = UNSAT, `.` = SAT.

* `cuts.py`, M = `(g−h,)`, every `0 ≤ h ≤ g ≤ 7`: `XXXX` exactly at
  `(h,g) = (0,0), (1,1), (1,2), (1,3), (2,3), (3,3), (2,4), (4,4), (3,5)`;
  `....` elsewhere. Mirror for descending steps.
* Same program, M = `(1,0)`, `h=g−1`, g = 1..7: all `XXXX`.
* `check.py`, L empty (exact identity), move sums i,j to the front,
  M = `(i,j−2)`. Every `1 ≤ i < j`, `i+j ≤ 11`: `XXXX` exactly for
  `i ≤ 4, j−i ≤ 3`, otherwise `....`. In particular `(4,5)` and
  `(5,6)` differ despite the same gap. This is a limit of the test,
  not evidence of a counterexample.

Cross-checks in `check.py`: all 40,716 state/letter inputs with entrance
and exit sizes 0..12 against [the partition implementation](../basket/machine.py);
mirror, transpose and existence of a legal pairing on the actual relations
of all 365 formal words of length 0..4 over `[-2,2]` with total 0..3.

## 4. NOTHING for a fixed port cutoff at arbitrary height

For **any** fixed cutoff K and fixed exposed word M of length d with
strictly increasing sums, this relaxation has spurious freedom at
arbitrarily high entrances. Here is a SAT model, not a real board.

Take p with row partition an `m × m` square (replace `−m..−1` by
`0..m−1`), columns empty. In the frame before M, assign its successive
sums to rows `−m+d−1, −m+d−2, ..., −m`. For sufficiently large m the
columns are distinct, increasing and at least d. Call the exit q.
Let a,b consist only of `empty → p`, `empty → F(q)` respectively and
their transposes. Existence holds but no size-3 entrance works.

Why no path clause fires: for empty entrance and exit `(U,V)` the
list length is `k + |U \ (V+k)| = |(V+k) \ U|`, for k nonnegative.
If one set has r nonnegative sites and the other t with `r ≥ t`, this
is at least `r−t` in either orientation: shifting the smaller set adds
at most k nonnegative sites, shifting the larger loses none.
For p the difference is m. For F(q) count negative holes in q:
at least `m−d` on rows and exactly d on columns. Thus `m > K+2d`
suffices once m is large enough for the construction. `blind_spot`
also checks a tighter example at K=4, M=`1,0`, m=6.

This rules out merely raising the constant while treating each such
split in isolation. It does **not** rule out correlating several splits,
or using a few paths from a pairing of unbounded size. The latter is
the next question: can one force an escape by tracking only the partners
of the entrance ports, even when the exit has many more ports?
