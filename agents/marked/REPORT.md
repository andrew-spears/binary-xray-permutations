# marked: two-colour certificates (one colour = a marked set B of stones)

Status: tested only, no proof. Builds on `agents/thirds/REPORT.md` Theorem 1 (proved) and Proposition 3.
Conventions: t_k = b_k − 2 = e_k + 2(k−1) (0-based row + column); "B works" means τ(B) = 1, where τ(B) is the parity
of the number of tournaments with score t whose draws are all between a player in B and a player outside B.
τ(B) = 1 implies a solution exists (Theorem 1 with u = ω on B, 1 elsewhere).

## 1. τ(B) as a band count (derived; checked)
Games inside B and inside the rest can't be drawn, and an ordinary tournament count with given scores is odd iff it is
transitive. So τ(B) ≡ #{M : B × B̄ → {0,1,2}} with residual scores of B̄ (t_q − Σ_p (2 − M_pq)) = {0, 2, …, 2|B̄| − 2}
and residual scores of B = {0, 2, …, 2|B| − 2} (mod 2). As a determinant: rows q ∈ B̄, columns c = residual 2c, entry =
Σ_{M ∈ {0,1,2}^B, ΣM = s} ∏ x_p^{M_p}, s = 2c − t_q + 2|B|, then the coefficient of ∏ x_p^{t_p − 2ρ(p)} summed over ρ.
`marked.py tau` computes it by a DP over rows. Check: `python3 p1m.py` (matrix count vs solution count, all B, n ≤ 6:
1,780 cases, 0 mismatches); `python3 marked.py verify 7` (DP vs solutions, |B| ≤ 3, n ≤ 7: 1,706 cases, 0 mismatches).

**Band condition (necessary, proved by the above).** If τ(B) = 1 then e_q + 2·#(B before q) ∈ [0, 2|B|] for every
q ∉ B — the pin condition 0 ≤ U ≤ 2m of Notes 9.3, with B as the pins.

## 2. Least |B| (exhaustive over valid words without tight cut)
| n | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|
| words | 21 | 61 | 184 | 573 | 1,835 | 5,969 |
| least |B| = 1 / 2 / 3 | 20/1/0 | 52/9/0 | 137/47/0 | 357/216/0 | 935/899/1 | 2,447/3,487/35 |
Source `least.txt` (`marked.py least 13`). The centre words need ⌊(n+1)/4⌋, with B = every other stone from the top
({1,3}, {1,3}, {2,4}, {2,4}, {1,3,5}, {1,3,5}, {2,4,6} for n = 7…13; `centre.py 13`).

**Band minimum = least |B|** for every word n ≤ 11; fails for 6 words at n = 12 (e.g. 2 2 2 3 2 1 0 −1 −2 −3 −4 −2:
band allows 2, needs 3) and for z_0 at n = 13 (`band.py 12`, `band12.txt`). With |B| = 1 every band-feasible stone works
(this is Prop. 3); with |B| = 2 about half of the band-feasible pairs work and no lex/simple rule picks one (`rule.py 9`).
The pair matrix τ({p,q}) has F_2-rank 2–8, and the hill-1 × hill-2 block of two-hill words has rank 1–3, so τ on pairs
is not a product of one-stone data (`rank.py`, `cross.py`).

## 3. The zero-run family needs only 3 marked stones (the main finding)
z_z = 2 1 0 −1 0^z 2 1 0 −1 −2 0^z 1 0 −1 −2 needs pinned-split chains of length ⌊(z−1)/3⌋ + 2 (cluster report).
Here: for z = 0 … 8 (n = 13 … 29) the least |B| is 3 (no pair works, 16 band-feasible pairs), and B = (first stone of
each hill) works, e.g. {1, z+5, 2z+10} … (`zztau.py 8`, `zztau.txt`). So the colour certificate stays bounded where
the pinned-split chain does not. Pinned-split pin sets are not always τ-odd: they are for every [−2, 2] word n ≤ 11
(`pinvstau.py 11`), but not for z_0, z_6, z_7 (`zzpins.py`).

## 4. Letters in [−2, 2]: at most one marked stone per hill
Least |B| ≤ number of hills h for every [−2, 2] word tested:
- exhaustive n ≤ 12 (`hillbound.py 12`): one hill always 1; two hills always 2; three hills 2 (18 words at n = 12);
- the 12 hard words at n = 16 (all need pinned chains of length 2): least |B| = 3 = h each (`hardtest.py`, `hard16_tau.txt`);
- 2 1 0 −1 (2 2 1 0 −1 −2 −2)^k 1 0 −1 −2, k = 1, 2: |B| = 3, 4 = h;
- z_z, z ≤ 8: |B| = 3 = h (§3);
- random words (`rnd3.py`, `rnd_tau.txt`): n = 16, 18, 20 with 3 hills (40 + 30 + 20 words): |B| = 2 for 80%, 3 for the rest;
  n = 20 with 4 hills (10 words): |B| ≤ 3.

**Which stone.** One hill: the stones that work are exactly an interval, from the hill's last positive letter to its
first negative letter (n ≤ 11, `single.py`; consistent with Prop. 3). Several hills: taking that summit stone in every hill
works for only about half the two-hill words (119 of 246 at n = 11) and 10 of 21 hard words (`summit.py`). So the choice
in one hill depends on the others, as with the pins; no rule found.

**Conjecture (tested as above):** every valid [−2, 2] word with h hills has a set B, |B| ≤ h, with τ(B) = 1.
Unlike the pinned-split conjecture, nothing here grows along zero runs.

## Recheck (each < 10 min, from this directory)
`python3 p1m.py`; `python3 marked.py verify 6`; `python3 band.py 10`; `python3 zztau.py 4`; `python3 hillbound.py 10`; `python3 centre.py 12`.

## handout/
`problems.pdf` (+ .tex): offline notes for Andrew with three pen-and-paper problems (this one, symmetric D as a
Skolem-type pairing, the zero-run family). p1/p1b/p1c/p2/p3.py are its checks.
