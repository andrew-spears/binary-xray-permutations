# HIT — every valid word in [−4,4], all lengths and slacks

**Theorem (computer-assisted).** Index from zero. Suppose the sums
`d_i = 2i + e_i` are strictly increasing, the partial sums of `e` are
nonnegative, the total is zero, and every `e_i` is in `[−4,4]`. Then
there is a permutation on `0..n−1` with these row-plus-column sums.
There is no limit on the number of hills, or on the peak slack.

The main change from [the bound 3](../endcycle/REPORT.md): **move
three units even when both ends have size four.** Don't strip the
ends off. Keep the same board, solve a less balanced target, then
use a few of its cells as movable holes. Sometimes we must reserve
cells at both ends, and deliberately skip a sum on one side.

Also: [a hand proof about the depth of holes](STAIRS.md) and
one-sided staircase extensions. The unrestricted conjecture is open.

## 1. Induction

* **Invariant:** the theorem's hypotheses. Induct lexicographically
  on length and the sum of the internal slacks (prefix sums).
* **Start:** the one-letter word is `0`.
* **Step:** let `s` be the least internal slack. Then
  `s ≤ min(e_first, −e_last)`. Put `j=min(3,s)`. Subtract `j`
  from the first letter and add `j` to the last, yielding `u`.
  This keeps both letters in range and preserves strict increase
  of the sums. Every internal slack drops by `j`.

If `s≤2`, split `u` at a cut attaining the minimum in the original
word. Both pieces satisfy the invariant (on the right, subtract
twice the cut index from the sums). Solve by length induction.
Use direct sum for zero, otherwise [two-unit gluing,
§2](../lift/REPORT.md) with the first and last cells marked:
that lemma restores one or two units between arbitrary solved blocks.

Otherwise solve `u` by the second induction parameter. We must
increase its first sum by 3 and decrease its last by 3. We need
information only about the first four and last four **target**
sums. View the high end reflected, with both coordinates sent to
`n−1−x`, hence sums sent to `2n−2−d`. In this frame the high letters
are the reversed, negated low-to-high word.

Both ends begin at 3 or 4 and letters drop by at most one per step
(strictly increasing sums). Thus `n≥7`, and `n≥9` if both start
at 4. The four-letter lists at each end belong to the 42 generated
by `prefixes()` in [check.py](check.py): choose 3 or 4 first,
then each letter between the preceding one minus 1 and 4 inclusive.
`prefixes()` returns their sums, not their letters.

`select` chooses sublists `a,b` of those two sum lists, always
including both extremes. It is just a finite lookup rule: `cases()`
checks every ordered pair of lists. Unless both start at 4, one
selection is a singleton and the other uses at most the first four;
otherwise even the full lists are disjoint **in rank**. The selections
therefore name distinct cells, even at `n=7`. Up to reflection this
leaves 35 pairs. Section 2 restores the three units in every case,
finishing the induction. The proof does not require that every abstract
pair of prefixes occur, or even that the rest of the word be bounded
for the restoration itself.

## 2. A three-unit transfer from any solution

For **each** pair `a,b` printed by `python3 check.py --cases` (one
hex digit per sum, `a` as a digit means 10), put `a'` equal to `a`
with its first entry reduced by 3; similarly `b'`. On any permutation
board, select disjoint cells of sums `a'` at the low end and `b'`
in the reflected frame at the high end. **Claim:** we can replace
these sums by `a,b` while retaining all other sums. Other cells can
have arbitrary sums, even repeats; select by cell identity in that
case. The solver for the binary theorem uses unique sums as IDs.

### State and invariant

Delete the selected cells. We can move the remaining core outside
the board temporarily. Record four sets of **blocked** sites, each
differing from `N={x<0}` at finitely many integers:

| | row | column | local coordinate of physical site `x` |
|---|---|---|---|
| low | A | B | `x` |
| high | C | D | `n−1−x` |

At **every integer**, the low block indicator, high block indicator
and core incidence indicator sum to 1, separately for rows and columns.
The core still uses distinct rows and columns. This handles overlap of
the two boundary regions without needing a large-board assumption.

Initially each set is `N` plus the corresponding coordinates of
the deleted cells. `placements` enumerates all possible pairs of row
and column sets by trying each nonnegative decomposition of each
sum and rejecting repeated rows or columns. So `start(a) × start(b)`
includes every actual root. At a goal the sets come instead from
`placements(a) × placements(b)`. By the invariant all reservations
fit on the board, do not overlap, and fill exactly the unused lines.
Taking the product may include impossible roots or goals, harmless
because a real core witnesses every state used in a real execution.

### The only move

Choose an integer `k`. Draw each core cell as `r → c+k`.
In the low frame translate `B` by `k`, in the high frame translate
`D` by `−k`. At each boundary the shifted column block minus the
row block gives the sources; the reverse difference gives the sinks.
Keep a tag (0 low, 1 high). This follows by subtracting the two
indicator sums above: the sum of the two local differences is
outdegree minus indegree. Coincident opposite ports give an empty
path (both incidences blocked). All others pair by directed paths,
since both degrees are at most one. Cycles can be ignored.

Choose a paired source and sink. Reverse their whole path, i.e.
replace `(r,c)` by `(c+k,r−k)` along it. At each tagged endpoint
swap row and shifted-column block membership for that boundary.
This preserves the invariant: internal vertices retain both
incidences; at the source a row becomes a shifted column, at the
sink vice versa. For an empty path the tags swap responsibility for
the two blocks, with no change of cells.

Finally translate **all** rows by `−z` and columns by `z`, where
`z = sink tag − source tag`. This recenters the low row block, which
gained `z` sites net. Translate the blocks accordingly, with opposite
signs in the reflected frame. Every cell sum is unchanged. This is
`turn` in the checker, `reverse_path` on an actual board. Stored
sets are exceptions (symmetric difference with `N`), so translating
also toggles the integer interval between the old and new origins.

### Finite argument

Goals have depth zero. Each hint supplies a state and a shift. For
**every permutation** pairing its sources to its sinks the checker
requires **some single paired path** giving a previously won state.
It assigns depth one plus the maximum over pairings of the minimum
available successor depth. Thus any real core can descend to a goal;
the hints never assume a convenient pairing. Finally every root is
looked up. No search bound is assumed complete.

The 35 cases have **9,849 roots** counted per case, 235,615 nonterminal
hints, and maximum root depth 66. At most four paths per move, shifts
from −3 to 3. The most expensive case is `468 467` (2,050 roots).
The first four sums at each end there can be `4678`: use the first,
second and fourth at one end, the first three at the other.

The C++ search is **not trusted**. It works in coordinates centered
after the reserved stones and searches pairs of partition diagrams.
For speed it finds a rectangle of winning source/sink pairs whose
height plus width exceeds the number of paths; every pairing hits
the rectangle. It emits hints in dependency order. The Python checker
decodes each mask by shifting back by the number reserved at that end,
then uses only sets, actual placements and permutations. It needs
neither the partition enumeration nor the rectangle argument.

### Small example

Take `4 3 2 1 0 −1 −2 −3 −4`, sums `4..12`. Both end lists start
`4567`, so use `457` and `456`. A solution after moving the extremes
apart is, in increasing sum order,

```
(0,1) (1,4) (4,2) (7,0) (3,5) (6,3) (2,8) (5,6) (8,7)
```

Remove low sums `1,5,7` and physical high sums `15,11,10`. Starting
with the three remaining cells, one replay uses shifts
`0,0,1,0,−2,3,3,2`. The final low reservations are rows `1,2,3`,
columns `1,3,6`; the reflected high reservations are rows `0,3,4`,
columns `1,3,4`. Filling gives the zero-based permutation
`8 6 3 1 7 5 0 2 4`.

## 3. Recheck and frontier

From this directory, Python 3.10+ without `-O` and g++:

```sh
g++ -std=c++17 -O3 -Wall -Wextra search.cpp -o /tmp/xray-both
python3 check.py --cases | /tmp/xray-both > /tmp/both.txt
python3 check.py < /tmp/both.txt
python3 solve.py < /tmp/both.txt
```

About two minutes here. The first three commands are the finite
proof. [solve.py](solve.py) rechecks the hints and constructs witnesses
for all 749,586 valid bounded words of lengths 1–15, checking the
core margins in flight as well as the final sums and both axes.
Optional cross-check of the 235,615 moves against
[the earlier convention](../minima/cuts.py) (needs `python-sat`):
`python3 compare.py < /tmp/both.txt`. With four paths the old routine
also permits two simultaneous reversals, so we check inclusion there.

**Extra HIT at 5.** The same transfer works for `56789ab 5` (1,686
roots, 4,949 hints, depth ≤16). Hence a valid word starting
`5 4 3 2 1 0 −1`, ending `−5`, otherwise bounded by 4 and with
minimum internal slack ≥3 is solved: move three units, apply the
theorem, restore. Recheck after compilation:

```sh
echo '56789ab 5' | /tmp/xray-both | python3 -c 'from check import *; next(sys.stdin); check(tuple(range(5,12)), (5,), list(sys.stdin))'
```

**Limit of this search, not a counterexample.** `echo '56789a 5' |
/tmp/xray-both` instead reports `not certified`. This search caps
local diagram sizes at the final weights, uses one path at a time
and at most four ports of each kind. More generally one could change
which sums are lowered, not just which ones are reserved. For instance
`56789a` can be lowered to `35789a` without a collision. Such a change
needs a fresh check of the roots and of validity, not just a successful
test of the original three-unit move.
