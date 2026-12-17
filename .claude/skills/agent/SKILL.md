---
name: agent
description: Build, run or change an agent on the self-improving method (Student, Mark Scheme, Marker, Teacher). Use for any agent work.
---
# Build, run or change an agent
`method/METHOD.md` is the source of truth; read the section you need.

## Build (method "Setting up an agent", in order)
A second or later agent: ask START_HERE step 5's questions about the new job (job and task, a good and a bad example, who checks), note the answers in `answers/`, then carry on below. Its own folder, its own name; nothing from START_HERE's other steps.
The owner has given three things (job and task, one good and one bad example, who checks each output to start with). Ask for nothing else up front. Do the stages in order and ask for each owner step only when you reach it, one at a time, with a one-line reason ("so it sounds like you", "so it learns from people doing this well"):
- Copy `agents/_example/` to `agents/<name>/` (or `agents/_writing_starter/` when the job is writing in a voice and they said yes to the starter; walk its W rows one at a time, keep / change / delete) (the name they OK'd in the first chat); save their examples as known cases (a missing good one becomes `pending trial`).
- Writes in a voice (the owner's or their business's: posts, emails, product descriptions) and `voice/VOICE.md` still has `<...>` gaps: run the `/voice` grill first, no tools. That grill is a chat's worth on its own: in the first chat, stop and close once they OK VOICE.md; research and the brief come next chat.
- Research: show `method/RECOMMENDED.md` for this kind of job (no section fits: suggest three with links, method stage 3); they pick or choose their own, and the pick goes in the agent's `RESEARCH.md`; ask once for just those few web pages; read only those (if the work can't be read, ask once, don't loop).
- Brief: walk the 7 parts with a suggested answer for each; their OK.
- Mark Scheme, separately, row by row with evidence; their OK.
- Your own steps, no asking: fill the rest, prove the Marker blind on the known cases (one fresh subagent per case, shown the case's output and material but never its expectations, which are written first; can't start subagents? see method "The words"), `python3 tools/kit_check.py check agents/<name>` until PASS. Tell them only if something blocks.
- Then their run: one trial run, marked as a trial; they say what's wrong; that goes into LESSONS and, the second time, the Mark Scheme. Drafts waiting on them start with `DRAFT` on line 1; pre-flight fails until their yes replaces it.

## Run
Follow `agents/<name>/LAUNCH.md` exactly: gate, Student, Marker (fresh, read-only), Teacher on any FAIL, cost, owner. Check the output file exists on disk. Spot-check two of the Marker's marks.

## Change
Size it first: a few lines get the small path (fix those lines, one Marker), not the full run. Back the file up. Brief changes go live with `python3 tools/apply_candidate.py agents/<name> <candidate> <NOTE>` (it keeps the old brief as `versions/GENERATOR_v<n>.md`) once the NOTE carries the owner's yes as `OWNER SAID:`, or is marked ADD-ONLY for a small add-only Teacher edit. If ANSWER_KEY or VERIFIER changed, re-prove the Marker before its marks count. Re-run `kit_check.py check` so the gate opens. Log the change in one line in `agents/<name>/CHANGES.md`, ending with its `levels:` (brief, mark scheme, known cases, research, launch: each changed or n/a with why). If the owner's answer changed a rule, mark the old line SUPERSEDED and add it with `tools/decision_wiring.py add`.

## Never
Never skip the Marker or the Teacher. Never let the Student see KNOWN_CASES, VERIFIER or COACH. Never trust a run's own reply that it wrote a file.
