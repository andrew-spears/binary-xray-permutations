# HIT — three units: two possible obstructions, one path-only trap

**Proved, all sizes.** The [count polygons](../runrule/COUNT3_REPORT.md)
hold through slack 4, even for formal words. At 3, the six proposed
generators give an **integer** decomposition. For a minimum cut of height
3 with the lowered children solved, the only possible failures are
`AD / AD` and `CE / CE` in the notation below. This is an exact reduction,
not a proof that neither occurs.

**Finite check.** Neither pair can obstruct gluing when at least one
side has length 2–14. The other side has **no** size or height bound.
Thus in a least binary counterexample every cut at height 3 must have
**each** side of size 1 or ≥15 (uses enumeration; not an all-size proof
of the three-unit step).

**NOTHING for a universal path-only repair.** At size 15 there is a
binary `CE` trap even allowing all shifted paths and transposes. Two
copies give incompatible orbits at a minimum cut. An ordinary cycle
reversal fixes the example. This is not a counterexample to existence.

## 1. A triangle trick

Zero-based. After m cells with prescribed sums `s_i = 2i+e_i` in distinct
nonnegative rows R and columns C, slack is `sum(e_i)`. Write `λ|μ` for
the row and column diagrams: the rows in decreasing order are
`m-1-i+λ_i`, similarly columns. Trailing zeros understood. The diagram
sizes sum to the slack. E.g. `21|` replaces row m−2 by m+1, leaving
columns `0..m−1`. See [Notes §§2–4](../../docs/notes.md). Count labelled
placements **per ordered state**; `λ|μ` and `μ|λ` have equal counts, not
to be added. Impossible diagrams have count zero.

For small m we can pad on the low side before doing any calculation:
prepend zero letters, i.e. forced cells `(0,0),(1,1),...`, translating the
original board up by the padding in both coordinates. This preserves every
diagram count and lets us assume m exceeds the slack.

Draw the arcs `r → c+k`. A whole directed path from a source u to a sink
v can be reversed when `u-k,v ≥ 0` and the internal vertices permit it
(automatic: they are both tails and heads). Replace cells along it by
`(c+k,r-k)`. This preserves sums, reversing the ownership of u,v between
R and C+k and changing nothing else in the margins. **Keep fixed the
multiset union of R and C+k**, so that only the singly covered vertices
can change sides.

* For k=1 and `|R minus (C+1)|=2` there are four singles. Vertex 0 is
  a forced source. Of the other three, one is a source and two are sinks.
  There are three states. Reverse the unique path **not** incident to 0.
  It moves to a different state and is its own inverse.
* For k=0 with four singles there are three unordered splits into pairs.
  Reverse the path through the least single. Again an involution changing
  the split, since exactly one of two paths reverses. Each split counts
  twice the per-state number by transposition.

Thus each count is at most the sum of the other two. In the k=1 case
the total is even, and the three counts are a sum of copies of
`(1,1,0),(1,0,1),(0,1,1)` by counting pairs. The same argument applies
inside any family closed under the specified paths and transposition.
For general k>0, with 0 through k−1 forced sources and just one further
source, the same reversal pairs up the k+2 choices.

Here is the entire table needed; row/column swaps are suppressed.
Each line is one triangle. To verify a k=1 row, use the displayed
orientations: the three multiset unions agree.

```
slack k   states
  2   1   |11     1|1     2|
  3   1   |21     1|2     3|
  3   1   |111    11|1    21|
  4   1   |31     1|3     4|
  4   1   |1111   111|1   211|
  4   1   |211    11|2    31|
  4   1   |22     2|2     3|1
  4   1   1|111   11|11   22|
  4   0   21|1    22|     2|11
```

The old polygon claim is about **all ways to add one box** to a diagram
pair. For slack 1 and for adding to `1|1`, terms occur in equal pairs.
For a single row or column with the other diagram empty we have a
triangle above. For `21|`, `2|1`, `11|1` respectively combine the last
triangle with the third, fourth, fifth slack-4 triangle respectively,
eliminating the common term: if `x,y,z` and `z,u,v` are triangles then
`x ≤ y+z ≤ y+u+v`, and similarly on the other sides. This exhausts
slacks 1–4 up to swap. At 5 the previously recorded `1 1 2 1` example
fails. No use here of bounded length, distinctness or intermediate slack.

## 2. Exact obstruction at three

Call the five states up to swap

```
A = 3|     B = 21|     C = 111|     D = 2|1     E = 11|1.
```

Thus `ABD` and `BCE` are triangles. Match each pair using B in the
first triangle with one using B in the second (equal number by
transposition). The other pairs stand alone. This decomposes the count
vector into indicator vectors of

```
AD   CE   ABC   ABE   BCD   BDE.
```

These rays occur up to scaling for formal words, respectively `3`, `3 1 −1`, `2 0 1`,
`1 2`, `1 2 0`, `2 1` (letters, not sums; see the old count report).
For supports alone it suffices that neither triangle can have exactly
one live vertex.

Read the right child backwards with signs negated. Its diagrams must
be conjugated before comparison with the left: reversing and taking the
complement of occupied lines interchanges beads and holes, i.e. flips
the diagram across its diagonal. This swaps A with C and D with E,
fixing B. A common state suffices: transpose one side if needed, rotate
the right placement by 180° on the full board, and join. Equivalently
use the mirror and cut identities of Notes §§3–4. Matching diagrams
also ensure both placements fit on the board.

Two **nonempty** supports fail to match exactly when both are AD or
both CE. Indeed if both contain B we're done; otherwise the one without
B contains AD or CE, forcing the other to avoid its mirror, which leaves
only that same pair by the triangle rules. Then the first cannot contain
anything else either.

### Why both sides are nonempty: any number of units

Let j be the minimum internal slack. Lower the first sum by j and raise
the last by j. All internal slacks drop by j, so we split at a minimum
into two valid shorter words. Assume they have witnesses, as they must
in a least counterexample. On **each** local board (right one mirrored)
we need to raise just the first sum by j. For j=0 join directly.

For j>0 use `r → c+j` on a full child permutation. If the marked edge
is on a cycle, reverse the cycle and transpose the board: its row drops
by j. Repeat until it lies on a path. Write the mark as `(r,c)` and let
t be the terminal vertex, in `[m,m+j−1]` and in `C+j`. Remove the mark
and reverse the rest of the path after it, from c+j to t. Add the
**undirected** edge `{r,c+j}`. Counting both incidences of a loop, the
final degrees are two on `0..m−1`, except that t−j has lost one
incidence and t has gained one outside. Indeed reversing the tail
replaces row c+j by t and column t−j by c, with cancellation for an
empty tail. Orient the unique open component end to end, other cycles
cyclically. This yields a partial placement whose one changed line
is `t−j → t` (a hook). All sums except the mark are unchanged.

This gives another proof of the [two-unit reduction](https://github.com/andrew-spears/binary-xray-permutations/pull/34):
at 1 there's one state up to swap; at 2 both sides have at least two
of three. At 3 it supplies a seed A, B or C. Close each seed under
transposition and path reversals; the same two-obstruction test applies
to the orbits. Enlarge the orbits by cycles if desired. Failure for
orbits is **not** failure for unrestricted supports.

Distinctness matters. Start from a child with sums `0,3,3,7,7`
(permutation `0,2,1,4,3`) and a singleton. Restoring three across
the cut gives `3,3,3,7,7,7` on six vertices, impossible since
rows 0 and 4 both require column 3. So the two-unit theorem's full
generality, allowing arbitrary repeated sums, is false at three.

## 3. Finite check and obstruction to the path-only proof

For a side of length m>1 at a minimum cut j=3, every sum is at least
3 and at most 2m−2 (its last letter is nonpositive). Distinctness
and total `m(m−1)+3` then imply m≥6 by summing the m smallest options.
It suffices to test A and C since B is already outside both exceptional
pairs and any trapped D or E would force A or C respectively.

**Tested, m=6…14:** every A and C placement with distinct sums in
`[3,2m−2]`, even without checking earlier heights. In each case
transposition and shifted **paths alone** escape its exceptional pair.
That is 353,340,508 boards. This check with the preceding all-size
argument yields the finite-side restriction at the top.

`search.cpp` fills the specified rows with all permutations of the
columns, pruning only on sum range and repetitions. It tries these
two-move rounds (coordinates relative to m; transpose between moves):

```
        shift  start  required sink    shift  start  required sink
A→D→A     +1    +2          0           +2     +1        +2
C→E→C     −1    −1         −3           −2     −3        −2
```

The sink is required **to stay trapped**. In the A row a different
sink gives B on step one, C or E on step two. In the C row use the
path ending at the listed sink: if it starts elsewhere that gives B
on step one, A or D on step two. These follow by exchanging endpoints
in the margins. In particular the negative-shift code need not reverse
an illegal path ending below 0. Survivors (return to start or 100
rounds) go to a separate BFS in Python, including shift zero. The
first 18 A and 24 C survivors are at m=11. At m=14 there are 5,808
and 1,533 respectively. All 8,389 survivors across all sizes escape.

**Exact path-only counterexample, m=15.** Use sums
`S = 4 6 7 8 11 12 13 14 15 16 17 20 21 22 27`. Take `S` followed by
`58−reverse(S)` on 30 vertices. The minimum cut at 15 has height 3.
On each side the above lift from the permutation

```
1 5 13 9 3 12 2 7 8 4 11 0 10 14 6
```

with the first stone marked gives, with one choice of orientation, C
with columns in increasing used-row order

```
11 5 13 9 0 3 1 7 8 4 12 10 14 6 2.
```

The full path/transposition orbit has 24 C and 24 E, so the two
copies cannot match. `orbits.py` checks all integer shifts (outside
±18 a reversed cell must have a negative coordinate). At a reachable
E, reversing the ordinary cycle on `{0,3,4,9,10,11,12}` and resuming
paths gives D, matching E across the cut.

**Next question:** can both bad orbits persist under *all* cycle
reversals, including independent reorientation of ordinary cycles?
The path pairing proof does not distinguish repeated sums. A proof
must use the binary hypothesis or a substitute somewhere.

### Recheck from repo root

```
cd agents/threecut
python3 triangles.py
python3 orbits.py
g++ -O3 -std=c++17 search.cpp -o /tmp/threecut && /tmp/threecut | python3 orbits.py --pipe
```

First two: table, disjoint supports, size-11 deterministic cycle,
repeated-sum obstruction and size-15 path trap. Last: finite sweep,
about a minute here. The all-size arguments above do not depend on
the programs.

**Related work.** [Jones](https://github.com/JD-Jones-ASES/x-ray-lean/blob/main/PROOF.md)
uses shifted paths for a two-end extension. [Uthkarsha's December
abstract](https://zenodo.org/records/25054975) reports inward transfer
across cuts of excess zero or one; files restricted when checked.
Possible overlap with the first two units; no priority claim.
