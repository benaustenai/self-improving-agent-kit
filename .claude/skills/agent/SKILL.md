---
name: agent
description: Build, run or change an agent on the self-improving method (doer, answer key, checker, coach). Use for any agent work.
---
# Build, run or change an agent
`method/METHOD.md` is the source of truth; read the section you need.

## Build (method "Setting up an agent", in order)
The owner has given three things (job and task, one good and one bad example, who checks each output to start with). Ask for nothing else up front. Do the stages in order and ask for each owner step only when you reach it, one at a time, with a one-line reason ("so it sounds like you", "so it learns from people doing this well"):
- Copy `agents/_example/` to `agents/<name>/`; save their examples as known cases (a missing good one becomes `pending trial`).
- Writes in the owner's name and `voice/VOICE.md` is empty: run the `/voice` grill first, no tools.
- Research: show `method/RECOMMENDED.md` for this kind of job; they pick or choose their own; ask once for just those few web pages; read only those (if the work can't be read, ask once, don't loop).
- Brief: walk the 7 parts with a suggested answer for each; their OK.
- Answer key, separately, row by row with evidence; their OK.
- Your own steps, no asking: fill the rest, prove the checker blind on the known cases (one fresh subagent per case, expectations written first), `python3 tools/kit_check.py check agents/<name>` until PASS. Tell them only if something blocks.
- Then their run: one trial run, marked as a trial; they say what's wrong; that goes into LESSONS and, the second time, the answer key. Drafts waiting on them start with `DRAFT` on line 1; pre-flight fails until their yes replaces it.

## Run
Follow `agents/<name>/LAUNCH.md` exactly: gate, doer, checker (fresh, read-only), coach on any FAIL, cost, owner. Check the output file exists on disk. Spot-check two of the checker's marks.

## Change
Back the file up. Brief changes go through `versions/` (live → `GENERATOR_v<n>.md`, then the candidate goes live) with the owner's yes, except small add-only coach edits. If ANSWER_KEY or VERIFIER changed, re-prove the checker before its marks count. Re-run `kit_check.py check` so the gate opens. Log the change in one line in `agents/<name>/CHANGES.md`.

## Never
Never skip the checker or the coach. Never let the doer see KNOWN_CASES, VERIFIER or COACH. Never trust a run's own reply that it wrote a file.
