# HIT — a moving error reaches whole cycles

The [boundary transfer](https://github.com/andrew-spears/binary-xray-permutations/pull/45)
used two particular routes. Here is an exact criterion for *all* endpoint
swaps, and a test that can succeed even when those swaps fail. No
distinctness or size hypothesis.

On vertices `0..N` take labelled unordered edges of degree two everywhere
(loops count twice). Orient the cycles for a permutation. A token of sign
`d = ±1` means that edge needs d added to its sum. Swap an endpoint x
with an occurrence of x+d on another edge; the latter now carries the
token. Its **support** is the set of all label IDs it can visit, starting
on the given board with no other token. Include the initial ID.

1. Every support is a union of entire ordinary cycles of the starting
   board. Its vertices include N for +, 0 for −.
2. Two opposite tokens can meet by swaps iff their solo supports intersect.
3. Otherwise let A,B be the +,− supports and t the desired sums after
   both changes. **Every** list `t − e_i + e_j` for `i∈A, j∈B` is
   realizable (`e_i` is a unit vector). Thus even disjoint supports
   solve t if `t_i = t_j+1` anywhere in this rectangle: exchange IDs.

## Proof

**Two facts used below.** Orient the ordinary cycles, then draw the
shifted arcs `r → c+1`, a path from 0 to N+1 and cycles. A + token
can follow successors by swapping its original column with the next
row. Take the largest possible token endpoint over all reachable states
and make it the column. On a shifted cycle following the entire cycle
would put that column plus one on the token at return, contradicting
maximality (for a singleton the larger endpoint is already there).
On the path follow to column N. Reflect for −.

Also a token can reach **any specified other label on its ordinary
cycle**, possibly using other cycles en route. For + remove the token
and destination edges, orient the two remaining paths from token ends
to destination ends, and orient other cycles. In shifted arcs the
sources are 0 and both token ends plus one; the sinks are N+1 and
both destination ends, including zero-length paths. Some token end
plus one leads to a destination end. Follow this route by swaps, the
last swap putting the token on the destination. Reflect for −.

**Completion trick.** Restrict to the edges of one support. Their
combined incidences never change during a chase. *Any* completion of
these incidences back to degree two at every vertex has the same
reachable support: until the first exit, every step still works on the
old board, and an exit would use an outside incidence also available
there. The sums of the replacement edges do not matter.

If the restricted graph contains a path with edges, take a reachable
state in which the token lies on a path. This is possible: follow a
route first touching that initial path. If the token didn't start on a
path, the entering swap joins its current cycle to the untouched path
(or it was already on a path). Now complete by closing the token path
with one new edge; close other paths and add loops at unused vertices.
The second fact reaches the new edge, impossible. This proves (1).
The argument works at any reachable state since swaps are reversible.

**Meeting.** Disjoint supports have disjoint vertices by (1), so the
two chases remain independent under any interleaving, giving (3).
Otherwise choose solo routes reaching a common initial cycle C with
minimum total number of steps, minimizing also over C. Their prefixes
before entering C use disjoint initial cycles, so run both. A first
entry into C merges it with the entering token's cycle. A token starting
in C needs no entry. If both must enter, the second can still use the
required vertex of C even if the first entry moved that particular
incidence: both occurrences now belong to the merged cycle. The tokens
meet or share a cycle, so the second fact finishes (stop if they meet
earlier). This proves (2).

## Consequences

For a strict binary target t, move the extremes apart by one and solve
by induction on total internal slack, splitting tight cuts by size.
For failure, **every** such predecessor witness must have two disjoint
supports as above with `t_B+1` disjoint from `t_A`. Further, writing U
for A's vertices and `S={x∈U : x=N or x+1∈U}`, we have

    |A|=|U|,  sum(t_A)=2 sum(U)+1,  t_A ⊆ S+S+1.

Indeed every A label can carry the + token, and both its endpoints
must then lie in S or there is an exit. Reflect for B. Every vertex
in U is in S or S+1: each edge either starts marked or can first be
entered by swapping x+1 for x, leaving its other end in S. In particular
there is no isolated site of U except possibly N. These are necessary
conditions, not a converse.

For [adjacent G1 holes](https://github.com/andrew-spears/binary-xray-permutations/pull/64)
close the ordinary path `h → m` with a dummy edge `{h,m}`, `0≤h<m`.
Run a − token from the mark. If its support meets the original path,
it reaches the dummy by (1). The first entry replaces h by h+1 (not m,
which would need m+1). Delete the dummy and orient the remaining path
from h+1 to m, or just cycles if h+1=m. This shifts the hole right
and decreases **only** the mark. In particular if 0 lies on the original
path we can do this for *every* mark.

**Limits and rechecks** (repo root, assertions on):

* `python3 agents/boundary/support.py` compares the intersection test
  to independent two-token BFS on all permutations through size 6 up to
  ordinary orientation and labelling, including ties. The final ID swap
  fixes the old size-11 trap. At size 17 even that rectangle test fails:
  A has targets `3 11 18 19 26`, B has `6 13 14 21 29`. The script also
  checks a size-7 G1 largest-mark trap at h=1. Both targets have separate
  explicit solutions; neither failure refutes the conjecture.
* `g++ -O3 -std=c++17 agents/boundary/bias.cpp -o /tmp/bias && /tmp/bias`
  checks a separate lead over **all** witnesses, not just swap orbits.
  Through m=13, for each nonempty binary G1 fibre with h<m and largest
  sum at least two above second largest, that largest cell has positive
  mean `column−row`. This would suffice for the G1 induction at all
  sizes: off the ordinary path, cycle reversal negates the difference.
  Output: m, fibres, minimum mean. The all-size sign is open.
