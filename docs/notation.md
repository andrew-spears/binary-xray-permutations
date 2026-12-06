# Notation for the hole-pattern machine (superseded)

**docs/notes.md supersedes this file.** The notes define every object of the machine route (words, slack, hole patterns, arrows, walks, images, reachable and completion sets, meets and covers, the two symmetries, families, I_l(s), U(s), weights, BRIDGE) with numbers, and cards cite them as "Notes 3.2" or "Notes §6". Use the notes' terms and symbols in new cards and reports.

Only the dictionary from older names is kept here, to read old reports and agent code.

## Dictionary from older names

| older name | notes |
|---|---|
| F(x), "alive set", "reachable states after x" | ∅·x, the reachable set (Notes 3.2). The *alive* set of older cards was ∅·x ∩ ⋃ y·∅ over the endings y that complete x: the part of ∅·x that can still be finished. |
| A(y), "completable set" | y·∅, the completion set (Notes 3.2) |
| step_m(S), step_w(S) | S·m, the forward image (Notes 3.1) |
| conj(u) | uᵀ (Notes 4.1). In the code's coordinates (λ, ν = μ′) conj conjugates both entries, which is uᵀ in display coordinates. |
| −reverse(y) | ȳ (Notes 4.1) |
| interface state, hole state, state | hole pattern g = (λ \| μ) (Notes 2.1) |
| shift (of a stone) | letter e_k (Notes 1.1) |
| tape | word (Notes 1.1) |
| move (one stone on the machine) | arrow g →ᵉ h (Notes 2.4) |
| "carried into", "carries" | covers or meets (Notes 3.5): say which |
| Central(s), "the odd-even class" | C(s), the central patterns (Notes 5.3) |
| CF(s, l) (agents/universal) | I_l(s) (Notes 6.2) |
| universal pattern, universal hole pattern | universal cut state, U(s) (Notes 6.3) |
| Theorem 0 / Theorem 0′ (agents/l2sets) | Notes 5.4 / Notes 5.5 |
| U(s) in agents/l2sets/REPORT.md | T⁻(s), with G⁻(s) = C(s) ∖ T⁻(s) (card upone); not the U(s) of Notes 6.3 |
| mirror (of a pattern) in agents/simorder | the swap g* (Notes 4.1) |

"word", "letter" and "slack" kept their meaning.
