# Notes: placing stones as walks on hole patterns

These notes are the single reference for the machine route: every definition used by the cards on that route is made here, with its number, and cards refer to it ("Notes 3.2", or "Notes §6" for a section) instead of redefining it. Readable introductions with pictures: `docs/lecture-notes/` (PDFs). Status tags: **Theorem / Proposition / Lemma** = proved (the tag says by whom it was checked when that matters); **Computation** = proved by an exhaustive program over a stated finite range; **Observation** = true in tests over a stated range, not a claim about all cases; **Conjecture** = open.

---

## 0. The problem

An arrangement is a set D = {d₁ < d₂ < … < dₙ} of n integers in [−(n−1), n−1]. Number the rows and the columns of the n×n board 1, …, n **starting from the bottom-left corner**. A cell (r, c) lies on the diagonal c − (n + 1 − r), so a stone on diagonal d must sit in a cell with

  **r + c = d + n + 1.**

A *solution* (witness) of D is a placement of n stones, one on each diagonal of D, in distinct rows and distinct columns. The conjecture (BMPS 2005, Conj. 5) says: D has a solution if and only if it satisfies Landau's condition Σ_{i≤k} s_i ≥ C(k,2) with equality at k = n, where s_i = d_i + n − i. Necessity is known.

---

## 1. Words

**Definition 1.1 (target, letter, word).** The *target* of stone k is b_k = d_k + n + 1. Its *letter* is e_k = b_k − 2k. The *word* of D is w(D) = e₁ e₂ … eₙ. Words are concatenated by juxtaposition (xy).

*Intuition.* If the first k stones filled exactly the k×k square in the corner, stone k would sit at the corner cell (k, k), whose target is 2k. The letter is how far stone k's line r + c = b_k lies beyond that corner.

**Definition 1.2 (slack).** σ_k(w) = e₁ + … + e_k, the slack after k letters; σ(w) = σ_n(w).

**Definition 1.3 (legal, beginning, valid).** A word is *legal* if e_{k+1} ≥ e_k − 1 for every k. A *beginning* is a legal word with σ_k ≥ 0 for every k. A *valid* word is a beginning with σ(w) = 0. A letter e is *high* if e ≥ 2 and *low* if e ≤ −2. A *tight cut* of a valid word is a k < n with σ_k = 0.

**Proposition 1.4.** D ↦ w(D) is a bijection from n-sets of diagonals in [−(n−1), n−1] onto legal words of length n with e₁ ≥ 0 and e_n ≤ 0, and D satisfies Landau's condition if and only if w(D) is valid. *Proof.* d_{k+1} ≥ d_k + 1 ⟺ e_{k+1} ≥ e_k − 1. And σ_k = Σ_{i≤k} d_i + kn − k² = Σ_{i≤k} s_i − C(k,2), so σ_k ≥ 0 is Landau's inequality at k and σ_n = 0 is the equality. ∎

So the conjecture says: **every valid word is solvable**. Example: P₄, D = {−2, −1, 1, 2}: targets 3, 4, 6, 7; letters +1 0 0 −1; slacks 1, 1, 1, 0.

**Lemma 1.5 (a cut "1 0").** Every valid word that is not all zeros contains two consecutive letters 1, 0. *Proof.* Let e_j be the first negative letter. The letters before it are ≥ 0 and sum to σ_{j−1} ≥ −e_j > 0, so some earlier letter is positive; let e_i be the last one, so e_{i+1}, …, e_{j−1} = 0. If i + 1 = j then e_j ≥ e_i − 1 ≥ 0, a contradiction; so e_{i+1} = 0, and legality gives 0 ≥ e_i − 1, so e_i = 1. ∎

---

## 2. Hole patterns and the machine

**Definition 2.1 (pattern).** A *hole pattern* is a pair g = (λ | μ) of partitions (Young diagrams), the *rows diagram* and the *columns diagram*. |g| = |λ| + |μ|. 𝒫_s is the set of patterns with |g| = s, and ∅ = (− | −) is the empty pattern.

**Definition 2.2 (pattern of a partial placement).** Let R be a set of k positive integers, listed x₁ > x₂ > … > x_k. Its diagram is λ(R) with λ_i = x_i − (k + 1 − i), the number of integers below x_i that are not in R. If stones 1, …, k are placed in rows R and columns C, their pattern is (λ(R) | λ(C)).

*Intuition.* After k stones the ideal is that rows 1…k and columns 1…k are used. A *hole* is an unused row (or column) below a used one; the diagram records, for each used row, how many holes lie below it.

**Lemma 2.3 (boxes = slack).** If stones 1, …, k are placed (distinct rows R, distinct columns C, r_i + c_i = b_i), their pattern has exactly σ_k boxes. *Proof.* |λ(R)| = Σ R − k(k+1)/2, the same for C, and Σ R + Σ C = Σ_{i≤k} b_i = k(k+1) + σ_k. ∎

**Definition 2.4 (arrow).** For patterns g, h and an integer e, write **g →ᵉ h** if: for some k at least the number of rows of both diagrams of g, the k-sets R, C with pattern g (they are unique: x_i = λ_i + k + 1 − i), a row r ∉ R and a column c ∉ C with r + c = 2(k + 1) + e, the pattern of (R ∪ {r}, C ∪ {c}) is h. This does not depend on k.

*Bead form (equivalent).* Write each diagram as a line of beads: a bead at position x − (k + 1) for each used row x, all positions ≤ −(k+1) filled. An arrow with letter e puts one bead into an empty place p of the rows line and one into the empty place e − p of the columns line, then shifts both lines one place down (to the left in the figures). [[fig:labs/figs.html#arrow 260]]

**Definition 2.5 (walk).** For a word w = e₁ … e_m, **g →ʷ h** means there are patterns g = g₀ →^{e₁} g₁ → … →^{e_m} g_m = h.

**Theorem 2.6 (solutions are walks).** Let w be the word of D. Then D has a solution if and only if **∅ →ʷ ∅**. *Proof.* A solution, with stones taken in order of diagonal, is a walk (Lemma 2.3 and Definition 2.4). Conversely a walk from ∅ to ∅ chooses rows and columns stone by stone; since the final pattern is ∅, the n rows used are exactly 1, …, n and so are the columns, so every stone is on the board. ∎ [[fig:labs/figs.html#walk 220]]

*The point.* The arrows form **one graph, the same for every arrangement and every n.** It is a nondeterministic machine and the word is its tape; a solution is an accepting run. Words are written w, patterns g, h, sets of patterns S, T.

---

## 3. Images, reachable and completion sets

**Definition 3.1 (images).** For a set of patterns S and a word w: S·w = {h : g →ʷ h for some g ∈ S} (forward image) and w·T = {g : g →ʷ h for some h ∈ T} (backward image). (S·x)·y = S·(xy) and x·(y·T) = (xy)·T.

**Definition 3.2 (reachable set, completion set).** For a beginning x, the *reachable set* is ∅·x. For a word y, the *completion set* is y·∅: the patterns from which y can finish on the empty pattern.

**Proposition 3.3 (static form of the reachable set).** Let x = e₁ … e_k and b_i = 2i + e_i. Then ∅·x is the set of patterns (λ(R) | λ(C)) over all k-sets R, C of positive integers that admit a bijection φ: R → C with {r + φ(r) : r ∈ R} = {b₁, …, b_k}. *Proof.* Order the pairs by their sums; for a legal word the b_i increase, so this is a walk. ∎ (So ∅·x depends only on the set of targets.)

**Lemma 3.4 (cut identity).** For w = xy: w is solvable ⟺ **∅·x ∩ y·∅ ≠ ∅**. *Proof.* Definition 2.5. ∎ [[fig:labs/figs.html#cut 260]]

**Definition 3.5 (meets, covers).** S·w *meets* T if S·w ∩ T ≠ ∅ (some walk goes from S to T). S *covers* T along w if T ⊆ S·w (every pattern of T is reached). [[fig:labs/figs.html#meets-covers 230]]

*Example.* ∅·(1 1) = {(− | 11), (− | 2), (2 | −), (11 | −)}: of the five patterns with two boxes only (1 | 1) is missing. ∅·(1 1 0) contains all five. Same slack, different sets: the reachable set depends on the history, not only on the slack.

[[fig:labs/figs.html#images 420]]

---

## 4. Symmetries

**Definition 4.1.** gᵀ = (λ′ | μ′) transposes both diagrams; g* = (μ | λ) swaps them; Sᵀ, S* act elementwise. w̄ = (−e_m) … (−e₁) reverses the word and negates every letter.

**Theorem 4.2 (swap law).** g →ʷ h ⟺ g* →ʷ h*. *Proof.* Exchanging rows and columns keeps every sum r + c. ∎

**Theorem 4.3 (mirror law).** g →ʷ h ⟺ hᵀ →^{w̄} gᵀ. *Proof sketch.* Rotating the board by 180° maps a target b to 2n + 2 − b and reverses the order of the stones, which turns the word into w̄; the rows used by the remaining stones become the complement of the used rows, which transposes the diagrams. (Proof written by an AI session; the law was checked by computer on all 5,112 arrows from patterns with ≤ 7 boxes and letters −4…4.)

**Corollary 4.4.** y·∅ = (∅·ȳ)ᵀ. Moreover w is legal ⟺ w̄ is legal, w is valid ⟺ w̄ is valid, and if w = xy is valid then ȳ is a beginning with σ(ȳ) = σ(x) (the slacks of ȳ are slacks of w, read backwards). So **an ending is a beginning run backwards.** [[fig:labs/figs.html#mirror 300]]

---

## 5. Families: what is reachable after gentle beginnings

**Definition 5.1 (family, step condition).** A *family* is a choice of a set F(s) ⊆ 𝒫_s for each s ≥ 0, fixed in advance (independent of any word). It satisfies the *step condition* for a set L of letters if F(0) ∋ ∅ and **F(s + e) ⊆ F(s)·e** for every s ≥ 0 and e ∈ L with s + e ≥ 0.

**Lemma 5.2.** If F satisfies the step condition for L, then F(σ(x)) ⊆ ∅·x for every beginning x with letters in L. *Proof.* Induction on the length of x. ∎

*Why backwards.* The condition asks every pattern of the new set to have an incoming arrow from the old set (covering), not every old pattern to have an outgoing one. Single walks inside F can die (after 1 1 1 0 −1 the pattern (2 | −) has no arrow with letter −2); the set never loses F.

**Definition 5.3 (central).** For a partition λ, a(λ) = #{beads at even positions ≥ 0} − #{holes at even positions < 0} in its bead line (the 2-core charge). A pattern g ∈ 𝒫_s is *central* if a(λ) + a(μ) = s mod 2 (that is, = 0 or 1). C(s) is the set of central patterns. One arrow sends c = a(λ) + a(μ) to 1 − c for letters ±1 and to −c or 2 − c for the letter 0.

**Theorem 5.4 (no high letters; cards l1, upone).** There is an explicit family G(s) = C(s) ∖ T(s), with T(s) a thin explicit set, and a variant G⁻(s) ⊇ G(s) used after a negative letter, such that **G(σ(x)) ⊆ ∅·x for every beginning x with all letters ≤ 1**. (Proof by the step condition, a pigeonhole count of predecessors and the class rule; written by one AI session and checked line by line by another; not yet read by a person.)

**Corollary 5.5 (low letters before high letters; card nocross).** If every low letter of a valid word comes before every high letter, the word is solvable. *Proof.* Cut between them, w = xy. By 5.4, G(s) ⊆ ∅·x; by 5.4 for ȳ and 4.4, G(s)ᵀ ⊆ y·∅. The pattern (s | −) lies in G(s) ∩ G(s)ᵀ: both (s | −) and its transpose (1ˢ | −) are central and outside T(s) (l2sets Theorem 0′; also checked for s < 40). Apply 3.4. ∎

**Computation 5.6 (bounded slack; cards slack16, slackB).** Every valid word whose slacks are all ≤ 24 is solvable, for every n (≤ 16 by two independent programs; 17–24 by a single implementation, not cross-checked). (Finitely many *situations* (∅·x, σ(x), last letter of x) occur when slacks are ≤ B; the program checks none has an empty reachable set, and via 6.5 below with B = 24.)

---

## 6. Intersections and universal cut states

**Definition 6.1.** For s ≥ 1 and l ∈ {0, 1}, W(s, l) is the set of beginnings x with σ(x) = s whose last letter is l. W_B(s, l) ⊆ W(s, l) keeps those with all slacks ≤ B.

**Definition 6.2 (intersections).** **I_l(s) = ⋂_{x ∈ W(s,l)} ∅·x**, the patterns reachable after *every* beginning of slack s ending in l. I_l^B(s) is the same intersection over W_B(s, l). I_l(s) ⊆ I_l^B(s), and I_l^B(s) can only shrink as B grows.

**Definition 6.3 (universal cut states).** **U(s) = I₁(s) ∩ I₀(s)ᵀ** = {u : u ∈ ∅·x for all x ∈ W(s,1), and uᵀ ∈ ∅·x′ for all x′ ∈ W(s,0)}. U_B(s) likewise with I^B.

**Theorem 6.4 (universal states suffice).** If U(s) ≠ ∅ for every s ≥ 1, every valid word is solvable. If U_B(s) ≠ ∅ for every 1 ≤ s ≤ B, every valid word with all slacks ≤ B is solvable. *Proof.* A valid word that is not all zeros has a cut w = xy at letters 1, 0 (Lemma 1.5); s = σ(x) ≥ 1. Then x ∈ W(s, 1) and ȳ ∈ W(s, 0) (Corollary 4.4: ȳ is a beginning, σ(ȳ) = s, its last letter is −0 = 0). For u ∈ U(s): u ∈ ∅·x and uᵀ ∈ ∅·ȳ, so u ∈ (∅·ȳ)ᵀ = y·∅. Apply 3.4. The bounded version is the same with W_B. An all-zero word is solved by the identity placement. ∎

*Intuition.* One pattern per slack that every beginning can reach (on the 1 side) and every ending can finish from (on the 0 side, run backwards). With a formula for such a pattern, the words themselves could be ignored.

**Computation 6.5.** U_24(s) ≠ ∅ for all 1 ≤ s ≤ 24 (hence Computation 5.6).

**Conjecture 6.6.** U(s) ≠ ∅ for every s ≥ 1. (Implies the conjecture by 6.4.)

**Observation 6.7 (what U(s) looks like; computed as the bounded versions I₁^B, U_B with B = 16, identical with B = 12).** |I₁^B(s)| = 2, 4, 4, 8, 6, 2, 8, 18, 12, 18, 22, 32 and |U_B(s)| = 2, 4, 4, 6, 6, 2, 6, 12, 8, 14, 12, 22 for s = 1 … 12 (|I₀(s)| = 518 at s = 12: the side ending in 1 binds). U(s) is closed under swap, not under transpose (U(6) = {(21 | 3), (3 | 21)}). All elements are central with a(λ), a(μ) ∈ {−1, 0, 1}, and "fat": no long rows or columns (largest part ≤ 5 up to s = 12). Elements with one empty diagram: (1 | −), (2 | −), (11 | −), (31 | −), (211 | −), (322 | −), (333 | −), (4332 | −) at s = 1, 2, 2, 4, 4, 7, 9, 12 (and swaps); none at s = 3, 5, 6, 8, 10, 11. At s = 6 the beginning 3 2 1 alone removes 30 of the 48 central candidates; 2 1 2 1, 1 2 2 1, 2 2 1 1, 2 1 1 1 1 remove the rest. (Code: agents/repair/ucut.js, killers.js.)

**Observation 6.8 (nonnegative beginnings decide the intersections; agents/fat).** I_l^B(s) is unchanged if W_B(s, l) is restricted to beginnings with all letters ≥ 0, for all s ≤ B = 26. The stronger per-word form (every ∅·x contains some ∅·x′ with x′ ≥ 0, same s and l) fails at s = 26. Restricting further to letters ≥ 1 leaves I₁(s) unchanged for s ≤ 22 except s = 5, 15, 20, 22.

**Observation 6.9 (no formula yet; agents/fat, agents/stair).** No rule from neighbouring slacks, dimension or a box describes U(s). For a staircase x = k (k−1) … 1, ∅·x is the region allowed by the proved necessary condition of card landauholes ("Theorem D") minus 6–14 %; the words that cut I₁(s) down are staircases placed after a long flat start, e.g. 1 0 0 0 0 0 1 3 2 1 at s = 8.

**Observation 6.10 (the 1 side is G followed by steep runs; agents/stair/REPORT.md §3).** Split each nonnegative x ∈ W_B(s, 1) as x = f t with f the longest prefix with letters ≤ 1, and let J(s) = ⋂_x G(σ(f))·t; by Theorem 5.4, J(s) ⊆ I₁^B(s). For s = 8, 9, 10, 11 (B = 22), J(s) misses at most 2 patterns of I₁^B(s) (with their swaps). A *steep run* of t is a maximal run of letters ≥ 2 (not a hill in the sense of 9.1); restricting to tails with at most one steep run never gives J(s), and the number of steep runs needed grows (three at s = 9, 10). So describing U(s) means describing what of G(s′) survives a tail of about s/3 steep runs; no formula built from single staircases can be exact. *Example (s = 9, exact sets, nonnegative beginnings with slacks ≤ 14).* The pattern (33 | 3) is reachable after every beginning ending in 1 with at most one steep run (e.g. 3 3 2 1, 3 2 1 1 1 1, 1 1 1 1 2 2 1), but not after the beginning with two steep runs 3 2 1 0 2 1: the patterns from which 2 1 can reach (33 | 3) are (− | 51), (4 | 11), (5 | 1), (41 | 1), (51 | −), all with a part ≥ 4, while ∅·(3 2 1 0) has all parts ≤ 3. Restricting to at most 0, 1, 2, 3 steep runs gives |I₁^14(9)| = 212, 34, 16, 12 (code: agents/repair/hills.js, ex2.js).

---

## 7. Weights at the cut

**Definition 7.1.** A *weight* is a function ω ≥ 0 on patterns with ω(gᵀ) = ω(g) and ω(𝒫_s) > 0 for every s. For S ⊆ 𝒫_s write ω(S) = Σ_{g∈S} ω(g), and a_s(l) = inf_{x ∈ W(s,l)} ω(∅·x) / ω(𝒫_s).

**Proposition 7.2 (majority; card majred).** If a_s(1) + a_s(0) > 1 for every s ≥ 1, every valid word is solvable. *Proof.* At the cut of Lemma 1.5, ω(∅·x) + ω(y·∅) = ω(∅·x) + ω(∅·ȳ) > ω(𝒫_s), so the two sets meet; apply 3.4. ∎ (Putting all the weight on one universal state gives a_s(1) + a_s(0) = 2, so 6.4 is the extreme case.)

**Definition 7.3 (dim).** dim(λ | μ) = C(s, |λ|) f^λ f^μ, the number of ways to grow the pattern one box at a time (f^λ = number of standard Young tableaux). dim(2 | 1) = 3, dim(1 | 1) = 2; ω(𝒫_s) = 1, 2, 6, 20, 76, 312, 1384, … for s = 0, 1, 2, …

**Observation 7.4 (cards dimweight, zerodim, fallrepair).** With ω = dim, a_s(1) + a_s(0) ≥ 1.29 for all s ≤ 24. The letter 0 never lowers ω(S) for any S (s ≤ 13). Falling letters do not shrink the deficit 1 − ω(∅·x)/ω(𝒫_s) by a uniform factor (s ≤ 16). Warning: ∅·1ˢ ⊆ C(s) (the class rule), and the dim-share of C(s) is below ½ for 32 ≤ s ≤ 44, so plain dim needs a_s(0) > ½ there; weights supported on central patterns avoid this.

**Observation 7.5 (weights with monotone letters; agents/spread, PR #27).** Over all words with slacks ≤ S, a linear program finds transpose-invariant weights with ω(∅·xe) ≥ ω(∅·x) whenever e < last letter of x (falls never lose), and still a_s(1) + a_s(0) − 1 ≥ 0.75 (S ≤ 10); with flat letters also monotone, ≥ 0.548. But no such weights bound the loss of rising letters by a factor β ≤ ½ (infeasible at S = 8), so falls alone give no induction: a beginning ending in 1 is a peak followed by falls and flats. A total-variation test on walk counts is weaker than the weight test and fails by s = 10.

---

## 8. BRIDGE: the steep middle

**Definition 8.1.** If a valid word has a high letter before a low letter, write w = x m y with m running from the first high letter to the last low letter; s₁ = σ(x), s₂ = σ(xm).

**Conjecture 8.2 (BRIDGE; card bridge).** **G(s₁)·m meets G(s₂)ᵀ.** By 5.4 and 4.4, G(s₁) ⊆ ∅·x and G(s₂)ᵀ ⊆ y·∅, so BRIDGE together with 5.5 implies the conjecture (and for x, y empty it is the conjecture for that word).

**Observation 8.3.** BRIDGE holds for all 48,064 such words with n ≤ 13 and 200 random longer ones. The covering form G(s₂)ᵀ ⊆ G(s₁)·m is false (first at 2 3 2 1 0 −1 −2 −1 −1 −1 −1 −1; card bridgecover). Odd-count and one-line shortcuts fail at n = 25 and 19 (cards oddbridge, linebridge).

## 9. Pins and chains: words made of hills

This section leaves the machine and works on the board directly. b_k = r + c is stone k's target (1.1).

**Definition 9.1 (hill; mass).** A *hill* of a word is a maximal stretch that first rises (letters ≥ 0) and then falls (letters ≤ 0); a new hill starts at each positive letter that follows a negative one. (Not the "steep run" of 6.10.) For a stretch A of letters, its *positive mass* P(A) is the sum of its positive letters and its *negative mass* N(A) the sum of |e| over its negative letters; P(k), N(k) are the masses of e₁ … e_k, so σ_k = P(k) − N(k).

*Example (used throughout).* e = 1 2 1 0 −1 −1 | 1 0 −1 −2 (n = 10, two hills); targets b = 3, 6, 7, 8, 9, 11, 15, 16, 17, 18; slacks 1 3 4 4 3 2 3 3 2 0.

**Lemma 9.2 (chain; Lemma R′ of agents/oddsplit/REPORT3.md).** Let B = {b₁ < … < b_k} be targets, R = {r₁ < … < r_k} rows and C = {c₁ < … < c_k} columns. If the multisets {r_i + c_i − 2i} and {b_i − 2i} are equal, the number of ways to place the k stones on R × C (one per row and column of R, C, stone i on r + c = b_i) is odd. Such (B; R, C) is a *chain*. *Proof.* Translate Lemma R of agents/oddsplit/REPORT.md: the count mod 2 is a Littlewood–Richardson coefficient, and the condition puts it at an extreme of the dominance order, where the coefficient is 1. ∎
*Reading.* Pair the i-th free row with the i-th free column (a staircase). Its letter r_i + c_i − 2i counts the excluded rows below r_i plus the excluded columns left of c_i. The chain condition says these staircase letters and the stones' own letters agree as multisets; the staircase itself need not be a solution.

**Proposition 9.3 (pinned stones plus one chain; agents/pin/REPORT.md §1).** Pin stones k₁ < … < k_m. Removing them raises the letter of each later stone by 2 per pin before it: let U be the multiset {e_k + 2·#(pins before k)} over the free stones and β_v = #{u ∈ U : u < v}. If 0 ≤ U ≤ 2m, put pinned rows at β_{2j−1} + j and pinned columns at β_{2j} + j (j = 1..m) and give pin j the j-th pinned row and column. Then the free stones form a chain (9.2), so the word is solvable as soon as each pin's cell has its target: r + c = b_{k_j}. *Proof.* Each pinned line raises the staircase letter of every free cell beyond it by 1; rows and columns alternately, at the positions β, make the staircase letters exactly U. ∎ The cells are forced by the choice of pins.

**Lemma 9.4 (σ form; letters in [−2, 2]).** Cut the word as G₀ k₁ G₁ … k_m G_m with no negative letter in G₀ and no positive letter in G_m. Pin j's cell has its target if and only if **N(G_j) = σ_{k_j}**: the negative mass of the gap after a pin equals the slack at the pin. *Proof sketch.* The cell of pin 1 is (1 + #{u ≤ 0}, 1 + #{u ≤ 1}). A free letter before pin 1 contributes 2 − e (climbing keeps the cell low); a letter of G₁ is shifted to e + 2 and contributes |e| if e < 0, else 0; later letters contribute 0. Equating with b_{k₁} gives e_{k₁} + P(G₀) = N(G₁); summing over pins gives the form. ∎
*Example.* Pins at stones 2 and 10: U = {1, 1, 1, 1, 2, 2, 3, 3}, β = 0, 4, 6, 8, cells (1, 5) and (8, 10), sums 6 = b₂ and 18 = b₁₀. Check: σ₂ = 3 = N(stones 3–9); σ₁₀ = 0 = N(∅). The chain has 3 completions.

**Theorem 9.5 (two hills; agents/pin/REPORT.md §2).** Every valid word with all letters in [−2, 2] and at most two hills is solvable. *Proof.* Split at tight cuts (one hill is card uni2). Let N₁ be the negative mass of hill 1 and l₂ the last positive letter of hill 2. Pin k₁ on hill 1's rise and k₂ ≥ l₂, with b = negative mass of l₂ … k₂ − 1; then pin 2's equation holds automatically and pin 1's reads **P(k₁) = N₁ + b**. On the rise P(k) moves in steps ≤ 2, so it hits N₁ or N₁ + 1 (N₁ + 1 ≤ P(rise) as there is no tight cut); a fall starts with −1, so b = 0 and b = 1 are both available. ∎ Hill 1 hands hill 2 one bit, b. New coverage: 5,407 of the 11,144 two-hill words without a tight cut at n = 14 lie outside Theorems 0′ and H.

**Observation 9.6 (three hills).** Letters in [−2, 2], no tight cut: the least number of pins is at most the number of hills for n ≤ 14. One pin per hill in σ form fails for 7 three-hill words at n = 14 (first 2 1 0 −1 2 1 0 −1 −2 0 1 0 −1 −2); allowing one swapped pair fixes n = 14 and fails for 12 words at n = 16, which need 4–5 pins in close pairs ("clusters"). Cause: a −2 makes N skip the value the next pin's equation needs. Fixed pin rules (turn stone, first or last positive) fail from n = 8–10. Open: does the information one hill passes to the next stay bounded (as b ∈ {0, 1} does for two hills)? Bounded would give an induction over hills for all of [−2, 2] (card threehill).

---

## Index of cards by section

§2: interface, notation · §5: l1, upone, nocross, slack16, slackB, alivedom, alivebox, online · §6: cutcore, cutgame, nonneg · §7: majred, dimweight, zerodim, fallrepair · §8: bridge, bridgecover, transfer, hybridplain, oddbridge, linebridge, hill2, padextreme · §9: uni2, pintwo, l22sigma, threehill.
