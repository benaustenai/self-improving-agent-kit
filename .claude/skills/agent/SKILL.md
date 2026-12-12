---
name: agent
description: Build, run or change an agent on the self-improving method (doer, answer key, checker, coach). Use for any agent work.
---
# Build, run or change an agent
`method/METHOD.md` is the source of truth; read the section you need.

## Build (method "Setting up an agent", stages 1-9, in order)
Copy `agents/_example/` to `agents/<name>/`. Open with a no-tools conversation about the owner's job and what the agent is for; never open with a permission prompt. If the agent writes in the owner's name and `voice/VOICE.md` is empty, run the 15-minute voice interview, still no tools. Then show `method/RECOMMENDED.md` (people we'd recommend studying, grouped by job); the owner picks or says "I'll choose my own". Announce the research, ask for only the picked sites in one go, and read real work by people doing the job well (if it can't be read, ask once, don't loop). Then run the brief interview and the answer-key interview separately (a suggested answer for every part, questions as one numbered list). Fill every file; `python3 tools/kit_check.py check agents/<name>` until PASS. Prove the checker blind on the known cases (one fresh subagent per case, expectations written first). Then one trial run, marked as a trial. Mark drafts waiting on the owner with `DRAFT` on line 1; pre-flight fails until the owner's yes replaces it.

## Run
Follow `agents/<name>/LAUNCH.md` exactly: gate, doer, checker (fresh, read-only), coach on any FAIL, cost, owner. Check the output file exists on disk. Spot-check two of the checker's marks.

## Change
Back the file up. Brief changes go through `versions/` (live → `GENERATOR_v<n>.md`, then the candidate goes live) with the owner's yes, except small add-only coach edits. If ANSWER_KEY or VERIFIER changed, re-prove the checker before its marks count. Re-run `kit_check.py check` so the gate opens. Log the change in one line in `agents/<name>/CHANGES.md`.

## Never
Never skip the checker or the coach. Never let the doer see KNOWN_CASES, VERIFIER or COACH. Never trust a run's own reply that it wrote a file.
