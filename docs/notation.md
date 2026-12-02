# Notation for the hole-pattern machine

The standard notation for cards, reports and chats from 2026-12-02 on. Older reports use F(x), A(y), conj, step_m(·); the dictionary at the end translates.

## Objects

| symbol | meaning |
|---|---|
| g = (λ \| μ) | a **hole pattern**: rows diagram λ, columns diagram μ (rows and columns numbered from the bottom-left corner; for each used row, one box per unused row below it; the same for columns) |
| \|g\| | its slack = \|λ\| + \|μ\| |
| ∅ | the empty pattern (− \| −), the only pattern of slack 0 |
| 𝒫_s | all patterns of slack s |
| e | a **letter** (shift): target of stone k minus 2k |
| w = e₁e₂…eₙ | a **word** (tape); concatenation is juxtaposition, xy. (Not +: + adds slacks.) |
| σ(w) | e₁ + … + eₙ, the change in slack along w; the slack after a beginning x is σ(x) |
| legal word | each letter is at least the previous letter − 1 (the diagonals increase) |
| valid word | legal, all slacks ≥ 0, σ = 0 (Landau's condition) |

## Moves

**g →ʷ h** (in plain text g →_w h): some walk that follows the letters of w, in order, takes g to h.
For a single letter this is one arrow of the graph. g →^{xy} h iff g →^x k →^y h for some k.

**w is solvable** iff ∅ →ʷ ∅.

## Sets: forward and backward images

| symbol | meaning | old name |
|---|---|---|
| S·w | {h : g →ʷ h for some g ∈ S}, the patterns reachable from S along w | step_w(S) |
| w·T | {g : g →ʷ h for some h ∈ T}, the patterns from which w can reach T | |
| ∅·x | the **reachable set** after the beginning x | F(x) |
| y·∅ | the **completion set**: patterns from which the ending y can finish | A(y) |

Rules: (S·x)·y = S·(xy) and x·(y·T) = (xy)·T. A word w = xy is solvable iff **∅·x ∩ y·∅ ≠ ∅**, at any cut.

Two kinds of statement about sets must not be confused:
- **meets** (∃∃): S·w ∩ T ≠ ∅: some walk along w goes from S to T.
- **covers** (∀∃): T ⊆ S·w: every pattern of T is reached from some pattern of S along w. This is the form of every step condition.

## Symmetries (both checked on every arrow from patterns of slack ≤ 7, letters −4…4)

| symbol | meaning |
|---|---|
| gᵀ = (λ′ \| μ′) | transpose both diagrams; Sᵀ = {gᵀ : g ∈ S} |
| g* = (μ \| λ) | swap rows and columns |
| w̄ = (−eₙ)…(−e₁) | reverse the word and negate every letter (the film run backwards) |

- **Mirror law:** g →ʷ h ⟺ hᵀ →^{w̄} gᵀ. Hence w·T = (Tᵀ·w̄)ᵀ, and in particular **y·∅ = (∅·ȳ)ᵀ**.
- **Swap law:** g →ʷ h ⟺ g* →ʷ h*. Every reachable set is closed under *.
- w̄ is valid iff w is; w̄ has no high letter iff w has no low letter.

## Families and word classes

| symbol | meaning |
|---|---|
| C(s) | central patterns of slack s: a(λ) + a(μ) = s mod 2, a = 2-core charge |
| G(s) | the family of the proof for letters ≤ 1: C(s) minus the explicit thin set T(s) |
| G⁻(s) | the slightly larger family used right after a negative letter |
| high / low letter | e ≥ 2 / e ≤ −2 |

## The results in this notation

- **Step condition** (letters −1, 0, 1): G(s + e) ⊆ G(s)·e for every s and e.
- **Theorem 0** (no high letter): x legal with letters ≤ 1 ⟹ G(σ(x)) ⊆ ∅·x.
- **Mirror of Theorem 0** (no low letter): y with letters ≥ −1, starting at slack s ⟹ G(s)ᵀ ⊆ y·∅.
- **Theorem 0′** (low letters before high letters): w = xy as above; (s \| −) ∈ G(s) ∩ G(s)ᵀ, so ∅·x ∩ y·∅ ≠ ∅.
- **BRIDGE** (open, tested to n = 13): w = x m y, m from the first high letter to the last low letter, s₁ = σ(x), s₂ = s₁ + σ(m):

  **G(s₁)·m ∩ G(s₂)ᵀ ≠ ∅** (meets).

  The covering form G(s₂)ᵀ ⊆ G(s₁)·m is **false**: it holds for 48,047 of the 48,064 BRIDGE words with n ≤ 13; the shortest failure is 2 3 2 1 0 −1 −2 −1 −1 −1 −1 −1 (s₁ = 0, s₂ = 5: 2 of the 24 patterns of G(5)ᵀ are not reached).
- **Bounded slack**: a situation is (∅·x, σ(x), last letter of x); the search checks ∅·x ≠ ∅ for every legal x with all slacks ≤ B.
- **Majority at a cut 1|0** (weights): for a weight ω on 𝒫_s with ω(gᵀ) = ω(g), ω(∅·x) + ω(y·∅) > ω(𝒫_s) forces ∅·x ∩ y·∅ ≠ ∅.

## Dictionary from older reports

F(x) = ∅·x; A(y) = y·∅; step_m(S) = S·m; conj(u) = uᵀ (in the code's coordinates (λ, ν = μ′) conj conjugates both entries, which is uᵀ in display coordinates); −reverse(y) = ȳ; "word", "letter", "slack" unchanged.

Also: "interface state" (older cards and reports) = hole pattern; CF(s, l) (agents/universal) = ∩ ∅·x over beginnings of slack s with last letter l; "carried into" / "carries" (older cards) = covers or meets, so say which; Central(s) = C(s). Cards: the machine is explained on card `interface`, this notation on card `notation`.
