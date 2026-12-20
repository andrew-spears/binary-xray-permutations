# HIT — a large letter within six positions of each end

**Computer-assisted theorem, all lengths.** If a shortest counterexample
exists then one of its first six letters is at least 5 **and** one of
its last six is at most −5. In fact if the first five are at most 4,
they must be `4 3 2 4 4`; use reversed negatives at the other end.
No upper bound on the middle heights or on the far end.

This is a restriction on a **globally shortest** counterexample, not
an existence theorem for all words bounded above by 4. The replacement
can create letters larger than 4. The unrestricted conjecture is open.

## 1. Change the beginning, leave the rest unspecified

Index from zero. Letter `e_i` requests the cell sum `2i+e_i`. Validity:
letters drop by at most one at each step, running totals (slacks) are
nonnegative, final total zero. We use the [two-unit theorem](../lift/REPORT.md):
if all shorter valid words are solvable, a valid word of this size with
any internal slack ≤2 is solvable. In particular this holds if the
first letter is 0, 1 or 2.

The idea is to **redistribute the slack within an initial segment**.
The [two-ended argument](../bothends/REPORT.md) used both ends to
restore three units. Here the new beginning has the same length and
total as the old one. This means we can solve a local problem without
knowing anything about the rest of the word, even its length. Unlike
asking for a universal state, the new starting configuration may depend
on the entire short segment. And we may have to change the suffix
*placement* even though we keep the suffix *sums*.

Example: replace `3 3 3 3` by `0 5 4 3`, i.e. sums `3 5 7 9` by
`0 7 8 9`. The next letter, if present, is at least 2, so the new
word is valid too. Its zero forces the corner, leaving a smaller board.
Delete the four new cells from a solution. There are 125 possible
ordered pairs of sets of missing rows and columns; only 53 directly
fit the old sums. For instance rows `0 4 6 7` and columns `0 1 2 4`
fit the new sums but cannot even make 3. Nevertheless at most five
path switches on the suffix suffice for every one of the 125 pairs.

**Substitution lemma (finite list).** For each line `w : v` of
[rules.txt](rules.txt), on *any* permutation board on which we can
identify cells of the sums of `v`, we can replace those sums by the
sums of `w` preserving all others. We identify cells by position, not
sum, so the other sums may even repeat. Each `v` starts at most at 2.

## 2. Proof of the lemma

Use the [switch and recenter operation](../bothends/REPORT.md#the-only-move)
on the remaining core, with the high end empty. Here are the details
needed to check this special case. The board has size N. For each axis,
the core occupies the complement in the integers of two **disjoint**
blocked sets: all integers ≥N, and a low set differing finitely from
the negative integers. Initially the low sets are the negative integers
plus the deleted rows and columns. At the goal they must be those for
some filling by `w`. Core cells may temporarily have negative coordinates.

For shift k draw arcs `r → c+k` on the integers. Translate the column
blocks by k. At each end separately, a column-only block gives a source,
a row-only block a sink. An opposite pair at the same site is matched
by the empty path. Otherwise these really are the starts and ends of
the core paths: subtract the two blocked indicators to get outdegree
minus indegree, and both degrees are ≤1.

Reverse one paired path, changing each cell on it to `(c+k,r−k)`.
At each tagged endpoint interchange the two block memberships at
its end; this accounts for the changed incidences even for an empty
path. Undo the coordinate shift of columns. Finally translate rows
by `−z`, columns by `z`, blocks included, where z is the sink's end
minus the source's end (low 0, high 1). Both steps preserve sums.
We only use results with the high blocks again exactly `[N,∞)`.
The operation is independent of N in low coordinates and reflected
high coordinates `N−1−x`. In particular a low-to-low switch always
leaves the high end alone; at k=1 a path ending at the sole high sink
also works since the recentering restores the high blocks.

`verify.py` computes all possible low block pairs for each list by
adding one cell at a time, trying every nonnegative decomposition of
its sum compatible with the used lines. Keeping one witness per pair
is exact: further extensions depend only on the two sets. For each
root (pair for `v`), prove it winning by descending integer depth:

* A pair for `w` wins immediately by filling. The disjointness invariant
  guarantees the fill is on the board.
* Otherwise take a suggested shift. For **every bijection** between
  the two port lists require some paired path whose result has smaller
  depth and is proved winning. This includes the actual pairing.

The suggestions in `pack.py` are untrusted. They use the fact that
a rectangle of winning pairs with height plus width greater than the
number of paths hits every bijection. The verifier needs neither this
optimization nor any completeness of the search. It uses absolute sets
and `bothends/check.py`, comparing moves to `minima/cuts.py` as well.

## 3. Coverage

Suppose a shortest counterexample starts with six letters at most 4.
We can assume length ≥7: starting at least at 3 and ending at most
at −3 already requires that many letters. Grow an initial segment
`w` beginning at 3 or 4, always respecting the drop rule.

* Negative slack is impossible; slack 1 or 2 contradicts minimality.
  At zero the word must end or have a tight cut. Check the possible
  terminal words directly (only the descending centers of sizes 7 and 9).
* At a rule `w : v`, every next letter ≥`last(v)−1` permits substitution.
  The checker verifies equal lengths and totals, drop rules and prefix
  inequalities. Thus `v` followed by that suffix is valid and solvable
  by the two-unit theorem, so the lemma solves the original. Recurse
  only on the remaining next letters.
* Without a rule at positive slack ≥3, try every allowed next letter
  up to 4. This requires the assumed bound **only** at positions 1–6:
  `cover` asserts that such a node always has length <6. At length 5
  the only one is `4 3 2 4 4`.

The tree exhausts all cases. Reflecting both axes and reversing the
order of the sums negates and reverses the letters, proving the other
end. The argument does not bound the gap between the two large letters.

## Recheck and next question

Run `python3 agents/depth/verify.py` from the root (no `-O`; about
35 seconds here, same Python environment as `agents/minima`, including
`python-sat`). 134 tree nodes, 97 rules of lengths 4–12, 50,204 roots
summed over rules, 21,752 nonterminal hints checked, maximum root depth
12. As an extra test, every root is replayed with a concrete suffix:
take the smallest board containing the deleted lines, zip the remaining
lines in increasing or opposite orders, run the strategy, and verify
both permutations and all sums by cell identity. The all-size proof
uses all abstract pairings, **not** this sample of concrete suffixes.

To search another prefix `w`, call `pack.replacement(w, last)` with
the desired upper bound on the replacement's last letter. It tries
the smallest possible last letter first, then the penultimate, etc.
`None` only means this sufficient test did not find a rule. Search
limits: shifts −3…3, up to four paths, and total slack <24.

The recurring successful shape after a small first letter is a run
of consecutive sums. A possible unbounded approach: characterize
when a nearly consecutive replacement works from the gaps of `w`.
Long consecutive runs in `w` itself can force one to read further:
`3 2 1 0` can be changed to `0 3 2 1` before a 0 but not before a
−1 (collision). The tree handles this by extending the run until
there is a gap or the slack runs out.
