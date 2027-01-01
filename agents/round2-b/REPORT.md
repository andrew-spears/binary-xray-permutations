# B2 — In every fibre checked, some longest solution has the trail we want

**The claim.** Every nonempty block fibre contains a maximizer with both
sides. **Status: tested, not proved.** It holds in all fibres with n ≤ 17.
No counterexample was found, and no fibre without a two-sided block.

**A stronger statement came out of this.** Let a *level* (m,x,y) be the
surplus setting: vertices 0..m−1 twice, extras x<y, m+1 distinct sums T with
x ≤ min T and max T ≤ m−1+y. A fibre is all solutions with the same T.

> **(M)** For 1 ≤ x < y ≤ m−2, every nonempty fibre at level (m,x,y) has a
> member with a trail x ⇒ y+1.

**(M) would imply the whole conjecture** (proved in [PROOFS.md](PROOFS.md) §4,
given the reduction in `agents/surplus`). Flip the trail, choose a new member
of the next fibre, and repeat until terminal. Anchors and splits are not
needed for these steps. **(M) is open.** In all 29,290,394 fibres with
1 ≤ x < y ≤ m−2 and m ≤ 18, up to reflection, a *maximizer* has the trail.

## Proved (all sizes; full proofs in PROOFS.md)

1. **Cuts reduce.** If T has a tight cut and the block fibre above the cut has
   a two-sided maximizer, so does the whole fibre. A smallest counterexample
   has no tight cut.
2. **No nesting means unique maximizer.** If no edge lies strictly inside
   another (a<c≤d<b), the solution is the only maximizer of its fibre. The
   proof builds a strictly convex price on the vertices.
3. **No nesting means both walks.** In such a block y+1 can be reached from −1
   and from 0 *if an edge may be reused in the other direction*. This does
   **not** prove the trails.
4. **What the block claim would give.** One may choose the smaller solution
   with both sides, which gives the **first** outward level of every anchored
   or split start. For an anchored start only side 2 is used; for a split
   start one two-sided block of the two is enough. This is terminal only if
   x ≤ 1 or y ≥ m−2. Later levels are not covered: after one step the state is
   never anchored or split. (M) is the statement that covers them.

## Tested: blocks

"Missing" counts maximizers that lack a side.

| n | blocks | fibres | maximizers | missing | fibres with no good maximizer |
|---|---|---|---|---|---|
| 10 | 201,961 | 2,062 | 11,655 | 28 | 0 |
| 11 | 1,661,385 | 6,992 | 52,451 | 67 | 0 |
| 12 | 14,704,272 | 23,945 | 281,903 | 203 | 0 |
| 13 | 139,248,237 | 82,736 | 1,402,125 | 732 | 0 |
| 14 | 1,409,597,346 | 288,325 | 8,000,446 | 2,649 | 0 |

For n = 15, 16, 17 I ran over the sum sets without a tight cut (enough by
item 1): 658,677, 2,335,189 and 8,326,828 fibres, all with a two-sided
maximizer. The n=10 row agrees with the preliminary check.

- **Worst case.** In no fibre do more than 1/4 of the maximizers miss a side.
  An example at 1/4, n=6, y=4, length 15: `0,1 −1,3 1,2 0,4 2,4 3,5 4,5` has no trail
  −1 ⇒ 5; the other three maximizers of its fibre have both sides.
- **Few maximizers, none bad.** For 7 ≤ n ≤ 14 without a tight cut, every
  fibre with at most 5 maximizers has only good ones.
- **Unique maximizers** are exactly the blocks without nesting for n ≤ 9
  (checked directly); the counts also agree for n ≤ 14. All 85 million such
  blocks with n ≤ 23 have both sides, as do 19,408 random ones with
  60 ≤ n ≤ 120.

## Tested: levels

Up to reflection (x+y ≤ m−1), tight cuts included. **These totals also contain x=0, where round 1 already
proves the trail; see the recheck below for the fibres (M) is about:**

| m | fibres | fibres where no maximizer has the trail |
|---|---|---|
| 13 | 154,626 | 0 (4 of 2,102,937 maximizers lack it) |
| 14 | 537,142 | 0 |
| 15 | 1,880,750 | 0 |
| 16 | 6,632,619 | 0 |
| 17 | 23,540,310 | 0 |

- For m ≤ 12 *every* maximizer has the trail. This stronger form is **false**
  later. At m=13 the four exceptions are two bad blocks glued at a cut.
  Without a cut, at (15,1,13), 1 of 214 maximizers lacks it:
  `0,1 0,3 1,3 2,4 1,7 2,10 4,9 5,9 7,8 5,11 6,11 6,12 8,14 10,14 12,13 13,13`.
- **The trapped fibre.** At (14,2,10) six states have no way out by unit
  steps. None is a maximizer: the maximum length is 80, and all 15 maximizers
  have the trail. Maximizer, flip, maximizer, flip leads out to (−1,13).
- For m ≤ 10, x ≥ 1, y ≤ m−2, some maximizer flips *to a maximizer* of the
  next fibre.

## Larger sizes (sampling only)

The linear program "one fractional edge per sum, right degrees, largest
length" gives an upper bound. In every fibre where I solved it exactly, a
solution attains it, so a SAT solver on the tight edges finds true
maximizers quickly. I do not know why the bound is attained. (The C++ sweeps
use an approximate bound and search downward until a solution appears, so they
do not assume this. At size 17 two block fibres and 124 levels needed a second
round; I did not check whether the exact bound is attained there.)

- Blocks, 20 ≤ n ≤ 60: about 4,800 random or structured fibres (runs of sums,
  near-tight, periodic). All good at the first maximizer.
- Levels, 12 ≤ m ≤ 100: 3,457 fibres, all with the trail.
- Sum sets adapted from the price walls (`agents/walls` plus an edge {−1,y}):
  r=1 (n=134) and r=2 (n=343) are both good at the first maximizer. The wall's
  own solution is far from longest (12,075 against 25,729 for r=2). I did not
  run the larger walls of `agents/twosides`.
- Annealing towards bad fibres (blocks n ≤ 20, levels m ≤ 16): none found.

These samples are mostly easy, so they are weaker evidence than the tables.

## What did not work

- **Canonical choices.** Σ(a−b)² is constant on a fibre, so it breaks no ties.
  Lexicographic, cubic and nesting-count tie-breaks each pick a bad maximizer
  in some fibre by n=14. So "some maximizer" cannot be replaced by these.
- **Other objectives.** Minimum length fails already at n=3.
- **Local repair.** For uncut n=14 every bad maximizer has a good one within
  unit changes, usually on 4 edges. At n=12 one does not.

## Open, and what would falsify it

- (M), or the block claim, at all sizes. One fibre with no good member refutes
  either; that would not by itself refute the conjecture.
- Trails instead of walks in item 3. Then all fibres with a non-nested
  solution would be done for the block claim.
- Why the linear bound is attained. A proof might give (M) by comparing the
  prices at two neighbouring levels.

## Replay

```
python3 agents/round2-b/replay.py          # 77 s; needs g++, scipy, python-sat
```
It recomputes n, m ≤ 9 in plain Python from the definitions, runs the C++
sweeps at smaller sizes, checks the examples above, and samples large fibres.
Longer runs (`g++ -O3 -std=c++17 X.cpp -o X` first):

```
fibres 12 14            # 4 min     sweep 15 | 16 | 17   # 42 s | 3 min | 13 min
levels 14 16 | 17       # 10 min | 25 min    levels 10 13 all     # 12 s
nonnest all 19 23       # 5 min     nonnest_levels 5 20  # 30 s
tie-breaks: ties 14     distance to a good maximizer: local 13
    hunts: hunt2 12 20 480 5; hunt_levels 10 16 90 1
python3 link.py 10      # 1 min     python3 walls_test.py 1 | 2   # 10 s | 8 min
python3 biglevels.py 60 100 120 11 3;  python3 big.py rand 20 40 15 1
```

## Checked by Claude (main session), 2027-01-02

- **Counts for (M) alone** (1 ≤ x < y ≤ m−2, x+y ≤ m−1; `recheck/levels1.cpp`). The table above also counts x=0.

  | m | 13 | 14 | 15 | 16 | 17 | 18 |
  |---|---|---|---|---|---|---|
  | fibres | 34,609 | 123,967 | 445,864 | 1,610,033 | 5,835,532 | 21,226,862 |

  A maximizer has the trail in every one. m=18 is new (26 min).
- **Separate brute force** (`recheck/brute.cpp`, written from the definitions): agrees on states, fibres, maximizers and
  exceptions for blocks n ≤ 12, and for levels m ≤ 11 with x=0 included.
- **The linear bound is exact through m=17.** The approximate bound missed in 29 of these fibres at m=17; the exact linear
  program equals the true maximum in all 29 (`recheck/levmiss.cpp`, `recheck/lp.py`). At m=18 it missed in 970, not examined.
- **The walls of `agents/twosides`** (r = 3, 5, 7, 9; m up to 36,010) satisfy (M): after the closed moves of `escape.py` the
  state is a member of the same fibre with the trail (`recheck/wallM.py`). Maximizers were not computed there.
- **Proofs.** §1, §2 and §4 read line by line: no gap found. §3 (walks) was not checked in full.
