# B3 — A linked fractional pair of maximum lengths always exists if the cumulative margins need only be right on average over each block of the common partition

**Status.** That sentence is proved for all sizes ([PROOF.md](PROOF.md)).
The question as asked (margins exactly right) is **open**: no failure in
8,063,532 fibres (all with m ≤ 17, up to reflection), and none in the
adversarial families below. I found neither a counterexample nor a proof.

Setting: `agents/prices`. A *linked pair* for a label is an inner and an outer
cell of the same sum whose sorted endpoints differ by at most one. *Linkage*
means: a distribution on linked pairs for each label, exact expected margins at
both levels, and maximum expected length at both levels.

## Proved

1. **Linkage with block-averaged margins.** Take a common optimal flow partition
   of the sites 0..m−2 into blocks. There is a distribution on linked pairs with
   exactly the maximum expected length at both levels. Its margins need not be
   exact. Let C(i) be the expected number of endpoints ≤ i. Exact margins mean
   C(i) = #slots≤i for every i. We get this on average over each block `[l,r)`,
   with a sign: `sum_{i=l}^{h} (#slots≤i − C(i)) ≥ 0`, with equality at h=r−1.
   With one-site blocks this is full linkage.

   *Outline.* By duality this is an inequality J(α,β) ≥ 0 for prices that are
   nondecreasing on blocks. (i) Replacing (α,β) by (min, max), after a shift,
   does not increase J. (ii) Then, on the set where α−β is largest, lowering α,
   or raising β, or both, does not increase J. This step uses integrality: the
   two levels differ by one unit, so both one-sided moves cannot fail. (iii) At
   α−β constant, J ≥ 0 is the known one-level theorem.
2. **The §3 family of `agents/prices` is linked for every k.** With seam bits
   equal to 1/2 everywhere, the cap goes 6 → 8 and the piece 38 → 48 with exact
   rational weights. These glue, and give 12+38k and 16+48k without loss. So the
   linear loss there is purely an effect of whole solutions.
3. **The strict m=17 example is linked**, with exact weights of denominator 3:
   `(1,15)`, T = 1 2 4 6 7 9 12 13 14 18 19 20 23 25 26 28 30 31, 52 → 60.

Items 2 and 3 are checked in `exact.py` with Fractions, from the definitions.
The LP solver only proposes the support.

## Tested (floating point; "feasible" here is not a proof)

| family | LPs | infeasible |
|---|---|---|
| all fibres, 1≤x<y≤m−2, x+y≤m−1, m ≤ 17 | 8,063,532 | 0 |
| T symmetric under t → 2m−2−t, y=m−1−x, 18 ≤ m ≤ 23 | 883,749 | 0 |
| cap 1234 + 1 to 6 pieces with tight seams + cap (m ≤ 67) | 249,209 | 0 |
| random T driven to small slack, m = 20, 30, 40, 60 | 23,920 | 0 |

The counts for m=13..17 agree with round2-b. The maxima from formula (1) and
the common partition were checked against a second LP written from the
definitions (`crosscheck.py`, every fibre with m ≤ 10 and samples to m=13).

**Tight seams.** At a tight inner cut the outer state is one number p in [0,1]
(the probability of bit 1). Two findings, both only tested:

* A cap does not always allow every p. The first restriction is at h=10 labels,
  x=1, T = 1 3 4 6 7 9 10 13 14 15, where p ≤ 2/3. In all 404,950 caps with
  h ≤ 15 the allowed interval contains [1/3, 2/3].
* For every piece with at most 13 labels whose outer maximum is the same for all
  four bit pairs (30,875 pieces), one can enter with p=1/2 and leave with q ≥ 1/2.
  The bound 1/2 is attained. Annealing at 14, 18, 20 and 24 labels never went below it.

So p=1/2 looks always possible, and a failure must come from elsewhere. By
reflection and convexity, a cap that forbids p=1/2, glued to its own
reflection, would be a counterexample. This is the cheapest place to look.

**Annealing.** I also minimised the largest λ for which the two margins can be
moved apart by a factor λ from their midpoint (linkage is λ ≥ 1). On T with
strict slack, m = 12 to 30, it reaches 1 very often but never less. This
objective has a large plateau at 1, so the search is weak evidence. The random
samples at m ≥ 40 rarely have many parts, so they are weak evidence too.

## The gap

Full linkage is J(α,β) ≥ 0 for **all** prices, not only those nondecreasing on
blocks. For general prices a label can have two far apart optimal levels, and
step (ii) fails. Two facts about this gap:

* Integrality and the block inequalities alone are not enough. `abstract.py` has
  four labels and two integral outflow vectors differing by one unit, both from
  nested choices, with no linked mixture (exact dual vector, J = −1). This is
  **not** a counterexample to linkage: those vectors are not margins of a valid
  T. A proof must use distinct sums and two slots per site.
* The one-level proof uses them by averaging prices inside blocks. Doing this
  separately at the two levels can increase J, so it does not carry over. But on
  5,263 random price pairs (m ≤ 10), some mixture of such averaging moves and
  the moves in (ii) never increased J (`descent_probe.py`, floating point).
  Proving that, with an argument that the process ends, would give full linkage.

## What a positive answer would mean

It is a statement about fractional solutions. It would not give (M), and would
not give a placement at any level. For whole solutions the analogue is false
(prices §3). Item 1 is weaker still, since its margins are not exact.

## Replay

```
agents/round3-b/replay.sh        # 45 s; needs g++, numpy, scipy
```
Longer runs (`g++ -O3 -std=c++17 X.cpp -o X` first):
```
sweep 15 17                      # 26 min (m=17 alone 20 min)
sweep 19 23 sym                  # 10 min       caps 14 15          # 1 min
chains 2 8; chains 3 6; chains 4 9 100000 2; chains 6 10 20000 3    edge 13 13
randbig 20 20000 5; randbig 30 3000 5; randbig 40 800 5; randbig 60 120 5
annp 20 280 7; annl 20 180 3     # annealing: seconds, seed
python3 descent_probe.py 7 10    # 1 min
```

## Checked by Claude (main session), 2027-01-01

- `PROOF.md` read step by step, including §4.2: no gap found. It rests on the suffix inequality and the partition
  structure from `agents/prices` and `agents/distance`, which were not re-proved.
- `replay.sh` rerun (45 s): passes.
- `independent.py`, written from the definitions (both maxima from their own LPs, not from the formula): exact-margin
  linkage is feasible in all 1,083 fibres with m ≤ 10 and in 3,727 random ones with m = 14–45 (floating point).
  Run: `python3 agents/round3-b/independent.py 200` (about 4 min).
