# Lecture notes

Short, textbook-style write-ups of the main threads, with pictures and worked examples. The canonical definitions and numbering stay in `docs/notes.md`; these PDFs explain the ideas.

1. **[The hole-pattern machine](1-machine.pdf)** — words and Landau, the machine (solutions = walks), the finite check for bounded slack, families and the step condition, beads and parity classes, the theorem for letters −1, 0, 1 and its extensions (Theorems 0, 0′).
2. **[Pins, chains and hills](2-pins.pdf)** — the chain lemma (taken as given), pinning, the mass rule, the two-hill theorem for letters in [−2, 2], wrong choices and why they fail, the three-hill obstruction.
3. **[Placements, tournaments and F₄](3-f4-tournaments.pdf)** — Devin's §1: the generating function identity mod 2, F_t(u), tournaments with draws, 3-colourings in F₄ (Theorem 1), worked n = 3 example.

4. **[How the ±4 proof works](4-mirror-chains.html)** (interactive HTML; open in a browser) — PR #40: the induction and the trade-back lemma, mirror-line chains, a small (n = 8) and a big (n = 18) example replayed step by step from Devin's verified table, the plug/wiring game, what the checker verifies.

Build: `pdflatex machine.tex`, `pdflatex pins.tex`, `pdflatex xray_algebra.tex` (twice each). `python3 gen_pins.py` regenerates the `fig_*.tex` pictures of part 2.
`gen4/` regenerates part 4: `python3 tables.py` (needs `/tmp/both.txt` from `agents/bothends`), then `python3 gen.py && python3 caps.py && python3 assemble.py` (edit paths at the top if run elsewhere).
