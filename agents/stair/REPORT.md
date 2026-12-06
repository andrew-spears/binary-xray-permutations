# NOTHING (2026-12-03): ∅·(staircase) is Theorem D up to a small set, but that does not describe U(s)

Option 1 of the T11 check-in: describe ∅·x for the steepest beginnings x = (j,) a, a−1, …, 1 and see how much of
U(s) = I_1(s) ∩ I_0(s)ᵀ it explains. Notation of `docs/notation.md`; Theorem D = the proved Landau-type necessary
condition of `../damage/` (`landau_lib.viol`). Nothing new is proved here.

**Direct model** (`direct.py`, agrees with `../notation/dimfrac.py`): ∅·x is the set of (λ|μ) whose row set R and
column set C (r_i = λ_i + k + 1 − i, k = |x|) admit a bijection with sums exactly b_i = 2i + e_i. For a legal word the b_i
increase, so ∅·x depends only on the set B(x). The full staircase k … 1 has B = {k+2, …, 2k+1}.

## 1. The staircase alone (tested, k ≤ 5)
`python3 thmd.py "3 2 1" "4 3 2 1" "5 4 3 2 1" "2 4 3 2 1" "4 4 3 2 1" "3 3 2 1"` (seconds):

| word | ∅·x | Theorem D allows | allowed, not reached |
|---|---|---|---|
| 3 2 1 | 27 | 28 | 1 (21\|21) |
| 4 3 2 1 | 151 | 160 | 9 |
| 5 4 3 2 1 | 982 | 1044 | 62 |
| 2 4 3 2 1 | 487 | 566 | 79 |
| 4 4 3 2 1 | 832 | 927 | 95 |
| 3 3 2 1 | 122 | 140 | 18 |

Everything reached lies in the k × k box and satisfies Theorem D (a theorem). The parity count (even sums need
two odd or two even lines, `par.py`) removes only 0–4 of the exceptions. So ∅·(staircase) = Theorem D region minus
6–14 %. I found no rule for that remainder: at k = 4 it is 21|331, 21|421, 221|32, 311|311, 311|32 and swaps.

## 2. Why this does not describe U(s)
- **Landau envelope** (`env.py`, exact by a DP over beginnings): Env_l(s) = ∩ over all beginnings x of the
  Theorem-D-allowed sets. It always contains I_l(s), but is far larger on the binding side:
  |Env_1| = 160, 364, 566 against |I_1| = 18, 22, 32 at s = 10, 11, 12. (On the 0 side: 235, 476, 711 against
  190, 340, 518.) `python3 env.py ../fat/dump22.txt 22 12` (1 min).
- **Adding parity and the exact flat sets does not close the gap** (`dpar.py`, all nonnegative words ending in 1,
  at most s + 2 letters). At s = 8: Theorem D + parity over all words leaves 80 states, and also intersecting with the
  exact ∅·x of every word with letters ≤ 1 leaves 77, against |I_1(8)| = 18. At s = 10: 112 against 18.
- **What removes the rest:** greedy over exact sets at s = 8: `1 0 0 0 0 0 1 3 2 1` (17 states), `3 2 2 1` (11),
  `2 1 1 1 2 1` (8), `1 0 0 0 0 0 3 2 1 1` (6), … Theorem D for these words only sees the last few letters. The binding
  words are staircases placed after a long flat start, which puts them on a larger board.

So the extra restriction is the damage a staircase does to the flat-start family G(s′). That is the open question
of `../damage/` and `../universal/REPORT4.md`, whose Theorem-D-sufficiency card is red. This option reduces to that
line rather than giving a new description.

## Recheck (under 10 minutes total)
    cd agents/stair
    python3 thmd.py "3 2 1" "4 3 2 1" "5 4 3 2 1"     # §1
    python3 env.py ../fat/dump22.txt 22 12            # §2 envelope, ~1 min (dump from ../fat, bound 22)
    python3 dpar.py 8 ../fat/dump22.txt               # §2, 6 s;  dpar.py 10: ~2 min

## 3. Follow-up (2026-12-06): G after the flat start, then hills — NOTHING
`flatcut.py`. Split every nonnegative beginning ending in 1 as x = f t, f = longest prefix with letters ≤ 1. Replace
∅·f by G(σf) (inside it, l2sets Theorem 0) and set J(s) = ∩_x G(σf)·t ⊆ I_1(s). A *hill* of t is a maximal run of
letters ≥ 2; J_k uses only beginnings with at most k hills.

| s | \|I_1\| | \|J\| | J_1 | J_2 | J_3 |
|---|---|---|---|---|---|
| 8 | 18 | 16 | 22 | 16 | 16 |
| 9 | 12 | 10 | 32 | 14 | 10 |
| 10 | 18 | 18 | 30 | 20 | 18 |
| 11 | 22 | 20 | 38 | – | – |

- Replacing ∅·f by G loses only 2 states (3|41, 22|311, 111|41111 and swaps at s = 8, 9, 11). So the 1-side is
  essentially "G(s′), then the steep tail".
- One hill is never enough, and the number of hills needed grows (3 at s = 9, 10). This is the same growing memory
  as `../universal/REPORT.md`, now with each hill (slack ≥ 3) cutting further. A description of U(s) therefore has to
  handle G(s′)·t for tails with about s/3 hills; a staircase-by-staircase formula cannot be exact.

Recheck: `for s in 8 9 10; do python3 flatcut.py $s ../fat/dump22.txt; done` (about 1 minute; s = 11 about 4 minutes).
