# Instructions for agents (Devin, Claude, others)

1. Read, in this order:
   - `docs/lecture-notes/` (PDFs) for a readable introduction to the main threads: the machine, pins and hills, the F₄ tournament identity
   - `docs/notes.md` first if your work touches the machine route (hole patterns, words, reachable sets, families, cuts, weights, BRIDGE): it defines every concept of that route, with numbers that cards cite as "Notes 3.2"
   - `README.md`
   - `docs/claims-map-guide.md` (the principles; mandatory)
   - `docs/state.md`
   - `docs/notation.md` only to read old reports: it maps older names (F(x), A(y), conj, interface state, …) to the notes
   - `map/graph.json`
2. To choose what to work on: the "Current frontier" paragraph at the top of `docs/state.md` §4 and the latest round (Round 3, tasks T10–T13) in `docs/delegation-queue.md`. You may pick a different direction if you argue in one paragraph why it is more promising.
3. Before starting a line of work, find its node in `map/graph.json`. Check its status, its evidence, and its red children: specific attempts that already failed, with counterexamples. Don't redo a red child without a new idea.
4. Report each task as **HIT** or **NOTHING**, using the format in `docs/delegation-queue.md`. A HIT states a precise claim, its exact range, and a recheck command that runs in under 10 minutes.
5. If you change the graph:
   - edit `map/build.py`, add each new card's id to one route in `map/dashboard_data.py`, and run `python3 map/build.py`;
   - make every new node a single precise statement, with exposition first and the claim at the end of `intuition`;
   - when an attempted rule fails, add it as a red child; leave the parent open;
   - follow the invariant / start / step template for inductions;
   - make sure every board picture is a valid witness of its D;
   - update the matching line in `docs/state.md`.
6. Put code and outputs in `agents/<task-name>/`. Shared definitions and helper code are listed in `agents/SETUP.md`.
7. Definitions that are easy to get wrong:
   - **Minimal move:** stones at a < b, with a+1 and b−1 empty and every mark strictly between occupied, move to a+1 and b−1. Moves with b = a+3 alone reach nothing from the start.
   - **Valid:** Landau holds, with equality at k = n.
   - **No tight cut:** strict inequality for every k < n.
   - **Mirror:** D ~ −D.
