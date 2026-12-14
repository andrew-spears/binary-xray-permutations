# rowsets: universally good solutions for the minimal-move repair (working notes)
- G(D) = solutions of D that satisfy the Claim 3 window (hallwalk) for EVERY move out of D at once.
- one.py: G(D) nonempty for every D with a move, n <= 9 (smallest share 0.093 at n = 9).
- gclose.py: L2 (for a move P -> D, some p in G(P) has a repair in G(D)): all moves n <= 9; n = 10 fails for 2 of 3,756 moves
  (first P = (-8,-6,-4,-2,-1,1,3,4,5,8), move (-4,1)); L3 (some parent works) all D n <= 10. G empty never (n <= 10).
- L1 (every p in G(P) works) fails from n = 7. hfix.py: no self-sustaining class with "every member, every move" from n = 7.
- l1fail.py: in L1 failures the violated D-moves are almost always new ones (an end moved): 324 of 340 at n = 8.
- gfirst.py: the first-run parent satisfies L2 for every D, n <= 9.
- Static row-sum sets (rs.py, mv.py): for move pairs the gaps of {r_x + r_y} are 1, 2 or 4 (4 only for two values);
  loop reflections do not give local ascent (asc.py).  sum r*c is constant over solutions (sum d^2 fixed).
