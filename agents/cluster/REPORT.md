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

**Update: the chain-length part is false (z_z family, part 2 below); width 1 still holds.** The handoff looks **bounded**: one pending pin at a time, carried through at most 3 consecutive pairs, in every test.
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


## Proof attempt, part 1: the chains written out (gadgets.py, gcat.py, sub.py)

**Setup.** Pins k_1 < … < k_m, β-pair (x_s, y_s) = (β_{2s−1}, β_{2s}) of pin s, and
ε_s = d_{k_s} − x_s − y_s − 2s (= e_{k_s} + P(G_{s−1}) − N(G_s) for letters in [−2, 2]). The canonical form is ε ≡ 0.
Write E_s = ε_1 + … + ε_s; then pin s+1 sits where N(< k_{s+1}) = P(≤ k_s) − E_s ("pin s lands short by E_s").

**Catalogue (exact).** `gadgets.py L` lists every chain of length L: pair types and matchings for pins j … j+L that
start and end with nothing pending, with one pin pending after each of the first L pairs and width ≤ 1. Each chain
fixes ε_j … ε_{j+L} as linear forms in the chain's β's, B_0 … B_{2L+1} (B_{2t}, B_{2t+1} = β-pair of pin j+t). The
counts of distinct ε vectors are 8, 140, 2,524 for L = 1, 2, 3 (6, 66, 756 distinct linear parts). This is a finite
symbolic enumeration, so it is exact, not sampled.

**Lemma (finite check, short.py).** In every chain of length ≤ 3, each intermediate offset E_t is a sum of window
counts #{u ∈ U : a ≤ u < b} = B_b − B_a plus a constant in [0, 6]. So E_t ≥ 0: inside a chain no pin lands long,
only short or exact. The chain ends with E = 0.

**Check.** gcat.py decides "split with chains from a given catalogue". With the full catalogue it agrees with run.py at
L = 3 on every word for n ≤ 12 (3,392 words) and accepts all 39 words of pm_in.txt (n = 14, 16, 18).

**Empirical reduction (sub.py; test set = 7 width-1 words at n = 14, 239 at n = 16, the 390 at n = 18 where chains of
length 1 fail, and the family w_k for k ≤ 3; 639 words).**

| chains allowed | size (L = 0, 1, 2, 3) | failures |
|---|---|---|
| length ≤ 1 | 1, 8, 0, 0 | 405 |
| length ≤ 2 | 1, 8, 140, 0 | 1 (w_3) |
| every E_t one window count + c, c ≤ 1 | 1, 6, 38, 250 | 0 |
| every E_t one window count (any c) | 1, 7, 88, 1,122 | 0 |
| every E_t > 0 | 1, 7, 125, 2,203 | 0 |

With the "one window count + 0 or 1" catalogue, a greedy pass over the 639 words uses only 31 chains (used1.txt).
Most common: L = 1 with E = #{U ∈ [β_{2j}, β_{2j+2})} + 1 (i.e. −B1 + B3 + 1), and an L = 3 chain with
E = (B3 − B0) + 1, B4 − B2, (B6 − B5) + 1.

**Sharper conjecture (tested on the 639 words; random words below).** Every valid word with letters in [−2, 2] has a
pinned split whose chains have length ≤ 3 and every intermediate offset of the form #{u ∈ U : window} + c, c ∈ {0, 1}.
Random words (rndc.py): n = 24, 400 samples (seed 1): 396 width 0, 4 need chains, all 4 fine with this catalogue;
n = 40, 200 samples (seed 2): 191 width 0, 9 need chains, all 9 fine.

**What a proof still needs.** The windows depend on the gaps after the chain, so each chain condition is
self-referential (where pin j+t+1 sits changes the count it must equal). The two-hill proof handled one such condition
by a discrete intermediate-value argument (running mass moves by 0, 1, 2). The open step is the same argument for a
landing target "T − (window count) − c, c ∈ {0, 1}" when a −2 skips T: show that as the next pin moves right, the target
and N(< k) cross without both skipping. Not done.

## Proof attempt, part 2: the chain-length bound is false (NOTHING for L <= 3; new lead, tested)

**Counterexample to "chain length <= 3".** The two-zero-run family
`z_z = 2 1 0 -1 0^z 2 1 0 -1 -2 0^z 1 0 -1 -2` (valid, three hills) has width 1, but its least chain length (run.py) is
1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7 for z = 0..16 (n = 13..45), i.e. L = floor((z - 1)/3) + 2 for z >= 1
(zz.py, zz.txt). Allowing width 2 or 3 does not shorten it (z = 4..7, zzw.py). So the conjecture of part 1 / Verdict
("width <= 1 and chain length <= 3") is **false**, and no finite catalogue of chains (gadgets.py) can work: a pending pin has
to be carried across a zero run with a pin about every 3 zeros. The words are still solved (width 1, odd count by Theorem M,
resting on run.py; brute force is out of reach at n >= 19).

**Local lemma fails too (before the counterexample was found).** Boundary-state game (dead.py): states (k0, k1) with
nothing pending, moves = one catalogue chain.
- c <= 1 catalogue: all 3,392 words at n = 12 have no losing reachable state (dead12.txt); on the 639 test words one word
  has 3 losing reachable states (dead639.txt).
- One zero run, `2 1 0 -1 0^z 2 1 0 -1 -2 0 1 0 -1 -2`: with the first pin forced at k1 = 2, 3 or 4 the least chain length
  grows (3, 3, 4, 4, 4, 5, 5 for z = 4..10 at k1 = 2), while k1 = 1 always needs L = 2 (forced.py). Even the full L <= 3
  catalogue has losing reachable states for z >= 6 (deadzall.txt).
- Rule "first pin at k1 = 1, any continuation" never got stuck on the 639 words (pol639.txt, policy.py) or on the one-run
  family, but on the two-run family it fails outright at z >= 12 (firstzbig.txt), as it must by the counterexample.

**What survives: bounded offsets (tested only, and probably also false).** Drop the chain-length limit and instead bound
how far pending pins, unused rows and unused columns sit from the current pair's sigma-form cell (b1 + s, b2 + s) by D
(runE.py, dtest.py). Least D:

| words | least D |
|---|---|
| 639 test words (all width-1 words n = 14, 16; 390 at n = 18; family w_k, k <= 3) | 1: 33, 2: 606 |
| w_k, k = 1..8 (n <= 64) | 2 for all |
| z_z, z <= 20; three zero runs, z <= 10; unequal runs `0^x`, `0^y`, x, y <= 9 | 2 for all |
| random n = 24 (300), 30 (600), 40 (150), 60 (60) | at most 3 |
| random n = 80 (40), 100 (30) | 5 occurs (1 and 2 words) |

So structured families stay at D = 2, but random words reach D = 5 by n = 80 to 100: with this normalisation the handoff
state is not obviously bounded either. Measuring offsets from the current pair's cell is crude (an unused row from many
pairs back drifts as free letters accumulate), so a better normalisation may still be bounded; untested.

**Branch closed (2026-12-08, Andrew's decision).** Map: card `chainbound` (disproved) under `threehill`.

**Verdict on this sub-branch.** A finite list of chains cannot prove the [-2, 2] class: the chain length is unbounded
(z_z). An induction over hills would need an infinite family of chains (periodic across zero runs), or a state that stays
bounded under a better normalisation than D above.

## Recheck (each under 10 minutes)

```
cd agents/cluster
python3 run.py hard          # 12 hard words, L = 2 each (< 1 s)
python3 fam.py 6             # family w_k, k <= 6 (about 1 min)
python3 cob.py 14            # isolated crossings, every word at n = 14: 0 failures (about 4 min)
python3 val.py 10            # DP vs brute force, 0 mismatches (< 1 s)
python3 gadgets.py 2 | head  # chain catalogue, L = 2 (< 1 s)
python3 short.py             # lemma: offsets inside chains are window counts + c >= 0 (< 1 s)
python3 gcat.py check 10     # catalogue form vs run.py, 0 mismatches (< 1 min)
python3 sub.py 'c<=1'        # sharper conjecture on the 639 test words: 0 failures (a few min)
python3 zz.py 10             # counterexample to L <= 3: L = 5 at z = 10 (a few min)
python3 forced.py            # least L with the first pin forced (about 4 min)
python3 dtest.py zz 12       # offset bound D = 2 on z_z (a few min)
python3 dtest.py rnd 30 600 10   # D at n = 30 (several min)
```
Longer runs: `python3 cob.py 16`, `python3 ex.py 18` (about 15 min), `python3 widths.py 16`, `python3 fam.py 10 7`.
