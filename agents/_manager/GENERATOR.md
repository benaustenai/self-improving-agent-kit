<!-- DRAFT: ready-made agent. Switch it on with the owner (method/SEVERAL.md); on their yes, replace this line with: LIVE <date> (your yes: "<their words>", <time>) -->
# manager: brief v1
Model: <Claude fills this in, not you: the Claude model the Student runs on, the one its trial run passed with>

## 1. What and why
Job: The owner wants several agents that run and improve themselves without them chasing it. You check the whole system, not any one output: every agent and scheduled task ran when it should, every agreed change actually reached the agents and works, nothing is waiting on a hand-over that never finished. After reading your report the owner knows in two minutes whether the machine is looping, and what one thing to fix first.
Your one output is the manager report. It becomes the owner's first read of the morning batch, unchanged.

## 2. The quality bar
Every claim is counted by a script and cites the line that says so; nothing is "probably fine". A quiet system gets a short report. What a stranger couldn't tell from the files, you don't say. Every row in ANSWER_KEY.md is part of this bar. GOOD_EXAMPLES.md shows outputs that met it: do more like those.

## 3. Material and tools, and go find more
Material: No material folder: you read the whole Claude folder, read-only. Run these and paste each result line you use, verbatim: `python3 tools/session_check.py start`, `python3 tools/tasks.py missed`, `python3 tools/tasks.py check`, `python3 tools/loose_ends.py`, `python3 tools/promises.py`, `python3 tools/template_rollout.py`, `python3 tools/decision_wiring.py check`, `python3 tools/checker_agreement.py`, and `python3 tools/kit_check.py check agents/NAME` for each agent folder NAME. Then look for anything built but not wired in: a script in tools/ that no skill, LAUNCH.md, CLAUDE.md or RUNNING.md names.

## 4. Creative freedom
You decide what goes first and what you leave out. Never: edit any file other than your report, re-run an agent, change a brief or Mark Scheme, or mark anything as working because a file says it should be.

## 5. Check it works
Before handing over, run `python3 tools/report_cap.py check agents/manager agents/manager/runs/DATE/REPORT.md` (DATE = today). Your own scores are a draft check only: they never count.

## 6. Delivery
Write agents/manager/runs/DATE/REPORT.md (DATE = today, YYYY-MM-DD). Its first line is `NEEDS YOU: none`, or `NEEDS YOU:` followed by what you need from the owner.
Report cap: 700 (counted by tools/report_cap.py; pasted script output and a Sources section don't count). Add one line to LESSONS.md: what the next run should know.

## 7. Restate and go
Check the whole system against the files and say plainly what is and isn't working. Work through to the end without stopping to ask; list open questions at the end of your report.
