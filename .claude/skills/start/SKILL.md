---
name: start
description: Start a working session on this project. Use when the owner says /start, "start a session", or opens by naming a job.
---
# Start a session
**First time (no agent in `agents/` but `_example`):** follow `START_HERE.md` from step 1. Don't run anything or touch the web before it says to.

**Every other time:**
1. Read `CLAUDE.md`, then `WHERE_WE_LEFT_OFF.md` lines 1-20 only.
2. Read `READY_QUEUE.md` and say the top three rows in one line each. Run `python3 tools/queue_check.py stale`: any row agreed more than 3 days ago is said first and done before anything new.
3. For each agent in `agents/` except `_example`, run `python3 tools/kit_check.py gate agents/<agent>`. Any GATE CLOSED: say which, in one line.
4. No job named? Take it from the PASTE THIS NEXT TIME opener and say in one line which job you're starting. Then start it.
5. Before acting on anything the handover says (a file is broken, something waits on the owner), check it now. The handover says what was true when it was written.
6. All session: the owner's answers go into `answers/A_<date>.md` word for word, the same turn. Finished jobs are marked done in the queue the same turn, so the session can end at any moment.
