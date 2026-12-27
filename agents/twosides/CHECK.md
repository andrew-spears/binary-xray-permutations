# Two finite proofs with no length cutoff

## 1. Outward

At peak slack ≤7, from **any** nonterminal guarded solution there
is a single radius-two move to `(x−1,y+1)`. Here slack is measured
at the **starting** pair. At x=0 or y=m−1 even radius one works
by the [path argument](../surplus/REPORT.md). Otherwise the check
below applies. Radius one for a single move fails already at peak 3:

    m=7, (x,y)=(1,4): 01 12 04 23 16 44 36 55

`wall.py:small` exhausts unit edits and checks the radius-two repair.

Thus for `x+y=m−1` and **terminal** peak ≤9, any guarded solution can
reach the ordinary permutation by repeated steps. Indeed each inward
contraction `(a,b) → (a+1,b−1)` lowers slack by one exactly on prefix
lengths `a+2..b`. At x≥1 the first two contractions have removed
two throughout `2..m−1`. At lengths 1 and m the terminal slack is
at most 3: its successive increments drop by at most one and it ends
at zero, so a first increment ≥4 would force peak ≥10; reflect for m.
Guards only loosen going out. This is a repair theorem, not an
assumption that a starting solution exists.

## 2. Block

Use the **reflected** version of [Claude B's block](https://github.com/andrew-spears/binary-xray-permutations/blob/claude/surplus-b/agents/surplus-b/REPORT.md):
`0..n−1` twice, extra x and n, `1≤x≤n−1`, distinct sums ≥x.
For each edge `{a,b}` allow either arc `a→b+1` or `b→a+1`;
a trail cannot reuse an edge ID. Reflection `v→n−1−v` reverses arcs
under `v→n−v`. The two sides now ask for trails from x to n and n+1.

**Claim.** If for some `x+2≤k≤n+1` the slack at k is ≤1 and the
peak through k is ≤5, **each side** can be exposed in at most one
radius-one rearrangement preserving degrees. The two rearrangements
may differ. In particular this works at peak ≤5 by taking the entire
block. There is no bound on the suffix peak.

Here is the cut test used by the finite proof. Pad the unused incidences
with a dummy n and two of every larger site. At k write offsets from k.
At slack 0 the residual is `−1,0,0,1,1,…` (call this T). At slack 1
it is obtained by lowering one of those entries by one: only
`−1,−1,0,1,1,…` (A) and `−2,0,0,1,1,…` (B) are possible, since
higher sites already have both copies unused. These are just the
cheapest 2k incidences in the prefix or a single unit increase.
The corresponding **ports** in absolute coordinates are

    T: k−1,k       A: k−1,k+1       B: k−2,k.

In each shape the actual suffix gives trails from both ports to n
and n+1 in some order. For `k≤n`, remove the padding. Orient the
ordinary graph from its low odd site (`k−1,k,k−2` respectively)
to n, then around cycles; at coincident endpoints just use cycles.
In the shifted arc graph the two ports are sources and n,n+1 sinks
by counting tails and heads; include zero-length paths at overlaps.
Moreover either slack-one suffix shape can be switched to the other
by a unit edit. Reverse the ordinary orientation before forming arcs:
the sole source/sink are `k−1→k` for A and `k→k−1` for B. Flip a
path, replacing each traversed `(a,b)` by `(a−1,b+1)`. This exchanges
two k−1's with k−2 and k or vice versa, as all internal changes cancel.
For k=n+1 only T occurs and both suffix trails are empty.

The checker finds a single residual shape W of the given slack with
the following property **for each of its ports p**:

1. A unit edit of the input prefix has residual W.
2. A further unit edit of that edited prefix, now using extra x−1
   instead of x, has residual W with one p reduced by one.

The first edit combines with the suffix switch if needed. The second
certifies a trail `x→p` on the first edited prefix. Indeed orient each
changed label as the arc from its decreasing endpoint to one above
its increasing endpoint. The net change in incidences replaces x by
x−1 and p−1 by p. Counting crossings at every unit boundary gives
outdegree minus indegree `1_x−1_p`, so take a simple path (empty
if x=p). This argument needs only the difference of the prefix
degrees, not a physical suffix for the second edit. Join the trail to
the appropriate suffix trail. The suffix after choosing W can be fixed
before picking the port; no simultaneous prefix witness is required.

## 3. Why the computation proves these claims

`python3 agents/twosides/check.py` explores a finite closure. With
assertions enabled it prints cap, queue insertions and retained records:

    block 5 26866 12900
    outward 7 286487 211051

**Invariant.** After k labels in increasing sum order, keep the input
residual u, slack h, pending extra locations relative to k (clipped
once past), and lower bound on the next sum relative to 2k. Alongside,
keep a set of options: residuals of edited outputs for the **same**
prefix. Outward uses one output; block uses a pair for the two edits
above. Each option represents an actual sequence of choices, not just
a degree inequality. Prefix histories with the same residuals need
not be distinguished: edits of the next label only consume available
incidences, and each earlier label already has its own correct sum
and radius. In particular no trail search on unlabelled residuals is
being assumed.

**Start.** Use two copies of each nonnegative integer through `H=cap+2`
plus the specified extras. Beyond H the ordinary tail is implicitly
doubled. Block has just the extra x, padding as above. The first sum
is at least x and equals first slack, so x≤cap. Outward initializes
all y through cap; larger y is delayed until its offset first equals
cap, inserting y+1 at offset cap+1 in the output.

**Step.** At rank k (zero based) consume any available pair of offsets
`a≤b` meeting the lower bound. The baseline paired sum minus 2k is
minus the number of extras strictly below k. Thus the new slack g
is h plus the gain `a+b−baseline`; the new lower bound is `a+b−1`.
Reject g above cap. A positive gain d forces at least `d(d−1)/2`
more rise before it can drop to zero (the next gain decreases
by at most one per step). Hence reject `g+d(d−1)/2 > cap` for d>0:
we must end at slack zero, or reach a block test at slack ≤1.

No needed input endpoint exceeds offset cap: the first `2k+2`
cheapest incidences have maximum ≤k in absolute coordinates, and
using a larger site costs at least its excess over k in slack. This
also justifies delaying y. Output edits change offsets by at most two
in total, so H suffices. For each option try every sorted equal-sum
pair at the stated radius on each edit in succession. Remove both
incidences in each list, decrement remaining offsets and append two
fresh H's. All these operations preserve the invariant.

**Dominance.** At fixed u,h and clipped locations a smaller lower
bound and a subset of options give a harder record. Every continuation
of the easier one is allowed there, with a subset of resulting options.
Both tests are monotone under adding options. Thus it suffices to
expand the undominated records; any discarded record stays dominated
even if its dominator is later replaced. The run terminates with a
closed cover of all reachable records.

**Finish.** Block checks §2 when k≥x+2 and h≤1. Outward at k=m+1
has residual `−1,−1,0,0,1,1,…` (unused sites m and above), k≥y+2,
and lower bound ≤−4 by `max T≤m−1+y`, `y≤m−2`. The checker demands
the same residual in an edited output. Thus no dummy site was used
and every prescribed incidence was consumed. As usual the two odd
vertices give an orientation from the smaller extra to the larger,
then cycles, so these unordered edits give both required margins.
