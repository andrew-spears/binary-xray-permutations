# Marked stones: two-colour parity certificates (full explainer)

This file is meant to be read on its own. It explains the work in `agents/marked/` (December 2026): what is proved,
what is only tested, what failed, and how to recheck everything. `REPORT.md` is the short version.
**The conjecture is still open. Everything labelled "tested" is computation over a stated range, not proof.**

---

## 0. Setup and notation

- Board n × n, rows and columns numbered 0..n−1 in this file (0-based).
- An arrangement is a set of n distinct targets. Stone k (k = 1..n, targets increasing) must sit on a cell (r, c) with
  r + c = t_k. In repo terms t_k = b_k − 2 = d_k + n − 1, where d_k is the diagonal and b_k the 1-based target.
- A **solution** puts every stone on its line with all rows distinct and all columns distinct (a permutation).
- **Landau / valid:** Σ_{i≤k} t_i ≥ k(k−1) for k < n, with equality at k = n. Equivalently t is the score vector of a
  *tournament with draws* on n players (2 points for a win, 1 each for a draw). The conjecture: every valid t (with
  distinct entries) has a solution.
- **Letters:** e_k = t_k − 2(k−1) (equivalently b_k − 2k). The word e_1 … e_n satisfies e_{k+1} ≥ e_k − 1. Slack
  σ_k = e_1 + … + e_k. Valid ⇔ σ_k ≥ 0 for all k and σ_n = 0. **No tight cut** ⇔ σ_k > 0 for k < n (other words split
  into smaller problems, so they are skipped in all tables).
- **Hill:** a stretch of the word that rises (letters ≥ 0) and then falls (letters ≤ 0). Here hills are counted by
  `hillstarts` in `hillrule.py`: stone 1 starts a hill, and so does every positive letter whose previous nonzero letter
  is negative. Example: 2 1 0 −1 0 0 2 1 0 −1 −2 0 1 0 −1 −2 has 3 hills, starting at stones 1, 7, 13.
- The **centre** word of size n: D = {−⌊n/2⌋, …, ⌊n/2⌋} (without 0 if n is even), word m, m−1, …, 1, (0), −1, …, −m.

## 1. Background: weighted solution counts over F_4 (proved earlier, agents/thirds)

Work in characteristic 2. Let a(x) = ∏_{i<j} (x_i + x_j). In characteristic 2 the Vandermonde determinant equals the
permanent, so a(x) = Σ_{σ ∈ S_n} ∏_i x_i^{σ(i)}. For weights u_i,

  a(ux)·a(x) = Σ_{σ,τ} ∏_i u_i^{σ(i)} x_i^{σ(i)+τ(i)},

and the coefficient of x^t is **F(u) = Σ_{solutions} ∏_k u_k^{row(k)}** (σ = rows, τ = columns). So F(u) ≠ 0 for any u
implies a solution exists. Also a(ux)a(x) = ∏_{i<j} (u_i x_i² + (u_i + u_j) x_i x_j + u_j x_j²): picking x_i² means i
beats j, x_j² means j beats i, x_i x_j means a draw. So F(u) counts tournaments with draws and scores t, with weights.

**Theorem 1 (agents/thirds/REPORT.md, proved).** In F_4 = {0, 1, ω, ω²}, ω² + ω + 1 = 0, give each stone a colour
u_k ∈ {1, ω, ω²}. Then F(u) = τ(u) · ∏_k u_k^{−t_k}, where τ(u) ∈ {0,1} is the parity of the number of tournaments with
score t in which **every draw is between two players of different colours**.
Proof: substitute x_i = y_i/u_i²; the middle coefficient becomes (u_i + u_j)u_i u_j ∈ {0, 1}.

So: **if some colouring has τ(u) = 1, the arrangement is solvable.** With one colour no draws are allowed and only the
evenly spaced arrangement has τ = 1 (an ordinary tournament count with given scores is odd iff the scores are those of
the transitive tournament, 0, 2, 4, … in our 2-points-a-win units).

Practical test: write u_k = ω^{c_k}; let N_j = #{solutions with Σ_k c_k row(k) ≡ j (mod 3)}. Then F(u) ≠ 0 iff
N_0, N_1, N_2 are not all of the same parity.

## 2. New: two colours = a marked set B

Use only colours 1 and ω: the stones coloured ω form the **marked set B**, the rest is B̄. Write τ(B).
Draws are allowed only between a marked and an unmarked player.

### 2.1 τ(B) as a matrix count (derived here; checked)
Games inside B and inside B̄ are decisive. Fix the outcomes of all cross games: M_pq ∈ {0, 1, 2} = points that p ∈ B
takes from q ∈ B̄. What remains is an ordinary tournament inside B and one inside B̄, with the residual scores
  B: t_p − Σ_q M_pq,  B̄: t_q − Σ_p (2 − M_pq).
Each count is odd iff the residual scores are exactly {0, 2, …, 2|B|−2} (resp. {0, 2, …, 2|B̄|−2}), and then it is 1. So

  **τ(B) ≡ #{ M : B × B̄ → {0,1,2} with both residual score sets transitive }  (mod 2).**

No permutations, no tournaments: just 0/1/2 matrices with prescribed residual row/column sums.
Checked against solution counts for every valid word and every B, n ≤ 6 (1,780 cases, `python3 p1m.py`).

### 2.2 As a determinant (for computation)
Sum over the bijection q ↦ residual value 2c(q). Since the sum is mod 2, it is a permanent = determinant over
F_2[x_p : p ∈ B]: rows q ∈ B̄, columns c = 0..|B̄|−1, entry
  W_s = Σ_{M ∈ {0,1,2}^B, Σ M = s} ∏_p x_p^{M_p}, s = 2c − t_q + 2|B| (0 if s ∉ [0, 2|B|]),
and τ(B) = Σ_{ρ} [∏_p x_p^{t_p − 2ρ(p)}] det, over the bijections ρ : B → {0..|B|−1}.
For |B| = 2 the entries are 1, 1+x, 1+x+x², x+x², x²; their generating function is (1+y+y²)(1+xy+x²y²).
Each row has at most |B|+1 nonzero entries (a band), so `marked.py` computes τ(B) by a DP over the rows with
polynomial weights. Checked against solution counts for |B| ≤ 3, n ≤ 7 (1,706 cases, `python3 marked.py verify 7`).
It runs up to n ≈ 30 for |B| ≤ 4 (listing solutions stops near n = 13).

### 2.3 Band condition (necessary; proved by 2.1)
Each unmarked q must get a residual in [t_q − 2|B|, t_q], and the residuals of B̄ are 0, 2, 4, … in order. With
β_q = #(marked stones before q), the i-th unmarked stone is q with i = q − 1 − β_q, so the condition is
  **e_q + 2β_q ∈ [0, 2|B|] for every unmarked q** (plus a mild condition on the marked stones' residuals).
This is exactly the pin condition 0 ≤ U ≤ 2m of the pinned-stones method (Notes 9.3) with B as the pins. So a marked
set is a set of pins, but **no cells are chosen for the pins**; τ(B) sums over all ways at once.

### 2.4 One marked stone (known: Proposition 3 of agents/thirds)
With B = {p} the band condition is also sufficient: every band-feasible single stone has τ = 1 (closed form
c·u^a(1+u)^b). For one-hill words with letters in [−2, 2] the stones that work are exactly an interval: from the
hill's last positive letter to its first negative letter (tested n ≤ 11, `single.py`).

## 3. Data: how many marked stones are needed

Least |B| with τ(B) = 1, over all valid words without tight cut (`least.txt`, from `python3 marked.py least 13`):

| n | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|
| words | 21 | 61 | 184 | 573 | 1,835 | 5,969 |
| least \|B\| = 1 | 20 | 52 | 137 | 357 | 935 | 2,447 |
| least \|B\| = 2 | 1 | 9 | 47 | 216 | 899 | 3,487 |
| least \|B\| = 3 | 0 | 0 | 0 | 0 | 1 | 35 |

Words that need 3 at n = 12 include 1 1 0 −1 3 2 1 0 −1 −2 −3 −1 and 1 4 4 3 2 1 0 −1 −2 −3 −4 −5.

**Centre words** need a growing number (`python3 centre.py 13`):

| n | 3–6 | 7, 8 | 9, 10 | 11, 12 | 13 |
|---|---|---|---|---|---|
| least \|B\| | 1 | 2 | 2 | 3 | 3 |
| a working B (stones) | {1} or {2} | {1,3} | {2,4} | {1,3,5} | {2,4,6} |

So least |B| = ⌊(n+1)/4⌋ for the centre (tested n ≤ 13), with B = every other stone from the top. This matches the band
condition exactly: the lowest centre score is (n−1)/2, and residual 0 needs (n−1)/2 ≤ 2|B|.

**Band minimum vs least |B|** (`band.py`, `band12.txt`): the smallest |B| allowed by the band condition is enough for
every word with n ≤ 11. It fails for 6 words at n = 12 (e.g. 2 2 2 3 2 1 0 −1 −2 −3 −4 −2: band allows 2, needs 3)
and for the zero-run word z_0 (n = 13). Among band-feasible pairs about half work; lexicographically first or last
feasible pair works for 30 of 47 words at n = 9 (`rule.py`). The matrix τ({p,q}) has F_2-rank 2–8, and its
hill-1 × hill-2 block in two-hill words has rank 1–3 (`rank.py`, `cross.py`), so pair values are not products of
single-stone data.

## 4. Main finding: the zero-run family needs only 3 marked stones

z_z = 2 1 0 −1 0^z 2 1 0 −1 −2 0^z 1 0 −1 −2 (n = 2z + 13, 3 hills). In the pinned-split branch (PR #31,
agents/cluster) this family needs pinned chains of length ⌊(z−1)/3⌋ + 2, unbounded, which killed that approach.

For marked stones (`python3 zztau.py 8`, `zztau.txt`), for every z = 0..8 (n = 13..29):
- no pair works (16 band-feasible pairs, all even);
- 3 marked stones work, e.g. {1, z+5, 2z+10}, which is the first stone of each hill (z = 0: {1, 5, 10}).

So the marked-stone certificate stays bounded on exactly the family where pinned splits grow. Pin sets found by the
pinned-split program are τ-odd for every [−2, 2] word up to n = 11 (`pinvstau.py`) but not for z_0, z_6, z_7
(`zzpins.py`), so the two methods are genuinely different.

## 5. Conjecture for letters in [−2, 2]

**Conjecture (tested only).** Every valid word with letters in [−2, 2] and h hills has a marked set B with |B| ≤ h and
τ(B) = 1. (By Theorem 1 this would prove the conjecture for the whole [−2, 2] class.)

Evidence:
- exhaustive n ≤ 12 (`hillbound.py 12`, `hillbound.txt`): one hill always 1; two hills always 2; the 2 + 18 three-hill
  words at n = 11, 12 need only 2;
- the 12 hard words at n = 16 (the ones that need pinned chains of length 2): exactly 3 each (`hard16_tau.txt`);
- 2 1 0 −1 (2 2 1 0 −1 −2 −2)^k 1 0 −1 −2 for k = 1, 2 (n = 15, 22): 3 and 4 = h;
- z_z for z ≤ 8: 3 = h;
- random words (`rnd3.py`, `rnd_tau.txt`): 90 words with 3 hills at n = 16, 18, 20 (80% need only 2), 10 words with
  4 hills at n = 20 (need ≤ 3).

Outside [−2, 2] the bound "≤ number of hills" is false: the centre word is one hill and needs ⌊(n+1)/4⌋.

**What is missing:** a rule for which stones to mark. "One summit stone per hill" (last positive letter, or first
negative letter, of each hill) works for every one-hill word but only for 119 of 246 two-hill words at n = 11 and
10 of 21 hard words (`summit.py`). So the choice in one hill depends on the other hills, as with pins.

### 5.1 Restricting to summit stones fails (added later; card summitbox, red)
Choosing one stone from each hill's summit interval, in some combination, works for every word up to n = 11 and in
every random test, but fails for 4 words at n = 12 (e.g. `1 1 2 1 0 −1 −1 1 0 −1 −2 −1`). There the working pairs are
two shifted rectangles: summit 1 with stones just after summit 2, or summit 2 with stones just before summit 1.
Which summit pairs work is not determined by the summits, the valley and their slacks (REPORT.md, "Summit transversals").

## 6. Why this might matter, and open questions

- Every earlier route stalled when hills interact; the pinned-split route stalled because the information carried
  between hills grows along zero runs. The marked-stone certificate needs no cells, no chains and no waits, and on the
  families that broke the pinned splits it stays at one stone per hill.
- Natural next problems:
  1. Two hills: find a closed form for τ({p, q}) (a 2-row matrix count) and a rule for a working pair.
  2. Carry it hill to hill: is there a finite "state" passed between hills (the band DP has a finite column window, but
     polynomial weights) that makes a hill-by-hill induction possible?
  3. General letters: is least |B| governed by the band condition plus a small correction? (It is exactly the band
     minimum for n ≤ 11.)
  4. An involution argument cancelling all but one matrix M for a well-chosen B.

## 7. Files and rechecks (run from agents/marked/, each under 10 minutes)

| file | what |
|---|---|
| `marked.py` | τ(B) by band DP; `verify N` (vs solutions), `least N` (least \|B\| table) |
| `p1.py`, `p1m.py` | brute-force solutions and F_4 checks; matrix-count formula check |
| `band.py` | band condition; band minimum vs least \|B\| |
| `centre.py` | centre words |
| `zztau.py`, `zzpins.py` | zero-run family: least \|B\|; τ of pinned-split pin sets |
| `hillrule.py`, `hillbound.py`, `hardtest.py`, `rnd3.py` | hills; least \|B\| vs hills (exhaustive, hard words, random) |
| `single.py`, `summit.py`, `rule.py`, `rank.py`, `cross.py`, `pinvstau.py` | rule searches (all negative) |
| `p1b.py`, `p1c.py`, `p2.py`, `p3.py` | checks for the offline handout |
| `handout/problems.pdf` | offline notes: this problem, symmetric D as Skolem-type pairing, the zero-run family |

Rechecks: `python3 p1m.py` · `python3 marked.py verify 6` · `python3 band.py 10` · `python3 zztau.py 4` ·
`python3 hillbound.py 10` · `python3 centre.py 12` ·
`python3 hardtest.py hard16.txt 12` (hard16.txt = the 12 hard words from agents/cluster).
