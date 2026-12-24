# HIT — a unit transfer costs exactly 2k+4 changed edges at maximum distance

For any k ≥ 0 use these lists of **sums**, translating each part by
twice its starting rank (zero based):

    L = 3 4 5 7 8 9
    M = 0 2 4 6 8
    A = -1 1 2 5     B = 0 1 2 4
    Z = -1

Compare `L M^k A Z` and `L M^k B Z`, length `11+5k`. Both are strict,
with prefix slack `S(i)=sum(first i sums)-i(i-1)` equal to 6 after
L and throughout the middle, 1 before Z and zero at the end. The
two changes are +1 and −1, both among the last five labels.

**Proved (finite lemma below).** Both maximum total distances
`sum |row-column|` are `40+24k`. Ignoring orientation of each cell,
the first has a unique maximizing placement and the second has
`5+2k`. The minimum number of labels changing their unordered pair
between maximizers is exactly `4+2k`: at least two in L, two in
**each** M, and two in the last five. Thus a bounded lookahead or
bounded rollback of committed placements cannot maintain optimality,
even with constant middle slack. This does not exclude finite-state
methods keeping alternatives.

**But** losing two units of distance allows a local repair. Relative
to the start of A, replace the last five edges

    (-3,2) (-1,2) (-1,3) (1,4) (3,4)
    (-1,1) (-3,4) (-1,3) (2,2) (3,4)    instead.

These have the same endpoint multiset. Both connect −3 to 1 by a
path (with an extra loop in the second), so even the orientation
outside can be preserved. This loss is sharp for freezing L since
total distance has fixed parity. The obstruction is not to existence.

## Proof and finite lemma

Use two slots per coordinate, slot i worth `floor(i/2)`. Pairing all
slots is sufficient: orient the resulting degree-two graph by cycles.
Write each edge smaller end first. Subtract twice the sum of the
internal cut slacks from total distance. The coefficients of the two
ends in a part followed by h other parts are `-1-2h, 1-2h`. Thus
rearrangement maximizes the expression by giving a part of length r
its next r slots for the smaller ends then r for the larger ones.
This standard allocation has zero cut slacks and distance
`floor(r²/2)` per part. Adding back the slacks gives the stated bound.
Equality requires exactly this allocation **except** that larger
ends and the next part's smaller ends share a pool (equal coefficients);
ties of slot values are immaterial.

`python3 agents/rigid/replay.py` (assertions on, under a second)
checks the following constant graph, not a length cutoff:

* Start with L's smaller ends `0,0,1,1,2,2`. A state is the sorted
  five smaller ends available to the next M, relative to its origin.
  `moves` tries every ordering, subtracts from the required sums
  and removes those larger ends from the shared pool. The remainder
  gives the next state. Close under M: nine states.
* To stop with A or B instead, the pool just used should have one
  fewer slot, worth 2 relative to this origin. Require and remove a
  remaining 2, then exhaust the two final parts by the same rule.
  Exactly five states accept, each with one ending, one for A and
  four for B. No other state leads to any of these five.
* Each accepting state has one self-loop. The A state has one start
  and no other incident transitions. The four B states have start
  counts `1,1,1,2`; the only other transitions go from two different
  single-start states to the double-start state. Hence B has five
  constant paths plus two choices for a single switch at each of k
  steps. States are determined by the preceding edges, so there is
  no double counting.
* Comparing the A edges to each live B choice separately for start,
  transition and end gives the lower bounds above. One constant B
  path attains all three. As a separate check the script orients and
  replays every labelled optimum up to reversal of cycles and the
  repair for `0≤k≤10`.
