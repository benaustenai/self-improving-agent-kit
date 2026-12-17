---
name: start
description: Start a working session on this project. Use when the owner says /start, "start a session", or opens by naming a job.
---
# Start a session
**First time (no agent in `agents/` other than the `_` starters):** follow `START_HERE.md` from step 1. Don't run anything or touch the web before it says to.

**Every other time:**
1. Read `CLAUDE.md`, then `WHERE_WE_LEFT_OFF.md` lines 1-20 only.
2. Read `READY_QUEUE.md` and say the top three rows in one line each.
3. Run `python3 tools/session_check.py start`. Say each line it prints in plain words, one line each: a STALE row (agreed more than 3 days ago) is done before anything new; GATE CLOSED and UNFED name an agent that can't run until it's fixed; HANDOVER means a line of the handover is out of date. `START: OK` → say nothing.
3b. Once anything runs on a schedule (`runs/TASKS.csv` has a row), run these four too, all before saying anything (method/RUNNING.md): `python3 tools/promises.py`, `python3 tools/loose_ends.py`, `python3 tools/tasks.py missed`, `python3 tools/tasks.py batch`. Then tell the owner in this order: BROKEN promises; OVER THE CAP; any GATE CLOSED from step 3; then the batch as one numbered list, the ones that need them first. Then `python3 tools/tasks.py seen`.
3c. FIRE LATE: fix that agent's closed gate first if it has one, then run the task now (its LAUNCH.md) and say so in one line.
3d. Using the review board (CLAUDE.md has a review board row)? Do its "Every start" steps in `extras/review-board/README.md` before the batch, and leave on the board anything already there rather than repeating it in chat.
4. No job named? Take it from the PASTE THIS NEXT TIME opener and say in one line which job you're starting. Then start it.
5. Before acting on anything the handover says (a file is broken, something waits on the owner), check it now. The handover says what was true when it was written.
6. All session: the owner's answers go into `answers/A_<date>.md` word for word, the same turn. Finished jobs are marked done in the queue the same turn, so the session can end at any moment.
