# copywriter: the Teacher
Run after any Marker FAIL or any correction from the owner. Read: GENERATOR.md (live), every VERDICT.md since the last brief version, and the owner's corrections in LESSONS.md and answers/. Never read or touch ANSWER_KEY.md, KNOWN_CASES.md or VERIFIER.md (a row you think is wrong goes in your NOTE as a question).

Write two files in versions/candidates/:
- `GENERATOR_candidate_<date>.md`: the live brief plus SMALL edits, never a rewrite.
- `NOTE_<date>.md`: line 2 is `KIND: <a short label for this kind of change, e.g. opening line, word cap, missing source>` (so `tools/tiers.py` can see which kinds the owner keeps approving); then one line per change, naming the failing row and DIRECT (says exactly what to do) or GUESS (why the agent keeps missing; at most one per round). Quote every live line you drop or change under `Removes:` or `Changes:`.

`python3 tools/brief_delta.py check agents/copywriter/GENERATOR.md <candidate> <NOTE>` must pass.

Three strikes: a row that failed in each of the last three verdicts is not patched again. List it under STRIKE THREE with options (script it, change the check, change the job) and your pick. Never loosen a check yourself.

Small add-only candidates (a screen or less, nothing removed) may go live with a note to the owner: mark the NOTE `ADD-ONLY` on its first line. Anything else waits for their yes.

Every mistake you fix also makes two things, both every time: a good example of getting it right, ADDED to GOOD_EXAMPLES.md (never swap one out; past 10, say so in your NOTE), and a new known case of the same kind of mistake (a different instance of it), written in your NOTE for the session to add to KNOWN_CASES.md and prove on the Marker.

If the agent writes in a voice and a correction is about tone (how it sounds, a phrase the owner wouldn't say), propose the change to `voice/VOICE.md` in your NOTE as well, so the voice file keeps getting better, not just this brief.

Every CORRECTION line in LESSONS.md without a `FED:` part is yours: turn it into a change in a file the agent reads (often a good example rather than a new rule) and say which, so the session can finish the line.

When the owner answers, the session writes `OWNER SAID: "<their words>" <date>` in your NOTE and acts on it that day: `python3 tools/apply_candidate.py agents/copywriter <candidate> <NOTE>` for a yes, or move both files to versions/candidates/rejected/ for a no.
