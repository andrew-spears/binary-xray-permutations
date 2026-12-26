# B — A split start whose cut is within 14 of an end always moves out one level

**Status.**
- *Proved, all sizes:* a qualifying start moves out one level, from (x,y)
  to (x−1,y+1), whenever a smaller "block" cut from it is **two-sided**
  (defined below). At x=1 or y=m−2 this reaches terminal.
- *Proved with an exhaustive computer check of blocks up to size 14:* the
  claim in the title, for every m. A cut k qualifies if k ≤ 15 or m−k ≤ 14.
- *Tested, not proved:* every block is two-sided. This would give one
  level for **every** anchored or split start.
- *Not covered:* what happens after that level. The landing state need not
  qualify, so for 2 ≤ x, y ≤ m−3 this does not give terminal.

All of this concerns the local radius-one rule, not the original conjecture.

## Trails

An edge {a,b} gives the arcs `a → b+1` and `b → a+1`. A *trail* uses each
edge at most once. *Flipping* it replaces {a,b} by {a−1,b+1} for each arc
`a → b+1` used. Sums stay fixed and each sorted endpoint moves by at most
one. (For b=a−1 the edge is unchanged; for a=b it becomes {a−1,a+1}.) At an
inner vertex v of the trail, the arriving edge loses v−1 and gains v, and
the leaving edge loses v and gains v−1. So a closed trail keeps all degrees,
and a trail from s to t only removes s, t−1 and adds s−1, t.

No arc enters 0 and none leaves m. **Hence for x ≥ 1, y ≤ m−2, flipping any
trail x ⇒ y+1 is a legal step to (x−1,y+1)**: it never visits 0 or m, so
coordinates stay in [0,m−1], and the guards only get looser.

At x=0 such a trail always exists. Orient the edges as in the earlier report
(tails [0..m−1]+x, other ends [0..m−1]+y). The arcs split into closed trails
and two trails from the sources 0,x to the sinks y+1,m; here both sources
are 0. Flipping the trail to y+1 lands at x=−1. Reflect for y=m−1.

## Blocks

A **block** (n,y), 0 ≤ y ≤ n−2, has vertices −1..n−1. Vertex −1 has degree 1,
y has degree 3, the others 2. Its n+1 sums are distinct and at most n−1+y.
Say a state *has side 1* if there is a trail −1 ⇒ y+1, and *side 2* if there
is a trail 0 ⇒ y+1.

*Every state has a side.* Walk from −1 until stuck; −1 and y are the only odd
vertices, so this ends at y. Orient the remaining cycles. Now −1..n−1 are
tails once each, and arc heads are 1..n once each plus one extra y+1. So the
arcs split into closed trails and two trails from −1, 0 to y+1, n.

A block component (radius-one steps keeping the block's degrees) is
**two-sided** if side 1 occurs at some state of it and side 2 at some state.

## Theorem (all sizes)

Take a qualifying start with x ≥ 1, y ≤ m−2.

**Anchored, edge {0,x}.** Delete it and subtract 1 from all coordinates. This
is a block with n=m−1 and extra y−1 ≤ n−2: vertex 0 had degree 2 and x had
degree 3, and each lost one. If its component contains a state with side 2,
the start moves out one level.

*Proof.* Move the block to that state with the anchor fixed; the pair (x,y)
and the sums do not change, so these are legal steps. Side 2 is now a trail
1 ⇒ y+1 avoiding the anchor. Put the anchor's arc `x → 1` in front and flip.
(For x=1 that arc is a loop 1 → 1 and can be dropped.) ∎ Reflect for {y,m−1}.

**Split at k.** *First, x+2 ≤ k ≤ y.* If k ≤ x+1 the first k margins total
k(k−1), but the first k sums are distinct and ≥ x ≥ max(1,k−1), so they total
at least k(k−1)/2 + k·max(1,k−1) > k(k−1). Reflect for k ≤ y.

Tightness forces the first k edges to use exactly the k smallest tails and
other ends: [0..k−2]+x and [0..k−1]. The rest use [k−1..m−1] and
[k..m−1]+y. So the edges above the cut form, after subtracting k, a block
with n=m−k and extra y−k. Those below, after v → k−2−v, form a block with
n=k−1 and extra k−2−x. Both extras lie in [0,n−2]. The reflection sends
arcs to reversed arcs by w → k−1−w. Therefore:

| | side 1 | side 2 |
|---|---|---|
| below the cut | x ⇒ k | x ⇒ k−1 |
| above the cut | k−1 ⇒ y+1 | k ⇒ y+1 |

If side 1 occurs in one block's component and side 2 in the other's, the
start moves out one level.

*Proof.* Move each block separately to the required state. The trails join
at k or at k−1, and share no edge because the blocks do not. Flip. ∎

Every block has a side, so **one two-sided block is enough**. (The guards give
the sum bound: above the cut it is max T ≤ m−1+y, below it is min T ≥ x.)

**What a closed nonterminal component must look like** (x ≥ 1, y ≤ m−2). At
every anchored state the deleted-anchor block has side 1 only, throughout its
component. At every split state both blocks are one-sided, with the same side.

**A cut inside a block.** Suppose a block's first j sums are tight and
1 ≤ j ≤ y. The first j edges have tails −1..j−2 and other ends 0..j−1, so
they give trails from −1 and 0 to j−1 and j, in some order. The edges above
the cut form a block (n−j,y−j). If that one is two-sided, so is the whole
block.

## The finite check and what follows

`block all` enumerates every block state. All components are two-sided:

| n | both sides at once | one step away | two steps away |
|---|---|---|---|
| 11 | 1,509,609 | 151,699 | 77 |
| 12 | 13,562,437 | 1,141,291 | 544 |
| 13 | 129,898,194 | 9,347,021 | 3,022 |
| 14 | 1,327,044,334 | 82,534,506 | 18,506 |

(n ≤ 10 is also clean; n=2 has no states.) Hence, for **every** m:

1. A split start with x ≥ 1, y ≤ m−2 and some tight cut k with k ≤ 15 or
   m−k ≤ 14 moves out one level.
2. If also x=1 or y=m−2, it reaches terminal (one more flip).
3. An anchored start moves out one level if its deleted-anchor block has a
   tight cut j ≤ y−1 with m−1−j ≤ 14 (for the
   anchor {0,x}; reflect for the other).

**Open lemma.** Every block is two-sided, for all n. With it, every anchored
or split start moves out one level, and those with x ≤ 1 or y ≥ m−2 reach
terminal.

## Evidence for the open lemma beyond 14

Sampling only, with n from 13 up; each run looks for the missing side by random closed trails.

- 2,000,000 random block states, half with n ≤ 60 and half with n ≤ 20:
  65,932 lacked a side at first, and all but one were then resolved. For
  that one the capped search did not even find the side it must have, so it
  was skipped, not tested.
- 9,500 states annealed towards having few closed trails (n ≤ 45): 5,815
  lacked a side at first, all resolved.

Random states are easy (usually both sides at once), so this is weak
evidence. The replay script also runs the whole recipe on starts, checking
sums and margins: all 10,133 qualifying starts with 1 ≤ x, y ≤ m−2 for
m ≤ 9, then 150 random anchored starts (m ≤ 30) and 150 glued split starts
(m ≤ 43). None of the random anchored ones needed a closed trail.

## The two examples

- `start` at (3,9) is anchored. Its block has side 2 at once, and the recipe
  lands on its component's single state at (2,10). There the theorem stops:
  that state does not qualify, and the component has nothing at (1,11).
  Terminal is reached by the separate jump from (3,9). In that jump the
  anchor {0,3} moves inward to {1,2}, and the other edge at 0, {0,8},
  becomes {−1,9}. So the one-level theorem does not explain this jump.
- In all six trapped states no arc walk from 2 reaches 11, even with edges
  reused. The unreached vertices are {0,9,11}: every neighbour of 8 and of
  10 lies in {0,9,11}. No state is anchored or split, so the theorem says
  nothing about them, as it should.

## What did not work

- **One closed trail is not always enough.** Block n=10, y=5 with edges
  `0,0 2,2 1,5 3,4 −1,9 4,5 1,9 3,8 6,6 5,8 7,7` needs two steps.
- **Distinct sums are needed.** `−1,0 0,1 0,1` (n=2, y=0) is one-sided.
- **y ≤ n−2 is needed** (y=n−1 is easy). At y=n, `−1,0 0,1` is one-sided.
- **Alternating two canonical reversals** (the edge cycle at y, the arc
  cycle at y+1) gives a path that should end at a two-sided state. It can
  instead end at the edges {y,y} or {y,y+1}, or run in a circle (first at
  n=8). So this gives no proof.
- **A cut argument alone** misses cases: sometimes a walk to y+1 exists but
  must reuse an edge.

## What would falsify it, and what remains

A single one-sided block refutes the open lemma. It would *not* by itself
refute the local rule, since a start may escape another way. Remaining:
prove the lemma, and handle the levels after the first.

## Replay

```
python3 agents/surplus-b/replay.py                                   # about 2.5 min
g++ -O3 -std=c++17 agents/surplus-b/block.cpp -o /tmp/block
/tmp/block all 2 12                                                  # about 25 s
/tmp/block all 13 13                                                 # a few minutes
/tmp/block all 14 14                                                 # 30-40 min
/tmp/block rand 13 60 1000000 7; /tmp/block rand 13 20 1000000 8
/tmp/block hard 13 24 8000 9;    /tmp/block hard 25 45 1500 10
```

## Checked by Claude (main session), 2026-12-27

- Read the proof of the theorem and the trail facts: no gap found.
- `independent.py`, written from the definitions with full radius-one components instead of closed trails,
  reproduces the state counts of `block.cpp` exactly for n ≤ 9 and finds no one-sided component
  (`python3 agents/surplus-b/independent.py 9`, 5 s).
- Reran `replay.py`, and `block all` for n = 2–14: same table as above.
