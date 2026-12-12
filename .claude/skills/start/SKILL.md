---
name: start
description: Start a working session on this project. Use when the owner says /start, "start a session", or opens by naming a job.
---
# Start a session
**First time (no agent in `agents/` but `_example`):** don't run anything, read anything aloud or touch the web. Say what the kit does in one line, then ask for three things only, in one message:
1. your job and the one task you want an agent to do (talk it, don't type it);
2. one good example and one bad one, with a line on why (no good one yet is fine: the first run becomes it);
3. that once it's built, you'll run it once and say what's wrong.
Fill the top of `CLAUDE.md` from their answer yourself. Then follow the /agent skill's Build; it asks for anything else later, one step at a time, with a one-line reason.

**Every other time:**
1. Read `CLAUDE.md`, then `WHERE_WE_LEFT_OFF.md` lines 1-20 only.
2. Read `READY_QUEUE.md` and say the top three rows in one line each.
3. For each agent in `agents/`, run `python3 tools/kit_check.py gate agents/<agent>`. Any GATE CLOSED: say which, in one line.
4. No job named? Take it from the PASTE THIS NEXT TIME opener and say in one line which job you're starting. Then start it.
5. Before acting on anything the handover says (a file is broken, something waits on the owner), check it now. The handover says what was true when it was written.
6. All session: the owner's answers go into `answers/A_<date>.md` word for word, the same turn. Finished jobs are marked done in the queue the same turn, so the session can end at any moment.
