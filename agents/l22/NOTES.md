# l22: letters in [-2, 2] via odd splits (working notes)
- Target: every valid word with letters in [-2,2] solvable. Proved already: one hill (Thm A/H). Open: several hills.
- l22.py N: every (s1, m) with multi-hill [-2,2] middle has an extreme split of 1^s1 m (-1)^s2 inside m, n <= 11 (109 pairs, mostly |S|=2 RR).
- Segment form (bal.py): for letters in [-2,2], an I-split (REPORT2 Prop 1, interleaved pairing) is S = k_1<..<k_m with
  A_0 >= 0, A_m <= 0 and e_{k_j} + P(A_{j-1}) = N(A_j). Exists for all no-tight-cut words n <= 12; fails for 7 of 28,606 at n = 14
  (e.g. 2 1 0 -1 2 1 0 -1 -2 0 1 0 -1 -2), which have 3-stone RR-splits with non-interleaved pairing (S = 3,5,14; N = 11,9,6,4,2,0
  paired (11,9),(6,2),(4,0) against u = 20,8,4).
- **σ form (proved by telescoping):** the segment equations e_{k_j} + P(A_{j-1}) = N(A_j) are equivalent to N(A_j) = σ(k_j) for every j
  (σ(k) = slack through stone k), plus A_0 >= 0, A_m <= 0. Equivalently σ(k_{j+1}) = P(A_j) + e_{k_{j+1}}.
- General pairing, letters in [-2,2]: with T_i = #letters in segments of level > i (level = #S after), N_{2i-1} = T_{i-1} - x_i + y_i,
  N_{2i} = T_{i-1} - x_i - z_i + w_i (x,z = #2, #1 at level i; y, w = #(e<=-1), #(-2) at level i-1). Non-interleaved pairings
  mix levels, so they need T_{i-1} ~ T_i: they only help across short gaps (|A| <= 2). Seen in the n=14 failures (gap A_1 = (-1)).
