# A3 — In an edge list with no nested pair and no repeated edge, a vertex with two ends in the same list has a trail to every larger vertex

**Status: proved, all sizes** (full proof below). It answers the question yes: every block with no nested
pair has edge-distinct trails from −1 and from 0 to y+1. The level version x ⇒ y+1 holds too. The bound on
the sums is not needed in either.

**Scope.** This is about single solutions with no nested pair. It proves (M) only in those fibres that
contain such a solution. It does not prove (M) or the conjecture.

## Statement

Vertices are 0..m−1. An edge {a ≤ b} offers the arcs a → b+1 (**up**) and b → a+1 (**down**), so arcs
go between the points 0..m. A trail uses each edge at most once.

Let E be a list of K edges with no nested pair and no repeated edge. Sort it as e_i = {a_i ≤ b_i} with
a_1 ≤ a_2 ≤ … and b_1 ≤ b_2 ≤ …. The a's are the *lower list*, the b's the *upper list*. (For such a list
"no repeated edge" and "distinct sums" say the same.) Assume every vertex has degree at least 2, except
that 0 and m−1 may have degree 1.

> **Theorem.** If s has two ends in the same list, there is a trail s ⇒ t for every t with s < t ≤ m.
>
> **Reflected form.** If t−1 has two ends in the same list, there is a trail s ⇒ t for every s with 0 ≤ s < t.

A vertex of degree 3 or more always has two ends in the same list.

- **Blocks.** Shift by 1. Vertex −1 is the lowest and has degree 1, which is allowed. y has degree 3.
  The reflected form with t = y+1 gives the trails from −1 and from 0. ∎
- **Levels.** x has degree 3, so the theorem gives x ⇒ y+1 whenever x < y, without the guards. ∎

The reflected form follows from the theorem. Replace each vertex v by m−1−v and each point u by m−u. This
turns the arc a → b+1 into an arc m−1−b → m−a of the reflected edge, so it reverses trails. It swaps the two lists and
keeps the hypotheses, and the source becomes m−t, the image of the vertex t−1.

## Proof

**Idea.** Grow a tree of reached points, going through the edges in order. When both ends of an edge are
already reached, both of its arcs may be used. Vertices that one of the lists skips are crossed by a
fixed detour. The order of growth then shows that no path in the tree uses an edge both ways.

**1. Steps.** Call an inner vertex (not 0 or m−1) *one-sided* if all its ends are in one list. It has at least two
ends, so two consecutive edges e_j, e_{j+1} meet it in that list. Fix one such pair for each one-sided
vertex. For s fix a given pair in the same way, one-sided or not. Define the *step* u ⇒ u+1 for these u:

- *Pair in the lower list.* The partners satisfy b_j < b_{j+1}, as no edge is repeated. Go up from u to
  b_j+1 by e_j. Then do the steps of b_j+1, …, b_{j+1}−1 in turn. This reaches b_{j+1}. Go down to u+1 by e_{j+1}.
- *Pair in the upper list.* Now a_j < a_{j+1}. Go down from u to a_j+1 by e_j, do the steps of
  a_j+1, …, a_{j+1}−1, and go up from a_{j+1} to u+1 by e_{j+1}.

In the first case the vertices in between lie strictly between consecutive entries of the upper list. So
they are inner and have no upper end: they are one-sided with pairs in the lower list, and they are larger
than u. In the second case they are one-sided with pairs in the upper list, and smaller than u. So the
recursion ends and steps are defined. (If b_j+1 = b_{j+1} there is nothing in between.)

Each arc in a step is the *opening* arc of some u (it leaves u) or its *closing* arc (it enters u+1), and
u is visited before the closing arc is used.

**2. Steps use each edge in one direction only.** In a lower pair the first edge goes up and the second
down. In an upper pair the first goes down and the second up. Each vertex has one pair, so an edge e_i
that is not a loop lies in at most two pairs, one at a_i and one at b_i. They are not both (i,i+1), since
then e_i = e_{i+1}; likewise not both (i−1,i). So e_i is first in one and second in the other. First at
a_i and second at b_i both mean up; second at a_i and first at b_i both mean down. A loop has only one arc.

**3. Growing the tree.** The root s is reached. *Adding* an arc from a reached point means: if its head is
new, the head becomes reached with this arc as its parent arc; otherwise nothing happens. Adding a step means
adding its arcs in order. Let j, j+1 be the pair of s. First add the step of s. Then for i = j+1, …, K:

- (a) if i > j+1, add the steps of a_{i−1}+1, …, a_i−1 and of b_{i−1}+1, …, b_i−1;
- (b) add the up arc and the down arc of e_i. Call these *main* arcs.

**After round i, all of a_i, a_i+1, b_i, b_i+1 are reached, and a_i and b_i were reached before (b).**

- *i = j+1.* If the pair of s is lower, then a_i = s, and the step of s has reached b_i and s+1. If it
  is upper, then b_i = s, and the step has reached a_i and s+1. Then (b) adds the rest.
- *i > j+1.* The vertices strictly between a_{i−1} and a_i are not in the lower list, so they are inner
  and one-sided. Since a_{i−1} and a_{i−1}+1 are reached, the steps in (a) lead to a_i. The same holds for
  b_i. Then (b) adds the rest.

Last, (c): add the steps of a_K+1, …, m−2. These vertices are above the whole lower list, so they are one-sided.

**4. Every t with s < t ≤ m is reached.** The vertex m−1 has an end, and the partner of a lower end
there would be m−1 as well. So b_K = m−1, and t = m is reached in round K. Let t ≤ m−1, so s ≤ t−1 < m−1.

- *Pair of s lower.* Here s = a_{j+1}. Either t−1 = a_i for some i ≥ j+1, or t−1 lies strictly between two such
  consecutive entries, or t−1 > a_K. So t is reached in (b), (a) or (c).
- *Pair of s upper.* Here s = b_{j+1} and b_K = m−1. Either t−1 = b_i for some i ≥ j+1, or it lies strictly
  between two such entries. So t is reached in (b) or (a).

**5. No tree path uses an edge twice.** Points along a tree path are distinct and appear in the order in
which they were reached. So no arc repeats. Suppose both arcs of e = {a,b}, a < b, lie on one path. Then one of
these holds:

- (A) a → b+1 comes first, later b → a+1; so b+1 was reached before b;
- (B) b → a+1 comes first, later a → b+1; so a+1 was reached before a.

(If a+1 = b, the down arc b → b never enters the tree, so there is nothing to show.)

*Both main.* Both were added in (b) of the same round, and a and b were reached before it. So b was reached
before b+1 and a before a+1. Neither (A) nor (B) is possible.

*Both from steps.* Excluded by part 2.

*One main, one from the step of u.* Here u is a or b. Write w for the other end. The arcs are
u → w+1 and w → u+1, one main and one from the step.

- *The step has the opening arc u → w+1, and w → u+1 is main.* If the main arc was added after the step
  arc, then the step of u had been completed, because (b) never interrupts a step. So u+1 was already
  reached and the main arc did not enter the tree. If it was added before, the path goes … w → u+1 … u → w+1,
  so u+1 was reached before u. But a and b, hence u, were reached before the main arc was added. Contradiction.
- *The step has the closing arc w → u+1, and u → w+1 is main.* On the path, if w → u+1 comes first, then
  u+1 was reached before u; but the step visits u before its closing arc. If u → w+1 comes first,
  then w+1 was reached before w; but w was reached before the main arc was added. Contradiction.

So every tree path is a trail. With part 4 this proves the theorem. ∎

## Checked as a hostile reader

- *Loops.* A loop at v gives the single arc v → v+1, and it cannot repeat on a path. A loop can be in the pair
  of s, or be the second edge of an upper pair of s. One-sided vertices have no loop.
- *Edges {a,a+1}.* The down arc a+1 → a+1 never enters the tree, since its head is its tail.
- *Vertex −1.* It is never strictly between entries of a list, so its degree 1 does no harm.
- *Top vertex.* No arc leaves m. m−1 gets no step unless it is s itself, and then its pair is given.
- *Cap, parity, tight cuts.* Not used.

## Why each hypothesis is there

| dropped | example | missing |
|---|---|---|
| no nested pair | n=6, y=4: `0,1 −1,3 1,2 0,4 2,4 3,5 4,5` | −1 ⇒ 5 |
| no repeated edge | n=7, y=5: `−1,1 0,2 0,2 1,4 3,5 3,5 4,6 5,6` | −1 ⇒ 6 |
| inner degrees ≥ 2 | vertices 0..3: `0,1 0,3 2,3` | 0 ⇒ 1 |
| two ends in one list | vertices 0..2: `0,1 0,2 1,2` | 1 ⇒ 2 |

## The example of PROOFS.md §3

n=12, y=9: `−1,1 0,2 0,4 1,5 2,6 3,8 3,9 4,9 5,9 6,10 7,10 7,11 8,11`. The construction gives, from −1,

−1 –{−1,1}→ 2 –{2,6}→ 7 –{7,10}→ 11 –{7,11}→ 8 –{3,8}→ 4 –{4,9}→ 10.

The middle part 7 → 11 → 8 is a step. 7 is skipped by the upper list, and its partners 10, 11 are neighbours,
so one goes up by one of its edges and comes back by the other, one place higher. This is why the longer trail exists.
From 0: 0 –{0,4}→ 5 –{5,9}→ 10.

## What was tested

The script runs the construction literally. Each claim of parts 1–3 is an assert, and a separate checker tests every trail.

- All lists with degrees 2–3 and m ≤ 8, 2–4 and m ≤ 6, 2–5 and m ≤ 5, and with end vertices of degree 1 for m ≤ 7:
  every s with two ends in one list, every such pair, every t > s. About 206,000 trails.
- All non-nested blocks with n ≤ 12, cap not assumed (52,564): both trails. For n ≤ 7 an independent search agrees that they exist.
- All levels with m ≤ 10, guards not assumed (11,483 lists).
- Before the proof, a separate C++ depth-first search (not kept) found no missing trail on the blocks with n ≤ 12 and levels
  with m ≤ 11, both without the cap.
- Random: 400 blocks with n up to 298, and 400 lists with mixed degrees, m ≤ 60.

```
python3 agents/round3-a/replay.py      # about 10 s, plain Python
```

## What remains

- **The weakest point for the main goal** is the restriction to no nesting. The proof uses it in every part: a vertex
  skipped by one list must have all its ends in the other, consecutive, with only skipped vertices between the partners.
- Flipping the trail need not give a solution without nested pairs, and the next fibre need not contain one. So
  this cannot be repeated level after level.
- I did not try to extend the steps to maximizers with nested pairs. Some of those do lack a trail (the first row
  of the table is one), so such an extension must choose the maximizer.

## Checked by Claude (main session), 2027-01-01

Read the proof step by step, including part 5: no gap found. `independent.py` enumerates the lists satisfying the
hypotheses with m−1 to m+2 edges for m ≤ 6, and with 6 to 8 edges for m = 7, and searches trails by brute force: 123,094 required trails, none
missing. `replay.py` rerun: passes.
