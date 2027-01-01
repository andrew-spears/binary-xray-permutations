# Proofs for B2

Edges are written {a ≤ b}. Within one fibre an edge is named by its sum.
Two edges are **nested** if a < c and d < b for edges {a,b}, {c,d}.

## 1. Cuts can be removed (all sizes)

**Lemma.** Let a fibre (n,y,T) have a tight cut j (the j smallest sums have
the same total as the 2j smallest edge ends, 1 ≤ j ≤ n). Then j ≤ y. The upper
parts of its blocks are exactly the blocks of one fibre of (n−j, y−j), and
the lower parts can be chosen independently. If that upper fibre has a
maximizer with both sides, so does the whole fibre.

*Proof.* Tightness forces the first j edges to use the 2j smallest ends.
If j > y, these are all ends of −1..j−2 when y ≤ j−2, and the same plus one
of the three ends of y when y = j−1. Either way n−j+1 ≥ 1 edges remain on
j−1..n−1, each vertex twice, with average sum n+j−2. For y ≤ j−2 this is at
least n+y, above the cap n−1+y. For y = j−1 it equals the cap, and there are
at least two edges (y ≤ n−2) with distinct sums, so one exceeds the cap.
Both are impossible.

So j ≤ y. The first j edges use all ends of −1..j−2 and one end of j−1. The
others use one end of j−1, two of each later vertex, three of y. Subtracting
j gives a block (n−j,y−j): the extra satisfies 0 ≤ y−j ≤ n−j−2 and the sums
are at most (n−j)−1+(y−j). The parts share no edge and lengths add, so
maximizers are pairs of maximizers. By round 1 ("A cut inside a block") the
lower part always has disjoint trails from −1 and 0 to j−1 and j in some
order. Both sides of the upper block then give both sides of the whole. ∎

A smallest counterexample to the question therefore has no tight cut.

## 2. A solution with no nested pair is the unique maximizer (all sizes)

**Theorem.** Let M have distinct sums, any degrees, each vertex of its
interval used at least once, and no nested pair. Any other edge set with the
same degrees and the same sums has strictly smaller length.

*Proof.* Sort the edges as {a_i,b_i} by (a,b). With no nested pair,
a_1 ≤ a_2 ≤ … and b_1 ≤ b_2 ≤ ….

*Step 1: prices.* We want reals q_i such that, giving the lower end of edge i
the value q_i and its upper end the value q_i+1, ends at a smaller vertex
have strictly smaller values. These are the conditions q_i < q_j + w with

- w = 0 if a_i < a_j or b_i < b_j,
- w = 1 if a_i < b_j,
- w = −1 if b_i < a_j.

They are solvable unless some closed chain i → j → … has total w ≤ 0.
Moves with w = 0 raise the index, and so do moves with w = −1, because
a_i ≤ b_i < a_j. So a bad chain contains a +1, hence at least as many −1's.
Somewhere a −1 move i → j is followed by 0-moves j → … → j' and then a +1
move j' → k. Then b_i < a_j ≤ a_j' < b_k, so i → k is itself a 0-move.
Replace the stretch by it. The total is unchanged and there is one +1 fewer.
Repeating leaves a nonempty closed chain in which every move raises the
index, which is absurd.

*Step 2: a convex function.* Choose h on the vertices with
h(v+1) − h(v) strictly between the largest value at v and the smallest at
v+1. Then for every end at v with value p and every integer k ≠ 0 in range,
h(v+k) > h(v) + pk.

*Step 3.* In a competitor the edge with sum a_i+b_i is {a_i−δ_i, b_i+δ_i},
and its length is larger by 2δ_i. By Step 2

h(a_i−δ_i) + h(b_i+δ_i) ≥ h(a_i) + h(b_i) + δ_i(q_i+1) − δ_i q_i,

strictly if δ_i ≠ 0. Sum over i. The totals of h agree, since the degrees
do. So Σδ_i ≤ 0, with equality only if every δ_i = 0. ∎

## 3. Blocks with no nested pair have walks for both sides (all sizes)

A *walk* may use an edge again, in the other direction; a *trail* may not.
This section is about walks only.

**Theorem.** In a block (n,y) with no nested pair there are walks from −1
and from 0 to y+1.

*Proof.* Let s be −1 or 0, let R be the set of vertices reachable by walks
from s, and suppose y+1 ∉ R. Write c(v)=1 if v ∈ R, else 0. Sort the edges
as in section 2; a_1 ≤ a_2 ≤ … is the *lower list*, b_1 ≤ b_2 ≤ … the
*upper list*. Edges consecutive in the order have distinct sums.

**(i)** For an edge {v,w}: c(v)=1 implies c(w+1)=1, and the same with v,w
exchanged.

**(ii) n ∈ R, and R contains exactly one of −1, 0.** Every end at a vertex of
R below n has its partner end at some w with w+1 ∈ R, and these w are not y.
Counting ends, 2|R∩[1,n−1]| + 2[0∈R] + [−1∈R] + [y∈R] ≤ 2|R∩[1,n]| + [0∈R].
So [0∈R]+[−1∈R]+[y∈R] ≤ 2[n∈R], and n ∈ R since s ∈ R. Every block has a
side (round 1), so R cannot contain both −1 and 0.

**(iii)** Call v ≤ n−1 a *descent* if c(v)=1, c(v+1)=0, an *ascent* if
c(v)=0, c(v+1)=1, and *flat* otherwise. Every neighbour w of a descent v is
an ascent: c(w+1)=1 by (i), and c(w)=1 would give c(v+1)=1. In particular a
descent has no loop. Also y is not an ascent, since c(y+1)=0.

**(iv) A descent has at most one end in each list.** Suppose v=a_i=a_{i+1}.
The partners b_i < b_{i+1} are ascents, so c(b_i+1)=1, c(b_{i+1})=0, and some
descent u lies strictly between them. As b_i,b_{i+1} are consecutive, u is
not in the upper list. As u > b_i ≥ v ≥ −1, it has degree at least 2, so it
has two consecutive ends in the lower list, and u > v. Repeating gives an
infinite increasing sequence of vertices. If v=b_i=b_{i+1}, the partners
a_i < a_{i+1} are ascents, and a descent u between them is not in the lower
list, so it is twice in the upper list, and u < a_{i+1} ≤ v. Repeating gives
an infinite decreasing sequence. Both are absurd.

Hence y is not a descent, so y is flat with c(y)=c(y+1)=0. Every descent
other than −1 has exactly one lower and one upper end.

**(v) The ascents and descents form a path.** They alternate from left to
right. All ascents other than −1 have degree 2.

*If s=−1:* v_0=−1 < w_0 < v_1 < w_1 < … < v_{k−1} < w_{k−1} ≤ n−1, k ≥ 1, with
v's descents and w's ascents. The ascents have 2k ends, the descents 2k−1.

*If s=0:* w_0=−1 < v_1 < w_1 < … < v_D < w_D ≤ n−1. The ascents have 2D+1
ends, the descents 2D. If D=0, then c=1 on all of 0..n, against c(y+1)=0. So
D ≥ 1.

In both cases exactly one ascent end, the *spare*, does not go to a descent.
Let w_{m(j)} be the partner of the lower end of v_j, and w_{l(j)} that of its
upper end (j ≥ 1). Then m(j) ≥ j, l(j) ≤ j−1, and both are weakly increasing.

If m(j)=m(j') with j<j', the two ends of that ascent are consecutive in the
upper list. So v_j and v_j' are consecutive in the lower list, j'=j+1, and w_j
has **no lower end**. Likewise l(j)=l(j+1) means w_j has **no upper end**.

- Suppose m is not injective, so some w_j has two upper ends. At most one is
  spare, so some descents v_i have m(i)=j, and i ≤ j. If both ends go to
  descents, these are v_i,v_{i+1} with i<j, and w_i has no lower end either.
  Going down, we reach an ascent holding the spare and without a lower end.
- Suppose l is not injective. In the same way, going up, we reach an ascent
  holding the spare and without an upper end.

Both cannot happen, since there is one spare and its ascent has an end. If l
is injective, then l(j)=j−1 for all j, so every ascent except the last has a
lower end; but non-injectivity of m would need such an ascent without one. So
m is injective, and m(j)=j. Then every ascent except possibly −1 has an upper
end, so l is injective too and l(j)=j−1.

So these vertices form a path p_0=−1 < p_1 < … < p_r, with edges
f_i={p_i,p_{i+1}}. All their ends are used by the path, except one spare end
at p_r, an ascent.

**(vi) p_i = i−1 for i < r.** Otherwise take the smallest i ≤ r−2 with a
vertex x strictly between p_i and p_{i+1}. It is flat, with at least 2 ends.

- An upper end of x comes before f_i in the order, so its partner is at most
  p_i. Those vertices are p_0..p_i, whose ends are used up. Impossible.
- So x has at least two lower ends. They lie between f_i and f_{i+1}, so the
  partners are between p_{i+1} and p_{i+2}. The ends of p_{i+1} are used up.
  Vertices strictly between p_{i+1} and p_{i+2} are flat of the other value
  of c, and by (i) flats of different value are never adjacent. That leaves
  p_{i+2}, with at most one spare end. Impossible.

**(vii) End.** Put v=p_{r−1}, a descent, and w=p_r. Flats with c=0 lie only
strictly between v and w, so v < y < w. Let H be the vertices w+1..n−1. They
are flats with c=1 and have degree 2. Their partners are in H, or the spare
end of w. By parity the spare is not used, so H carries exactly |H| edges. If
H is nonempty their average sum is w+n > n−1+y, against the cap. So w=n−1.

Now look at the edge {v,n−1}. A lower end of y comes after it, so its partner
is n−1, which has only one other end. An upper end of y comes before it, so
its partner is at most v, where all ends are used. So y has at most one end.
But it has three. ∎

**What is missing.** The walk may need an edge in both directions. Example,
from −1 with n=12, y=9: in `−1,1 0,2 0,4 1,5 2,6 3,8 3,9 4,9 5,9 6,10 7,10
7,11 8,11` every shortest walk repeats an edge, though a longer trail exists.

## 4. What the two open statements would give

**(S)** *Every nonempty block fibre contains a block with both sides.*

Take a start of the surplus induction at (x,y) with 1 ≤ x and y ≤ m−2.

- *Anchored at {0,x}.* The induction supplies one smaller solution, a block in
  one fibre of size m−1. Choose it with side 2. Round 1 then gives the step to
  (x−1,y+1). Only side 2 is used. Reflect for {y,m−1}.
- *Split at k.* The induction supplies two blocks, each freely chosen in its
  own fibre. Choose one of them with both sides. The other has some side, and
  the matching one is joined to it.

So (S) gives the first outward level for every anchored or split start, and a
terminal solution if x ≤ 1 or y ≥ m−2. It says nothing about later levels. At
(x−1,y+1) both guards are strict and every prefix slack between x+1 and y+1
has risen, so the new state is never anchored or split, and no smaller
solution is left to choose.

**(M)** *For 1 ≤ x < y ≤ m−2, every nonempty fibre at level (m,x,y) contains a
member with a trail x ⇒ y+1.*

Here a fibre at level (m,x,y) is the set of all solutions on 0..m−1 with
extras x,y, the same distinct sums T, and x ≤ min T, max T ≤ m−1+y.

**(M) implies the open implication of `agents/surplus`, for every guarded
start, and so, by the reduction there, the binary x-ray conjecture.** *Proof.*
Keep T fixed. If the fibre at (x,y) is nonempty, take a member with a trail
x ⇒ y+1: by (M), or by round 1 if x=0 or y=m−1, where every member has one.
Flip it. For x ≥ 1, y ≤ m−2 this is a legal solution at (x−1,y+1) with the
same T, and the guards still hold because they got looser. For x=0 or y=m−1
it is terminal. After at most min(x+1, m−y) flips we are terminal. ∎

The member may be chosen anew at each level. This is why (M) does not conflict
with the trapped component at (2,10): that component contains no maximizer.
