# What the proved restrictions leave, and a test of "radius two" (Claude, 2026-12-24)

Written from the statements in the reports, not from their code. Sums are row + column counted from 0;
letter `e_i = t_i − 2i`. "Unsplit" = positive slack at every internal cut.

## 1. Survivors
For every unsplit valid list we test whether the proved results rule it out as a **smallest** counterexample:
band ±4 (bothends), inner slack ≥ 3 and a letter ≥ 3 before one ≤ −3 (lift), a letter ≥ 5 in the first six and
≤ −5 in the last six (depth), the ordered excess theorem (depth/EXCESS), the gap theorem (firing) and both
dense-subset conditions (absorb). Not used: arms, frames, slack-3 dip results, one-hill and no-crossing families.

| n | unsplit lists | left (24 Dec) | left with PR #79 (26 Dec) |
|---|---|---|---|
| ≤ 14 | 66,054 at 14 | 0 | 0 |
| 15 | 223,971 | 11 | 2 |
| 16 | 767,174 | 113 | 5 |
| 17 | 2,651,771 | 873 | 52 |
| 18 | 9,240,766 | 7,197 | 221 |
| 19 | 32,436,016 | 50,548 | 2,182 |

PR #79 adds: at most two gaps > 2, and the shortening lemma for one block (both lines, both orientations).
The two left at 15 are `3 5 4 3 2 1 0 1 0 −1 −2 −3 −4 −5 −4` and its reflection. These lists are solvable (the
conjecture is checked through 22); they are what a proof still has to cover. Correct only if all the cited proofs are.

The same program brute-forces all permutations at small n (here n ≤ 5; run with `if(n<=9)` it passed through 9):
every dense list (gaps ≤ 2, repeats allowed, right total) is solvable, and the maximum of Σ|row − column| equals
the partition minimum of agents/distance for every valid distinct list.

    g++ -O3 -march=native agents/survivors/survivors.cpp -o /tmp/s && /tmp/s 17

## 2. Radius two (true through 13, FALSE in general)
**Refuted by PR #77** (agents/walls): at n = 343 a solution needs a move of at least 3. Checked separately here:
`python3 agents/survivors/wall.py` builds the board from the report and an LP finds no repair within radius 2, even fractional.
The small-size test below stays correct; it was misleading.

Question from agents/radius: start from **any** solution of a valid list of distinct sums; raise the smallest
sum by one, lower the largest by one, and suppose the result is again valid with distinct sums. Is there a solution
of it in which no coordinate of any stone moves by more than 2 (stones as unordered pairs)?
Yes for all 5,394,435 starting solutions at n = 13 and all smaller ones (up to orientation of cycles).
Radius 1 suffices for all but 27,282 of them; it first fails at n = 7. Split starting lists are included.

    g++ -O3 -march=native agents/survivors/radius.cpp -o /tmp/r && /tmp/r 12     # argument: one size
