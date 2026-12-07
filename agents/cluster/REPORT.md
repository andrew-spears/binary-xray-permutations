# Handoff between hills for pinned splits, letters in [−2, 2]

Status: **tested only** (HIT as a measurement; nothing new is proved). Follows `../pin/REPORT.md` (two hills proved) and
`../l22/REPORT.md` (sparse σ-form families fail at n = 14 / 16).

## Question

Pinned stones plus one chain (Theorem M, `../pin/REPORT.md` §1): pins k_1 < … < k_m take the rows and columns
β_v + (index), v = 1..2m, of a shuffle of m R-steps and m C-steps; pin j fits when its row + column equals
d_{k_j} = e_{k_j} + 2k_j. The canonical σ form (`../pin`) uses the shuffle RC RC … RC with pin j on pair j. Read the
shuffle pair by pair, left to right. After pair j, a pin is **pending** if it is not yet matched to a row and a column.

- **width** = largest number of pins pending at once (dp.py, least over all splits);
- **chain length L** = largest number of consecutive pairs that end with a pending pin (run.py, least over all splits).

Width 0 is the σ form. If width and L stay bounded as the number of hills grows, a hill-by-hill induction that hands
on a bounded amount of information is plausible. If they grow, the parity route hits the same interaction obstruction
as the cut-state route.

## Results

**Width (every valid word with letters in [−2, 2], no tight cut):**

| n | width 0 | width 1 | width ≥ 2 |
|---|---|---|---|
| ≤ 12 | all | 0 | 0 |
| 14 | 28,599 | 7 | 0 |
| 16 | 247,919 | 239 | 0 |

Random samples (gen.py, uniform) n = 20, 30, 40, 60, 100 and local search (climb.py) up to n = 64: width ≤ 1 always.

**Isolated crossings in mass terms (cob.py).** Write ε_j = e_{k_j} + P(G_{j−1}) − N(G_j) (so the σ form is ε_j = 0
for all j). A *crossing* at pins j, j+1 is ε_j = D, ε_{j+1} = −D with

D ∈ {b3−b2, b3−b2+1, b4−b2+1, b3−b1+1, b4−b1+1, b4−b1+2}, (b1, b2, b3, b4) = (β_{2j−1}, …, β_{2j+2}),

where b3 − b2 = #{u ∈ U : u = 2j} etc. Derivation: list the four step types of pairs j, j+1 that leave exactly pin j
pending after pair j and nothing after pair j+1; the shift of pin j's cell from the canonical cell is one of the six
values. "σ form plus non-adjacent crossings" agrees with dpm.py's iso mode on every word with n = 12 (3,392 words)
and:

| n | words | σ form + isolated crossings fails |
|---|---|---|
| 14 | 28,606 | 0 |
| 16 | 248,158 | 12 (exactly the 12 hard words of `../pin/hard16.py`) |
| 18 | 2,200,781 | 390 |

**Chain length (run.py, ex.py):** the 12 hard words at n = 16 and all 390 failures at n = 18 have L = 2. Random
samples: n = 40, 11 of 3,000 have L = 2; n = 80, 8 of 800 have L = 2; none have L ≥ 3.

**A family with L = 3, and no growth beyond it:**
w_k = `2 1 0 −1 (2 2 1 0 −1 −2 −2)^k 1 0 −1 −2` (k + 2 hills, n = 7k + 8):

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| width | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| L | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |

Allowing width 2 does not lower L for k ≤ 10. Words built from a first, k middle and a last hill of the 12 hard words
(blocks.py; 6 first, 7 middle, 3 last hills): all 126 words for k = 1 and all 882 for k = 2 have L ≤ 2. Restricted to the
2 middle hills `2 2 1 0 −1 −2 −2` and `2 2 1 0 0 −1 −2 −2` (with 2 first and 2 last hills), all words for k ≤ 4 have L ≤ 3. Local search (climbL.py) from w_3 and from random L = 2 words at n = 24, 40
found nothing with L ≥ 4.

## Verdict

The handoff looks **bounded**: one pending pin at a time, carried through at most 3 consecutive pairs, in every test.
Neither number grows with the number of hills in the tested ranges. This is the opposite of the cut-state branch,
where the memory needed grew with slack. It suggests:

**Conjecture (tested only).** Every valid word with letters in [−2, 2] has a pinned split (Theorem M with one free
chain) of width ≤ 1 and chain length ≤ 3.

Proved would give all of [−2, 2] by the parity theorem. A proof needs an explicit mass rule for chains of 2 and 3
crossings (cob.py does length 1) and the cobweb argument of `../pin/REPORT.md` §3 with that rule.

**Caveats.** dp.py is checked against brute-force pinned splits (cl.py) only for n ≤ 11 (val.py); cl.py lets the pins
take the rows and the columns in any order. Odd completion counts were checked independently for the 7 width-1 words at
n = 14 and the 12 at n = 16 (odd.py). For longer words,
"has a split" is the DP's word. L = 3 at k = 3 may also hide a larger L for other families; only the families above
were searched.

## Recheck (each under 10 minutes)

```
cd agents/cluster
python3 run.py hard          # 12 hard words, L = 2 each (< 1 s)
python3 fam.py 6             # family w_k, k <= 6 (about 1 min)
python3 cob.py 14            # isolated crossings, every word at n = 14: 0 failures (about 4 min)
python3 val.py 10            # DP vs brute force, 0 mismatches (< 1 s)
```
Longer runs: `python3 cob.py 16`, `python3 ex.py 18` (about 15 min), `python3 widths.py 16`, `python3 fam.py 10 7`.
