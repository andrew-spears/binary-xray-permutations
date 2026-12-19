# Instructions for agents (Devin, Claude, others)

## How the project runs
- **Devin** does the research: experiments and proofs, each in its own folder `agents/<task>/` with a `REPORT.md`, delivered as a pull request.
- **Claude** reviews and merges the pull requests, keeps the dashboard and notes consistent, and explains results to Andrew.
- **Andrew** reads the dashboard (https://andrew-spears.github.io/binary-xray-permutations/) and Claude's explanations. He does not read markdown state files, so there are none: the dashboard is the record of where things stand.

## Where things are
- `map/` — the dashboard. Cards in `map/build.py`; routes (each with a summary and the open gap) in `map/dashboard_data.py`; `python3 map/build.py` rebuilds `graph.json`. Rules for cards: `docs/claims-map-guide.md`.
- `docs/notes.md` — definitions and numbered results of the machine route (cards cite "Notes 3.2"; build.py checks the citations).
- `docs/lecture-notes/` — readable PDF introductions (machine, pins and hills, F₄ tournaments).
- `agents/` — one folder per investigation: code, outputs, `REPORT.md`. Shared helpers: `agents/SETUP.md`.

## When you finish a piece of work
1. Write `agents/<task>/REPORT.md`: HIT (precise claim, exact range, recheck command under 10 minutes) or NOTHING. Mark what is proved, what is tested, and what is open.
2. If it changes what we believe, update the dashboard: add or edit cards in `map/build.py` (one precise statement each; failed rules become red children; the parent stays open), put new card ids in one route in `map/dashboard_data.py`, update that route's summary and gap, run `python3 map/build.py`.
3. Open a pull request against `main`.

## Choosing what to work on
The routes in `map/dashboard_data.py` (state "active") and their gaps are the frontier. Before starting, find the relevant card and its red children: don't redo a failed attempt without a new idea.

## Definitions that are easy to get wrong
- **Minimal move:** stones at a < b, with a+1 and b−1 empty and every mark strictly between occupied, move to a+1 and b−1.
- **Valid:** Landau holds, with equality at k = n. **No tight cut:** strict inequality for every k < n.
- **Mirror:** D ~ −D (transpose). Only D without a tight cut matter.
