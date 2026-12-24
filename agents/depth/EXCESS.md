# HIT — ordered excess theorem (computer-assisted, all lengths)

Call an interval of letters **steep up** if its sum is at least twice
its length plus 5. Steep down means the negated sum meets that bound.
**Every valid word without a steep up interval followed by a disjoint
steep down interval has a permutation witness.** Intervals may touch
at a cut. The converse is not claimed.

This extends [two-unit gluing](../lift/REPORT.md) beyond forbidding
a single ≥3 before a single ≤−3. Neither extreme is bounded. For
example concatenate `3 2^M 1 0 −1 … −K` with its negated reversal
(`K≥5, M=K²`, exponent denotes repetition). The middle jump is
`−K,K`; minimum internal slack is 3. In the first half upward excess
is at most 1, and in the second downward excess is at most 1.

**Induct on length**, starting with `0`. If the minimum internal slack
is `j≤2`, subtract j from the first letter and add it to the last,
split at the new zero and use two-unit gluing. Both children satisfy
the hypothesis: intervals are inherited, the first letter only
decreased (and cannot enter the later interval), the last only
increased (and cannot enter the earlier interval).

Otherwise orient so that through the first letter ≤−3 there is no
steep up interval. Indeed, if there is a steep down interval, trim
its start to a letter ≤−3. No steep up interval can end before that
start, and the first ≤−3 cannot create one. If there is none, reverse
and negate. The two endpoints now force at least one letter ≤−3.

Use [these substitutions](excess.txt) with the [same proof and
checker](REPORT.md#2-proof-of-the-lemma). For each `w : v`, v has no
steep up interval and its maximum suffix sum of `letter−2` (allow
empty) is at most w's. Thus substituting v for w preserves the
hypothesis: any new steep up interval would have to end past v, where
one in the original word could end too, leaving the later interval
unchanged. Check the drop rule at the join. Now v starts at most at
2, so apply the **small-cut step above**, not induction at equal
length. Restore w by the substitution lemma.

**Coverage.** Before the first ≤−3 all letters are ≤4: a 5 or more
forces at least `5 4 3` in componentwise order before reaching −3.
Likewise after 4 charge at least another unit of upward excess for
the forced next letter ≥3. Start at 3 or 4, branching on all possible
next letters unless a substitution applies (next ≥`last(v)−1`).
After reaching ≤−3, the checker requires a rule at every surviving
node, with all uncovered continuations still ≤−3, so no upper bound
on later rises is needed. Discard negative or small internal slacks;
check zero-total leaves by direct filling.

Recheck from root: `python3 agents/depth/excess.py` (same dependencies
as `verify.py`, about 15 s). 168 nodes, 90 rules, 111,637 root replays,
25,405 switch hints, depth ≤11. To search higher bounds filter
`pack.candidates` by the two excess conditions before testing coverage
by `pack.strategy`. A long plateau of 3s consumes one unit per step:
changing a same-total prefix to start at 2 pushes the excess into
the remaining letters. No bound-independent rule is proved.
