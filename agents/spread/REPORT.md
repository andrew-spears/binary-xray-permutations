# T10 spread / LP weights — NOTHING (with one tested observation)

Notation as in `docs/notation.md`. F(x) = ∅·x. Cut 1|0: x ends in 1, y starts with 0, and by the mirror law
w(y·∅) = w(F(ȳ)) for a transpose-invariant w, with ȳ ending in 0. So a(0) + a(1) > 1 at every slack would prove the conjecture.

## 1. Walk-count distributions (`tv.py`) — NOTHING
μ_x(g) = (walks reaching g)/(all walks). If max_x TV(μ_x, π) + max_x' TV(μ_x', π) < 1 for a transpose-invariant π
(x ending in 1, x' ending in 0, letters ≥ 0) the cut meets.

Maxima are over words of at most s + 2 letters (the cap in `gen`). Longer zero tails can raise them (eleven zeros after
`3 2 1` give 0.403 at s = 6), which only strengthens the NOTHING.

| s | π = dim: 1-side | 0-side | sum | π = sym(μ_{1^s}): sum |
|---|---|---|---|---|
| 6 | 0.481 | 0.402 | 0.883 | 1.017 |
| 8 | 0.493 | 0.432 | 0.926 | 0.919 |
| 10 | 0.503 (at 1^10) | 0.483 | 0.987 | 1.194 |

The sum climbs to 1 by slack 10. Also TV(μ_x, π) ≥ 1 − π(F(x)), so this test is never easier than the weight
inequality (M) with the same π. It adds nothing. Recheck: `cd agents/spread && for s in 6 8 10; do python3 tv.py $s; done` (~1 min).

## 2. LP over all weight systems with "low letters never lose" (`lp.py`) — tested only, no proof skeleton
Nodes (F(x), last(x)) for all legal words with prefix slacks in [0, S]. Variables: a transpose-invariant w_s per slack.
Constraints: w(F(xe)) ≥ w(F(x)) for every step with e < last(x) (falls), or with FLAT=1 also e = last(x). Maximise min_s a_s(0)+a_s(1) − 1.

| S | falls monotone | falls + flats monotone | strict rises (e > last) lose ≤ β |
|---|---|---|---|
| 5–7 | 1.0, 0.75, 0.75 | – | – |
| 8 | 0.75 | 0.548 | β = 0.5 infeasible; β = 0.75: 0.170; β = 0.9: 0.714 |
| 10 | 0.75 | 0.548 | – |

So weight systems where falling and flat letters never lose weight exist through S = 10, with a margin that does not shrink
(0.548). Ordinary dim and core2·dim² are not of this kind (`agents/weights`: a letter 1 can lose a quarter).
Why this is not a step lemma: rises are unconstrained, and any uniform bound β ≤ 0.5 on strict rises is infeasible. A word ending in 1 is
a peak followed by falls and flats, and nothing bounds the peak's weight. Monotone falls alone give no induction.
Recheck: `cd agents/spread && python3 lp.py 8 && FLAT=1 python3 lp.py 10 && python3 lp.py 8 0.5` (~2 min).

## Branch verdict (T10/T11/T12 cut-state branch)
- **Exact universal states (T11):** no rule. Neighbouring-slack recursion, dimension ranking, box/parity, quotient and greedy covers all fail (`agents/fat`). Staircase sets are close to Theorem D, but the hills needed grow with slack (`agents/stair`).
- **Weights (T10):** fixed weights pass (M) through slack 24 (`agents/weights`). No step lemma: dim is not monotone under 0 or 1. Walk-count spreading is weaker than weights. LP weights can be made fall-monotone but not rise-bounded.
- **Choosing the cut per word:** this gives no relaxation. A solvable word meets at every cut, so the choice only changes which proof is convenient. The first 1|0 cut is the one with a nonnegative beginning, which is the NONNEG intersection form already in `agents/fat`.
