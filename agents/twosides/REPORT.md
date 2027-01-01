# HIT — an anchored start can be far from every way out

Use the [surplus notation](../surplus/REPORT.md): two copies of `0..m−1`
plus x,y paired to distinct increasing sums T between x and `m−1+y`.
Compare edges by sum, endpoints sorted; radius is the largest change
of a coordinate. Slack is prefix total minus the corresponding total
on the two sorted margins. All results below are for arbitrary lengths.

* **Hand proof.** Even with `x+y=m−1` and the minimum anchored at
  `(0,x)`, getting to **any** outer pair can require radius
  Θ(√m) from the given solution. Five changed labels suffice to
  jump to the ordinary permutation in this family.
* **Exact finite distances.** For odd r from 3 to 15 the shortest
  unit route to first descent takes `r+2` steps; the deleted block
  needs exactly `r+1` preparation steps for the missing side.
* **Finite proofs** ([details](CHECK.md)). At peak slack ≤7 **every**
  guarded solution can move out one level at radius two. Hence for
  ordinary targets of peak slack ≤9 every guarded start can reach
  terminal by such steps. For the two-sided block question, peak ≤5
  up to a suitable low cut suffices, with the rest unrestricted.
* **Open.** With arbitrarily many unit steps, can every anchored
  or split start reach terminal? Can every block component expose both
  sides? Neither a constant number of preparation steps nor a constant
  repair radius can explain the small examples. Look for a potential
  that improves over many steps, or choose the smaller solution rather
  than promising to repair every one.

Recheck with assertions: `python3 agents/twosides/escape.py` and
`python3 agents/twosides/check.py`. The former runs `wall.py`'s
price and jump checks and orients the starting, deleted-anchor,
intermediate and terminal witnesses, including actual permutations
after the row shift.

## The obstruction

Adapt the [price construction](../walls/REPORT.md). Here **no sums
change**. Instead every outward move lowers the total price required
by the margins, while no edge can get cheaper locally. The challenge
is to keep the anchor, both guards, and a known ordinary solution.

For odd `r≥3`, put `k=4r+4, D=100r, B=kD, N=B+r, m=N+1` and
`x=4r, y=B−3r`. Thus `x+y=N`. Use the centers

    A_j = jD (0≤j≤k), except A_2 = D+8r+2
    R_0 = 4r+1,  R_1 = D+2r+1,  R_{k−1} = B−4r−1
    R_i = iD+40r+2i+1  (2≤i≤k−2).

They alternate `A_0,R_0,…,R_{k−1},A_k`, gaps ≥`2r+1`.
Start with `(0,x)` and `(y,B)`. Assign two shifts s to each layer d:

    d=0: 1,3
    −r..−1: remaining shifts of 0..2r+1, paired in order
    1..r: shifts 2r+4..k−1, paired in order.

For each shift and `0≤i<k`, put in `(R_i−d,A_j+d)` with
`j=(i+s) mod k`, subject to these replacements:

* For `d≤0`, change j=0 to k unless `(d,s)=(0,1)`.
* For `d>0`, change j=1 to k.

Each shift uses all R sites of its layer and one copy of its indicated
A sites. Thus the layers alone give degree two on their union except
for one incidence each at 0 and B. The starting two edges complete
those and give the extras x,y (y still needs its ordinary copies).

To avoid small loop sums, set `C=3D+6r+1` and add the triangles
`v,v+C,v+2C` for `r+1≤v≤3r`. These lie in the gaps on the rising
intervals with indices 0,3,6 respectively, at least r from either
center, outside the layers. Fill all sites outside layers and triangles
with loops, including y.

**Checks on T.** Layer sums `R_i+A_j` are odd. For fixed i the j's
are distinct: a duplicate k from opposite types would need a positive
layer shift exactly one above a nonpositive layer shift. Across i,
reduce modulo D. The R residues are
`4r+1,2r+1,D−4r−1,40r+2i+1`; the exceptional A adds `8r+2`.
The only overlap is `R_last+A_2=B+D+4r+1`, too big for `R_0+A_j`.
The triangle odd sums `2v+C,2v+3C` have residues in
`[8r+3,12r+1]` and `[20r+5,24r+3]`; the only possible layer
overlap by residue is `R_1+A_2`, below 3D. Triangle even sums
`2(v+C)` replace absent loops. The anchor is the unique minimum:
sites through 3r have no loops. The odd hook `B+y` exceeds every
layer and triangle sum. All sites from `B−r` up are in layers,
so loops sum to less than `N+y=2B−2r`. This proves both guards
and distinctness. Deleting the anchor and shifting by −1 gives
exactly the smaller terminal solution of the surplus induction.

**Prices.** On `−1..N+1` let F start at zero, with slope one on
each `[A_i,R_i]` and `[B,N+1]`, zero elsewhere. For a layer edge
any allowed change of radius ≤r+1 replaces d by t with `|t|≤2r+1`.
The new endpoints have prices `F(R_i)−max(t,0)` and
`F(A_j)+max(t,0)`. This works also at the clipped ends. Triangle
edges stay on slopes one. Loops see no concave corner strictly within radius r+1.
The hook has y in a flat neighborhood and B at a convex corner.
On the anchor `(0,x)` the inward shift costs zero, and the only
possible outward shift to `(−1,x+1)` costs one. Thus no label can
get cheaper. Yet at `(x−h,y+h)`, `1≤h≤4r+1`, the required change is

    −min(h,4r) + max(0,h−3r) < 0.

This excludes all such landings within radius r+1. By the triangle
inequality a sequence of unit steps needs at least r+2 steps even
for first descent.
In the deleted block, a trail from 0 to y (shifted coordinates)
would extend via the anchor to an outward move. Thus reaching that
side alone needs at least r+1 same-block unit steps, **if reachable**.

**Escape.** Write `z=D+4r+1`; it lies in the gap after R₁ and has a
loop. Change just these five labels (the middle two layer edges
use shifts 1,3 at d=0):

    (0,x)          → (−1,R_0)
    (R_0,D)        → (0,z)
    (A_2,R_last)   → (z,B)
    (z,z)          → (D,A_2)
    (y,B)          → (R_last,N+1).

Each sum is preserved, radius is `4r+1`, and x,y are replaced by
−1,N+1. Orient from −1 to N+1 then around cycles, and increment
all rows: the result is a permutation with sums T+1. Since
`m=(4r+4)100r+r+1`, the two bounds match in order.

## How the shortest unit escapes work in the seven checked cases

Use arcs `a→b+1` from `{a,b}` in either orientation; flip each
traversed pair to `{a−1,b+1}`. Internal incidence changes cancel.
Set aside the anchor and the **run** of 2r loop labels originally
at `y..B−r−1`. Keep this split of labels even as endpoints move.

* At j=0,…,r, find a trail **outside** the run and anchor from
  `B−r+j` to `y−j`, and one **inside** the run going back. Flip
  both. These are r+1 closed moves in the deleted block. The run
  pays for the changes by extending its two ends by one each time.
* Now `y−r−1=R_last`. Use the anchor `x→1`, an outside trail
  `1→R_last`, then an inside trail `R_last→y+1`. The last two
  pieces expose the required side before flipping. The whole flip
  lands at `x−1,y+1`, attaining the lower bound.

`escape.py` replays this in order, checking every edge ID, radius,
sum and margin. It tries shortest outside paths, deleting a repeated
ID and retrying if needed (heuristic), and a depth-first inside trail.
This says nothing about subsequent unit descents. **Next question:**
can one choose both schedules at all r? They are independent. The
inside question alone starts with loops on `0..2r−1`, asks successively
for `−j→2r+j` with a flip after each trail, then `−r−1→1`.
Not every choice must work; the task is to find one schedule.
