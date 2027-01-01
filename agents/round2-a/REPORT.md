# A2 — For every r ≥ 3 the inside schedule exists, by an explicit halving recursion

**Status: proved** for all r ≥ 3, odd and even (proof below, complete).
Also **tested**: every stage replayed by an edge-level checker for
r = 3, 4, …, 201, 301, 501.

**Scope.** This settles only the inside half (the run of 2r loops) of the
shortest unit escape in one family of wall examples. It says nothing
about the outside trails for general r, later unit descents, or the
conjecture.

## Setting

Label v has edge {v−d, v+d}. Its arcs are v−d → v+d+1 (d goes up by
one) and v+d → v−d+1 (d goes down by one; at d = 0 both are v → v+1 and
d becomes 1). Start: all d = 0, labels 0..2r−1. Stage j (0 ≤ j ≤ r) needs
a trail −j → 2r+j, then a flip. At the end a trail −r−1 → 1 must exist.

**Undoing.** An arc x → y on a label turns its edge {x, y−1} into
{x−1, y}. The new edge has the arc y → x, and flipping that gives
{x, y−1} back. So after a trail x ⇝ y is flipped, the same labels in
reverse order form a trail y ⇝ x, and flipping it restores the old state.

## The block problem P(n)

Labels 1..n, all starting at d = 0. Row t is to be a trail from t+1 to
n+1−t, for t = 0, 1, …, n in order, flipping each. (Past the middle the
trail goes backwards.) Put c = ⌈n/2⌉. Define states and rows:

* **S_n(t)**, 0 ≤ t ≤ n+1. S_0 is empty. If 2t ≤ n+1: label c has d = t,
  labels 1..c−1 are in state S_{c−1}(t), and labels c+1..n are in state
  S_{n−c}(t) shifted by c. If 2t > n+1: S_n(t) = S_n(n+1−t).
* **T_n(t)**, 0 ≤ t ≤ n. If 2t < n: T_{c−1}(t), then the arc
  c−t → c+t+1 on label c, then T_{n−c}(t) shifted by c. If 2t = n: the
  empty trail. If 2t > n: T_n(n−t) reversed (undone).

In words: the middle label grows by one every row. What is left on each
side of it is exactly row t of a half-size copy of the problem. A half
runs out of room after about half its rows and then undoes them; it has
just enough rows to last until the big block reaches its own middle.

S_n(t) is well defined: if 2t ≤ n+1 then t ≤ ⌊(n+1)/2⌋ = c, so
t ≤ (c−1)+1, and t ≤ c ≤ (n−c)+1.

**Lemma.** For 0 ≤ t ≤ n, in state S_n(t), T_n(t) is a trail (possibly
empty) from t+1 to n+1−t using each label at most once, and flipping it
gives S_n(t+1).

*Proof.* Induction on n. For n = 0 only t = 0 occurs: start = end = 1,
and the trail is empty.

*Case 2t < n.* Then t ≤ ⌊(n−1)/2⌋ = c−1 and t ≤ ⌊n/2⌋ = n−c, so both
smaller rows are defined. Since 2t ≤ n+1, the state is the recursive one.
By induction the left part goes from t+1 to (c−1)+1−t = c−t. Label c has
edge {c−t, c+t}, which offers c−t → c+t+1 (for t = 0 this is the loop
arc c → c+1). The right part goes from c+(t+1) to c+(n−c)+1−t = n+1−t.
So the pieces join. Their label sets 1..c−1, {c}, c+1..n are disjoint, so
no label repeats and the three flips do not affect each other. After the
flip the parts are in states S_{c−1}(t+1), d = t+1, S_{n−c}(t+1). As
2(t+1) ≤ n+1, that is S_n(t+1).

*Case 2t = n.* Start and end are both t+1, and
S_n(t+1) = S_n(n+1−(t+1)) = S_n(t). The empty trail works.

*Case 2t > n.* Put u = n−t, so 2u < n. By the first case T_n(u) goes from
u+1 to n+1−u and takes S_n(u) to S_n(u+1). Here S_n(t) = S_n(n+1−t) =
S_n(u+1). So the reversed trail is available. It goes from n+1−u = t+1
to u+1 = n+1−t and gives S_n(u) = S_n(n+1−(t+1)) = S_n(t+1). ∎

**Two facts.** S_n(0) has all d = 0. For n ≥ 1, S_n(1) has all d = 1
(induction: 2 ≤ n+1, so label c has d = 1, and so do both nonempty parts).

## The schedule

**Stages j = 0..r.** Labels 0 and 2r−1 have d = j at the start of stage
j, and labels 1..2r−2 are in state S_{2r−2}(j). The trail is

    −j → j+1  (label 0),   T_{2r−2}(j) from j+1 to 2r−1−j,   2r−1−j → 2r+j  (label 2r−1).

* Label 0 is {−j, j} and label 2r−1 is {2r−1−j, 2r−1+j}, so both outer
  arcs exist (loop arcs at j = 0). Both labels then have d = j+1.
* The middle is row j of P(2r−2), defined because j ≤ r ≤ 2r−2. By the
  Lemma it has the stated ends and leads to S_{2r−2}(j+1).
* At j = r−1 the middle is empty, which is allowed: the whole trail still
  has two arcs. At j = r the middle undoes row r−2.

The three parts use disjoint labels, so this is one trail −j → 2r+j.
No extra closed trails are ever flipped.

**Last trail −r−1 → 1.** After stage r, labels 1..2r−2 are in state
S_{2r−2}(r+1) = S_{2r−2}(r−2). Here c = r−1 and 2(r−2) ≤ 2r−1, so:

* label 0 is {−r−1, r+1};
* label r−1 has d = r−2, so it is {1, 2r−3};
* labels 1..r−2 are in state S_{r−2}(r−2) = S_{r−2}(1), all d = 1.
  There is at least one as r ≥ 3, so label 1 is {0, 2};
* labels r..2r−2 are in state S_{r−1}(r−2) = S_{r−1}(2), shifted by r−1.

So row 2 of P(r−1) is available on labels r..2r−2 (2 ≤ r−1). It goes from
(r−1)+3 = r+2 to (r−1)+(r−2) = 2r−3. The last trail is

    −r−1 → r+2 (label 0),  T_{r−1}(2) shifted by r−1, from r+2 to 2r−3,  2r−3 → 2 (label r−1),  2 → 1 (label 1).

The labels 0, 1, r−1 and r..2r−2 are distinct. For r = 5 the middle
piece is empty, and for r = 3 it is the undoing of a row; both are
covered by the Lemma. Parity of r is never used. ∎

**Closed form for d.** After t stages labels 0 and 2r−1 have d = t. For
any other v start with the gap (0, 2r−1), of length g = 2r−1. Replace t by
min(t, g−t) and cut the gap after its first ⌊g/2⌋ units. If v is the cut
point then d_v = t. Otherwise go on with the part containing v.

## Example r = 3, all stages (from `--show 3`)

`x -[v]-> y` is an arc of label v; the last column gives d_0..d_5 after
the flip.

    j=0   0 -[0]-> 1 -[1]-> 2 -[2]-> 3 -[3]-> 4 -[4]-> 5 -[5]-> 6    1 1 1 1 1 1
    j=1  -1 -[0]-> 2 -[1]-> 1 -[2]-> 4 -[5]-> 7                      2 0 2 1 1 2
    j=2  -2 -[0]-> 3 -[5]-> 8                                        3 0 2 1 1 3
    j=3  -3 -[0]-> 4 -[2]-> 1 -[1]-> 2 -[5]-> 9                      4 1 1 1 1 4
    last -4 -[0]-> 5 -[4]-> 4 -[3]-> 3 -[2]-> 2 -[1]-> 1

## Replay

    python3 agents/round2-a/schedule.py            # about 7 s: r = 3..201, 301, 501
    python3 agents/round2-a/schedule.py --show 5   # print one case
    python3 agents/round2-a/schedule.py --wall     # about 5 s

The checker keeps only the 2r edges. For each trail it tests that every
arc is offered by the current edge, the arcs join, no label repeats and
the ends are right. It also tests the closed form for d after each stage.

`--wall` runs `twosides/escape.py` with its depth-first inside search
replaced by this formula. All seven wall instances (r = 3, 5, …, 15) pass
that script's own checks. That is a test at seven sizes only, because the
outside trails are still found by search.

## Open

* The outside trails B−r+j → y−j and 1 → R_last for all odd r. With the
  inside half proved, they are what is missing for the claim that the
  first unit descent takes r+2 moves in this family.
* Nothing here covers unit descents after the first one.

## Checked by Claude (main session), 2027-01-02

Read the proof line by line: no gap found. `independent.py` rebuilds the schedule from the prose with its own
edge-level checker and passes for r = 3..129, 251 and 400 (1 s). `schedule.py` and `--wall` rerun: pass.
