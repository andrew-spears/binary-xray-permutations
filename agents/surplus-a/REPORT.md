# A — No trap found: up to m=15, every qualifying start can move at least one level outward

**Status: the attempt to break the rule failed.** I found no qualifying
start that is stuck. This is not a proof of the rule for all m, and at
m=15 it does not show that every start reaches terminal. Everything here
is about the radius-one rule, not the original conjecture.

"Drop a level" means: by radius-one steps at (x,y), then one more, reach
(x−1,y+1). For x=0 or y=m−1 this was already proved.

## What the exhaustive checks show

* **Split starts drop a level whenever both blocks have size ≤ 13.**
  This covers all split starts with m ≤ 17. Cut at k. The left block has
  vertices 0..M−1 twice, x once more and M once, with M=k−1; the right
  block mirrors to the same kind with M=m−k. An edge {a,b} gives arcs
  a→b+1 and b→a+1. A trail from x to y+1 using each edge at most once
  drops a level. It can cross the cut at node k, so it is enough that
  the left block can reach node M+1 and the mirrored right block node M.
  All 139,248,237 blocks of size 13, and all smaller ones, can reach
  both nodes, if needed after rearranging within the block. Distinct
  sums ≥ x force x ≤ (M−1)/2, so both blocks have size ≥ 3.
* **Anchored starts at m=15 all drop a level.** The quick test (a trail,
  or one cycle then a trail) left 169 starts. A full search took each of
  them to terminal, in at most three steps. (y=x+1 forces m even.)

So a qualifying start that cannot leave its own level needs m ≥ 16 if
anchored and m ≥ 18 if split. **Gap:** at m=15 a start might drop a level
and still never reach terminal. I did not rule that out.

## The best candidate and its escape

m=15, (x,y)=(1,10), anchored by {0,1}. It has 23 states at its own level
before terminal is found, the most among the 169:

    01 12 04 23 47 66 59 1-14 88 3-14 5-13 7-12 9-11 10-11 10-12 10-13

1. 88→79, 7-12→8-11, 9-11→8-12.
2. 47→38, 66→57, 79→6-10, 3-14→4-13, 5-13→6-12, 8-12→7-13, 10-13→9-14.
3. Straight to (−1,12): (−1)2 03 04 14 29 57 68 1-14 5-11 3-14 6-12 8-11
   7-13 9-12 10-12 10-13.

Blocking the start itself is easy; a rearrangement then opens a way out.

## Why the known m=14 trap holds, and why it did not extend

The six states at (2,10) share one price function. For −1..14 it is
`15 0 11 9 20 18 29 27 38 36 21 19 4 2 0 11`. Every edge of every state
is locally cheapest and all other allowed pairs cost less, so no step
leaves. In plain terms, take the nodes U={0,9,11}: all neighbours of
vertices 8 and 10 lie in U, so no arc enters U from outside. Since x=2
is outside U and y+1=11 is inside, no trail gets out.

In general prices can only stay level along any cycle of arcs. So a
barrier is a nested family of such sets U, and one can search for the
sets directly:

* `levels.py` (SAT) finds the m=14 trap from scratch using four sets;
  two or three are not enough. With four sets at m=15 it excluded
  anchored starts for 9 pairs (x,y) and timed out on 2.
* `anneal.cpp` (random search, m=15..22) never found a qualifying
  barrier, even allowing fractional edges. The best shortfall was half an
  edge for anchored starts and one edge for split starts. It did find
  *unqualified* outward barriers at m=18, (2,12) and (6,12), but only
  with fractional edges: whole edges fall one short.

These two searches are evidence only. They cannot see a trap that has no
price function.

## What remains

A qualifying closed component would refute the rule; none is known. The
natural lemma to prove is the block statement for every M: every block
can reach both M and M+1. That would let every split start drop a level.

**Recheck:** `python3 agents/surplus-a/replay.py` (2.5 min): the m=14
trap, blocks up to size 12 (up to 7 also by a separate Python checker
written from the definitions), anchored starts to m=14. Adding `full`
includes size 13 and m=15 (about 25 min). The m=15 and size-13 results
come from the C++ programs only.

## Checked by Claude (main session), 2026-12-27

- `replay.py full` run end to end: exit 0, 22 minutes. It says each m=15 start drops a level *or* reaches terminal.
- `candidate_check.py` (written separately from the definitions) explores the whole component of the best candidate:
  20,016 states at x=1, 22,413 at x=0, 50,152 at x=−1; terminal is first met at step 3, as reported.
- The size-13 block count agrees with the independently written `agents/surplus-b/block.cpp` (branch claude/surplus-b).
