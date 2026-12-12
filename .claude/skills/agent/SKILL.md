---
name: agent
description: Build, run or change an agent on the self-improving method (doer, answer key, checker, coach). Use for any agent work.
---
# Build, run or change an agent
`method/METHOD.md` is the source of truth; read the section you need.

## Build (method "Setting up an agent", stages 1-8, in order)
Copy `agents/_example/` to `agents/<name>/`. Research real examples of people doing the job well, then run the brief interview and the answer-key interview separately (a suggested answer for every part, questions as one numbered list). Fill every file; `python3 tools/kit_check.py check agents/<name>` until PASS. Prove the checker blind on the known cases (one fresh subagent per case, expectations written first). Then one trial run, marked as a trial.

## Run
Follow `agents/<name>/LAUNCH.md` exactly: gate, doer, checker (fresh, read-only), coach on any FAIL, cost, owner. Check the output file exists on disk. Spot-check two of the checker's marks.

## Change
Back the file up. Brief changes go through `versions/` (live → `GENERATOR_v<n>.md`, then the candidate goes live) with the owner's yes, except small add-only coach edits. If ANSWER_KEY or VERIFIER changed, re-prove the checker before its marks count. Re-run `kit_check.py check` so the gate opens. Log the change in one line in `agents/<name>/CHANGES.md`.

## Never
Never skip the checker or the coach. Never let the doer see KNOWN_CASES, VERIFIER or COACH. Never trust a run's own reply that it wrote a file.
